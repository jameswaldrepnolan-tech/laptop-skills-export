# Workflow: Verify Before Done (Proof Receipt)

Run this workflow right before finishing any non-trivial code edit, bug fix, or refactor:

1. **Run `proof_cli.py receipt`** with the repo's exact lint/typecheck/test commands:
   ```bash
   python3 ~/.gemini/skills/proof-engine/scripts/proof_cli.py receipt --repo . \
     --cmd "<typecheck/lint cmd>" --cmd "<test cmd>"
   ```
2. **Triage Red Flags**:
   - If `diff-audit` flags deleted assertions or skipped tests, inspect the test diff immediately. Restore strict assertions unless the user explicitly requested changing that behavior.
   - Fix any failing verification commands and re-run *after* your final edit.
3. **High-Stakes Independent Review (Optional for large/risky diffs)**:
   - Spawn a read-only `research` subagent with the original user prompt and `git diff` to check for missed edge cases or unintended side effects.
4. **Deliver Concise Proof Receipt**:
   - Include: files changed, diff-audit status, exact commands run with exit codes, and any remaining risks/warnings.
