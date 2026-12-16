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
- **Evidence**: Confirmed via Antigravity's built-in `agy-customizations` skill and cross-flavor empirical testing.

### 2026-11-28 — `[VERIFIED]` Skill Descriptions Must Include Trigger Contexts
- **Pattern / Failure Mode**: Minimalist descriptions ("Helps with X") cause agents to undertrigger skills on natural, casual user prompts.
- **Rule / Correction**: Write descriptions that state both what the skill does and specific user phrasings/contexts that should activate it (within the 1,024-char Agent Skills spec limit).
- **Evidence**: Documented in `agentskills.io` best practices and Anthropic's `skill-creator`.

### 2026-11-28 — `[VERIFIED]` Windows Python Command and CRLF Frontmatter Parsing
- **Pattern / Failure Mode**: On Windows, `python3` triggers a Microsoft Store stub while `python` executes Python 3.x; CRLF line endings (`\r\n`) also broke strict `---\n` frontmatter matching.
- **Rule / Correction**: Normalize `\r\n` to `\n` in `parse_frontmatter()` and use `python` on Windows (`python3` on macOS/Linux).
- **Evidence**: Verified on Windows 11 with Python 3.14.10.

---

## Active Hypotheses

*(None yet)*
