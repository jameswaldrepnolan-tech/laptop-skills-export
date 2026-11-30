---
name: next
description: Resume Gameplan work in a fresh chat. Use when the founder types /next or says "continue", "pick up where we left off", or opens a new chat with no task.
metadata:
    category: workflow
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---

Resume without asking. Keep it cheap: no broad exploration, no re-reading files already in context.

1. The SessionStart hook already printed branch, uncommitted count and `## Now`. If there are uncommitted changes,
   run `git status --short` and `git diff --stat`, then read only the hunks you need: that is unfinished work from a
   chat that died. Finish it first. Same for a `wip/*` branch named in the prompt or in `git branch -r`
   (pushed by the `gp` launcher): check it out, finish it, PR it, and delete the branch once merged.
2. Otherwise take the first "Next" item in `## Now` of `INFRASTRUCTURE_STATUS.md`. If it's empty, take the next
   unbuilt item from the newest decision in `docs/COUNCIL-LOG.md`, then `docs/PLAN.md`.
3. Product/design work follows `docs/PRODUCT.md` (goal, guidelines, council table, autonomy). Decide and build; don't
   ask the founder unless real money or Stripe keys are involved.
4. Narrowest test, then `npm test` once; commit on a branch, PR, merge when green (autonomy rule).
5. Before stopping, rewrite `## Now` (≤ 6 lines: what's done, what's in progress, the next item) so the next chat
   starts from there. Tell the founder in 2-3 short lines what changed and what's next.

## When NOT to Use

Do NOT use when the user gives a specific task or asks a targeted question — execute their explicit request directly instead of pulling from `## Now`.
