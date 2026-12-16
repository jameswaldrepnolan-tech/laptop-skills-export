# Workflow: Local-First Personal CRM Architecture & Pre-Ship QA

Use this 5-phase workflow when building a new local-first personal command center or refactoring a drifted Markdown/spreadsheet folder into a zero-drift dashboard + AI memory system.

## Phase 1: Pre-Flight Backup & Git/PII Safety Setup

1. **Snapshot Existing Data First**: If migrating an unversioned workspace, copy all existing files to an immutable timestamped archive outside Git (`backups/v1-archive-YYYYMMDD-HHMMSS/`) and verify file count.
2. **Initialize Git With PII Isolation FIRST**:
   - Run `git init -b main`.
   - Write `.gitignore` excluding `data/private/`, `backups/`, `*.sqlite*`, `*.db*`, `*.tmp`, `.env*` (keeping `!.env.example`), and PII-bearing `CORE_MEMORY.md`.
   - Move any legacy PII files into gitignored `data/private/legacy-v1/` (kept strictly read-only).
   - Verify `git status --ignored` shows zero private files staged.
   - Commit clean baseline on `main` (`v1-baseline` tag) and cut `git checkout -b rebuild/v2`.
3. **Install Shift-Left Guards**: Configure `gitleaks` pre-commit hook (`.pre-commit-config.yaml` + tight `.gitleaks.toml`) and a staged PII check script (`scripts/check-pii.mjs`) blocking private paths, non-example emails, and phone/SSN patterns.

## Phase 2: Data Model, Versioned Schema & Pure Validators (Core First)

Build and test `src/core/` **before** writing any UI code:
1. **Choose Store**: Normalized JSON + Zod (<5,000 records, user-triggered saves) or SQLite WAL (>5,000 rows or concurrent writers).
2. **Normalize Entities**: Flat top-level collections (`items[]`, `contacts[]`, `tasks[]`, `drafts[]`) joined by stable IDs — zero duplicated statuses, dates, or names.
3. **Versioned Zod Schema**: Add `schemaVersion: z.literal(N)` + `z.discriminatedUnion("schemaVersion", [...])` + pure sequential migration functions (`v1 -> v2`).
4. **Pure Functional Core (`src/core/`)**:
   - Implement calendar-day arithmetic (`YYYY-MM-DD`, injected `todayIso`, zero `new Date()` calls inside core).
   - Implement multi-part deadline dependency graphs (`dependsOn[]`, cycle detection, effective deadline propagation) and 7-day rolling urgency buckets (`overdue`, `due_today`, `urgent_7d`, `upcoming_30d`, `later`).
   - Implement explicit blocker detection (`bounced_email`, `missing_doc`, `portal_locked`, `awaiting_reply` auto-escalation).
   - Implement draft guards (word count, CRLF-normalized char count, em-dash regex, placeholder guard) and pure financial/comparison formulas (integer cents or `Math.round()`, transparent breakdowns).
5. **Unit Tests on Synthetic Fixtures**: Test every validator, dependency edge case, timezone boundary, and financial formula against `data/example/store.example.json`.

## Phase 3: Crash-Safe Persistence & Derived Markdown View Sync

1. **Atomic Save Layer (`src/io/store.ts`)**:
   - Validate via `LatestStoreSchema.parse()` in memory before touching disk.
   - Serialize writes through an in-process async queue.
   - Write to same-directory temp file -> `fh.sync()` -> `fh.close()` -> `fs.rename()` with Windows `EPERM`/`EBUSY` exponential backoff retry.
   - Create pre-migration backup snapshot before upgrading `schemaVersion`; quarantine corrupt files (`corrupt-<ts>.json`) instead of silently resetting.
2. **Canonical Store -> Derived `CORE_MEMORY.md`**:
   - Write pure `renderMemoryMarkdown(store, todayIso)` calling the *exact same* `src/core/` selectors used by the UI.
   - Prepend `<!-- AUTO-GENERATED — DO NOT EDIT MANUALLY -->`, sort deterministically, trigger automatically after every `saveStore()`, and add `npm run sync -- --check` drift verification.

## Phase 4: Calm Non-Coder Dashboard UI & One-Click Launch

1. **Layer 1 Overview**: Critical Blocker Banner (never hidden) + "Today's Top 3 Actions" hero + 3–4 plain-English KPI cards + scannable active list with semantic status pills (color + icon + text).
2. **Layer 2 Detail**: Slide-over drawer or expandable card with descriptive trigger labels (strong information scent), draft copy-to-clipboard button + live green/amber/red limit badge, and default-hidden `Show archived (N)` toggle.
3. **Side-by-Side Comparison**: Max 3–4 finalist cards with horizontally aligned attributes and explicit `Estimated` flags for TBD values.
4. **Local-Only Launch**: Bind strictly to `127.0.0.1`, ship one-command/double-click startup (`start-dashboard.bat` / `npm start`) that validates, syncs `CORE_MEMORY.md`, boots server, and opens the browser.

## Phase 5: Parity Verification & 10-Point Pre-Ship QA Checklist

If migrating from v1, import a copy of `data/private/legacy-v1/` into `data/private/store.json` and run an automated parity script confirming 100% record count and exact match on all upcoming deadlines before merging `rebuild/v2` -> `main`.

### 10-Point Pre-Ship QA Checklist
- [ ] **1. Single Source of Truth**: Every mutable fact lives in one normalized field; zero manually maintained duplicate checklists.
- [ ] **2. Atomic & Windows-Safe Writes**: Live saves use same-dir temp + `fsync` + `EPERM`/`EBUSY` retry-rename (or SQLite WAL) behind a write queue; corrupt files quarantine rather than reset.
- [ ] **3. Schema Versioned & Migratable**: `schemaVersion` discriminated union parses cleanly, creates a pre-migration backup, and passes unit tests.
- [ ] **4. Zero-Drift AI Memory**: `CORE_MEMORY.md` regenerates automatically on every save with a `DO NOT EDIT` header and passes `npm run sync -- --check`.
- [ ] **5. Deterministic Shared Core**: UI, CLI, and Markdown generator import the same `src/core/` functions with injected `todayIso` (zero UTC off-by-one bugs).
- [ ] **6. Blockers & Multi-Part Deadlines Surfaced**: Overdue prerequisites, 7-day rolling deadlines, and bounced emails/blockers appear prominently on Layer 1 without clicking toggles.
- [ ] **7. Draft & Financial Guards Tested**: Word/char limits, em-dash/placeholder detection, and net-cost edge cases ($0, over-award, TBD fields) have passing unit tests.
- [ ] **8. Calm Non-Coder UX**: Zero raw JSON, zero enum keys/UUIDs, 2-layer disclosure max, archive toggle hides dropped items by default, and Copy buttons show live limit badges.
- [ ] **9. Local-Only & 1-Click Start**: Server binds strictly to `127.0.0.1` and launches via a single command/launcher script.
- [ ] **10. PII & Git Hygiene Verified**: `git status --ignored` confirms `data/private/`, `backups/`, `.env`, and live `CORE_MEMORY.md` are excluded; `gitleaks` + PII guard pass on `git diff main` and `data/example/` contains 100% synthetic data.
