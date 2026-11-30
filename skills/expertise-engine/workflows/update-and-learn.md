# Workflow: Update & Self-Improve Expertise

Use this workflow in two situations:
1. **Post-task self-improvement**: After completing a significant task, capture durable verified lessons.
2. **User-requested refresh**: The user says "update your knowledge of X" or a fast-moving domain has stale facts.

## Rule 1: Triage Before Writing (Anti-Bloat)

Not every observation belongs in the knowledge base. Route each lesson strictly:

| Observation Type | Action |
| :--- | :--- |
| Multi-step reusable procedure or recurring workflow | Add or refine a file in `workflows/` (or `templates/`) |
| Durable fact, gotcha, mistake + correction, or decision rule | Add a concise entry to `LEARNINGS.md` (and update the specific `references/` module if it supersedes old guidance) |
| Unverified suspicion or single-case anecdote | Either skip, or log in `LEARNINGS.md` explicitly tagged `[HYPOTHESIS]` |
| One-off task detail, temporary workaround, or project-specific secret | **Skip — do not save** |

## Rule 2: The Promotion Gate (Don't Enshrine Guesses)

Promote a lesson to `[VERIFIED]` (or into `SKILL.md` / `references/`) only when it has:
1. **Concrete verification** — a passing test, observed execution result, or authoritative primary source (not "seemed right").
2. **A named failure mode or decision rule** — clearly states what mistake it prevents or what choice it changes.
3. **General applicability** — useful beyond this single session.

Anything missing these stays `[HYPOTHESIS]` until confirmed.

## Rule 3: Surgical Edits Only

- **Never rewrite the entire knowledge base** after a task.
- Edit only the specific module or append to `LEARNINGS.md`.
- If `LEARNINGS.md` grows past ~150 lines, consolidate promoted `[VERIFIED]` items into their respective `references/` or `SKILL.md` Gotchas and prune superseded entries.

## Targeted Knowledge Refresh ("Update your knowledge of X")

When explicitly refreshing a subject package:
1. Read `SKILL.md` and `INDEX.md` to see what subdomains exist and when they were last verified.
2. Search specifically for **what changed** since the last verification date (new versions, deprecations, new benchmarks, shifted consensus).
3. Update only the affected `references/` modules and `Last Verified` dates in `INDEX.md` (both subject `INDEX.md` and `expertise-engine/INDEX.md`).
4. Mark deprecated advice clearly under **Outdated / Superseded Advice** so the agent doesn't revert to old training habits.
5. Run `expertise_cli.py validate <subject-dir>` and re-register with `update_skill` / `save_skill` if `SKILL.md` changed.

## Pre-Write Security Audit

Before saving any update, confirm no credentials, tokens, API keys, PII, or private client data are present (see [../references/security-and-trust.md](../references/security-and-trust.md)).
