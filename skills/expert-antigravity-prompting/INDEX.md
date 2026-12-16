# Antigravity Prompting — Knowledge Index

**Last Verified**: 2026-11-28 | **Freshness Sensitivity**: high

Load **only** the 1–3 files relevant to the active task.

## Reference Modules (`references/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [references/prompt-patterns-and-verification.md](references/prompt-patterns-and-verification.md) | Explore→Plan→Execute, `@` grounding, visual evidence, 4-layer verification loop, anti-hallucination | prompt structure, verification, testing, hallucinations, `@` mentions, `/browser`, screenshots |
| [references/rules-skills-context.md](references/rules-skills-context.md) | Rules vs. Skills vs. Hooks, exact paths, YAML triggers, file includes, 24KB/20K budgets, session management | `AGENTS.md`, `GEMINI.md`, `.agents/rules`, `SKILL.md`, triggers, `/compact`, `/fork`, `/rewind`, context |
| [references/multi-agent-and-modes.md](references/multi-agent-and-modes.md) | `/plan`, `/grill-me`, `/goal`, `/boost`, `/swarm`, `/teamwork`, `/run-workflow`, CLI modes, permissions & sandbox | slash commands, multi-agent, subagents, execution modes, `Shift+Tab`, permissions, hooks, sandbox |

## Workflows & Checklists (`workflows/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [workflows/craft-and-audit-prompt.md](workflows/craft-and-audit-prompt.md) | Step-by-step prompt/rule crafting procedure + 10-point pre-delivery quality checklist | writing a prompt, auditing a prompt, reviewing `AGENTS.md`, improving agent reliability |

## Templates (`templates/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [templates/antigravity-task-prompt.md](templates/antigravity-task-prompt.md) | Reusable high-precision Antigravity task prompt skeleton | drafting a complex feature, bugfix, or refactor prompt |

## Annotated Examples (`examples/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [examples/prompt-before-after.md](examples/prompt-before-after.md) | Annotated weak prompt vs. expert Antigravity prompt with rationale | calibrating prompt specificity, teaching/demonstrating best practices |

## Learnings & Quality Control

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [LEARNINGS.md](LEARNINGS.md) | Verified Antigravity traps, corrections, and hypotheses | Before major deliverables; after discovering new Antigravity quirks |
| `evals/evals.json` | 3 realistic test tasks & objective assertions | Validating or updating this expertise package |
| `evals/benchmark.json` | Verified offline A/B benchmark results | Checking pass rates vs. baseline |
