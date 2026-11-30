# Template: High-Precision Antigravity Task Prompt

Adapt and delete optional sections not needed for the task.

```text
[/plan | /grill-me | /boost | /swarm | /goal — choose one or omit for simple edits]

Goal:
[1–2 sentences stating the exact desired outcome and acceptance criteria.]

Context:
- Inspect @<path/to/primary-file> and @<path/to/related-module>
- Ground library versions and scripts in @package.json (or @pyproject.toml)
- [Optional for UI: paste screenshot with Ctrl+V]

Constraints:
- Do NOT modify [public API / unrelated modules / database schema].
- Do NOT weaken, skip, or delete existing test assertions.
- Follow existing conventions in @AGENTS.md (if present).

Approach:
1. Explore how [subsystem] currently handles [behavior] and outline the implementation plan before editing.
2. Implement the fix/feature with minimal, focused diffs.

Verification (required before finishing):
1. Run `<typecheck / lint command>` — must exit 0.
2. Add/update unit tests covering [edge cases] and run `<test command>` — all tests must pass.
3. [If UI] Start the dev server and use /browser to verify [main flow] loads with zero console errors and no horizontal overflow on desktop and mobile.
```
