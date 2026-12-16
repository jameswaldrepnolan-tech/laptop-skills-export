# Single-Source-of-Truth Data Architecture for Local-First Personal CRMs

**Evidence Basis**: Ink & Switch *Local-First Software* (2019), Node.js filesystem durability & Windows locking semantics, SQLite WAL docs, and Zod versioned migration patterns.

## 1. Local-First Principles Applied to Personal Command Centers

A personal CRM / tracker works best when it honors three adapted Ink & Switch ideals `[CONSENSUS]`:
1. **Local Authoritative Copy ("No Spinners")**: The canonical dataset lives on the user's disk (`127.0.0.1`), giving instant reads/writes with zero cloud latency or vendor lock-in.
2. **The Long Now (Longevity)**: Data is stored in an open, inspectable format (UTF-8 JSON or standard SQLite) that outlives any UI framework.
3. **Privacy & Ownership by Default**: Personal records never leave disk unless the user explicitly exports or copies them.

*(Note: Full CRDT stacks like Automerge/Yjs are overkill for single-user, single-device personal CRMs `[PRACTITIONER]` — reserve CRDTs for real-time multi-device/multi-user concurrent editing.)*

## 2. Choosing the Right Local Store (<5,000 Records)

| Criterion | Normalized JSON + Zod Schema | Embedded SQLite (`better-sqlite3` / `node:sqlite`) |
| :--- | :--- | :--- |
| **Sweet Spot** | <5,000 records, human-triggered saves (seconds/minutes apart), simple local web app + AI scripts | Frequent background/concurrent writes, >5,000 rows, complex ad-hoc joins, or heavy multi-tab/multi-process writes |
| **Data Integrity** | Safe **only** with same-dir temp + `fsync` + retry-rename + write queue `[PROVEN]` | Native ACID transactions + WAL mode (`PRAGMA journal_mode = WAL; PRAGMA busy_timeout = 5000;`) `[PROVEN]` |
| **Windows Reliability** | Vulnerable to `EPERM`/`EBUSY` on bare `fs.rename`; requires bounded retry loop `[PROVEN]` | Handles Windows file locking and AV interference reliably out of the box `[PROVEN]` |
| **Inspectability & Diffs** | Trivially readable in any editor; easy to inspect backup snapshots | Requires SQLite viewer/CLI; binary file is not line-diffable |
| **Dependencies** | Zero native build dependencies (pure JS/TS + Zod) | `better-sqlite3` needs native prebuilds (Node 22+ `node:sqlite` removes this friction) |

**Decision Rule `[PRACTITIONER]`**:
- Default to **Normalized JSON + Zod** for personal trackers under ~5,000 records with single-user, button-click saves — **provided** you enforce single-writer serialization (in-process write queue) and Windows-safe atomic saves.
- Switch to **SQLite (WAL mode)** the moment you have concurrent writers (e.g., background cron + live web server + AI agent writing simultaneously), high write frequency (>1 save/sec), or relational reporting across >5,000 rows.

### Normalize Your JSON (Stop Nesting Copies)
Store entities in flat keyed maps or arrays with stable IDs (`contacts[]`, `tasks[]`, `drafts[]`, `organizations[]`) referencing each other by `id` — **never** duplicate an organization's name, deadline, or status across three nested arrays `[CONSENSUS]`. One fact lives in one field; every badge, summary count, or rollup is computed on read.

## 3. Crash-Safe & Windows-Safe Atomic Writes

Never call `fs.writeFileSync(targetPath, json)` directly on a canonical store `[PROVEN]`. A process crash, disk-full error, or power cut mid-write leaves a truncated 0-byte or half-written file.

### Mandatory 6-Step Atomic Save Sequence `[PROVEN]`
1. **Validate Before Touching Disk**: Run `LatestStoreSchema.parse(nextState)` in memory. Reject invalid writes before opening any file.
2. **Serialize Writes**: Route all saves through an in-process async mutex/queue so two UI clicks never race.
3. **Write Temp File in the SAME Directory**: Use `${targetPath}.${process.pid}.${Date.now()}.tmp` in the exact same folder. Writing to `/tmp` causes `EXDEV` (cross-device rename failure) and breaks atomicity.
4. **Flush to Disk (`fsync`) & Close**: Call `await fh.writeFile(payload, 'utf8')`, `await fh.sync()`, and `await fh.close()` so data is physically flushed before replacing the live file.
5. **Rename With Windows Backoff Retry**: Wrap `fs.rename(tmpPath, targetPath)` in a retry loop (up to 6 attempts, exponential backoff 25ms -> 400ms) specifically for `EPERM`, `EBUSY`, and `EACCES` triggered by Windows Defender or Search Indexer holding transient locks on the closed temp file `[PROVEN]`.
6. **Clean Up Orphan Temp Files**: In `catch`, unlink the `.tmp` file if rename never succeeded; on boot, warn/clean stale `*.tmp` files.
7. **Keep Live Stores Out of Cloud-Sync Folders**: Never place live `data/private/store.json` or SQLite `-wal`/`-shm` files inside OneDrive, Dropbox, or Google Drive on Windows — real-time sync engines lock files mid-rename and create silent conflict copies `[PROVEN]`. Sync only closed, encrypted backup snapshots if off-device backup is needed.

