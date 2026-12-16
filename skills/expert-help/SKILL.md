---
name: expert-help
description: >-
  Display the always-accessible cheat sheet of all Expertise Engine slash
  commands (/expert, /expert-learn, /expert-apply, /expert-update, /expert-eval,
  /expert-status, /expert-help) with explanations and examples.
license: MIT
metadata:
  parent_skill: expertise-engine
  command_type: help
---

# `/expert-help` — Expertise Engine Command Reference

When invoked, display this concise command reference directly to the user (no extra tool calls needed unless they also ask for live package status):

| Command | Purpose | Example Usage |
| :--- | :--- | :--- |
| **`/expert <anything>`** | Smart all-in-one router — auto-detects whether to acquire, apply, update, or evaluate | `/expert cold calling local businesses` |
| **`/expert-learn <subject>`** | Deeply research a new subject, build a modular `expert-<subject>` package, validate, and A/B benchmark it | `/expert-learn HVAC conversion websites` |
| **`/expert-apply <subject> <task>`** | Selectively load only the 1–3 needed modules from a package, apply directly to your task, and run its quality checklist | `/expert-apply cold-calling-local tighten gatekeeper opener` |
| **`/expert-update <subject> [lesson]`** | Refresh stale knowledge in a fast-moving domain, OR log a verified discovery/correction to `LEARNINGS.md` | `/expert-update cold-calling-local` |
| **`/expert-eval <subject>`** | Run offline isolated A/B benchmarks (with-skill vs. baseline), grade assertions, fix gaps, and update `evals/benchmark.json` | `/expert-eval cold-calling-local` |
| **`/expert-status [search <kw>]`** | List all installed packages with benchmark scores & freshness TTLs (`FRESH`/`STALE`), or search across all `INDEX.md` files | `/expert-status` or `/expert-status search objection` |
| **`/expert-help`** | Show this command cheat sheet anytime | `/expert-help` |

**Power Tips:**
- **Automate freshness**: Pair `/schedule` with `expertise_cli.py check-freshness` to get monthly alerts when `high`-freshness packages go stale.
- **Zero-effort discovery**: Every acquired subject (`expert-<subject>`) is also its own slash command (e.g., `/expert-cold-calling-local`).
