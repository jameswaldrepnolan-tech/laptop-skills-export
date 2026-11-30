#!/usr/bin/env python3
"""Expertise Engine CLI — scaffold, validate, list, search, freshness-check, and log learnings.

Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ENGINE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ENGINE_DIR / "templates"


def resolve_default_skills_root() -> Path:
    env_root = os.environ.get("ANTIGRAVITY_SKILLS_ROOT")
    if env_root:
        return Path(env_root).expanduser()
    if (ENGINE_DIR / "SKILL.md").exists():
        return ENGINE_DIR.parent
    for candidate in (
        Path.home() / ".gemini" / "skills",
        Path.home() / ".gemini" / "config" / "skills",
    ):
        if candidate.exists():
            return candidate
    return Path.home() / ".gemini" / "skills"


DEFAULT_SKILLS_ROOT = resolve_default_skills_root()

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

FRESHNESS_TTL_DAYS: Dict[str, int] = {
    "high": 30,
    "medium": 90,
    "low": 365,
}

# High-confidence secret patterns (long real-looking credentials, not short doc prefixes)
SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Private Key Block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]{20,}")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("OpenAI/Stripe-style Secret Key", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Hardcoded Bearer Token", re.compile(r"Authorization:\s*Bearer\s+[A-Za-z0-9._-]{24,}")),
]


def scan_secrets(text: str) -> List[str]:
    return [label for label, pat in SECRET_PATTERNS if pat.search(text)]


def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    """Minimal YAML frontmatter parser supporting single-line, folded (>-, >), and 1-level nested maps."""
    if not text.startswith("---\n"):
        return {}, text
    end_idx = text.find("\n---", 4)
    if end_idx == -1:
        return {}, text
    raw_fm = text[4:end_idx]
    body = text[end_idx + 4 :].lstrip("\n")

    data: Dict[str, str] = {}
    lines = raw_fm.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.strip().startswith("#"):
            i += 1
            continue
        if not line.startswith(" ") and ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|", "|-"):
                block_lines: List[str] = []
                i += 1
                while i < len(lines) and (lines[i].startswith("  ") or not lines[i].strip()):
                    block_lines.append(lines[i].strip())
                    i += 1
                data[key] = " ".join(l for l in block_lines if l).strip()
                continue
            elif val == "":
                i += 1
                while i < len(lines) and lines[i].startswith("  "):
                    sub = lines[i].strip()
                    if ":" in sub:
                        sk, sv = sub.split(":", 1)
                        data[f"{key}.{sk.strip()}"] = sv.strip().strip('"').strip("'")
                    i += 1
                continue
            else:
                data[key] = val.strip('"').strip("'")
        i += 1
    return data, body


def freshness_status(last_verified: str, freshness: str, today: Optional[dt.date] = None) -> Tuple[str, Optional[int]]:
    """Return ('FRESH'|'STALE'|'UNKNOWN', age_days)."""
    if today is None:
        today = dt.date.today()
    ttl = FRESHNESS_TTL_DAYS.get(freshness.lower())
    if not ttl or not last_verified or last_verified == "unknown":
        return "UNKNOWN", None
    try:
        verified_date = dt.date.fromisoformat(last_verified)
    except ValueError:
        return "UNKNOWN", None
    age = (today - verified_date).days
    return ("STALE" if age > ttl else "FRESH"), age


def benchmark_summary(pkg: Path) -> str:
    bm = pkg / "evals" / "benchmark.json"
    if not bm.exists():
        return "unbenchmarked"
    try:
        data = json.loads(bm.read_text(encoding="utf-8"))
        ws = data.get("with_skill", {}).get("pass_rate")
        bl = data.get("baseline", {}).get("pass_rate")
        if ws is not None and bl is not None:
            return f"eval {int(round(ws * 100))}% vs {int(round(bl * 100))}% baseline"
        if ws is not None:
            return f"eval {int(round(ws * 100))}%"
    except (json.JSONDecodeError, TypeError, ValueError):
        return "invalid benchmark.json"
    return "unbenchmarked"


def cmd_list(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser()
    if not root.exists():
        print(f"Skills directory not found: {root}")
        return 0

    packages = sorted(
        p for p in root.iterdir()
        if p.is_dir() and p.name.startswith("expert-") and (p / "SKILL.md").exists() and (p / "INDEX.md").exists()
    )
    if not packages:
        print(f"No subject expertise packages (expert-*) installed in {root}.")
        return 0

    print(f"Installed Subject Expertise Packages ({len(packages)}) in {root}:\n")
    for pkg in packages:
        text = (pkg / "SKILL.md").read_text(encoding="utf-8", errors="replace")
        fm, _ = parse_frontmatter(text)
        lines = len(text.splitlines())
        ref_count = len(list((pkg / "references").glob("*.md"))) if (pkg / "references").exists() else 0
        wf_count = len(list((pkg / "workflows").glob("*.md"))) if (pkg / "workflows").exists() else 0
        last_verified = fm.get("metadata.last_verified", "unknown")
        freshness = fm.get("metadata.freshness", "unknown")
        status, age = freshness_status(last_verified, freshness)
        age_str = f"{age}d" if age is not None else "?"
        bm_str = benchmark_summary(pkg)
        desc = fm.get("description", "")
        if len(desc) > 100:
            desc = desc[:97] + "..."
        print(f"- {pkg.name} [{status}, {age_str} old | {bm_str}]")
        print(f"  Path: {pkg}")
        print(f"  SKILL.md: {lines} lines | Refs: {ref_count} | Workflows: {wf_count} | Verified: {last_verified} ({freshness})")
        print(f"  Desc: {desc}")
    return 0


def cmd_check_freshness(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser()
    if not root.exists():
        print(f"Skills directory not found: {root}")
        return 0

    today = dt.date.fromisoformat(args.as_of) if args.as_of else dt.date.today()
    packages = sorted(
        p for p in root.iterdir()
        if p.is_dir() and p.name.startswith("expert-") and (p / "SKILL.md").exists() and (p / "INDEX.md").exists()
    )
    stale_pkgs: List[str] = []
    for pkg in packages:
        fm, _ = parse_frontmatter((pkg / "SKILL.md").read_text(encoding="utf-8", errors="replace"))
        lv = fm.get("metadata.last_verified", "unknown")
        fr = fm.get("metadata.freshness", "medium")
        ttl = FRESHNESS_TTL_DAYS.get(fr.lower(), 90)
        status, age = freshness_status(lv, fr, today=today)
        age_str = f"{age}d/{ttl}d" if age is not None else "unknown"
        print(f"[{status}] {pkg.name} (verified {lv}, freshness={fr}, age={age_str})")
        if status == "STALE":
            stale_pkgs.append(pkg.name)

    if stale_pkgs:
        print(f"\nRefresh needed for {len(stale_pkgs)} package(s): {', '.join(stale_pkgs)}")
        return 2
    print("\nAll installed expertise packages are within their freshness TTL.")
    return 0


def cmd_learn(args: argparse.Namespace) -> int:
    skill_dir = Path(args.skill_dir).expanduser().resolve()
    learnings_file = skill_dir / "LEARNINGS.md"
    if not learnings_file.exists():
        print(f"ERROR: LEARNINGS.md not found in {skill_dir}", file=sys.stderr)
        return 1

    today = dt.date.today().isoformat()
    status = args.status.upper()
    entry = (
        f"\n### {today} — `[{status}]` {args.title.strip()}\n"
        f"- **Pattern / Failure Mode**: {args.pattern.strip()}\n"
        f"- **Rule / Correction**: {args.rule.strip()}\n"
        f"- **Evidence**: {args.evidence.strip()}\n"
    )

    leaks = scan_secrets(entry)
    if leaks:
        print(f"BLOCKED: Potential secret detected ({', '.join(leaks)}). Refusing to write.", file=sys.stderr)
        return 1

    content = learnings_file.read_text(encoding="utf-8")
    target_heading = "## Verified Learnings" if status == "VERIFIED" else "## Active Hypotheses"
    if target_heading in content:
        # Remove placeholder line if present right under heading, then insert entry
        idx = content.index(target_heading) + len(target_heading)
        next_sec = content.find("\n## ", idx)
        if next_sec == -1:
            updated = content.rstrip() + "\n" + entry
        else:
            section_body = content[idx:next_sec]
            section_body = re.sub(r"\n*\*\([^)]*\)\*\s*", "\n", section_body)
            updated = content[:idx] + section_body.rstrip() + "\n" + entry + "\n" + content[next_sec:].lstrip("\n")
    else:
        updated = content.rstrip() + "\n" + entry

    learnings_file.write_text(updated, encoding="utf-8")
    print(f"Logged [{status}] learning to {learnings_file}: {args.title.strip()}")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser()
    terms = [t.lower() for t in re.split(r"\s+", args.query.strip()) if t]
    if not terms:
        print("Provide a non-empty search query.", file=sys.stderr)
        return 1
    if not root.exists():
        print(f"Skills directory not found: {root}")
        return 0

    candidates = sorted(
        p for p in root.iterdir()
        if p.is_dir() and (p.name.startswith("expert-") or (args.include_engine and p.name == "expertise-engine"))
    )
    matches_found = 0
    for pkg in candidates:
        index_file = pkg / "INDEX.md"
        if not index_file.exists():
            continue
        lines = index_file.read_text(encoding="utf-8", errors="replace").splitlines()
        pkg_hits: List[Tuple[int, str]] = []
        for lineno, line in enumerate(lines, start=1):
            lower = line.lower()
            score = sum(1 for t in terms if t in lower)
            if score > 0 and not line.startswith("#") and not line.startswith("| :---"):
                pkg_hits.append((score, f"  L{lineno}: {line.strip()}"))
        if pkg_hits:
            pkg_hits.sort(key=lambda x: x[0], reverse=True)
            print(f"[{pkg.name}] ({index_file})")
            for _, formatted in pkg_hits[:8]:
                print(formatted)
            print()
            matches_found += len(pkg_hits)

    if matches_found == 0:
        print(f"No INDEX.md matches for '{args.query}' in {root}.")
    return 0


def cmd_scaffold(args: argparse.Namespace) -> int:
    slug = args.slug.strip().lower()
    if slug.startswith("expert-"):
        slug = slug[len("expert-") :]
    skill_name = f"expert-{slug}"

    if not NAME_RE.match(skill_name) or len(skill_name) > 64:
        print(
            f"ERROR: Invalid subject slug '{args.slug}'. Resulting name '{skill_name}' "
            "must be 1-64 chars of lowercase letters, digits, and single hyphens.",
            file=sys.stderr,
        )
        return 1

    root = Path(args.root).expanduser()
    target = root / skill_name
    if target.exists() and not args.force:
        print(f"ERROR: Target already exists: {target} (use --force to overwrite)", file=sys.stderr)
        return 1

    today = dt.date.today().isoformat()
    subs = {
        "{{SKILL_NAME}}": skill_name,
        "{{TITLE}}": args.title,
        "{{DESCRIPTION}}": args.description.strip(),
        "{{DATE}}": today,
        "{{FRESHNESS}}": args.freshness,
    }

    def render(template_name: str) -> str:
        tmpl = (TEMPLATES_DIR / template_name).read_text(encoding="utf-8")
        for k, v in subs.items():
            tmpl = tmpl.replace(k, v)
        return tmpl

    for sub in ("references", "workflows", "templates", "examples", "evals"):
        (target / sub).mkdir(parents=True, exist_ok=True)

    (target / "SKILL.md").write_text(render("subject-SKILL.md.tmpl"), encoding="utf-8")
    (target / "INDEX.md").write_text(render("subject-INDEX.md.tmpl"), encoding="utf-8")
    (target / "LEARNINGS.md").write_text(render("subject-LEARNINGS.md.tmpl"), encoding="utf-8")
    (target / "evals" / "evals.json").write_text(render("eval-suite.json.tmpl"), encoding="utf-8")

    print(f"Scaffolded subject expertise package at: {target}")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    skill_dir = Path(args.skill_dir).expanduser().resolve()
    errors: List[str] = []
    warnings: List[str] = []

    if not skill_dir.is_dir():
        print(f"FAIL: Directory does not exist: {skill_dir}", file=sys.stderr)
        return 1

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append("Missing required SKILL.md")
    else:
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        fm, body = parse_frontmatter(text)
        name = fm.get("name", "")
        desc = fm.get("description", "")

        if not name:
            errors.append("SKILL.md frontmatter missing required 'name'")
        else:
            if not NAME_RE.match(name) or len(name) > 64:
                errors.append(f"Invalid frontmatter name '{name}' (must match ^[a-z0-9]+(-[a-z0-9]+)*$, <=64 chars)")
            if name != skill_dir.name:
                errors.append(f"Frontmatter name '{name}' does not match directory name '{skill_dir.name}'")

        if not desc:
            errors.append("SKILL.md frontmatter missing required 'description'")
        elif len(desc) > 1024:
            errors.append(f"Frontmatter description too long ({len(desc)} > 1024 chars)")

        line_count = len(text.splitlines())
        if line_count > 500:
            errors.append(f"SKILL.md exceeds 500-line spec limit ({line_count} lines)")
        elif line_count > 250:
            warnings.append(f"SKILL.md is {line_count} lines (recommended <250 lines for token efficiency)")

        # Freshness check for subject packages
        if skill_dir.name.startswith("expert-"):
            lv = fm.get("metadata.last_verified", "")
            fr = fm.get("metadata.freshness", "medium")
            status, age = freshness_status(lv, fr)
            if status == "STALE":
                warnings.append(f"Package is STALE (last_verified={lv}, freshness={fr}, age={age}d)")
            if not (skill_dir / "evals" / "benchmark.json").exists():
                warnings.append("No evals/benchmark.json recorded yet (run A/B evals to verify performance)")

        for link in LINK_RE.findall(body):
            if link.startswith(("http://", "https://", "mailto:", "#", "file://")):
                continue
            target_path = (skill_dir / link.split("#")[0]).resolve()
            if not target_path.exists():
                errors.append(f"Broken relative link in SKILL.md: '{link}'")

    for req_file in ("INDEX.md", "LEARNINGS.md"):
        if not (skill_dir / req_file).exists():
            errors.append(f"Missing required knowledge file: {req_file}")

    index_md = skill_dir / "INDEX.md"
    if index_md.exists():
        idx_text = index_md.read_text(encoding="utf-8", errors="replace")
        for link in LINK_RE.findall(idx_text):
            if link.startswith(("http://", "https://", "mailto:", "#", "file://")):
                continue
            target_path = (skill_dir / link.split("#")[0]).resolve()
            if not target_path.exists():
                errors.append(f"Broken relative link in INDEX.md: '{link}'")

    refs_dir = skill_dir / "references"
    if refs_dir.exists():
        for ref_file in sorted(refs_dir.glob("*.md")):
            ref_lines = len(ref_file.read_text(encoding="utf-8", errors="replace").splitlines())
            if ref_lines > 350:
                warnings.append(f"{ref_file.name} is {ref_lines} lines (consider splitting >300-line modules)")

    evals_file = skill_dir / "evals" / "evals.json"
    if evals_file.exists():
        try:
            payload = json.loads(evals_file.read_text(encoding="utf-8"))
            if "evals" not in payload or not isinstance(payload["evals"], list) or len(payload["evals"]) == 0:
                warnings.append("evals/evals.json has no test cases")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in evals/evals.json: {exc}")

    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file() or path.suffix in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"}:
            continue
        content = path.read_text(encoding="utf-8", errors="replace")
        for label in scan_secrets(content):
            rel = path.relative_to(skill_dir)
            errors.append(f"Potential secret detected ({label}) in {rel}")

    print(f"Validation report for: {skill_dir}")
    if warnings:
        print(f"Warnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print(f"Errors ({len(errors)}):")
        for e in errors:
            print(f"  [FAIL] {e}")
        return 1

    print("PASS: All Agent Skills spec, structure, link, budget, and secret checks passed.")
    return 0


def cmd_root(args: argparse.Namespace) -> int:
    print(Path(args.root).expanduser())
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Expertise Engine CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_root = sub.add_parser("root", help="Print the resolved global skills directory")
    p_root.add_argument("--root", default=str(DEFAULT_SKILLS_ROOT), help="Global skills directory")
    p_root.set_defaults(func=cmd_root)

    p_list = sub.add_parser("list", help="List installed subject expertise packages with freshness and eval status")
    p_list.add_argument("--root", default=str(DEFAULT_SKILLS_ROOT), help="Global skills directory")
    p_list.set_defaults(func=cmd_list)

    p_fresh = sub.add_parser("check-freshness", help="Check freshness TTLs (high=30d, medium=90d, low=365d)")
    p_fresh.add_argument("--root", default=str(DEFAULT_SKILLS_ROOT), help="Global skills directory")
    p_fresh.add_argument("--as-of", default=None, help="Override current date (YYYY-MM-DD) for testing")
    p_fresh.set_defaults(func=cmd_check_freshness)

    p_learn = sub.add_parser("learn", help="Append a verified or hypothesis learning to LEARNINGS.md (secret-audited)")
    p_learn.add_argument("skill_dir", help="Path to skill directory")
    p_learn.add_argument("--title", required=True, help="Short title of the learning")
    p_learn.add_argument("--pattern", required=True, help="Failure mode or pattern observed")
    p_learn.add_argument("--rule", required=True, help="Concrete rule or correction")
    p_learn.add_argument("--evidence", required=True, help="Verification evidence")
    p_learn.add_argument("--status", choices=("VERIFIED", "HYPOTHESIS"), default="VERIFIED")
    p_learn.set_defaults(func=cmd_learn)

    p_search = sub.add_parser("search", help="Search INDEX.md files across installed expertise packages")
    p_search.add_argument("query", help="Keywords to search for")
    p_search.add_argument("--root", default=str(DEFAULT_SKILLS_ROOT), help="Global skills directory")
    p_search.add_argument("--include-engine", action="store_true", help="Also search expertise-engine/INDEX.md")
    p_search.set_defaults(func=cmd_search)

    p_scaffold = sub.add_parser("scaffold", help="Scaffold a new expert-<subject-slug> package")
    p_scaffold.add_argument("slug", help="Subject slug (e.g., cold-calling-local)")
    p_scaffold.add_argument("--title", required=True, help="Human-readable subject title")
    p_scaffold.add_argument("--description", required=True, help="Trigger-rich Agent Skills description")
    p_scaffold.add_argument("--freshness", choices=("low", "medium", "high"), default="medium")
    p_scaffold.add_argument("--root", default=str(DEFAULT_SKILLS_ROOT), help="Global skills directory")
    p_scaffold.add_argument("--force", action="store_true", help="Overwrite existing directory")
    p_scaffold.set_defaults(func=cmd_scaffold)

    p_val = sub.add_parser("validate", help="Validate skill spec compliance, budgets, freshness, links, and secrets")
    p_val.add_argument("skill_dir", help="Path to skill directory")
    p_val.set_defaults(func=cmd_validate)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
