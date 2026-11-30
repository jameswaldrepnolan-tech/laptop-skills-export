# Boundary Guide: Repo Cortex vs. Expertise Engine vs. AGENTS.md

| Knowledge Type | Where It Belongs | Why |
| :--- | :--- | :--- |
| **Why this repo uses SQLite instead of Postgres** | `repo-cortex` (`.agents/memory/DECISIONS.md`) | Repo-specific ADR; prevents future sessions from "helpfully" migrating it |
| **Non-obvious race condition or fragile module in `src/billing/`** | `repo-cortex` (`.agents/memory/LANDMINES.md`) | Scoped to `src/billing/**`; 0 tokens spent when editing unrelated code |
| **Where we stopped before `/compact` or end of day** | `repo-cortex` (`.agents/memory/HANDOFF.md`) | Ephemeral session state; overwritten cleanly each handoff |
| **Reusable Stripe webhook or Next.js best practices** | `expertise-engine` (`expert-<subject>`) | Applies across all repos; belongs in global domain expertise |
| **Universal build/test command for every turn in this repo** | `AGENTS.md` (<200 lines total) | Needed almost every turn across the whole codebase |
