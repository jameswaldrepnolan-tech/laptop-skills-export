# Antigravity Prompting — Learnings Log

Capture durable, verified discoveries from real Antigravity usage.

## Verified Learnings

### 2026-11-28 — `[VERIFIED]` Rule Frontmatter Triggers Must Be Exact snake_case
- **Pattern / Failure Mode**: Authors often write `alwaysOn` or `modelDecision` (camelCase) or omit YAML frontmatter in `.agents/rules/*.md`, causing Antigravity to silently drop the rule with no error.
- **Rule / Correction**: Always use exact snake_case `trigger: always_on | model_decision | glob | manual`, quote glob patterns starting with `*`, and use `AGENTS.md` (no frontmatter) for simple always-on repo rules.
- **Evidence**: Official Google Antigravity Rules documentation (`antigravity.google/docs/rules/`).

### 2026-11-28 — `[VERIFIED]` Legacy `/planning` and `/fast` Commands Are Removed
- **Pattern / Failure Mode**: Outdated blog posts still recommend typing `/planning` or `/fast` in Antigravity CLI.
- **Rule / Correction**: Use `Shift+Tab` to cycle CLI execution modes (`default > accept-edits > auto > plan`) or prefix prompts with `/plan`.
- **Evidence**: Official Antigravity CLI Execution Modes documentation (`antigravity.google/docs/cli/modes/`).

### 2026-11-28 — `[VERIFIED]` Subfolder Rules Are Ignored Unless Registered
- **Pattern / Failure Mode**: Organizing rules into `.agents/rules/frontend/react.md` causes them to be skipped by flat scanning, and Antigravity does not load rules from subfolders below the workspace root.
- **Rule / Correction**: Keep rule files flat in `.agents/rules/*.md` or explicitly register nested paths in `.agents/rules.json`.
- **Evidence**: Official Google Antigravity Rules documentation (`antigravity.google/docs/rules/`).

### 2026-11-28 — `[VERIFIED]` Prefer Recursive **/*.ext Globs Over Root-Only *.ext
- **Pattern / Failure Mode**: Using globs: "*.sql" only matches files in the repo root and misses nested subdirectories like backend/ or migrations/.
- **Rule / Correction**: Default to recursive globs (e.g., "**/*.sql" or "backend/**/*.sql") in .agents/rules/*.md frontmatter.
- **Evidence**: Surfaced during offline A/B Eval 1 comparison (2026-11-28).

## Active Hypotheses

*(None yet)*
