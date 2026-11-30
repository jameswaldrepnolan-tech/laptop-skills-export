#!/usr/bin/env python3
"""Reflexion Engine CLI (debrief_cli.py).

Deterministic Stage-1 session miner (transcript.jsonl + transcript_full.jsonl
escalation + git fallback), AGENTS.md smell gate, and outcome-grounded
provenance ledger (.agents/debrief/provenance.json). Zero external dependencies.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

USER_CORRECTION_RE = re.compile(
    r"\b(?:no,\s+that'?s\s+wrong|don'?t\s+do|stop\s+doing|actually,|why\s+did\s+you|"
    r"revert\s+that|wrong\s+file|you\s+broke|not\s+what\s+i\s+asked|fix\s+the\s+issues)\b",
    re.I,
)
NORMALIZE_NOISE_RE = re.compile(
    r"(?:0x[0-9a-fA-F]+|\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|"
    r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}[^\s]*|\bline\s+\d+\b|:\d+:\d+|/tmp/[^\s]+)"
)
SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Private Key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]{10,}")),
    ("AWS Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("API Secret", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Bearer Token", re.compile(r"Authorization:\s*Bearer\s+[A-Za-z0-9._-]{24,}")),
]
LINT_LEAKAGE_RE = re.compile(
    r"\b(?:2|4)\s+spaces?\s+indent|max(?:imum)?\s+line\s+length|PEP\s*8|sort\s+imports\b", re.I
)


def scan_secrets(text: str) -> List[str]:
    return [label for label, pat in SECRET_PATTERNS if pat.search(text)]


def redact_secrets(text: str) -> str:
    out = text
    for label, pat in SECRET_PATTERNS:
        out = pat.sub(f"[REDACTED:{label}]", out)
    return out


def normalize_error(msg: str) -> Tuple[str, str]:
    cleaned = NORMALIZE_NOISE_RE.sub("<N>", msg.strip())
    cleaned = re.sub(r"\s+", " ", cleaned)[:200]
    sig = hashlib.sha256(cleaned.encode("utf-8")).hexdigest()[:12]
    return sig, cleaned


def read_full_line(full_path: Path, line_idx_0: int) -> Optional[Dict[str, Any]]:
    if not full_path.exists():
        return None
    try:
        with full_path.open("r", encoding="utf-8", errors="replace") as f:
            for idx, raw in enumerate(f):
                if idx == line_idx_0:
                    return json.loads(raw)
    except Exception:
        return None
    return None


def mine_transcript(transcript_path: Path) -> Dict[str, Any]:
    full_path = transcript_path.with_name("transcript_full.jsonl")
    error_clusters: Dict[str, Dict[str, Any]] = {}
    file_edits: Counter[str] = Counter()
    user_corrections: List[Dict[str, Any]] = []
    expanded_lines = 0
    total_lines = 0

    with transcript_path.open("r", encoding="utf-8", errors="replace") as f:
        for idx, raw in enumerate(f):
            raw = raw.strip()
            if not raw:
                continue
            total_lines += 1
            try:
                rec = json.loads(raw)
            except json.JSONDecodeError:
                continue

            role = str(rec.get("role", rec.get("type", ""))).lower()
            text_blob = json.dumps(rec, ensure_ascii=False)

            # Track file edits
            tool_name = str(rec.get("tool", rec.get("name", "")))
            if tool_name in ("write_to_file", "replace_file_content", "multi_replace_file_content"):
                args = rec.get("args", rec.get("arguments", {}))
                if isinstance(args, dict):
                    tf = args.get("TargetFile") or args.get("path") or ""
                    if tf:
                        file_edits[str(tf)] += 1

            # Flag user corrections
            if role == "user":
                content = str(rec.get("content", rec.get("text", "")))
                if USER_CORRECTION_RE.search(content):
                    user_corrections.append({"line": idx + 1, "excerpt": redact_secrets(content[:220])})

            # Flag tool errors / non-zero exit codes
            exit_code = rec.get("exit_code")
            has_error = (
                (isinstance(exit_code, int) and exit_code != 0)
                or bool(rec.get("error"))
                or "Traceback (most recent call last)" in text_blob
                or "exited with code" in text_blob
            )
            if has_error:
                if rec.get("truncated_fields"):
                    expanded = read_full_line(full_path, idx)
                    if expanded:
                        rec = expanded
                        expanded_lines += 1
                err_text = str(rec.get("error") or rec.get("stderr") or rec.get("output") or text_blob)
                sig, sample = normalize_error(redact_secrets(err_text))
                entry = error_clusters.setdefault(
                    sig, {"signature": sig, "count": 0, "first_line": idx + 1, "last_line": idx + 1, "sample": sample}
                )
                entry["count"] += 1
                entry["last_line"] = idx + 1

    retry_loops = [v for v in error_clusters.values() if v["count"] >= 3]
    high_churn_files = [{"file": f, "edits": c} for f, c in file_edits.most_common(10) if c >= 3]

    return {
        "source": str(transcript_path),
        "total_lines": total_lines,
        "expanded_from_full": expanded_lines,
        "retry_loops": sorted(retry_loops, key=lambda x: x["count"], reverse=True)[:8],
        "error_clusters": sorted(error_clusters.values(), key=lambda x: x["count"], reverse=True)[:10],
        "high_churn_files": high_churn_files,
        "user_corrections": user_corrections[:10],
    }


def mine_git_fallback(repo: Path) -> Dict[str, Any]:
    info: Dict[str, Any] = {"source": f"git-fallback:{repo}", "recent_commits": [], "reverts_or_fixups": [], "modified_files": []}
    if not (repo / ".git").exists():
        info["note"] = "Not a git repository and no transcript.jsonl found."
        return info
    try:
        log = subprocess.check_output(
            ["git", "log", "-n", "15", "--oneline"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
        ).splitlines()
        info["recent_commits"] = [redact_secrets(l) for l in log]
        info["reverts_or_fixups"] = [
            redact_secrets(l) for l in log if re.search(r"\b(?:revert|fixup|hotfix|oops|typo|retry)\b", l, re.I)
        ]
    except Exception:
        pass
    try:
        status = subprocess.check_output(
            ["git", "status", "--short"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
        ).splitlines()
        info["modified_files"] = status[:30]
    except Exception:
        pass
    return info


def cmd_mine(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    tpath = Path(args.transcript).expanduser() if args.transcript else None

    if tpath and tpath.exists():
        digest = mine_transcript(tpath)
        digest["mode"] = "transcript"
    else:
        digest = mine_git_fallback(repo)
        digest["mode"] = "git-fallback"
        if tpath:
            digest["missing_transcript"] = str(tpath)

    out_str = json.dumps(digest, indent=2)
    if args.out:
        Path(args.out).expanduser().write_text(out_str + "\n", encoding="utf-8")
        print(f"Wrote Anomaly Digest to {args.out}")
    else:
        print(out_str)
    return 0


def cmd_smell_check(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    errors: List[str] = []
    warnings: List[str] = []

    agents_md = repo / "AGENTS.md"
    if agents_md.exists():
        txt = agents_md.read_text(encoding="utf-8", errors="replace")
        lines = txt.splitlines()
        if len(lines) >= 200:
            errors.append(f"AGENTS.md Context Bloat: {len(lines)} lines (>=200 hard limit)")
        elif len(lines) >= 150:
            warnings.append(f"AGENTS.md approaching limit: {len(lines)} lines (>=150 warn)")
        if LINT_LEAKAGE_RE.search(txt):
            warnings.append("AGENTS.md potential Lint Leakage (formatting/PEP8/indent prose)")
        for label in scan_secrets(txt):
            errors.append(f"AGENTS.md potential secret detected ({label})")

    rules_dir = repo / ".agents" / "rules"
    if rules_dir.is_dir():
        for sub in sorted(rules_dir.iterdir()):
            if sub.is_dir() and list(sub.rglob("*.md")):
                errors.append(f"Nested rule folder .agents/rules/{sub.name}/ is silently ignored (keep flat)")
        for rf in sorted(rules_dir.glob("*.md")):
            rt = rf.read_text(encoding="utf-8", errors="replace")
            if not rt.startswith("---\n"):
                errors.append(f".agents/rules/{rf.name}: Missing YAML frontmatter")
            if re.search(r"^trigger:\s*(?:alwaysOn|modelDecision)\b", rt, re.M):
                errors.append(f".agents/rules/{rf.name}: camelCase trigger is silently discarded (use snake_case)")
            if re.search(r"^globs:\s*\*", rt, re.M):
                errors.append(f".agents/rules/{rf.name}: Unquoted glob starting with '*' breaks YAML")

    print(f"Debrief Smell Check ({repo}):")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [FAIL] {e}")
    if not errors and not warnings:
        print("  PASS: Zero configuration smells or rule syntax errors.")
    return 1 if errors else 0


def ledger_paths(repo: Path) -> Tuple[Path, Path, Path]:
    base = repo / ".agents" / "debrief"
    return base / "provenance.json", base / "candidates.json", base / "archive.md"


def load_json_file(path: Path, default: Dict[str, Any]) -> Dict[str, Any]:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def cmd_ledger_record(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    prov_path, cand_path, _ = ledger_paths(repo)
    prov_path.parent.mkdir(parents=True, exist_ok=True)

    payload_text = " ".join([args.failure_mode, args.hypothesis, args.outcome, args.target_file])
    leaks = scan_secrets(payload_text)
    if leaks:
        print(f"BLOCKED: Potential secret detected ({', '.join(leaks)}). Refusing to write ledger.", file=sys.stderr)
        return 1

    today = dt.date.today().isoformat()
    ref_paths = [p.strip() for p in args.referenced_paths.split(",") if p.strip()] if args.referenced_paths else []

    # Check if already promoted in provenance.json
    prov = load_json_file(prov_path, {"schema_version": 1, "rules": []})
    for r in prov["rules"]:
        if r["rule_id"] == args.id:
            r["recurrence_count"] = int(r.get("recurrence_count", 1)) + 1
            r["outcome"] = args.outcome
            r["last_validated"] = today
            if ref_paths:
                r["referenced_paths"] = ref_paths
            prov_path.write_text(json.dumps(prov, indent=2) + "\n", encoding="utf-8")
            print(f"Updated promoted rule {args.id} (recurrence_count={r['recurrence_count']}) in {prov_path}")
            return 0

    # If low/medium severity and not forced, check candidates.json recurrence threshold (>=2)
    cand = load_json_file(cand_path, {"schema_version": 1, "candidates": []})
    existing_cand = next((c for c in cand["candidates"] if c["candidate_id"] == args.id), None)

    if args.severity != "high" and not args.force_promote:
        if existing_cand is None:
            cand["candidates"].append({
                "candidate_id": args.id,
                "target_primitive": args.target_primitive,
                "target_file": args.target_file,
                "failure_mode": args.failure_mode,
                "hypothesis": args.hypothesis,
                "outcome": args.outcome,
                "recurrence_count": 1,
                "promote_at": 2,
                "first_seen": today,
                "last_seen": today,
            })
            cand_path.write_text(json.dumps(cand, indent=2) + "\n", encoding="utf-8")
            print(f"Staged 1st-sighting candidate {args.id} in {cand_path} (will become promotion-eligible at recurrence=2)")
            return 0
        else:
            existing_cand["recurrence_count"] = int(existing_cand.get("recurrence_count", 1)) + 1
            existing_cand["last_seen"] = today
            cand["candidates"] = [c for c in cand["candidates"] if c["candidate_id"] != args.id]
            cand_path.write_text(json.dumps(cand, indent=2) + "\n", encoding="utf-8")
            rec_count = existing_cand["recurrence_count"]
    else:
        rec_count = (int(existing_cand.get("recurrence_count", 0)) + 1) if existing_cand else 1
        if existing_cand:
            cand["candidates"] = [c for c in cand["candidates"] if c["candidate_id"] != args.id]
            cand_path.write_text(json.dumps(cand, indent=2) + "\n", encoding="utf-8")

    prov["rules"].append({
        "rule_id": args.id,
        "status": "promoted",
        "severity": args.severity,
        "target_primitive": args.target_primitive,
        "target_file": args.target_file,
        "failure_mode": args.failure_mode,
        "hypothesis": args.hypothesis,
        "outcome": args.outcome,
        "recurrence_count": rec_count,
        "referenced_paths": ref_paths,
        "added_date": today,
        "last_validated": today,
    })
    prov_path.write_text(json.dumps(prov, indent=2) + "\n", encoding="utf-8")
    print(f"Promoted rule {args.id} (severity={args.severity}, recurrence_count={rec_count}) to {prov_path}")
    return 0


def cmd_ledger_audit(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    prov_path, cand_path, _ = ledger_paths(repo)
    prov = load_json_file(prov_path, {"schema_version": 1, "rules": []})
    cand = load_json_file(cand_path, {"schema_version": 1, "candidates": []})
    today = dt.date.today()

    flagged = 0
    print(f"Provenance Ledger Audit ({repo})")
    print(f"  Promoted rules: {len(prov['rules'])} | Staged candidates: {len(cand['candidates'])}")

    for r in prov["rules"]:
        issues: List[str] = []
        for rp in r.get("referenced_paths", []):
            if not (repo / rp).exists():
                issues.append(f"DRIFTED (missing path: {rp})")
        try:
            lv = dt.date.fromisoformat(r.get("last_validated", "2000-01-01"))
            age = (today - lv).days
            if age > args.max_age_days:
                issues.append(f"STALE ({age}d > {args.max_age_days}d)")
        except ValueError:
            issues.append("INVALID_DATE")
        if issues:
            flagged += 1
            print(f"  [AUDIT] {r['rule_id']} ({r['target_file']}): {', '.join(issues)}")

    agents_md = repo / "AGENTS.md"
    if agents_md.exists():
        ln = len(agents_md.read_text(encoding="utf-8", errors="replace").splitlines())
        print(f"  AGENTS.md budget: {ln} / 200 lines")

    if flagged == 0:
        print("  PASS: All promoted rules are valid and within TTL.")
    return 0


def cmd_ledger_archive(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    prov_path, _, archive_path = ledger_paths(repo)
    prov = load_json_file(prov_path, {"schema_version": 1, "rules": []})

    match = next((r for r in prov["rules"] if r["rule_id"] == args.id), None)
    if not match:
        print(f"ERROR: Rule ID '{args.id}' not found in {prov_path}", file=sys.stderr)
        return 1

    prov["rules"] = [r for r in prov["rules"] if r["rule_id"] != args.id]
    prov_path.write_text(json.dumps(prov, indent=2) + "\n", encoding="utf-8")

    today = dt.date.today().isoformat()
    header = "# Archived Debrief Rules\n\n" if not archive_path.exists() else ""
    entry = (
        f"{header}## {today} — `{match['rule_id']}` ({match['target_file']})\n"
        f"- **Archived Reason**: {args.reason}\n"
        f"- **Failure Mode**: {match['failure_mode']}\n"
        f"- **Outcome**: {match['outcome']} (recurrence={match['recurrence_count']})\n\n"
    )
    with archive_path.open("a", encoding="utf-8") as f:
        f.write(entry)
    print(f"Archived {args.id} to {archive_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Reflexion Engine (/debrief) CLI")
    sub = p.add_subparsers(dest="command", required=True)

    p_mine = sub.add_parser("mine", help="Deterministically mine transcript.jsonl (or git fallback) into an Anomaly Digest")
    p_mine.add_argument("--repo", default=".", help="Repository path")
    p_mine.add_argument("--transcript", default=None, help="Path to transcript.jsonl")
    p_mine.add_argument("--out", default=None, help="Optional JSON output file")
    p_mine.set_defaults(func=cmd_mine)

    p_sm = sub.add_parser("smell-check", help="Check AGENTS.md smells and .agents/rules/*.md syntax")
    p_sm.add_argument("--repo", default=".", help="Repository path")
    p_sm.set_defaults(func=cmd_smell_check)

    p_led = sub.add_parser("ledger", help="Manage outcome-grounded provenance ledger")
    lsub = p_led.add_subparsers(dest="ledger_cmd", required=True)

    p_rec = lsub.add_parser("record", help="Record a candidate or promoted rule with outcome & recurrence_count")
    p_rec.add_argument("--repo", default=".", help="Repository path")
    p_rec.add_argument("--id", required=True, help="Rule/Candidate ID (e.g., R-001)")
    p_rec.add_argument("--target-primitive", required=True, choices=("test", "hook", "expertise-engine", "scoped-rule", "agents-md"))
    p_rec.add_argument("--target-file", required=True, help="Target file or hook identifier")
    p_rec.add_argument("--failure-mode", required=True, help="Trigger failure mode addressed")
    p_rec.add_argument("--hypothesis", required=True, help="Rule/fix hypothesis")
    p_rec.add_argument("--outcome", required=True, help="Observed verification outcome")
    p_rec.add_argument("--severity", choices=("low", "medium", "high"), default="medium")
    p_rec.add_argument("--referenced-paths", default="", help="Comma-separated repo paths referenced by this rule")
    p_rec.add_argument("--force-promote", action="store_true", help="Promote immediately even on 1st sighting")
    p_rec.set_defaults(func=cmd_ledger_record)

    p_aud = lsub.add_parser("audit", help="Audit provenance ledger for deleted-path drift and stale rules")
    p_aud.add_argument("--repo", default=".", help="Repository path")
    p_aud.add_argument("--max-age-days", type=int, default=90, help="Staleness TTL in days")
    p_aud.set_defaults(func=cmd_ledger_audit)

    p_arc = lsub.add_parser("archive", help="Archive a pruned rule to .agents/debrief/archive.md")
    p_arc.add_argument("--repo", default=".", help="Repository path")
    p_arc.add_argument("--id", required=True, help="Rule ID to archive")
    p_arc.add_argument("--reason", required=True, help="Reason for archiving")
    p_arc.set_defaults(func=cmd_ledger_archive)

    return p


def main() -> int:
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
