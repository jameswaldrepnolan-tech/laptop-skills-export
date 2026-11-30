---
name: proof-engine
description: Proof and Verification Engine for coding tasks. Automatically use before finishing, committing, opening a PR, or claiming completion on non-trivial code edits, refactors, bug fixes, or test modifications. Audits git diffs for weakened or deleted assertions, skipped tests, swallowed exceptions, type-safety bypasses, secrets, and out-of-scope edits, runs exact local verification checks, and produces a grounded Proof Receipt.
metadata:
    category: verification
    freshness: medium
    last_verified: "2026-11-29"
license: MIT
---
# Proof Engine — Deterministic Verification & Proof-of-Work

Prevents silent regressions, weakened test assertions, skipped checks, and unverified "done" claims by pairing a deterministic diff-auditor CLI with reproducible test/lint execution.

## When to Auto-Activate (No Slash Command Needed)

Activate automatically whenever you are about to:
- Finish a non-trivial coding task, bug fix, feature implementation, or refactor.
- Commit changes, open a pull request, or claim "tests pass / fixed / verified".
- Review a diff that touches test files (`*test*`, `*spec*`), error handling, or critical logic.

## Core Operating Principles

1. **No Completion Claim Without Proof**: Never state "fixed" or "tests pass" without running the repo's actual verification commands *after* your final edit and reporting exact exit codes.
2. **Inspect Test Diffs First**: Agents can make tests green by loosening assertions or skipping tests. Always run `proof_cli.py diff-audit` before declaring done.
3. **Hard Red Flags Block Completion**: Weakened/deleted test assertions, newly added `.skip`/`@pytest.mark.skip`, hardcoded secrets, or out-of-scope file edits MUST be resolved (or explicitly approved by the user) before finishing.
4. **Independent Verification for High-Stakes Changes**: For multi-file refactors or security-sensitive diffs, spawn a fresh read-only verifier subagent to review the diff against the user's original requirements.

## Helper CLI (`scripts/proof_cli.py`)

Zero-dependency Python 3 CLI (on Windows or local IDE/CLI, use `python` if `python3` is unavailable and resolve from `~/.gemini/skills/` or `~/.gemini/config/skills/`):

```bash
# Audit git diff for weakened assertions, skipped tests, swallowed errors, secrets, and scope drift
python3 ~/.gemini/skills/proof-engine/scripts/proof_cli.py diff-audit --repo .

# Restrict edits to expected paths (flags out-of-scope modifications as errors)
python3 ~/.gemini/skills/proof-engine/scripts/proof_cli.py diff-audit --repo . \
  --allowed-paths "src/**,tests/**"

# Run verification commands (or auto-detect pytest/npm/cargo/go) and emit a Markdown Proof Receipt
python3 ~/.gemini/skills/proof-engine/scripts/proof_cli.py receipt --repo . \
  --cmd "pytest -q"
```

## Red Flags Detected Deterministically

| Severity | Pattern Detected in `git diff` | Why It Matters |
| :---: | :--- | :--- |
| **FAIL** | Deleted/weakened `assert`, `expect(`, `assertEqual`, `toBe`, `toEqual` in test files | Classic reward-hacking to make failing tests pass |
| **FAIL** | Added `.skip(`, `xit(`, `xdescribe(`, `@pytest.mark.skip`, `unittest.skip`, `#[ignore]` | Silently disables regression coverage |
| **FAIL** | Hardcoded API keys, private keys, Bearer tokens, or `.env` secrets | Security incident if committed |
| **FAIL** | Modified files outside `--allowed-paths` | Prevents silent collateral edits |
| **WARN** | Added `except Exception: pass`, empty `catch {}`, `@ts-ignore`, `# type: ignore`, `: any` | Hides runtime bugs and type errors |
| **WARN** | Added `console.log(`, `breakpoint()`, `pdb.set_trace()`, `debugger;` | Debug leftovers in production code |

## Module Index (Load On Demand Only)

- **Map**: [INDEX.md](INDEX.md)
- **Pre-Completion Verification Workflow**: [workflows/verify-before-done.md](workflows/verify-before-done.md)
- **Verification Standards & Diff Audit Reference**: [references/verification-standards.md](references/verification-standards.md)
- **Learnings Log**: [LEARNINGS.md](LEARNINGS.md)

## When NOT to Use

Do NOT use for pure brainstorming, read-only Q&A, or single-line typo/comment edits with no behavioral impact.
