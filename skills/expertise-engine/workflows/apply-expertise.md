# Workflow: Apply Expertise to Real Tasks

Use this workflow whenever a user task touches a domain where an `expert-<subject-slug>` package exists.

## Core Rule: Retrieve Selectively, Apply Directly

Do not lecture the user with a summary of principles when they asked for a deliverable. Let the expertise shape every decision in the actual work.

## Step 1: Locate the Right Modules (Zero-Bloat Retrieval)

1. Identify the matching subject package (`~/.gemini/skills/expert-<subject-slug>/`) via `list_skills`, `expertise-engine/INDEX.md`, or:
   ```bash
   python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py search "<task keywords>"
   ```
2. Read the subject's `SKILL.md` (core principles + decision rules) and `INDEX.md` (module map).
3. Select **only** the 1–3 files in `references/`, `workflows/`, `templates/`, or `examples/` that directly govern the current task.
4. Check `LEARNINGS.md` for known gotchas relevant to this task.
5. **Do NOT** read unrelated subdomains or reread source URLs unless a genuine gap exists.

## Step 2: Gap & Freshness Check

Check freshness and coverage before browsing the web:
1. **Automatic freshness TTL**: Check `last_verified` vs. `freshness` (`high` = 30d, `medium` = 90d, `low` = 365d, or run `expertise_cli.py check-freshness`).
   - If **FRESH** and loaded knowledge covers the task: do **NOT** search the web.
   - If **STALE**: note it briefly, run 1–2 targeted delta searches for *only* what changed since `last_verified`, apply the updated facts, and update the affected module + `last_verified` date.
   - For `high`-freshness packages, users can also set a recurring Antigravity `/schedule` task running `expertise_cli.py check-freshness` to auto-detect drift.
2. **Unresolved gap**: If a specific question isn't covered, run 1–2 tightly targeted searches for *only* that gap.

## Step 3: Execute with Domain Mastery

1. Follow the relevant file in `workflows/` and adapt any matching file in `templates/`.
2. Make explicit expert trade-offs grounded in the loaded `references/` (e.g., for an HVAC landing page, actively apply conversion psychology, emergency-intent hierarchy, trust signals, local SEO, mobile tap targets, and speed — don't just list them).
3. Avoid the documented failure modes and gotchas from `SKILL.md` and `LEARNINGS.md`.

## Step 4: Pre-Delivery Expert Quality Review

Before presenting significant work to the user, run an internal check against the subject's quality checklist (in `workflows/` or `SKILL.md`):
- **Accuracy**: Are facts, numbers, and technical choices aligned with verified evidence?
- **Decision quality**: Did we apply the subject's decision rules and trade-offs?
- **Completeness**: Are critical domain elements (edge cases, accessibility, objection handling, etc.) present?
- **Practicality**: Is the deliverable immediately usable rather than theoretical?

Fix any failed checks silently before returning the final output.

## Step 5: Frictionless Post-Task Learning Capture

After any significant task, ask: *"Did this task reveal a durable correction, edge case, or better default that isn't already in the package?"*
- If **yes**, log it in one deterministic, secret-audited command (no manual markdown wrangling):
  ```bash
  python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py learn \
    ~/.gemini/skills/expert-<subject-slug> \
    --title "<Short Title>" --pattern "<Failure mode>" \
    --rule "<Correction>" --evidence "<How verified>" --status VERIFIED
  ```
- Use `--status HYPOTHESIS` if unverified; skip completely for one-off task trivia. Users can also invoke Antigravity's `/learn` command to harvest session corrections.
