---
name: expert-status
description: >-
  Inspect all installed expertise packages, freshness TTLs, and benchmark scores,
  or search across all knowledge indexes (/expert-status [search <keywords>]).
license: MIT
metadata:
  parent_skill: expertise-engine
  command_type: status
---

# `/expert-status [search <keywords>]` — Inventory, Freshness & Search

Run the bundled CLI without loading full knowledge files:

- **Default (`/expert-status`)**:
  ```bash
  python ~/.gemini/config/skills/expertise-engine/scripts/expertise_cli.py list
  python ~/.gemini/config/skills/expertise-engine/scripts/expertise_cli.py check-freshness
  ```
  Report installed packages, benchmark pass rates, and whether any package is `[STALE]` and needs `/expert-update`.
- **Search mode (`/expert-status search <keywords>`)**:
  ```bash
  python ~/.gemini/config/skills/expertise-engine/scripts/expertise_cli.py search "<keywords>" --include-engine
  ```
  Return only the matching `INDEX.md` entries and file paths.
