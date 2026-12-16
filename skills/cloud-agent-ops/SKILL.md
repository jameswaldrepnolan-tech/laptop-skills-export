---
name: cloud-agent-ops
description: >-
  Operate James's 24/7 cloud agent team across colleges, scholarships, portals,
  Gmail/iCloud, Google Calendar, Telegram approvals, jobs, and content with
  minimum token spend.
---

# Cloud Agent Ops — Zero-Waste 24/7 Orchestration

Run James's autonomous cloud team reliably at near-zero token cost without risking unapproved high-stakes actions.

## Zero-Waste Hybrid Architecture

1. **0-Token Watchers First:** Scheduled GitHub Actions or Cloudflare Workers poll Gmail/iCloud, portal status, deadlines, and job feeds using deterministic scripts (`0` LLM tokens).
2. **Wake AI Only on Delta:** Trigger an agent only when a new email, deadline change, portal update, or new opportunity is detected.
3. **Tiered Model Routing:**
   - **Hydrogen / Flash:** Triage, classification, calendar sync, tracker JSON updates, routine follow-up drafts.
   - **Neon:** High-stakes college/scholarship essays, coach emails, and `expert-james-voice` + `humanizer` final QA.

## Approval & Training-Wheels Policy

| Action Type | Policy | Notification |
| :--- | :--- | :--- |
| Internal sync (Google Calendar, `store.json`, trackers, portal logs) | **Autonomous** (after Run #1 proofread) | Daily digest |
| Routine low-stakes emails/follow-ups | **Training Wheels on Run #1** -> Autonomous after James proofreads | Telegram + iCloud |
| High-stakes college/scholarship essays & coach emails | **Always Approval-Gated** | Instant Telegram (`Approve` / `Edit`) |
| Spending money, deleting data, submitting paid/irreversible apps, public posts | **Hard Pause Gate** | Instant Telegram (`Approve` / `Reject`) |

## Voice & Reliability Gates

- Every external text must pass `expert-james-voice` + `humanizer` (`score_human.py` `<= 10`, zero em-dashes, zero dropped facts).
- Critical script or sync failures must exit non-zero and alert both Telegram and `<USER_EMAIL>` immediately.
- Send a clean daily backup digest to `<USER_EMAIL>` summarizing completed autonomous actions and pending approvals.
