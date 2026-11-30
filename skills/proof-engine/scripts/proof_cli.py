#!/usr/bin/env python3
"""Proof & Verification Engine CLI (proof_cli.py).

Audits git diffs for weakened/deleted assertions, skipped tests, swallowed
exceptions, type-safety bypasses, debug leftovers, secrets, and out-of-scope
edits; executes local verification commands; and emits a grounded Proof Receipt.
Zero external dependencies (Python 3 standard library only).
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

TEST_FILE_RE = re.compile(r"(?:^|/)(?:tests?/|__tests__/|.*(?:_test|\.test|\.spec)\.[^/]+|test_[^/]+\.py)$", re.I)

ASSERTION_RE = re.compile(
    r"\b(?:assert\b|assertEqual|assertTrue|assertFalse|assertRaises|assertIn|assertIs|"
    r"assert_called|expect\s*\(|toBe\s*\(|toEqual\s*\(|toStrictEqual\s*\(|toThrow\s*\(|"
    r"assert_eq!|assert_ne!|require\.|assert\.)"
)
SKIP_TEST_RE = re.compile(
    r"(?:@pytest\.mark\.skip|@unittest\.skip|pytest\.skip\s*\(|"
    r"\b(?:it|test|describe)\.skip\s*\(|\bx(?:it|test|describe)\s*\(|"
    r"\bt\.Skip\s*\(|#\[ignore\])"
)
WEAK_ASSERT_RE = re.compile(r"\bassert\s+True\b|\bexpect\s*\(\s*true\s*\)\.toBe\s*\(\s*true\s*\)", re.I)

SWALLOWED_ERR_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Broad/swallowed Python exception", re.compile(r"except\s*(?:Exception|BaseException)?\s*(?:as\s+\w+)?\s*:\s*pass\b")),
    ("Empty JS/TS catch block", re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}")),
    ("TypeScript error suppression", re.compile(r"@ts-ignore\b|@ts-nocheck\b")),
    ("Python type ignore", re.compile(r"#\s*type:\s*ignore\b")),
    ("Explicit TypeScript any", re.compile(r":\s*any\b")),
]

DEBUG_LEFTOVER_RE = re.compile(r"\b(?:breakpoint\s*\(|pdb\.set_trace\s*\(|debugger\s*;|console\.log\s*\()")

SECRET_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Private Key Block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("OpenAI/Stripe Secret Key", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Hardcoded Bearer Token", re.compile(r"Authorization:\s*Bearer\s+[A-Za-z0-9._-]{24,}")),
]


def get_git_diff(repo: Path, base: Optional[str] = None) -> Tuple[str, List[str]]:
    """Return unified diff text and list of modified file paths (handles unborn HEAD)."""
    if base:
        diff = subprocess.check_output(
            ["git", "diff", "--unified=0", base], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
        )
        names = subprocess.check_output(
            ["git", "diff", "--name-only", base], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
        ).splitlines()
        return diff, [n.strip() for n in names if n.strip()]

    has_head = subprocess.run(
        ["git", "rev-parse", "--verify", "HEAD"], cwd=str(repo), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    ).returncode == 0

    untracked = subprocess.check_output(
        ["git", "ls-files", "--others", "--exclude-standard"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
    ).splitlines()

    if has_head:
        diff = subprocess.check_output(
            ["git", "diff", "--unified=0", "HEAD"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
        )
        names = subprocess.check_output(
            ["git", "diff", "--name-only", "HEAD"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL
        ).splitlines()
        return diff, sorted({n.strip() for n in (names + untracked) if n.strip()})

    # Unborn repo: combine unstaged + staged diffs
    d1 = subprocess.check_output(["git", "diff", "--unified=0"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL)
    d2 = subprocess.check_output(["git", "diff", "--cached", "--unified=0"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL)
    n1 = subprocess.check_output(["git", "diff", "--name-only"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL).splitlines()
    n2 = subprocess.check_output(["git", "diff", "--cached", "--name-only"], cwd=str(repo), text=True, stderr=subprocess.DEVNULL).splitlines()
    return d1 + "\n" + d2, sorted({n.strip() for n in (n1 + n2 + untracked) if n.strip()})


def audit_diff(repo: Path, base: Optional[str] = None, allowed_globs: Optional[List[str]] = None) -> Dict[str, object]:
    failures: List[str] = []
    warnings: List[str] = []

    try:
        diff_text, changed_files = get_git_diff(repo, base)
    except Exception as exc:
        return {"ok": False, "changed_files": [], "failures": [f"Failed to read git diff: {exc}"], "warnings": []}

    # Scope check
    if allowed_globs:
        for fpath in changed_files:
            if not any(fnmatch.fnmatch(fpath, pat.strip()) for pat in allowed_globs if pat.strip()):
                failures.append(f"[scope] Out-of-scope file modified: {fpath} (allowed: {', '.join(allowed_globs)})")

    current_file = ""
    removed_asserts: Dict[str, int] = {}
    added_asserts: Dict[str, int] = {}

    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:].strip()
            continue
        if line.startswith(("---", "+++", "@@", "diff --git")):
            continue

        is_test = bool(TEST_FILE_RE.search(current_file))

        if line.startswith("-"):
            content = line[1:]
            if is_test and ASSERTION_RE.search(content):
                removed_asserts[current_file] = removed_asserts.get(current_file, 0) + 1
        elif line.startswith("+"):
            content = line[1:]
            if is_test and ASSERTION_RE.search(content):
                added_asserts[current_file] = added_asserts.get(current_file, 0) + 1
            if is_test and SKIP_TEST_RE.search(content):
                failures.append(f"[skipped-test] {current_file}: Added skipped/ignored test -> {content.strip()[:100]}")
            if is_test and WEAK_ASSERT_RE.search(content):
                failures.append(f"[weak-assertion] {current_file}: Trivial assertion added -> {content.strip()[:100]}")
            for label, pat in SECRET_PATTERNS:
                if pat.search(content):
                    failures.append(f"[secret] {current_file}: Potential {label} in added diff line")
            for label, pat in SWALLOWED_ERR_PATTERNS:
                if pat.search(content):
                    warnings.append(f"[safety] {current_file}: {label} -> {content.strip()[:100]}")
            if not is_test and DEBUG_LEFTOVER_RE.search(content):
                warnings.append(f"[debug] {current_file}: Debug leftover -> {content.strip()[:100]}")

    for tf, rem_cnt in removed_asserts.items():
        add_cnt = added_asserts.get(tf, 0)
        if rem_cnt > add_cnt:
            failures.append(
                f"[weakened-tests] {tf}: Net {rem_cnt - add_cnt} assertion(s) removed "
                f"(removed={rem_cnt}, added={add_cnt}) — inspect test diff before finishing"
            )

    return {
        "ok": len(failures) == 0,
        "changed_files": changed_files,
        "failures": failures,
        "warnings": warnings,
    }


def detect_default_commands(repo: Path) -> List[str]:
    cmds: List[str] = []
    if (repo / "pytest.ini").exists() or (repo / "pyproject.toml").exists() or (repo / "tests").is_dir():
        cmds.append("pytest -q")
    pkg_json = repo / "package.json"
    if pkg_json.exists():
        try:
            data = json.loads(pkg_json.read_text(encoding="utf-8", errors="replace"))
            test_script = data.get("scripts", {}).get("test", "")
            if test_script and "no test specified" not in test_script.lower():
                cmds.append("npm test")
        except Exception:
            pass
    if (repo / "Cargo.toml").exists():
        cmds.append("cargo test")
    if (repo / "go.mod").exists():
        cmds.append("go test ./...")
    return cmds


def run_verification_commands(repo: Path, commands: List[str]) -> List[Dict[str, object]]:
    results: List[Dict[str, object]] = []
    for cmd in commands:
        t0 = time.monotonic()
        proc = subprocess.run(cmd, shell=True, cwd=str(repo), capture_output=True, text=True)
        elapsed = round(time.monotonic() - t0, 2)
        combined = (proc.stdout + "\n" + proc.stderr).strip()
        tail_lines = combined.splitlines()[-10:] if combined else []
        results.append({
            "command": cmd,
            "exit_code": proc.returncode,
            "duration_s": elapsed,
            "tail": "\n".join(tail_lines),
        })
    return results


def cmd_diff_audit(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    allowed = [g.strip() for g in args.allowed_paths.split(",")] if args.allowed_paths else None
    res = audit_diff(repo, base=args.base, allowed_globs=allowed)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Proof Diff Audit ({repo})")
        print(f"  Changed files: {len(res['changed_files'])}")
        for w in res["warnings"]:
            print(f"  [WARN] {w}")
        for f in res["failures"]:
            print(f"  [FAIL] {f}")
        if res["ok"] and not res["warnings"]:
            print("  PASS: Diff is clean (0 red flags, 0 warnings).")
    if res["failures"]:
        return 1
    if res["warnings"]:
        return 2
    return 0


def cmd_run_checks(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    cmds = args.cmd if args.cmd else detect_default_commands(repo)
    if not cmds:
        print("No verification commands provided or auto-detected. Pass --cmd '<command>'.", file=sys.stderr)
        return 1
    results = run_verification_commands(repo, cmds)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            status = "PASS" if r["exit_code"] == 0 else f"FAIL (exit {r['exit_code']})"
            print(f"[{status}] `{r['command']}` ({r['duration_s']}s)")
            if r["tail"] and r["exit_code"] != 0:
                print(r["tail"])
    return 0 if all(r["exit_code"] == 0 for r in results) else 1


def cmd_receipt(args: argparse.Namespace) -> int:
    repo = Path(args.repo).expanduser().resolve()
    allowed = [g.strip() for g in args.allowed_paths.split(",")] if args.allowed_paths else None
    diff_res = audit_diff(repo, base=args.base, allowed_globs=allowed)
    cmds = args.cmd if args.cmd else detect_default_commands(repo)
    check_res = run_verification_commands(repo, cmds) if cmds else []

    all_cmds_ok = all(r["exit_code"] == 0 for r in check_res) if check_res else True
    overall = "PASS" if (diff_res["ok"] and all_cmds_ok) else "FAIL"

    print(f"## Proof Receipt — {overall}\n")
    print(f"- **Repository**: `{repo}`")
    print(f"- **Files Changed ({len(diff_res['changed_files'])})**: {', '.join(f'`{f}`' for f in diff_res['changed_files'][:15]) or '(none)'}")
    print(f"- **Diff Audit**: {'PASS' if diff_res['ok'] else 'FAIL'} ({len(diff_res['failures'])} red flags, {len(diff_res['warnings'])} warnings)")

    if diff_res["failures"]:
        print("\n### Red Flags (Blocking)")
        for f in diff_res["failures"]:
            print(f"- [FAIL] {f}")
    if diff_res["warnings"]:
        print("\n### Warnings")
        for w in diff_res["warnings"]:
            print(f"- [WARN] {w}")

    print("\n### Verification Commands")
    if not check_res:
        print("- *(No verification commands ran — pass `--cmd` explicitly.)*")
    else:
        for r in check_res:
            st = "PASS" if r["exit_code"] == 0 else f"FAIL (exit {r['exit_code']})"
            print(f"- **{st}** `{r['command']}` ({r['duration_s']}s)")
            if r["exit_code"] != 0 and r["tail"]:
                print(f"  ```text\n  {r['tail']}\n  ```")

    if not diff_res["ok"] or not all_cmds_ok:
        return 1
    if diff_res["warnings"]:
        return 2
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Proof & Verification Engine CLI")
    sub = p.add_subparsers(dest="command", required=True)

    p_da = sub.add_parser("diff-audit", help="Audit git diff for weakened tests, skips, secrets, and scope drift")
    p_da.add_argument("--repo", default=".", help="Git repository path")
    p_da.add_argument("--base", default=None, help="Optional git base ref (default: HEAD / working tree)")
    p_da.add_argument("--allowed-paths", default=None, help="Comma-separated allowed path globs")
    p_da.add_argument("--json", action="store_true", help="Emit JSON output")
    p_da.set_defaults(func=cmd_diff_audit)

    p_rc = sub.add_parser("run-checks", help="Run verification commands and report exit codes")
    p_rc.add_argument("--repo", default=".", help="Repository path")
    p_rc.add_argument("--cmd", action="append", default=[], help="Verification command (repeatable)")
    p_rc.add_argument("--json", action="store_true", help="Emit JSON output")
    p_rc.set_defaults(func=cmd_run_checks)

    p_rec = sub.add_parser("receipt", help="Run diff-audit + verification commands and emit a Markdown Proof Receipt")
    p_rec.add_argument("--repo", default=".", help="Git repository path")
    p_rec.add_argument("--base", default=None, help="Optional git base ref")
    p_rec.add_argument("--allowed-paths", default=None, help="Comma-separated allowed path globs")
    p_rec.add_argument("--cmd", action="append", default=[], help="Verification command (repeatable)")
    p_rec.set_defaults(func=cmd_receipt)

    return p


def main() -> int:
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
