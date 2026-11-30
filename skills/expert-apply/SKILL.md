---
name: expert-apply
description: Apply an installed subject expertise package directly to a real task (/expert-apply <subject> <task>). Loads only the 1-3 relevant modules, skips redundant web searches, and runs the domain quality checklist before delivery.
metadata:
    command_type: apply
    parent_skill: expertise-engine
    category: knowledge-management
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---
# `/expert-apply <subject> <task>` — Apply Expertise Directly

Execute `~/.gemini/skills/expertise-engine/workflows/apply-expertise.md`:

1. Locate the matching `expert-<subject>` package via `expertise_cli.py list` or `expertise_cli.py search "<keywords>"`.
2. Read its `SKILL.md` and `INDEX.md`, then load **only** the 1–3 relevant modules (plus `LEARNINGS.md` for gotchas).
3. Check freshness TTL (`high`=30d, `medium`=90d, `low`=365d). If `FRESH` and covered, do **not** search the web; if `STALE` or a gap exists, run 1–2 targeted delta searches only.
4. Apply the expertise directly to the deliverable (don't lecture) and run the domain quality checklist before responding.
5. If a durable new insight or correction emerged, log it via `expertise_cli.py learn`.

## When NOT to Use

Do NOT use `/expert-apply` when no matching `expert-*` package exists (use `/expert-learn` instead) or for trivial edits outside the package's domain.

> **Path Portability:** In Antigravity Cloud/VM, global skills live under `~/.gemini/skills/`. On local IDE/CLI installs, substitute `~/.gemini/config/skills/`.
