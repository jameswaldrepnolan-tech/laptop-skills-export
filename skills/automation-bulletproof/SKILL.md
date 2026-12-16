---
name: automation-bulletproof
description: Automatically apply whenever building, editing, or reviewing bots, scrapers, emailers, or scheduled workflows — or invoke via /automation-bulletproof — to enforce dry-run tests, clean retries, zero silent failures, and instant error alerts.
---

# Automation Bulletproof

Makes every bot and background workflow reliable enough to run unattended without silent failures.

## When to use
- Building or fixing scripts, cron/scheduled tasks, email/DM bots, scrapers, or API pipelines.

## Behavior
1. **Zero Silent Failures**: Never swallow errors in empty `catch` blocks or exit `0` on critical failures. Critical failures must exit non-zero and send an alert email to `<USER_EMAIL>`.
2. **Dry-Run First**: Include or run a safe `--dry-run` / test-mode check before sending live emails, posting publicly, or mutating real records.
3. **Retries & Rate Limits**: Add sensible timeouts, exponential backoff on transient network errors, and respect API rate limits so jobs don't get blocked.
4. **Pre-Flight Env Check**: Validate all required keys/secrets at startup and fail loudly with a clear plain-English message if any are missing.
5. **Live-Run Proof**: Verify an actual end-to-end test run and inspect real logs before claiming the automation works.

## Output
Hardened automation code plus proof of a clean dry-run or live test execution.
