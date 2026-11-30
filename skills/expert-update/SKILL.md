---
name: expert-update
description: Refresh stale knowledge in an installed subject package or log a verified discovery to LEARNINGS.md (/expert-update <subject> [optional lesson]). Performs surgical delta updates without rewriting the whole knowledge base.
metadata:
    command_type: update
    parent_skill: expertise-engine
    category: knowledge-management
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---
# `/expert-update <subject> [optional lesson]` — Refresh & Self-Improve

Execute `~/.gemini/skills/expertise-engine/workflows/update-and-learn.md`:

- **If the user provided a specific lesson/correction**: triage it (promotion gate: verified evidence + named failure mode + reusable), then append it via `expertise_cli.py learn <skill-dir> --title ... --pattern ... --rule ... --evidence ... --status VERIFIED|HYPOTHESIS`.
- **If refreshing a subject** (or if no specific lesson was given):
  1. Read `SKILL.md` and `INDEX.md` to check `last_verified` and subdomains.
  2. Search specifically for **what changed** since `last_verified` (new versions, deprecations, benchmarks).
  3. Update only affected `references/` modules and `last_verified` dates; mark superseded advice clearly.
  4. Run `expertise_cli.py validate <skill-dir>` and sync with `update_skill`.

## When NOT to Use

Do NOT use `/expert-update` to build a brand-new subject package from scratch (use `/expert-learn` instead).

> **Path Portability:** In Antigravity Cloud/VM, global skills live under `~/.gemini/skills/`. On local IDE/CLI installs, substitute `~/.gemini/config/skills/`.
