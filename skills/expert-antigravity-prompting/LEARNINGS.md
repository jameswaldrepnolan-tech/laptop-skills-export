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
- **Pattern / Failure Mode**: Using `globs: "*.sql"` only matches files in the repo root and misses nested subdirectories like `backend/` or `migrations/`.
- **Rule / Correction**: Default to recursive globs (e.g., `"**/*.sql"` or `"backend/**/*.sql"`) in `.agents/rules/*.md` frontmatter.
- **Evidence**: Surfaced during offline A/B Eval 1 comparison (2026-11-28).

### 2026-12-14 — `[VERIFIED]` Trace Full End-to-End Delivery & Run Wildcard/Adversarial UX Pass Before Pitching
- **Pattern / Failure Mode**: In early product planning, asking the non-coder founder to pick between an obvious winner and a weak option, missing hands-free 10x UX flows, and hand-waving the final platform integration ("export/copy-paste" instead of verified 1-tap API delivery) destroys trust immediately.
- **Rule / Correction**: Enforced permanently in `~/.gemini/config/GEMINI.md` ("Zero-Oversight Product & Architecture Standard"): own obvious how-decisions, trace the full physical-to-finished loop, verify external API limits before promising, and run a Wildcard + Adversarial pass before presenting any plan.
- **Evidence**: User correction during Big Rich's Collectables eBay automation session (2026-12-14).

## Active Hypotheses

*(None yet)*
