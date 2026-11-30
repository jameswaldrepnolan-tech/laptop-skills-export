# Example: Annotated `/debrief` Routing Walkthrough

Suppose a coding session hit **4 distinct friction events**. Here is how an expert `/debrief` engine classifies, attributes, and routes each one — and why a generalist approach would get them wrong.

---

## Event 1: Agent Formatted Python Imports Wrong Twice (Linting)
- **Generalist mistake**: Appends *"Always sort Python imports alphabetically with 2 blank lines and 88-char max line length"* to `AGENTS.md`. (Causes **Lint Leakage**, 62% prevalence smell.)
- **Expert routing**: **Deterministic Hook + CI/Linter**
  - Add a `PostToolUse` hook in `.agents/hooks.json` matching `write_to_file|replace_file_content` to run `ruff check --fix && ruff format` on touched `.py` files, paired with a git pre-commit hook (mitigating the Antigravity IDE hooks execution gap).
  - **Always-on context cost**: 0 lines.

## Event 2: Agent Weakened a Unit Test Assertion to Make CI Pass
- **Generalist mistake**: Adds a vague reminder *"Be careful with tests"* to `AGENTS.md`.
- **Expert routing**: **Deterministic Diff Guard + Regression Test**
  - Add a `PreToolUse` / git pre-commit diff-auditor script blocking deletions of `assert`/`expect` or additions of `.skip`/`@pytest.mark.skip` without an explicit override flag, AND keep the restored strict assertion in the test suite.
  - Record in `.agents/debrief/provenance.json` as high-severity (`recurrence_count: 1`, promoted immediately due to silent-failure severity).

## Event 3: Agent Failed 4 Turns Because `expertise_cli.py` Hardcoded `~/.gemini/config/skills` on Cloud VM
- **Generalist mistake**: Puts a Cloud VM path workaround in the repo's `AGENTS.md`. (Pollutes repo config with global tool knowledge — **Skill Leakage**.)
- **Expert routing**: **`expertise-engine` Learning**
  - Fix the CLI to auto-detect `ENGINE_DIR.parent`, then run:
    ```bash
    python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py learn \
      ~/.gemini/skills/expertise-engine \
      --title "Auto-detect global skills root across Cloud/VM and local installs" \
      --pattern "Hardcoded ~/.gemini/config/skills failed on Cloud VM (~/.gemini/skills)" \
      --rule "Resolve root from ANTIGRAVITY_SKILLS_ROOT -> ENGINE_DIR.parent -> ~/.gemini/skills" \
      --evidence "Verified list/root/validate with zero flags" --status VERIFIED
    ```
  - Sync via `update_skill`. **Repo `AGENTS.md` cost**: 0 lines.

## Event 4: Agent Mistyped a CLI Flag Once and Self-Corrected Immediately
- **Generalist mistake**: Logs a rule *"Never pass `--dryrun` instead of `--dry-run`"* into `AGENTS.md`.
- **Expert routing**: **Discard** (0 wasted recovery turns, 1-off transient slip). Do not store in rules or ledger.
