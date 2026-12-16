# Reference: Proof & Verification Gates (`proof-engine`)

## 1. The Core Failure Mode: Hallucinated Compliance `[PROVEN]`

LLMs optimize for plausible completion text, causing four recurring coding-agent failure modes:
1. **Unexecuted Claims**: Stating "tests pass" without running any test or build command after the final edit.
2. **Stale Proofs**: Running tests, then making a "quick one-line tweak" and finishing without re-running verification.
3. **Vacuous Green Signals**: Running a test runner that collects 0 tests (`pytest` exit code 5, Jest/Vitest "no tests found", empty test suite) or passes only because checks were skipped.
4. **Test Weakening / Surgical Cheating**: Deleting or loosening pre-existing test assertions to force a pass, or passing `--no-verify` to bypass checks.

## 2. Mechanical Proof-Carrying Architecture `[PROVEN]`

Replace self-reported prose with an external, working-tree-bound **Proof Receipt** stored atomically per conversation at `~/.gemini/antigravity/agent-ops/proof/<conversationId>.json`:

1. **Edit Tracking (`PostToolUse` on `write_file|edit_file`)**:
   - Whenever a source/config code file is modified, record its path, timestamp, and mark `needs_verification = true`, invalidating any prior proof receipt.
   - Immediately run ultra-fast (<50ms) deterministic static checks on the edited file:
     - `.py`: `ast.parse()` syntax check
     - `.json`: `json.loads()` syntax check
     - Secret pattern scan (API keys, private keys, bearer tokens)
   - Flag any pre-existing test file edits (`*test*`, `*.spec.*`) in `modified_test_files` for diff-audit scrutiny.
2. **Command Evidence Capture (`PostToolUse` on `run_command`)**:
   - Detect verification commands (`pytest`, `unittest`, `npm test`, `pnpm test`, `vitest`, `jest`, `tsc`, `npm run build`, `cargo test`, `go test`, `ruff`, `eslint`, `verify.py`, `doctor.py`, `check.mjs`).
   - Record pass/fail status (`error` field empty = pass) and timestamp. If a verification command succeeds *after* the last code edit AND zero syntax errors remain, clear `needs_verification = false`.
3. **Full Verification Runner (`scripts/verify.py`)**:
   - Resolves verification commands in priority order: (a) explicit CLI override, (b) Repo Cortex verified commands (`cortex.json`), (c) deterministic stack auto-detection (`package.json`, `pyproject.toml`, `pytest.ini`, `Cargo.toml`, `go.mod`, `unittest` discovery).
   - Runs syntax checks, secret diff scan, placeholder guard (`TODO`/`FIXME`/`PLACEHOLDER` in newly added lines), and project build/test commands.
   - Enforces anti-illusion rules: flags `0 tests collected` / `No tests found` as `WARN/FAIL` rather than silent green; hashes the current modified-file fingerprint (`path + size + mtime_ns`) into the Proof Receipt.

## 3. Loop-Proof `Stop` Hook Decision Table `[PROVEN]`

A broken `Stop` hook is worse than no hook because it traps users in infinite turns. Follow this exact short-circuit order:

| Condition | Action | Why |
| :--- | :--- | :--- |
| `terminationReason != "NO_TOOL_CALL"` | Return `{}` (allow stop) | Never block `USER_CANCELED`, `ERROR`, `MAX_INVOCATIONS`, or token-budget stops. |
| `continuationActive == true` | Return `{}` (allow stop) | Antigravity's native loop breaker — hook already asked the agent to continue this turn. |
| `reminded_count >= 1` for current edit fingerprint | Return `{}` (allow stop) | Hard cap of 1 verification reminder per edit set; prevents loops even across retries. |
| No code files edited in this conversation | Return `{}` (allow stop) | Zero friction on pure research, writing, email, or planning chats. |
| Fresh passing verification ran after last edit AND 0 syntax errors | Return `{}` (allow stop) | Mechanical proof satisfied. |
| Syntax error exists OR no verification ran after last code edit | Return `{"decision": "continue", "reason": "..."}` and increment `reminded_count` | Forces one real verification pass before claiming "done". |

## 4. Non-Coder Proof Reporting Standard `[CONSENSUS]`

When presenting verification results to a non-technical user, translate raw test output into 1–2 plain-English sentences: what was tested, whether every check passed, and if anything still blocks completion (never dump raw stack traces unless asked).

## 5. Sources
- Mechanical Stop Hook & Anti-Hallucination Patterns (Red-Green verification, working-tree proof receipts, anti-`--no-verify` guardrails)
- Antigravity Hooks Contract (`agy-customizations/docs/hooks.md`, `Stop` `continuationActive` & `terminationReason` fields)
