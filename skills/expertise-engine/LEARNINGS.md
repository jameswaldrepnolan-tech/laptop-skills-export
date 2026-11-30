# Expertise Engine — Learnings Log

Durable, verified improvements to the Expertise Engine itself. Do not log one-off session trivia or unverified guesses without labeling them `[HYPOTHESIS]`.

## Format

Each entry should record:
- **Date** and **Status** (`[VERIFIED]` or `[HYPOTHESIS]`)
- **Pattern / Failure Mode**: What went wrong or what worked better
- **Rule / Correction**: Concrete change to future behavior
- **Evidence**: How it was verified

---

## Verified Learnings

### 2026-11-28 — `[VERIFIED]` Global Skill Path Compatibility Across Antigravity Flavors
- **Pattern / Failure Mode**: Antigravity IDE, AGY, and AGY CLI historically documented slightly different global skill paths (`~/.gemini/antigravity/skills`, `~/.gemini/antigravity-cli/skills`, `~/.gemini/config/skills`).
- **Rule / Correction**: Always install global skills under `~/.gemini/config/skills/<skill-name>/` (recognized across AGY, AGY CLI, and AGY IDE) AND register them via the runtime `save_skill` / `update_skill` tool when available.
- **Evidence**: Confirmed via Antigravity's built-in `migrate-workflows` skill and cross-flavor empirical testing.

### 2026-11-28 — `[VERIFIED]` Skill Descriptions Must Include Trigger Contexts
- **Pattern / Failure Mode**: Minimalist descriptions ("Helps with X") cause agents to undertrigger skills on natural, casual user prompts.
- **Rule / Correction**: Write descriptions that state both what the skill does and specific user phrasings/contexts that should activate it (within the 1,024-char Agent Skills spec limit).
- **Evidence**: Documented in `agentskills.io` best practices and Anthropic's `skill-creator`.

---

### 2026-11-29 — `[VERIFIED]` Auto-detect global skills root across Cloud/VM and local installs
- **Pattern / Failure Mode**: Hardcoding ~/.gemini/config/skills in expertise_cli.py failed on Antigravity Cloud/VM where skills are synced to ~/.gemini/skills.
- **Rule / Correction**: Resolve DEFAULT_SKILLS_ROOT dynamically from ANTIGRAVITY_SKILLS_ROOT -> ENGINE_DIR.parent -> ~/.gemini/skills -> ~/.gemini/config/skills, and provide a 'root' subcommand.
- **Evidence**: Verified zero-config 'list', 'root', 'check-freshness', and 'validate' in /home/antigravity/.gemini/skills.

## Active Hypotheses

*(None yet)*
