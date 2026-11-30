---
name: repo-cortex
description: Per-Repository Institutional Memory and Session Handoff Engine. Automatically use when onboarding to an unfamiliar codebase, editing files in a repository that has .agents/memory/, recording a local Architecture Decision Record (ADR) or codebase landmine/gotcha, checking if documented decisions have drifted via git history, or generating a concise pre-/compact or end-of-day handoff brief.
metadata:
    category: project-memory
    freshness: medium
    last_verified: "2026-11-29"
license: MIT
---
# Repo Cortex — Per-Repository Memory & Handoff Engine

The per-project counterpart to global `expertise-engine`: stores local Architecture Decision Records (`DECISIONS.md`), repo-specific landmines (`LANDMINES.md`), and compact session handoffs (`HANDOFF.md`) in `.agents/memory/`, loading **only** the entries matching the files you are currently editing.

## When to Auto-Activate (No Slash Command Needed)

Activate automatically whenever you:
- Start working in a repository that contains `.agents/memory/` (run `cortex_cli.py recall` to check for landmines/ADRs on the files you plan to touch).
- Onboard to a new repository and need to map its non-obvious architecture decisions and landmines.
- Make a non-obvious architectural trade-off or discover a repo-specific trap that future sessions must not accidentally undo.
- Are about to `/compact`, pause a long session, or hand off work across sessions (`cortex_cli.py handoff`).

## Core Operating Principles

1. **Per-Repo vs. Global Boundary**: Store **repo-specific** architecture choices and code landmines in `.agents/memory/` (`repo-cortex`). Store **reusable cross-repo domain knowledge** in `expertise-engine`. Keep `AGENTS.md` lean (<200 lines) for universal repo invariants only.
2. **Glob-Scoped Selective Recall (Zero Context Bloat)**: Never load all ADRs into every turn. Run `cortex_cli.py recall --files ...` to pull **only** decisions and landmines whose globs match the files you are actively modifying.
3. **Git-Backed Drift Detection**: Architecture memory decays when code moves. Run `cortex_cli.py drift` to flag ADRs/landmines whose referenced files were heavily modified or deleted since `last_verified`.
4. **Compact Handoffs**: Keep `.agents/memory/HANDOFF.md` under 80 lines (goal, done, next exact step, blockers, current git state) so `/compact` or a fresh chat resumes in seconds.

## Helper CLI (`scripts/cortex_cli.py`)

Zero-dependency Python 3 CLI (on Windows or local IDE/CLI, use `python` if `python3` is unavailable and resolve from `~/.gemini/skills/` or `~/.gemini/config/skills/`):

```bash
# Initialize .agents/memory/ in a repository
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py init --repo .

# Record an Architecture Decision (ADR) or repo Landmine indexed by file globs (secret-audited)
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py remember --repo . \
  --type landmine --title "Auth token refresh race" \
  --summary "Never call refreshToken() concurrently from interceptor" \
  --rationale "Backend revokes refresh token on first use; use single-flight mutex in src/auth/client.ts" \
  --globs "src/auth/**"

# Selectively recall ONLY decisions/landmines matching currently touched files (or git status)
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py recall --repo . --files "src/auth/client.ts"

# Detect drifted or orphaned ADRs/landmines via git log
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py drift --repo .

# Generate a crisp, bounded .agents/memory/HANDOFF.md with live git state
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py handoff --repo . \
  --goal "Migrate billing webhooks to v2" \
  --done "Added signature verification + unit tests" \
  --next "Wire idempotency table in src/billing/webhook.py"
```

## Module Index (Load On Demand Only)

- **Map**: [INDEX.md](INDEX.md)
- **Memory & Handoff Workflow**: [workflows/memory-and-handoff.md](workflows/memory-and-handoff.md)
- **Boundary Guide (Repo Cortex vs. Expertise Engine vs. AGENTS.md)**: [references/memory-vs-expertise.md](references/memory-vs-expertise.md)
- **Learnings Log**: [LEARNINGS.md](LEARNINGS.md)

## When NOT to Use

Do NOT use for trivial one-line edits in already-familiar files or to duplicate rules that belong in `AGENTS.md` or linters.
