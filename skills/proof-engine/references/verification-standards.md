# Verification Standards & Diff Audit Reference

## 1. Exit Code Contract (`proof_cli.py`)
- **`0` (PASS)**: Zero hard red flags and all executed verification commands exited `0`.
- **`2` (WARN)**: Zero hard red flags, all checks passed, but warnings exist (e.g., debug `console.log`, `@ts-ignore`, empty `catch`). Review before shipping.
- **`1` (FAIL)**: At least one hard red flag (deleted/weakened test assertion, newly skipped test, secret leak, out-of-scope file) OR at least one verification command exited non-zero.

## 2. Legitimate Test Modifications vs. Weakened Assertions
- If requirements genuinely changed and an existing assertion *must* be updated:
  1. Ensure the replacement assertion is equally strict or stricter (not replaced by `assert True` or deleted).
  2. Document *why* the expected behavior changed in your Proof Receipt so the user can approve it explicitly.

## 3. Auto-Detected Verification Runners
When `--cmd` is omitted in `proof_cli.py run-checks` / `receipt`, the CLI checks for:
- Python: `pytest` (if `pytest.ini`, `pyproject.toml`, or `tests/` exists)
- Node/TS: `npm test` / `pnpm test` (if `package.json` defines a non-placeholder `"test"` script)
- Rust: `cargo test` (if `Cargo.toml` exists)
- Go: `go test ./...` (if `go.mod` exists)
Always pass explicit `--cmd` flags when a project has custom lint, typecheck, or targeted test commands (e.g., `--cmd "npx tsc --noEmit" --cmd "pytest tests/auth"`).
