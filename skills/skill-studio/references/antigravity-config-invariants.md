# Antigravity Config Invariants Reference

## 1. Agent Skills (`SKILL.md`) Spec
- **Location**: `~/.gemini/skills/<name>/SKILL.md` (Cloud/VM), `~/.gemini/config/skills/<name>/SKILL.md` (local IDE/CLI), or `<workspace>/.agents/skills/<name>/SKILL.md`.
- **Frontmatter**: Required `name` (`^[a-z0-9]+(-[a-z0-9]+)*$`, ≤64 chars, must match directory name) and `description` (≤1024 chars, trigger-rich for automatic discovery).
- **Budgets**: `SKILL.md` <250 lines ideal (<500 max); `references/*.md` <300 lines each.
- **Trigger Collision Hygiene**: Keep pairwise token Jaccard similarity between skill descriptions below `0.40` (excluding intentional sibling slash-command wrappers) so Antigravity auto-routes cleanly.

## 2. Rules (`.agents/rules/*.md` & `AGENTS.md`)
- **Flat scan**: Antigravity auto-scans only immediate `.md` children of `.agents/rules/` (nested subfolders are ignored unless registered in `.agents/rules.json`).
- **YAML Frontmatter**: `trigger:` MUST be snake_case (`always_on`, `model_decision`, `glob`, `manual`). Missing frontmatter or camelCase (`alwaysOn`, `modelDecision`) causes silent discard.
- **Glob Quoting**: Always quote globs starting with `*` (`globs: "**/*.ts, **/*.tsx"`) so YAML does not parse `*` as an alias anchor. Prefer recursive `**/*.ext` over root-only `*.ext`.
- **`AGENTS.md` Smell Gates** (`arXiv:2606.15828`):
  - **Context Bloat**: Warn at ≥150 lines, fail at ≥200 lines.
  - **Lint Leakage**: Move formatting/indent/naming rules to linters/hooks.
  - **Skill Leakage**: Move multi-step procedures (>15 lines) to on-demand skills.
  - **Blind References**: Pair every external file link with a 1-line "when/why to read" pitch.
  - **Init Fossilization**: Flag single-commit `AGENTS.md` in repos with >50 subsequent commits.

## 3. Lifecycle Hooks (`.agents/hooks.json` & `~/.gemini/config/hooks.json`)
- **Valid Events**: `SessionStart`, `PreInvocation`, `PreToolUse`, `PostToolUse`, `PostInvocation`, `Stop`.
- **Schema**: Top-level keys are hook names (no outer `"hooks"` wrapper). `PreToolUse`/`PostToolUse` use `[{"matcher": "<regex>", "hooks": [{"type": "command", "command": "...", "timeout": 30}]}]`. Other events take flat handler lists. Only `type: "command"` is supported.
- **Legacy Path Trap**: `~/.gemini/antigravity-cli/settings.json` is NOT loaded for hooks.
- **IDE vs. CLI Gap**: On public Antigravity IDE desktop builds, `.agents/hooks.json` may not fire; pair critical guardrails with git pre-commit / CI checks and guard `Stop` hooks against recursive re-entrancy.
