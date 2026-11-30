---
name: expert-antigravity-prompting
description: Expert guidance for writing high-precision prompts, rules, skills, verification loops, and multi-agent workflows for Google Antigravity (App, CLI, IDE). Use when crafting, auditing, or improving Antigravity prompts, AGENTS.md/rules files, slash command strategies (/plan, /grill-me, /goal, /boost, /swarm, /teamwork, /compact), or fixing agent loops and hallucinations.
metadata:
    created_by: expertise-engine
    freshness: high
    last_verified: "2026-11-28"
    version: 1.0.0
    category: prompting-and-config
license: MIT
---
# Antigravity Prompting — Expert Package

## How to Use This Knowledge Base (Selective Loading)

1. Read [INDEX.md](INDEX.md) first and load **only** the 1–3 modules required for the active task.
2. Apply principles directly to the prompt, rule, skill, or workflow you are writing or auditing — do not dump theory.
3. Do not re-search settled Antigravity mechanics unless checking for a brand-new release change.
4. Before finishing significant prompt/rule/skill work, run the quality checklist in [workflows/craft-and-audit-prompt.md](workflows/craft-and-audit-prompt.md).

## Core Operating Principles

1. **Verification Is Part of the Prompt**: Never end a coding or UI prompt at "implement X." Specify the exact local verification loop (typecheck/lint, unit test command, and `/browser` visual check for UI).
2. **Explore → Plan → Execute**: For multi-file or unfamiliar changes, partition exploration and planning (`/plan` or `/grill-me`) from code edits instead of one-shotting.
3. **Ground Context Explicitly**: Pin exact files/dirs with `@path`, package manifests (`package.json`, `pyproject.toml`), and pasted screenshots (`Ctrl+V`) rather than letting the agent guess or scan blindly.
4. **Right Primitive for the Job**: Use **Rules** for standing invariants/constraints, **Skills** for multi-step procedures loaded on demand, and **Hooks** (`.agents/hooks.json`) for deterministic enforcement that must never be skipped.
5. **Match Orchestration to Problem Shape**: Single agent for focused edits, subagents for side tasks, `/boost` for deep hard bugs, `/swarm` for parallel independent work with `@verifier`, `/teamwork` for multi-milestone projects.
6. **Manage Context Proactively**: Use `/compact` between milestones, `/fork` for risky experiments, `Esc` to interrupt drift early, and `/rewind` to roll back broken turns.

## Critical Decision Rules

| Situation | Default Choice | Escape Hatch / Exception |
| :--- | :--- | :--- |
| Standing invariant ("always use zod", "never touch legacy/") | **Rule** (`AGENTS.md` or `.agents/rules/*.md`) | Use **Hook** (`PreToolUse`) if it is a hard safety/lint boundary that must run 100% of the time |
| Multi-step reusable procedure or domain playbook | **Skill** (`SKILL.md` + `references/`) | Keep `SKILL.md` <250 lines; put details in `references/` |
| Ambiguous requirements or architecture trade-offs | `/grill-me` then `/plan` | Skip to direct prompt only for trivial 1-file edits |
| Hard single-root-cause bug / race condition / algorithm | `/boost` | Use `/swarm` only if the task splits cleanly across independent files |
| Broad parallel work across files/packages/tests | `/swarm` (with `@verifier`) | Use `/teamwork` if spanning hours/days with milestone audit gates |
| Long session starting to drift or bloat | `/compact <next-step>` | Use `/fork` before testing a speculative rewrite |

## High-Impact Gotchas (Antigravity-Specific)

- **Silent rule discard**: Every `.agents/rules/*.md` file MUST have valid YAML frontmatter with snake_case `trigger:` (`always_on`, `model_decision`, `glob`, `manual`). Missing frontmatter or camelCase (`alwaysOn`, `modelDecision`) causes Antigravity to **silently ignore** the rule.
- **Flat rule scanning**: Antigravity scans only immediate `.md` children of `.agents/rules/` (nested subfolders are ignored unless registered in `.agents/rules.json`).
- **Removed legacy commands**: `/planning` and `/fast` were removed in CLI v1.1.0 — use `Shift+Tab` mode cycling or `/plan` instead.
- **Glob YAML quoting**: In rule frontmatter, always quote globs starting with `*` (`globs: "*.ts, *.tsx"`) or YAML parses `*` as an alias anchor.
- **Weakened test assertions**: Agents can make tests pass by loosening assertions. Always instruct "do not weaken or delete existing assertions" and inspect test diffs first (or use a cross-model `@verifier` in `/swarm`).

## Quick Module Router

- **Full Knowledge Map**: [INDEX.md](INDEX.md)
- **Learnings & Gotchas Log**: [LEARNINGS.md](LEARNINGS.md)
- **Craft & Audit Workflow + Checklist**: [workflows/craft-and-audit-prompt.md](workflows/craft-and-audit-prompt.md)