# Subdomain: Rules, Skills, Hooks & Context Hygiene

**Last Verified**: 2026-11-28 | **Scope**: Choosing between Rules, Skills, and Hooks; exact Antigravity paths, YAML triggers, token budgets, and session management.

## Decision Matrix: Rule vs. Skill vs. Hook

| Mechanism | Purpose | Loading / Execution | Best For |
| :--- | :--- | :--- | :--- |
| **Rule** (`AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md`) | Standing constraints & invariants | Cumulative; loaded by trigger (`always_on`, `model_decision`, `glob`, `manual`) | Code style, architecture boundaries, "always use zod", "never import `internal/`" |
| **Skill** (`SKILL.md` + `references/`, `scripts/`) | Multi-step reusable workflows & domain expertise | Progressive disclosure (~100-token metadata upfront; body + refs on demand) + `/<skill-name>` | Migrations, release checklists, deep domain playbooks, repeatable scripts |
| **Lifecycle Hook** (`.agents/hooks.json`, `~/.gemini/config/hooks.json`) | Deterministic shell guardrails (`PreToolUse`, `PostToolUse`) | Runs **every time** deterministically (cannot be forgotten by the model) | Blocking unsafe shell commands, auto-running linters/formatters after edits |

## Exact File Locations (Verified)

- **Workspace rules**: `<dir>/AGENTS.md`, `<dir>/GEMINI.md`, `<dir>/.agents/rules/*.md` (discovered from workspace folder up to repo root; subfolders below workspace are NOT scanned).
- **Global rules**: `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/AGENTS.md`, `~/.gemini/config/rules/*.md`.
- **Workspace skills**: `<workspace>/.agents/skills/<skill-name>/SKILL.md`.
- **Global skills**: `~/.gemini/skills/<skill-name>/SKILL.md` in Antigravity Cloud/VM (and `~/.gemini/config/skills/<skill-name>/SKILL.md` in local AGY/CLI/IDE installs); register via `save_skill` / `update_skill` so active discovery stays in sync.

## Rule YAML Triggers & File Includes

Every file in `rules/*.md` MUST include YAML frontmatter (`AGENTS.md` / `GEMINI.md` do NOT use frontmatter and are always active):

```yaml
---
trigger: model_decision   # always_on | model_decision | glob | manual
description: "Apply when writing or reviewing SQL migrations."
globs: "**/*.sql, migrations/**"  # Required for glob; quote patterns starting with * and use ** for nested dirs
---
```

- **`@[label](path)`**: Inlines the target file's Markdown body (stripping its frontmatter) before size checks.
- **`@filename`**: Does NOT inline; rewrites to a canonical workspace path reference so the agent can read it on demand.

## Budgets & Context Hygiene

- `[PROVEN]` **Rule size limits**: 24 KB (24,000 bytes) max per rule file (after `@[label](path)` expansion); 20,000-token aggregate budget across all active global + `always_on` rules (overflowing rules are auto-demoted to path + description pointers).
- `[PROVEN]` **Skill size limits**: Keep `SKILL.md` <500 lines (<250 ideal) and split details into `references/` (<300 lines each) with explicit "load when" guidance.
- `[PROVEN]` **Proactive session controls**:
  - `Esc` — immediately interrupt a drifting or looping turn.
  - `/compact` (or `/compact <next-step>`) — summarize completed milestones into a lean checkpoint.
  - `/rewind` (or `/undo`) — roll back conversation and changes to a prior stable point.
  - `/fork` — branch a speculative experiment; return via `/resume` if it fails.
  - `/learn` — turn session corrections into persistent rules or skills.

## Edge Cases & Failure Modes

- **Silent rule discard**: Missing frontmatter or camelCase triggers (`alwaysOn`, `modelDecision`) are silently dropped.
- **Nested rule directories**: `.agents/rules/frontend/react.md` is ignored by flat scanning unless explicitly listed in `.agents/rules.json`.
- **CLI limitation**: `manual` trigger rules (`@`-mentioning a rule) are not supported in Antigravity CLI.

## Primary Sources

- [Rules | Google Antigravity Docs](https://antigravity.google/docs/rules/) — Locations, triggers, includes, 24KB/20K budgets, flat scanning.
- [Workflows to Skills Migration | Google Antigravity Docs](https://antigravity.google/docs/migration/workflows-to-skills/) — Legacy `.agents/workflows/` deprecation vs. Agent Skills.
- [CLI Best Practices | Google Antigravity Docs](https://antigravity.google/docs/cli/best-practices/) — `/compact`, `/rewind`, `/fork`, `Esc`.
