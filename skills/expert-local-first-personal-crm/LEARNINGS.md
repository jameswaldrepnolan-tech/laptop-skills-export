# Local-First Personal CRM & Zero-Drift Dashboard Architecture — Learnings Log

Capture only durable, non-obvious discoveries from real execution. Promote to `[VERIFIED]` only when backed by concrete verification (passing check, observed outcome, or primary source).

## Verified Learnings

### 2026-11-28 — `[VERIFIED]` Windows `EPERM`/`EBUSY` on Atomic `fs.rename`
- **Pattern / Failure Mode**: Standard POSIX atomic writes (`write temp -> fsync -> rename`) intermittently crash on Windows with `EPERM` or `EBUSY` when Windows Defender or Search Indexer briefly locks the newly closed temp file.
- **Rule / Correction**: Place temp files in the *same directory* as the target (preventing `EXDEV`), flush via `fsync`, close the handle, and wrap `fs.rename` in a bounded exponential-backoff retry loop (e.g., 5–8 retries, 20ms–300ms) for `EPERM`/`EBUSY`/`EACCES` — or use SQLite (`better-sqlite3` / `node:sqlite`) in WAL mode if saves happen frequently.
- **Evidence**: Node.js `write-file-atomic` / `graceful-fs` / `atomically` Windows lock-contention issue history and SQLite WAL architecture docs.

### 2026-11-28 — `[VERIFIED]` Never Silently Overwrite Corrupt Local Stores With Empty Defaults
- **Pattern / Failure Mode**: Naive `schema.safeParse(raw)` handlers catch parse failures by returning `getDefaultState()` and immediately saving it, permanently erasing recoverable user data after a partial edit or schema bug.
- **Rule / Correction**: On parse failure, copy the unreadable file to `data/private/backups/corrupt-<timestamp>.json`, halt automatic writes, surface a plain-English recovery banner pointing to the last clean backup, and require explicit restore/repair.
- **Evidence**: Local-first data longevity principles (Ink & Switch "The Long Now") and Zod versioned storage migration best practices.

### 2026-11-28 — `[VERIFIED]` Calendar-Day (`YYYY-MM-DD`) Math Eliminates UTC Off-By-One Deadline Bugs
- **Pattern / Failure Mode**: Calling `new Date("2026-12-01")` parses as UTC midnight (`00:00Z`), which renders as November 30 in Americas timezones — causing "Due Today" and 7-day urgency windows to misfire by 1 day.
- **Rule / Correction**: Store date-only deadlines as `YYYY-MM-DD` strings, inject `todayIso: string` into pure urgency functions, and compute day deltas using pure integer UTC-noon or `(Y, M-1, D)` epoch-day math with zero system-clock calls inside validators.
- **Evidence**: Functional Core / Imperative Shell determinism rules (Gary Bernhardt) and JS `Date` ISO-8601 parsing semantics.

### 2026-11-28 — `[VERIFIED]` Configure `.gitignore` and Pre-Flight Backups Before `git init` + First Commit
- **Pattern / Failure Mode**: Running `git init && git add . && git commit` on an unversioned workspace bakes private emails, phone numbers, and financial data into the root commit permanently — adding `.gitignore` afterward does not scrub history.
- **Rule / Correction**: Always create a timestamped pre-flight backup first, write `.gitignore` excluding `data/private/`, `backups/`, `*.db`, `.env*`, and PII-bearing generated views *before* staging, verify with `git status --ignored`, and commit only code + synthetic `data/example/` fixtures on `main`.
- **Evidence**: Gitleaks / shift-left secret hygiene best practices and Git object-history immutability rules.

### 2026-11-28 — `[VERIFIED]` Keep Live Local Stores Out of OneDrive & Guard Loopback With Host/Origin Checks
- **Pattern / Failure Mode**: Placing active JSON/SQLite-WAL stores in OneDrive triggers sync locks/conflict copies on Windows, and binding to 127.0.0.1 alone still allows browser-tab cross-origin POSTs to local mutation endpoints.
- **Rule / Correction**: Store live data/private/ outside OneDrive/Dropbox (sync only closed encrypted backups) and validate Host + Origin headers on all local mutation routes.
- **Evidence**: Surfaced during offline A/B evals (2026-11-28) and promoted to references/single-source-of-truth-data-architecture.md and references/non-coder-dashboard-ux-patterns.md.

## Active Hypotheses

*(No unverified hypotheses pending.)*
