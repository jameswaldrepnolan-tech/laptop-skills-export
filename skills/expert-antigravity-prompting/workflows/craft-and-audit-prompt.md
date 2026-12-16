# Workflow: Craft or Audit an Antigravity Prompt / Rule / Skill

## Step 1: Pick the Right Mechanism
1. **One-off task?** Structured turn prompt ([../templates/antigravity-task-prompt.md](../templates/antigravity-task-prompt.md)).
2. **Standing constraint?** Rule (`AGENTS.md` or `.agents/rules/<topic>.md` with snake_case `trigger:`).
3. **Reusable multi-step workflow?** Skill (`SKILL.md` + `references/`).
4. **Hard safety/lint invariant?** Lifecycle Hook (`.agents/hooks.json`) + `Deny` permissions.

## Pre-Delivery 10-Point Quality Checklist

- [ ] **Exact verification command included** (lint/typecheck + test + `/browser` for UI)?
- [ ] **Exact files/dirs pinned with `@`** instead of vague references?
- [ ] **Scope boundaries stated** (what not to touch; no loosening test assertions)?
- [ ] **Right orchestration command chosen** (`/plan`, `/grill-me`, `/boost`, `/swarm`, `/teamwork`, or single agent)?
- [ ] **No removed legacy syntax** (no `/planning`, `/fast`, or `--permission-mode`)?
- [ ] **If authoring a Rule**: exact snake_case `trigger:`, quoted `*` globs (`**/*.ext`), flat path in `.agents/rules/*.md` (or registered in `rules.json`), under 24 KB?
- [ ] **If authoring a Skill**: `SKILL.md` <250 lines ideal (<500 max), trigger-rich `description`, details split into `references/`?
- [ ] **No deterministic safety rule left solely to prompt prose** when a Hook or `Deny` rule is needed?
- [ ] **Context hygiene accounted for** (mention `/compact` between milestones for multi-phase tasks)?
- [ ] **Zero secrets, tokens, or private data** embedded?
