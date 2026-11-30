---
name: expert-status
description: Inspect all installed expertise packages, freshness TTLs, and benchmark scores, or search across all knowledge indexes (/expert-status [search <keywords>]).
metadata:
    command_type: status
    parent_skill: expertise-engine
    category: knowledge-management
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---
# `/expert-status [search <keywords>]` — Inventory, Freshness & Search

Run the bundled CLI without loading full knowledge files:

- **Default (`/expert-status`)**:
  ```bash
  python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py list
  python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py check-freshness
  ```
  Report installed packages, benchmark pass rates, and whether any package is `[STALE]` and needs `/expert-update`.
- **Search mode (`/expert-status search <keywords>`)**:
  ```bash
  python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py search "<keywords>" --include-engine
  ```
  Return only the matching `INDEX.md` entries and file paths.

## When NOT to Use

Do NOT use `/expert-status` for general codebase search (`rg`) or workspace git status.

> **Path Portability:** In Antigravity Cloud/VM, global skills live under `~/.gemini/skills/`. On local IDE/CLI installs, substitute `~/.gemini/config/skills/`.
