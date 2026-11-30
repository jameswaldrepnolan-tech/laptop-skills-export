#!/usr/bin/env python3
"""Repo Cortex CLI (cortex_cli.py).

Per-repository institutional memory (.agents/memory/): Architecture Decision
Records (DECISIONS.md), codebase landmines (LANDMINES.md), glob-scoped
selective recall, git-backed drift detection, and compact session handoffs
(HANDOFF.md). Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Private Key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]{10,}")),
    ("AWS Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("API Secret", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Bearer Token", re.compile(r"Authorization:\s*Bearer\s+[A-Za-z0-9._-]{24,}")),
]


def scan_secrets(text: str) -> List[str]:
    return [label for label, pat in SECRET_PATTERNS if pat.search(text)]


def norm_rel(path_str: str) -> str:
    s = path_str.strip().replace("\\", "/")
    while s.startswith("./"):
        s = s[2:]
    return s


def glob_matches(rel_path: str, pattern: str) -> bool:
    rp = norm_rel(rel_path)
    pat = norm_rel(pattern)
    if not pat:
        return False
    if fnmatch.fnmatch(rp, pat):
        return True
    # Handle trailing /** matching files directly in that dir or nested
    if pat.endswith("/**"):
        prefix = pat[:-3].rstrip("/")
        if rp == prefix or rp.startswith(prefix + "/"):
            return True
    try:
        if Path(rp).match(pat):
            return True
    except Exception:
        pass
    return False


def mem_dir(repo: Path) -> Path:
    return repo / ".agents" / "memory"


def load_index(repo: Path) -> Dict[str, Any]:
    idx_path = mem_dir(repo) / "index.json"
    if not idx_path.exists():
        return {"schema_version": 1, "entries": []}
    return json.loads(idx_path.read_text(encoding="utf-8"))


def save_index(repo: Path, data: Dict[str, Any]) -> None:
    idx_path = mem_dir(repo) / "index.json"
    idx_path.parent.mkdir(parents=True, exist_ok=True)
    idx_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def cmd_init(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    md = mem_dir(repo)
    md.mkdir(parents=True, exist_ok=True)

    defaults = {
        "DECISIONS.md": "# Architecture Decision Records (ADRs)\n\n*(Recorded via `cortex_cli.py remember --type decision`)*\n",
        "LANDMINES.md": "# Repository Landmines & Gotchas\n\n*(Recorded via `cortex_cli.py remember --type landmine`)*\n",
        "HANDOFF.md": "# Session Handoff\n\n*(Updated via `cortex_cli.py handoff`)*\n",
    }
    created: List[str] = []
    for fname, body in defaults.items():
        fpath = md / fname
        if not fpath.exists():
            fpath.write_text(body, encoding="utf-8")
            created.append(fname)
    if not (md / "index.json").exists():
        save_index(repo, {"schema_version": 1, "entries": []})
        created.append("index.json")

    print(f"Initialized Repo Cortex at {md} (created: {', '.join(created) or 'already initialized'})")
    return 0


def cmd_remember(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    md = mem_dir(repo)
    if not md.exists():
        cmd_init(argparse.Namespace(repo=str(repo)))

    combined = " ".join([args.title, args.summary, args.rationale, args.globs])
    leaks = scan_secrets(combined)
    if leaks:
        print(f"BLOCKED: Potential secret detected ({', '.join(leaks)}). Refusing to write.", file=sys.stderr)
        return 1

    idx = load_index(repo)
    prefix = "ADR" if args.type == "decision" else "LM"
    existing_nums = [
        int(e["id"].split("-")[1])
        for e in idx["entries"]
        if e["id"].startswith(prefix + "-") and e["id"].split("-")[1].isdigit()
    ]
    next_num = max(existing_nums, default=0) + 1
    entry_id = f"{prefix}-{next_num:03d}"
    today = dt.date.today().isoformat()
    globs = [norm_rel(g) for g in args.globs.split(",") if g.strip()]

    target_md = md / ("DECISIONS.md" if args.type == "decision" else "LANDMINES.md")
    block = (
        f"\n## {entry_id}: {args.title.strip()} ({today}, `{args.status}`)\n"
        f"- **Scope Globs**: `{', '.join(globs) or '*'}`\n"
        f"- **Summary**: {args.summary.strip()}\n"
        f"- **Rationale**: {args.rationale.strip()}\n"
    )
    with target_md.open("a", encoding="utf-8") as f:
        f.write(block)

    idx["entries"].append({
        "id": entry_id,
        "type": args.type,
        "status": args.status,
        "title": args.title.strip(),
        "summary": args.summary.strip(),
        "rationale": args.rationale.strip(),
        "globs": globs,
        "added_date": today,
        "last_verified": today,
        "file": target_md.name,
    })
    save_index(repo, idx)
    print(f"Recorded {entry_id} ({args.type}) in {target_md} and indexed under globs: {globs}")
    return 0


def git_touched_files(repo: Path) -> List[str]:
    if not (repo / ".git").exists():
        return []
    try:
        out = subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
        ).splitlines()
        return [norm_rel(line[3:].split(" -> ")[-1]) for line in out if len(line) > 3]
    except Exception:
        return []


def cmd_recall(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    idx = load_index(repo)
    entries = [e for e in idx.get("entries", []) if e.get("status", "active") == "active"]
    if not entries:
        print(f"No active Repo Cortex entries in {mem_dir(repo)}.")
        return 0

    files = [norm_rel(f) for f in args.files.split(",") if f.strip()] if args.files else git_touched_files(repo)
    query_terms = [t.lower() for t in re.split(r"\s+", args.query.strip()) if t] if args.query else []

    hits: List[Dict[str, Any]] = []
    for e in entries:
        matched_by: List[str] = []
        if files:
            for f in files:
                if any(glob_matches(f, g) for g in e.get("globs", [])):
                    matched_by.append(f"file:{f}")
                    break
        if query_terms:
            hay = f"{e['title']} {e['summary']} {e['rationale']} {' '.join(e.get('globs', []))}".lower()
            if any(t in hay for t in query_terms):
                matched_by.append("query")
        if matched_by:
            hits.append({**e, "_matched_by": matched_by})

    if not hits:
        print(f"No matching ADRs/Landmines for files={files or 'none'} query='{args.query or ''}'.")
        return 0

    print(f"Repo Cortex Recall ({len(hits)} match(es) for {files or query_terms}):\n")
    for h in hits:
        print(f"- **{h['id']}** [{h['type'].upper()}] {h['title']} (globs: `{', '.join(h['globs'])}`)")
        print(f"  Summary  : {h['summary']}")
        print(f"  Rationale: {h['rationale']}")
    return 0


def cmd_drift(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    idx = load_index(repo)
    entries = [e for e in idx.get("entries", []) if e.get("status", "active") == "active"]
    if not entries:
        print("No active entries to check for drift.")
        return 0

    all_repo_files = [
        norm_rel(str(p.relative_to(repo)))
        for p in repo.rglob("*")
        if p.is_file() and ".git" not in p.parts and ".agents" not in p.parts
    ]

    today = dt.date.today()
    flagged = 0
    print(f"Repo Cortex Drift Audit ({repo}):")
    for e in entries:
        globs = e.get("globs", [])
        matched_files = [f for f in all_repo_files if any(glob_matches(f, g) for g in globs)]
        status_flags: List[str] = []
        if globs and not matched_files:
            status_flags.append("ORPHANED (0 files match globs)")
        elif matched_files and (repo / ".git").exists():
            since = e.get("last_verified", e.get("added_date", "2000-01-01"))
            try:
                commits = subprocess.check_output(
                    ["git", "rev-list", "--count", f"--since={since} 23:59:59", "HEAD", "--"] + matched_files[:20],
                    cwd=str(repo), text=True, stderr=subprocess.DEVNULL
                ).strip()
                c_num = int(commits) if commits.isdigit() else 0
                if c_num >= args.commit_threshold:
                    status_flags.append(f"DRIFTED ({c_num} commits to matched files since {since})")
            except Exception:
                pass
        try:
            lv = dt.date.fromisoformat(e.get("last_verified", "2000-01-01"))
            age = (today - lv).days
            if age > args.since_days:
                status_flags.append(f"STALE ({age}d > {args.since_days}d)")
        except ValueError:
            pass

        if status_flags:
            flagged += 1
            print(f"  [WARN] {e['id']} ({e['title']}): {', '.join(status_flags)}")

    if flagged == 0:
        print(f"  PASS: All {len(entries)} active entries are fresh and aligned with repository files.")
    return 0


def cmd_handoff(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    md = mem_dir(repo)
    md.mkdir(parents=True, exist_ok=True)

    combined = " ".join([args.goal, args.done, args.next, args.blockers or ""])
    leaks = scan_secrets(combined)
    if leaks:
        print(f"BLOCKED: Potential secret detected ({', '.join(leaks)}). Refusing to write handoff.", file=sys.stderr)
        return 1

    branch = "(non-git)"
    recent_commits: List[str] = []
    touched = git_touched_files(repo)
    if (repo / ".git").exists():
        try:
            branch = subprocess.check_output(
                ["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
            ).strip()
        except Exception:
            branch = "(unborn)"
        try:
            recent_commits = subprocess.check_output(
                ["git", "log", "-n", "3", "--oneline"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
            ).splitlines()
        except Exception:
            pass

    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        f"# Session Handoff ({now})",
        "",
        f"- **Branch**: `{branch}`",
        f"- **Goal**: {args.goal.strip()}",
        f"- **Completed**: {args.done.strip()}",
        f"- **Exact Next Step**: {args.next.strip()}",
        f"- **Blockers / Open Questions**: {(args.blockers or 'None').strip()}",
        "",
        "## Working Tree",
        *(f"- `{f}`" for f in touched[:15]),
        *([] if touched else ["- *(Clean working tree)*"]),
        "",
        "## Recent Commits",
        *(f"- `{c}`" for c in recent_commits),
        *([] if recent_commits else ["- *(No commits yet)*"]),
        "",
    ]
    handoff_path = md / "HANDOFF.md"
    handoff_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote compact handoff ({len(lines)} lines) to {handoff_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Repo Cortex — Per-Repository Memory & Handoff CLI")
    sub = p.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize .agents/memory/ in a repository")
    p_init.add_argument("--repo", default=".", help="Repository path")
    p_init.set_defaults(func=cmd_init)

    p_rem = sub.add_parser("remember", help="Record a glob-scoped ADR or Landmine (secret-audited)")
    p_rem.add_argument("--repo", default=".", help="Repository path")
    p_rem.add_argument("--type", required=True, choices=("decision", "landmine"))
    p_rem.add_argument("--title", required=True, help="Short title")
    p_rem.add_argument("--summary", required=True, help="1-line actionable rule or summary")
    p_rem.add_argument("--rationale", required=True, help="Why this decision or landmine exists")
    p_rem.add_argument("--globs", required=True, help="Comma-separated repo-relative file globs (e.g., src/auth/**)")
    p_rem.add_argument("--status", choices=("active", "superseded"), default="active")
    p_rem.set_defaults(func=cmd_remember)

    p_rec = sub.add_parser("recall", help="Selectively recall ADRs/Landmines matching touched files or query")
    p_rec.add_argument("--repo", default=".", help="Repository path")
    p_rec.add_argument("--files", default="", help="Comma-separated repo-relative file paths (default: git status)")
    p_rec.add_argument("--query", default="", help="Optional keyword query")
    p_rec.set_defaults(func=cmd_recall)

    p_dr = sub.add_parser("drift", help="Detect drifted or orphaned ADRs/Landmines via git log")
    p_dr.add_argument("--repo", default=".", help="Repository path")
    p_dr.add_argument("--since-days", type=int, default=90, help="Staleness TTL in days")
    p_dr.add_argument("--commit-threshold", type=int, default=5, help="Commits to matched files triggering drift warning")
    p_dr.set_defaults(func=cmd_drift)

    p_ho = sub.add_parser("handoff", help="Write a compact .agents/memory/HANDOFF.md with live git state")
    p_ho.add_argument("--repo", default=".", help="Repository path")
    p_ho.add_argument("--goal", required=True, help="Current goal")
    p_ho.add_argument("--done", required=True, help="Completed verified work")
    p_ho.add_argument("--next", required=True, help="Exact next step")
    p_ho.add_argument("--blockers", default="None", help="Blockers or open questions")
    p_ho.set_defaults(func=cmd_handoff)

    return p


def main() -> int:
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
