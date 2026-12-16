---
name: job-hunter-ats
description: >-
  Tailor resumes, ATS keywords, cover letters, job applications, and follow-ups
  for James Nolan using verified facts from remote-job-hunter without AI tells.
---

# Job Hunter & ATS Optimization

Tailor job applications, resumes, and outreach using only James's real verified experience.

## Source of Truth (Never Fabricate)

- Load facts, metrics, and existing resume templates from `remote-job-hunter/` (`jobs_pipeline.json`, `resume/`, `applications/`).
- Never invent roles, metrics, employers, or skills not present in James's verified files.

## 5-Step Workflow

1. **Parse the Posting:** Extract required skills, exact ATS keywords, role title, and problem the team is hiring to solve.
2. **Map Real Facts:** Match James's real projects, cold-calling/sales numbers, and technical/automation wins to the posting.
3. **Optimize ATS & Bullets:**
   - Use standard single-column headings (`Experience`, `Projects`, `Skills`, `Education`) with zero tables/graphics in ATS resumes.
   - Rewrite bullets in `Action + Metric + Outcome` (STAR) format mirroring exact job-posting keywords naturally.
4. **Voice & Humanizer Gate:**
   - Route cover letters, short-answer questions, and outreach DMs/emails through `expert-james-voice` (Gear 2: Polite / Emails) and `humanizer`.
   - Run `python "~/.gemini/config/skills/humanizer/scripts/score_human.py"` and confirm `score <= 10`, zero em-dashes, and zero dropped metrics.
5. **Track & Queue Follow-Up:**
   - Log application status in `remote-job-hunter/jobs_pipeline.json` and schedule follow-up in `remote-job-hunter/outbox/pending_followups.json`.
   - Pause for James's approval before any public submission or external send unless pre-approved under `cloud-agent-ops`.
