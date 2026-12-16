---
name: expert
description: >-
  Smart all-in-one Expertise Engine command (/expert). Automatically routes to
  acquiring new subject expertise, applying existing expertise, updating stale
  knowledge, or evaluating a package based on what you type after /expert.
license: MIT
metadata:
  parent_skill: expertise-engine
  command_type: router
---

# `/expert` — Smart Expertise Router

Load `~/.gemini/config/skills/expertise-engine/SKILL.md` and route the user's request automatically:

- **New subject** (e.g., `/expert cold calling local businesses`): follow `workflows/acquire-expertise.md`.
- **Task in an existing subject** (e.g., `/expert fix my AGENTS.md`): follow `workflows/apply-expertise.md`.
- **Research + apply together** (e.g., `/expert research and build an HVAC landing page`): check `expertise_cli.py list`, apply if installed (researching only gaps), or acquire a focused package then apply.
- **Update / refresh** (e.g., `/expert update cold-calling-local`): follow `workflows/update-and-learn.md`.
- **No arguments** (just `/expert`): show the quick command menu from `~/.gemini/config/skills/expert-help/SKILL.md`.
