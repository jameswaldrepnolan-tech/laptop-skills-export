---
name: expert-local-first-personal-crm
description: >-
  Evidence-backed architecture guide for building local-first personal command
  centers and non-coder dashboards. Covers single-source-of-truth typed schemas,
  atomic writes, auto-generated AI memory views, deterministic validators and
  deadline alerts, calm non-coder UX, and Git/PII isolation.
license: MIT
metadata:
  created_by: expertise-engine
  version: "1.0.0"
  last_verified: "2026-11-28"
  freshness: "medium"
---

# Local-First Personal CRM & Zero-Drift Dashboard Architecture

## How to Use This Knowledge Base (Selective Loading)

1. Read [INDEX.md](INDEX.md) first and load **only** the 1–3 modules required for the active task.
2. Check [LEARNINGS.md](LEARNINGS.md) for verified local-first, Windows file-IO, and PII gotchas.
3. Apply rules directly into schemas, validators, UI components, or migration plans — never lecture on theory.
4. Do not re-search settled architecture fundamentals; search the web only for new library breaking changes.
5. Before shipping any local CRM or refactor, run the 10-point QA checklist in [workflows/local-crm-architecture-and-qa.md](workflows/local-crm-architecture-and-qa.md).

## Core Operating Principles

- **One Canonical Store, Many Derived Views `[CONSENSUS]`**: Store mutable state in exactly one typed local source (normalized JSON+Zod or SQLite). Auto-generate read-only Markdown views (`CORE_MEMORY.md`) with a `DO NOT EDIT` header so humans, UI, and AI agents never drift out of sync.
- **Functional Core, Imperative Shell `[PROVEN]`**: Put all validators, word/char counters, deadline urgency math, blocker detection, and financial formulas in pure deterministic functions with an injected `now` date. UI, CLI, and Markdown sync import the exact same core — zero duplicated math.
- **Crash-Safe, Windows-Safe Persistence `[PROVEN]`**: Never use bare `fs.writeFileSync` on live data. Write to a same-directory temp file, call `fsync`, close, and rename with `EPERM`/`EBUSY` exponential backoff (or use SQLite WAL mode), preceded by a versioned backup on schema migrations.
- **Calm 2-Layer Progressive Disclosure `[PROVEN]`**: Non-technical users see "Today's Top 3 Actions", visible blockers, and 3–4 plain-English KPIs on Layer 1; details live 1 click deeper on Layer 2. Hide archived/dropped records behind a toggle, never expose raw JSON or jargon, and never hide urgent blockers.
- **Isolate PII Before the First Commit `[CONSENSUS]`**: Take a timestamped backup before touching an unversioned workspace, gitignore `data/private/`, `backups/`, `.env*`, and generated PII views *before* `git add`, commit only code + synthetic `data/example/` fixtures on `main`, and build v2 on a `rebuild/v2` branch.

## Critical Decision Rules

| Situation | Decision / Default | Escape Hatch / Exception |
| :--- | :--- | :--- |
| Dataset <5,000 records, infrequent user-driven saves, human/Git-diffable | Normalized JSON (`data/private/store.json`) + Zod discriminated union + Windows-safe atomic writer | Frequent background/concurrent writes or >5,000 rows -> SQLite (`better-sqlite3` / `node:sqlite`) in WAL mode |
| AI agent needs fast context alongside web dashboard | Auto-generate read-only `CORE_MEMORY.md` on every write from canonical store | If agent edits data, route edits through CLI/API write helper so store + Markdown stay atomic |
| Rebuilding an unversioned live workspace with urgent deadlines | Timestamped pre-flight backup -> `.gitignore` PII first -> `v1-baseline` on `main` -> `rebuild/v2` branch -> parallel parity check | Never delete or overwrite live v1 files until automated v1-vs-v2 deadline & record parity passes 100% |
| Multi-part deadline with prerequisites or bounced outreach | Model explicit `dependsOn` / `blockedReason` fields; surface blockers in Layer 1 hero banner | If prerequisite is overdue, elevate prerequisite above child task even if child due date is further out |
| Non-coder needs to paste drafted text into external portal | One-click Copy button + live green/amber/red word/char badge + em-dash/placeholder guard | Disable "Ready" badge (never hard-block saving drafts) when limits or style guards fail |

## High-Impact Gotchas & Common Failure Modes

- **Direct `fs.writeFile` Overwrite**: Crash or power loss mid-write truncates the live JSON to 0 bytes. Always use same-directory temp + `fsync` + retry-rename.
- **Bare `fs.rename` on Windows**: Fails intermittently with `EPERM`/`EBUSY` due to Windows Defender / Search indexer locks. Always wrap rename in bounded exponential backoff or switch to SQLite WAL.
- **UTC Midnight Date Drift**: Parsing `"2026-12-01"` via `new Date(str)` shifts deadlines by 1 day in US timezones. Always use explicit calendar-day (`YYYY-MM-DD`) arithmetic with an injected local `todayIso`.
- **Silent Corruption Overwrite**: Calling `safeParse()` and silently resetting to empty defaults destroys user data. Quarantine corrupt files (`store.corrupt.<ts>.json`) and prompt recovery from the latest backup.
- **Retroactive `.gitignore` After `git add .`**: Once PII enters Git history, `.gitignore` does not remove it. Configure `.gitignore` and pre-commit PII/secret guards *before* staging the first commit.

## Quick Module Router

- **Full Knowledge Map**: [INDEX.md](INDEX.md)
- **Execution Learnings**: [LEARNINGS.md](LEARNINGS.md)
- **End-to-End Architecture & 10-Point QA Workflow**: [workflows/local-crm-architecture-and-qa.md](workflows/local-crm-architecture-and-qa.md)
