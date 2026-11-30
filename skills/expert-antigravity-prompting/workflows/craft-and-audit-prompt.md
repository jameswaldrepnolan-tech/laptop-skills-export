# Workflow: Craft or Audit an Antigravity Prompt / Rule / Skill

Use this procedure whenever drafting a high-stakes Antigravity prompt, auditing a failing prompt, or authoring workspace rules/skills.

## Step 1: Pick the Right Mechanism

1. **One-off task?** Write a structured turn prompt (use [../templates/antigravity-task-prompt.md](../templates/antigravity-task-prompt.md)).
2. **Standing constraint across turns?** Write a Rule (`AGENTS.md` or `.agents/rules/<topic>.md` with snake_case `trigger:`).
3. **Reusable multi-step workflow?** Write a Skill (`SKILL.md` + `references/`).
4. **Hard safety/lint invariant that must NEVER be skipped?** Use a Lifecycle Hook (`.agents/hooks.json`) + `Deny` permissions, not just prompt text.

## Step 2: Pick the Right Slash Command / Mode

- Unclear requirements → `/grill-me` first.
- Multi-file or risky change → `/plan` (or `Shift+Tab` to `plan` mode) before editing.
- Hard single-root-cause bug / race condition → `/boost`.
- Parallel independent work across files/packages → `/swarm` (with `@verifier`).
- Multi-milestone migration/project → `/teamwork`.
- Well-defined autonomous execution → `/goal`.

## Step 3: Draft or Refactor Using the 5 Core Blocks

1. **Goal**: Exact outcome and user-facing behavior.
2. **Grounded Context**: Pin `@file` / `@dir`, manifest files (`package.json`, `pyproject.toml`), and visual screenshots (`Ctrl+V`) for UI.
3. **Scope & Constraints**: What NOT to modify, style/architecture invariants, and "do not weaken or delete existing assertions."
4. **Execution Strategy**: Explore→Plan→Execute (or direct execution for trivial edits).
5. **Verification Loop**: Exact typecheck/lint command, unit test command, and `/browser` visual check if frontend.

## Pre-Delivery 10-Point Quality Checklist

Before finalizing any Antigravity prompt, rule, or skill, verify:

- [ ] **Exact verification command included** (lint/typecheck + test + `/browser` for UI)?
- [ ] **Exact files/dirs pinned with `@`** instead of vague references?
- [ ] **Scope boundaries stated** (what not to touch; no loosening test assertions)?
- [ ] **Right orchestration command chosen** (`/plan`, `/grill-me`, `/boost`, `/swarm`, `/teamwork`, or single agent)?
- [ ] **No removed legacy syntax** (no `/planning`, `/fast`, or `--permission-mode`)?
- [ ] **If authoring a Rule**: exact snake_case `trigger:`, quoted `*` globs, flat path in `.agents/rules/*.md` (or registered in `rules.json`), under 24 KB?
- [ ] **If authoring a Skill**: `SKILL.md` <250 lines ideal (<500 max), trigger-rich `description`, details split into `references/`?
- [ ] **No deterministic safety rule left solely to prompt prose** when a Hook or `Deny` rule is needed?
- [ ] **Context hygiene accounted for** (mention `/compact` between milestones for multi-phase tasks)?
- [ ] **Zero secrets, tokens, or private data** embedded?
