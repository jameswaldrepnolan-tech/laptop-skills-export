#!/usr/bin/env python3
"""Antigravity Config Doctor & Skill Studio CLI (ag_doctor.py).

Audits Antigravity skills, workspace rules, AGENTS.md smells, and hooks.json;
detects skill trigger-description collisions; measures always-on token budgets;
and scaffolds spec-compliant skills. Zero external dependencies (Python 3 stdlib).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

SKILL_DIR = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
VALID_TRIGGERS = {"always_on", "model_decision", "glob", "manual"}
CAMEL_TRIGGERS = {"alwaysOn", "modelDecision"}
VALID_HOOK_EVENTS = {
    "SessionStart",
    "PreInvocation",
    "PreToolUse",
    "PostToolUse",
    "PostInvocation",
    "Stop",
}
MATCHER_HOOK_EVENTS = {"PreToolUse", "PostToolUse"}

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "when", "use", "any",
    "all", "your", "into", "over", "only", "also", "are", "can", "not", "you",
    "runs", "run", "automatically", "whenever", "based", "without", "before",
    "after", "about", "using", "across", "each", "more", "than", "other",
}

SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Private Key Block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]{20,}")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("OpenAI/Stripe Secret Key", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Hardcoded Bearer Token", re.compile(r"Authorization:\s*Bearer\s+[A-Za-z0-9._-]{24,}")),
]

LINT_LEAKAGE_PATTERNS = [
    re.compile(r"\b(?:2|4)\s+spaces?\s+(?:indent|indentation)\b", re.I),
    re.compile(r"\bmax(?:imum)?\s+line\s+length\b", re.I),
    re.compile(r"\b(?:camelCase|PascalCase|snake_case)\s+for\s+(?:variables|functions|classes)\b", re.I),
    re.compile(r"\bimport\s+order(?:ing)?\b|\bsort\s+imports\b", re.I),
    re.compile(r"\bPEP\s*8\b|\bsemicolons?\s+(?:required|forbidden)\b", re.I),
]

BLIND_REF_RE = re.compile(r"^\s*(?:[-*]\s*)?(?:see|read|refer\s+to)\s+[`'\"]?[\w./-]+\.(?:md|txt|json|yaml|yml)[`'\"]?\.?\s*$", re.I)


def resolve_skills_root(explicit: Optional[str] = None) -> Path:
    if explicit:
        return Path(explicit).expanduser()
    env_root = os.environ.get("ANTIGRAVITY_SKILLS_ROOT")
    if env_root:
        return Path(env_root).expanduser()
    if (SKILL_DIR / "SKILL.md").exists():
        return SKILL_DIR.parent
    for cand in (Path.home() / ".gemini" / "skills", Path.home() / ".gemini" / "config" / "skills"):
        if cand.exists():
            return cand
    return Path.home() / ".gemini" / "skills"


def scan_secrets(text: str) -> List[str]:
    return [label for label, pat in SECRET_PATTERNS if pat.search(text)]


def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str, List[str]]:
    """Parse YAML frontmatter and also return raw frontmatter lines for syntax checks."""
    if not text.startswith("---\n"):
        return {}, text, []
    end_idx = text.find("\n---", 4)
    if end_idx == -1:
        return {}, text, []
    raw_fm = text[4:end_idx]
    body = text[end_idx + 4:].lstrip("\n")
    raw_lines = raw_fm.splitlines()

    data: Dict[str, str] = {}
    i = 0
    while i < len(raw_lines):
        line = raw_lines[i]
        if not line.strip() or line.strip().startswith("#"):
            i += 1
            continue
        if ":" in line and not line.startswith((" ", "\t")):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|", "|-"):
                block: List[str] = []
                i += 1
                while i < len(raw_lines) and (raw_lines[i].startswith((" ", "\t")) or not raw_lines[i].strip()):
                    block.append(raw_lines[i].strip())
                    i += 1
                data[key] = " ".join(x for x in block if x).strip()
                continue
            elif val == "":
                i += 1
                while i < len(raw_lines) and raw_lines[i].startswith((" ", "\t")):
                    sub = raw_lines[i].strip()
                    if ":" in sub:
                        sk, sv = sub.split(":", 1)
                        data[f"{key}.{sk.strip()}"] = sv.strip().strip('"').strip("'")
                    i += 1
                continue
            else:
                data[key] = val.strip('"').strip("'")
        i += 1
    return data, body, raw_lines


def estimate_tokens(text: str) -> int:
    return max(1, (len(text) + 3) // 4) if text else 0


def audit_skill_dir(skill_dir: Path) -> Tuple[List[str], List[str], Optional[Tuple[str, str]]]:
    errors: List[str] = []
    warnings: List[str] = []
    meta_pair: Optional[Tuple[str, str]] = None

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"{skill_dir.name}: Missing SKILL.md")
        return errors, warnings, None

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm, body, _ = parse_frontmatter(text)
    name = fm.get("name", "")
    desc = fm.get("description", "")

    if not name:
        errors.append(f"{skill_dir.name}: SKILL.md missing frontmatter 'name'")
    else:
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{skill_dir.name}: Invalid name '{name}' (must match ^[a-z0-9]+(-[a-z0-9]+)*$, <=64 chars)")
        if name != skill_dir.name:
            errors.append(f"{skill_dir.name}: Frontmatter name '{name}' != directory '{skill_dir.name}'")

    if not desc:
        errors.append(f"{skill_dir.name}: SKILL.md missing frontmatter 'description'")
    elif len(desc) > 1024:
        errors.append(f"{skill_dir.name}: Description too long ({len(desc)} > 1024 chars)")
    else:
        meta_pair = (name or skill_dir.name, desc)

    lines = len(text.splitlines())
    if lines > 500:
        errors.append(f"{skill_dir.name}: SKILL.md exceeds 500-line limit ({lines} lines)")
    elif lines > 250:
        warnings.append(f"{skill_dir.name}: SKILL.md is {lines} lines (recommended <250)")

    # Check relative links in SKILL.md and INDEX.md
    for md_name in ("SKILL.md", "INDEX.md"):
        md_path = skill_dir / md_name
        if not md_path.exists():
            continue
        md_text = md_path.read_text(encoding="utf-8", errors="replace")
        for link in LINK_RE.findall(md_text):
            if link.startswith(("http://", "https://", "mailto:", "#", "file://")):
                continue
            target = (skill_dir / link.split("#")[0]).resolve()
            if not target.exists():
                errors.append(f"{skill_dir.name}: Broken relative link in {md_name}: '{link}'")

    # Check reference module budgets
    refs_dir = skill_dir / "references"
    if refs_dir.exists():
        for ref in sorted(refs_dir.glob("*.md")):
            ref_lines = len(ref.read_text(encoding="utf-8", errors="replace").splitlines())
            if ref_lines > 350:
                warnings.append(f"{skill_dir.name}: references/{ref.name} is {ref_lines} lines (>300 recommended)")

    # Secret scan
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file() or path.suffix in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"}:
            continue
        content = path.read_text(encoding="utf-8", errors="replace")
        for label in scan_secrets(content):
            errors.append(f"{skill_dir.name}: Potential secret ({label}) in {path.relative_to(skill_dir)}")

    return errors, warnings, meta_pair


def tokenize_desc(desc: str) -> Set[str]:
    words = re.findall(r"[a-z0-9][a-z0-9_-]{2,}", desc.lower())
    return {w for w in words if w not in STOPWORDS}


def find_collisions(skills_meta: List[Tuple[str, str]], threshold: float = 0.40) -> List[Tuple[str, str, float, List[str]]]:
    hits: List[Tuple[str, str, float, List[str]]] = []
    tokenized = [(name, tokenize_desc(desc)) for name, desc in skills_meta]
    for i in range(len(tokenized)):
        n1, s1 = tokenized[i]
        for j in range(i + 1, len(tokenized)):
            n2, s2 = tokenized[j]
            if not s1 or not s2:
                continue
            # Skip intentional expert-* slash-command wrappers vs expertise-engine
            if (n1 == "expertise-engine" and n2.startswith("expert")) or (n2 == "expertise-engine" and n1.startswith("expert")):
                continue
            inter = s1 & s2
            union = s1 | s2
            score = len(inter) / len(union)
            if score >= threshold:
                hits.append((n1, n2, score, sorted(inter)[:8]))
    hits.sort(key=lambda x: x[2], reverse=True)
    return hits


def audit_workspace_rules(workspace: Path) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []

    rules_dir = workspace / ".agents" / "rules"
    if rules_dir.is_dir():
        # Check nested subdirectories (silently ignored unless registered)
        for sub in sorted(rules_dir.iterdir()):
            if sub.is_dir():
                nested_mds = list(sub.rglob("*.md"))
                if nested_mds:
                    errors.append(
                        f"rules: Nested subfolder '.agents/rules/{sub.name}/' has {len(nested_mds)} .md file(s) "
                        "(Antigravity only auto-scans immediate .md children of .agents/rules/)"
                    )

        for rule_file in sorted(rules_dir.glob("*.md")):
            text = rule_file.read_text(encoding="utf-8", errors="replace")
            fm, _, raw_lines = parse_frontmatter(text)
            if not raw_lines:
                errors.append(f"rules/{rule_file.name}: Missing YAML frontmatter (silently discarded by Antigravity)")
                continue

            trig = fm.get("trigger", "")
            if not trig:
                errors.append(f"rules/{rule_file.name}: Missing 'trigger:' in frontmatter (silently discarded)")
            elif trig in CAMEL_TRIGGERS:
                errors.append(f"rules/{rule_file.name}: camelCase trigger '{trig}' is silently discarded (use snake_case)")
            elif trig not in VALID_TRIGGERS:
                errors.append(f"rules/{rule_file.name}: Unknown trigger '{trig}' (expected {sorted(VALID_TRIGGERS)})")

            for rl in raw_lines:
                stripped = rl.strip()
                if stripped.startswith("globs:"):
                    raw_val = stripped.split(":", 1)[1].strip()
                    if raw_val.startswith("*"):
                        errors.append(
                            f"rules/{rule_file.name}: Unquoted glob starting with '*' ({raw_val}) breaks YAML parsing — quote it"
                        )
                    if trig == "always_on" and raw_val:
                        warnings.append(f"rules/{rule_file.name}: 'globs' is set alongside 'trigger: always_on' (use 'trigger: glob')")
            for label in scan_secrets(text):
                errors.append(f"rules/{rule_file.name}: Potential secret ({label}) detected")

    # Audit AGENTS.md / GEMINI.md smells
    for cfg_name in ("AGENTS.md", "GEMINI.md"):
        cfg_path = workspace / cfg_name
        if not cfg_path.exists():
            continue
        text = cfg_path.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()
        if len(lines) >= 200:
            errors.append(f"{cfg_name}: Context Bloat ({len(lines)} lines >= 200 hard limit; arXiv:2606.15828)")
        elif len(lines) >= 150:
            warnings.append(f"{cfg_name}: Approaching Context Bloat ({len(lines)} lines >= 150 warning threshold)")

        for pat in LINT_LEAKAGE_PATTERNS:
            if pat.search(text):
                warnings.append(f"{cfg_name}: Potential Lint Leakage detected ({pat.pattern}) — prefer linter/formatter/hook")
                break

        blind_refs = [i + 1 for i, ln in enumerate(lines) if BLIND_REF_RE.match(ln)]
        if blind_refs:
            warnings.append(f"{cfg_name}: Potential Blind Reference(s) on line(s) {blind_refs[:5]} — explain why/when to read")

        for label in scan_secrets(text):
            errors.append(f"{cfg_name}: Potential secret ({label}) detected")

        # Init Fossilization check if inside a git repo
        if (workspace / ".git").exists():
            try:
                file_commits = subprocess.check_output(
                    ["git", "rev-list", "--count", "HEAD", "--", cfg_name],
                    cwd=str(workspace), stderr=subprocess.DEVNULL, text=True
                ).strip()
                total_commits = subprocess.check_output(
                    ["git", "rev-list", "--count", "HEAD"],
                    cwd=str(workspace), stderr=subprocess.DEVNULL, text=True
                ).strip()
                if file_commits == "1" and int(total_commits) > 50:
                    warnings.append(f"{cfg_name}: Possible Init Fossilization (only 1 commit across {total_commits} repo commits)")
            except Exception:
                pass

    return errors, warnings


def audit_hooks_file(hooks_path: Path, workspace: Optional[Path] = None) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    if not hooks_path.exists():
        return errors, warnings

    raw = hooks_path.read_text(encoding="utf-8", errors="replace")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        errors.append(f"{hooks_path}: Invalid JSON ({exc})")
        return errors, warnings

    if not isinstance(data, dict):
        errors.append(f"{hooks_path}: Root must be a JSON object mapping hook names to event maps")
        return errors, warnings

    if "hooks" in data and len(data) == 1 and isinstance(data["hooks"], dict):
        errors.append(f"{hooks_path}: Do not wrap hooks in an outer 'hooks' key — top-level keys must be hook names")

    has_pre_or_post = False
    for hook_name, events in data.items():
        if not isinstance(events, dict):
            errors.append(f"{hooks_path}: Hook '{hook_name}' must map to an object of lifecycle events")
            continue
        for ev_name, entries in events.items():
            if ev_name not in VALID_HOOK_EVENTS:
                errors.append(f"{hooks_path}: Hook '{hook_name}' has invalid event '{ev_name}' (valid: {sorted(VALID_HOOK_EVENTS)})")
                continue
            if not isinstance(entries, list):
                errors.append(f"{hooks_path}: Hook '{hook_name}.{ev_name}' must be an array")
                continue
            if ev_name in MATCHER_HOOK_EVENTS:
                has_pre_or_post = True
                for idx, grp in enumerate(entries):
                    if not isinstance(grp, dict) or "hooks" not in grp or not isinstance(grp["hooks"], list):
                        errors.append(f"{hooks_path}: '{hook_name}.{ev_name}[{idx}]' must be a matcher group with a 'hooks' array")
                        continue
                    for h_idx, h in enumerate(grp["hooks"]):
                        if not isinstance(h, dict) or h.get("type") != "command" or not h.get("command"):
                            errors.append(f"{hooks_path}: '{hook_name}.{ev_name}[{idx}].hooks[{h_idx}]' must have type='command' and non-empty 'command'")
            else:
                for idx, h in enumerate(entries):
                    if not isinstance(h, dict) or h.get("type") != "command" or not h.get("command"):
                        errors.append(f"{hooks_path}: '{hook_name}.{ev_name}[{idx}]' must have type='command' and non-empty 'command'")

    if has_pre_or_post and workspace is not None:
        has_git_precommit = (workspace / ".git" / "hooks" / "pre-commit").exists() or (workspace / ".pre-commit-config.yaml").exists()
        if not has_git_precommit:
            warnings.append(
                f"{hooks_path}: PreToolUse/PostToolUse hooks execute reliably in agy CLI but may not fire in Antigravity IDE — "
                "pair critical guardrails with a git pre-commit hook or CI check"
            )

    for label in scan_secrets(raw):
        errors.append(f"{hooks_path}: Potential secret ({label}) detected")

    return errors, warnings


def cmd_audit(args: argparse.Namespace) -> int:
    skills_root = resolve_skills_root(args.skills_root)
    workspace = Path(args.workspace).expanduser().resolve() if args.workspace else Path.cwd()

    all_errors: List[str] = []
    all_warnings: List[str] = []
    skills_meta: List[Tuple[str, str]] = []
    audited_skills = 0

    for root_label, root_dir in (("global", skills_root), ("workspace", workspace / ".agents" / "skills")):
        if not root_dir.is_dir():
            continue
        for entry in sorted(root_dir.iterdir()):
            if entry.is_dir() and not entry.name.startswith("."):
                errs, warns, meta = audit_skill_dir(entry)
                all_errors.extend(f"[{root_label}] {e}" for e in errs)
                all_warnings.extend(f"[{root_label}] {w}" for w in warns)
                if meta:
                    skills_meta.append(meta)
                audited_skills += 1

    collisions = find_collisions(skills_meta, threshold=args.collision_threshold)
    for n1, n2, score, shared in collisions:
        all_warnings.append(
            f"[trigger-collision] '{n1}' <-> '{n2}' similarity={score:.2f} (shared: {', '.join(shared)})"
        )

    r_errs, r_warns = audit_workspace_rules(workspace)
    all_errors.extend(r_errs)
    all_warnings.extend(r_warns)

    for hp, ws in (
        (workspace / ".agents" / "hooks.json", workspace),
        (Path.home() / ".gemini" / "config" / "hooks.json", None),
    ):
        h_errs, h_warns = audit_hooks_file(hp, ws)
        all_errors.extend(h_errs)
        all_warnings.extend(h_warns)

    legacy_settings = Path.home() / ".gemini" / "antigravity-cli" / "settings.json"
    if legacy_settings.exists():
        try:
            legacy_txt = legacy_settings.read_text(encoding="utf-8", errors="replace")
            if "PreToolUse" in legacy_txt or "PostToolUse" in legacy_txt or "Stop" in legacy_txt:
                all_errors.append(
                    f"Legacy hook definitions found in {legacy_settings} (not loaded by Antigravity — move to ~/.gemini/config/hooks.json)"
                )
        except Exception:
            pass

    print(f"Antigravity Config Doctor Audit")
    print(f"  Skills root: {skills_root} ({audited_skills} skills audited)")
    print(f"  Workspace  : {workspace}")
    if all_warnings:
        print(f"\nWarnings ({len(all_warnings)}):")
        for w in all_warnings:
            print(f"  [WARN] {w}")
    if all_errors:
        print(f"\nErrors ({len(all_errors)}):")
        for e in all_errors:
            print(f"  [FAIL] {e}")
        return 1

    print("\nPASS: Zero errors across all audited skills, rules, AGENTS.md, and hooks.")
    return 0


def cmd_collisions(args: argparse.Namespace) -> int:
    skills_root = resolve_skills_root(args.skills_root)
    if not skills_root.is_dir():
        print(f"Skills directory not found: {skills_root}", file=sys.stderr)
        return 1
    meta: List[Tuple[str, str]] = []
    for entry in sorted(skills_root.iterdir()):
        if entry.is_dir() and (entry / "SKILL.md").exists():
            fm, _, _ = parse_frontmatter((entry / "SKILL.md").read_text(encoding="utf-8", errors="replace"))
            if fm.get("description"):
                meta.append((fm.get("name", entry.name), fm["description"]))

    hits = find_collisions(meta, threshold=args.threshold)
    print(f"Trigger-Description Collision Check ({len(meta)} skills, threshold={args.threshold:.2f}):")
    if not hits:
        print("  PASS: No overlapping skill trigger descriptions detected.")
        return 0
    for n1, n2, score, shared in hits:
        print(f"  [WARN] {n1} <-> {n2}: Jaccard={score:.2f} | shared={', '.join(shared)}")
    return 0


def cmd_budget(args: argparse.Namespace) -> int:
    workspace = Path(args.workspace).expanduser().resolve()
    files: List[Tuple[str, Path]] = []
    for name in ("AGENTS.md", "GEMINI.md"):
        p = workspace / name
        if p.exists():
            files.append((name, p))
    rules_dir = workspace / ".agents" / "rules"
    if rules_dir.is_dir():
        for rf in sorted(rules_dir.glob("*.md")):
            fm, _, _ = parse_frontmatter(rf.read_text(encoding="utf-8", errors="replace"))
            if fm.get("trigger") == "always_on":
                files.append((f".agents/rules/{rf.name} [always_on]", rf))

    total_lines = 0
    total_tokens = 0
    print(f"Always-On Context Budget for {workspace}:")
    if not files:
        print("  (No always-on AGENTS.md, GEMINI.md, or always_on rules found.)")
        return 0
    for label, p in files:
        txt = p.read_text(encoding="utf-8", errors="replace")
        ln = len(txt.splitlines())
        tok = estimate_tokens(txt)
        total_lines += ln
        total_tokens += tok
        flag = " [BLOAT >=200]" if ln >= 200 else (" [WARN >=150]" if ln >= 150 else "")
        print(f"  - {label}: {ln} lines (~{tok} tokens){flag}")
    print(f"  TOTAL always-on: {total_lines} lines (~{total_tokens} tokens)")
    return 1 if total_lines >= 200 else 0


def cmd_scaffold(args: argparse.Namespace) -> int:
    name = args.name.strip().lower()
    if not NAME_RE.match(name) or len(name) > 64:
        print(f"ERROR: Invalid skill name '{name}' (must match ^[a-z0-9]+(-[a-z0-9]+)*$, <=64 chars)", file=sys.stderr)
        return 1
    root = Path(args.dir).expanduser() if args.dir else resolve_skills_root(None)
    target = root / name
    if target.exists() and not args.force:
        print(f"ERROR: Target already exists: {target} (use --force to overwrite)", file=sys.stderr)
        return 1

    today = dt.date.today().isoformat()
    for sub in ("references", "workflows", "scripts", "evals"):
        (target / sub).mkdir(parents=True, exist_ok=True)

    (target / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {args.description.strip()}\nmetadata:\n  last_verified: \"{today}\"\n  freshness: medium\nlicense: MIT\n---\n"
        f"# {args.title}\n\n## Core Operating Principles\n\n1. ...\n\n## Module Index\n\n- [INDEX.md](INDEX.md)\n- [LEARNINGS.md](LEARNINGS.md)\n",
        encoding="utf-8",
    )
    (target / "INDEX.md").write_text(
        f"# {args.title} — Knowledge Map\n\n| File | Load When... | Keywords |\n| :--- | :--- | :--- |\n| [LEARNINGS.md](LEARNINGS.md) | Checking verified gotchas | learnings, gotchas |\n",
        encoding="utf-8",
    )
    (target / "LEARNINGS.md").write_text(
        f"# {args.title} — Verified Learnings\n\n## Verified Learnings\n\n*(None yet.)*\n\n## Active Hypotheses\n\n*(None yet.)*\n",
        encoding="utf-8",
    )
    (target / "evals" / "evals.json").write_text(
        json.dumps({"skill_name": name, "evals": []}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Scaffolded skill at: {target}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Antigravity Config Doctor & Skill Studio CLI")
    sub = p.add_subparsers(dest="command", required=True)

    p_aud = sub.add_parser("audit", help="Audit global/workspace skills, rules, AGENTS.md smells, and hooks")
    p_aud.add_argument("--workspace", default=".", help="Workspace directory to audit")
    p_aud.add_argument("--skills-root", default=None, help="Override global skills directory")
    p_aud.add_argument("--collision-threshold", type=float, default=0.40, help="Trigger-description Jaccard warning threshold")
    p_aud.set_defaults(func=cmd_audit)

    p_col = sub.add_parser("collisions", help="Check trigger-description overlap across installed skills")
    p_col.add_argument("--skills-root", default=None, help="Override global skills directory")
    p_col.add_argument("--threshold", type=float, default=0.40, help="Jaccard similarity threshold")
    p_col.set_defaults(func=cmd_collisions)

    p_bud = sub.add_parser("budget", help="Measure always-on line and token budgets in a workspace")
    p_bud.add_argument("--workspace", default=".", help="Workspace directory")
    p_bud.set_defaults(func=cmd_budget)

    p_scaf = sub.add_parser("scaffold", help="Scaffold a spec-compliant Antigravity skill")
    p_scaf.add_argument("name", help="Skill slug (lowercase hyphenated)")
    p_scaf.add_argument("--title", required=True, help="Human-readable title")
    p_scaf.add_argument("--description", required=True, help="Trigger-rich Agent Skills description")
    p_scaf.add_argument("--dir", default=None, help="Parent skills directory (default: auto-detected)")
    p_scaf.add_argument("--force", action="store_true", help="Overwrite existing directory")
    p_scaf.set_defaults(func=cmd_scaffold)

    return p


def main() -> int:
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