## 4. Schema Versioning & Safe Migrations

Local data persists across code updates. Never mutate a schema in place without a version discriminator `[CONSENSUS]`.

- **Version Discriminator**: Include `schemaVersion: z.literal(N)` on the root object. Combine all historical versions with `z.discriminatedUnion("schemaVersion", [StoreV1Schema, StoreV2Schema])`.
- **Immutable History**: Never edit `StoreV1Schema` once shipped; add `StoreV2Schema` and a pure migration step `migrateV1ToV2(v1): StoreV2`.
- **Sequential Chaining**: Always step `v1 -> v2 -> v3` sequentially in a `while (data.schemaVersion < CURRENT_VERSION)` loop `[CONSENSUS]`.
- **Pre-Migration Backup Snapshot**: Before writing migrated data back to disk, copy the original file to `data/private/backups/pre-migration-v${oldVersion}-${timestamp}.json` `[PRACTITIONER]`.
- **Corruption Quarantine (Never Silent Reset)**: If `StoredUnionSchema.safeParse(raw)` fails, **do not** overwrite the file with empty defaults. Copy the broken file to `data/private/backups/corrupt-${timestamp}.json`, block writes, and surface a clear recovery error naming the latest valid backup.

## 5. Canonical Store -> Generated Views (Zero-Drift AI Interoperability)

AI coding/assistant agents read Markdown far faster and more accurately than raw normalized JSON, while humans need a visual dashboard. Maintaining both manually guarantees drift within days `[PRACTITIONER]`.

### The Projection Pattern `[CONSENSUS]`
Treat `CORE_MEMORY.md` (and any summary briefs) as **pure, read-only projections** computed from the canonical store:

```text
  [Dashboard UI]  ──┐
  [CLI / Scripts] ──┼──> saveStore() ──> data/private/store.json (SSOT)
  [AI Tool Calls] ──┘                           │
                                                ▼ (pure renderMemoryMarkdown(store, todayIso))
                                         CORE_MEMORY.md (READ-ONLY VIEW)
```

### 5 Rules to Keep Generated Views Drift-Free
1. **Unmistakable Banner**: Line 1 of every generated Markdown file must state `<!-- AUTO-GENERATED FROM canonical store — DO NOT EDIT MANUALLY. Run npm run sync-views after edits. -->`.
2. **Deterministic Output**: Sort all tables/sections by a deterministic key (e.g., `(urgencyRank, dueDate, id)`). Never embed volatile random IDs or wall-clock timestamps unless intentionally tracked in a metadata header — this prevents noisy diffs and enables hash-based staleness checks.
3. **Same-Pipeline Trigger**: Call `syncDerivedViews(store, todayIso)` automatically inside the post-save hook of `saveStore()` AND expose an explicit `npm run sync` CLI command.
4. **Shared Pure Logic**: Both the Dashboard UI and `renderMemoryMarkdown()` call the *exact same* pure selector functions (`getTopActions`, `getBlockers`, `computeNetTotals`) so the AI agent and the user always see identical numbers and priorities.
5. **Drift Detection & Manual-Edit Safety Net**: Provide a `--check` mode (`npm run sync -- --check`) that computes expected Markdown in memory and exits non-zero if disk differs. Before overwriting `CORE_MEMORY.md`, compare its current SHA-256 against the last generated hash; if a human hand-edited it by mistake, copy it to `data/private/backups/CORE_MEMORY.manual-conflict-<ts>.md` before regenerating so nothing is silently lost `[PRACTITIONER]`.

## Sources
- Ink & Switch, *Local-First Software: You Own Your Data, in Spite of the Cloud* (2019): https://www.inkandswitch.com/local-first/
- Node.js `fs` Promises API (`filehandle.sync`, `rename`): https://nodejs.org/api/fs.html
- SQLite Write-Ahead Logging (WAL): https://www.sqlite.org/wal.html
- Zod Discriminated Unions & Safe Parsing: https://zod.dev/
