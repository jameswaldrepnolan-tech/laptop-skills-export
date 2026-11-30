---
name: expert
description: Smart all-in-one Expertise Engine command (/expert). Automatically routes to acquiring new subject expertise, applying existing expertise, updating stale knowledge, or evaluating a package based on what you type after /expert.
metadata:
    command_type: router
    parent_skill: expertise-engine
    category: knowledge-management
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---
# `/expert` — Smart Expertise Router

Load `~/.gemini/skills/expertise-engine/SKILL.md` and route the user's request automatically:

- **New subject** (e.g., `/expert cold calling local businesses`): follow `workflows/acquire-expertise.md`.
- **Task in an existing subject** (e.g., `/expert fix my AGENTS.md`): follow `workflows/apply-expertise.md`.
- **Research + apply together** (e.g., `/expert research and build an HVAC landing page`): check `expertise_cli.py list`, apply if installed (researching only gaps), or acquire a focused package then apply.
- **Update / refresh** (e.g., `/expert update antigravity-prompting`): follow `workflows/update-and-learn.md`.
- **No arguments** (just `/expert`): show the quick command menu from `~/.gemini/skills/expert-help/SKILL.md`.

## When NOT to Use

Do NOT use `/expert` for routine one-off coding edits or quick factual lookups that do not warrant creating, consulting, or updating a reusable expertise package.

> **Path Portability:** In Antigravity Cloud/VM, global skills live under `~/.gemini/skills/`. On local IDE/CLI installs, substitute `~/.gemini/config/skills/`.
