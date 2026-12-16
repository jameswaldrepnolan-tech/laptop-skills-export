# Annotated Example: Refactoring a 15-File Drifted Markdown Folder into a Zero-Drift Local CRM

**Scenario**: An independent grant consultant manages 14 active fellowship/grant targets across 15 unversioned Markdown and JSON files (`CORE_MEMORY.md`, `TARGETS.md`, `DEADLINES.md`, `FINANCES.md`, `OUTREACH_LOG.md`, 8 per-grant essay files, `summary.json`, and `checklist.md`). Within 3 weeks:
- One target was dropped in `TARGETS.md` but still appeared as urgent in `CORE_MEMORY.md` and `summary.json`.
- A bounced reviewer email sat buried inside `OUTREACH_LOG.md` line 84.
- A portal essay was 19 words over the 250-word cap and contained 3 em-dashes + `[INSERT METRIC]`.
- Real phone numbers, personal emails, and bank/budget figures sat in the same unversioned folder as scratch scripts.

---

## Step 1: Safe Pre-Flight Backup & Git/PII Split *(Why: Prevents Irreversible Data Loss or PII Commits)*

```bash
# 1. Immutable backup BEFORE touching any file
cp -R ./grant-tracker ../grant-tracker-backup-2026-11-28

# 2. Initialize Git and lock down .gitignore BEFORE staging anything
cd grant-tracker
git init -b main
# Write .gitignore excluding data/private/, backups/, CORE_MEMORY.md, .env*
mkdir -p data/private/legacy-v1 data/private/backups data/example
# Move live 15 PII-bearing files into gitignored read-only archive
mv *.md summary.json data/private/legacy-v1/

# 3. Verify zero private files are tracked before commit #1
git status --ignored
git add .gitignore data/example/store.example.json
git commit -m "chore: v1-baseline with PII-safe gitignore and synthetic fixtures"
git tag v1-baseline

# 4. Build v2 safely on an isolated branch
git checkout -b rebuild/v2
```

> **Expert Annotation**: Running `git init && git add .` first would have baked real emails and budget figures into commit #1 permanently. Moving the 15 files into gitignored `data/private/legacy-v1/` keeps them intact and read-only as a parity oracle while keeping `main` 100% share-safe.

---

## Step 2: Collapse 15 Files into One Normalized Canonical Store *(Why: Eliminates Drift at the Root)*

Instead of repeating grant status across 4 Markdown checklists, every fact lives in one normalized record in `data/private/store.json`:

```json
{
  "schemaVersion": 1,
  "programs": [
    {
      "id": "meridian-fellowship",
      "name": "Meridian Health Innovation Fellowship",
      "status": "active",
      "fitScore": 9,
      "grossCostCents": 1200000,
      "guaranteedGrantCents": 1000000,
      "conditionalGrantCents": 200000,
      "costEstimated": false
    }
  ],
  "tasks": [
    {
      "id": "meridian-primary",
      "parentId": "meridian-fellowship",
      "title": "Submit primary fellowship application",
      "dueDate": "2026-12-03",
      "status": "in_progress",
      "dependsOn": []
    },
    {
      "id": "meridian-budget-portal",
      "parentId": "meridian-fellowship",
      "title": "Submit supplemental budget form (unlocks after primary)",
      "dueDate": "2026-12-05",
      "status": "todo",
      "dependsOn": ["meridian-primary"]
    }
  ],
  "contacts": [
    {
      "id": "coord-meridian",
      "parentId": "meridian-fellowship",
      "name": "Jordan Lee",
      "email": "j.lee@meridian.example.test",
      "lastContacted": "2026-11-26",
      "blocker": {
        "kind": "bounced_email",
        "summary": "550 User unknown — look up updated program coordinator address",
        "detectedAt": "2026-11-26"
      }
    }
  ],
  "drafts": [
    {
      "id": "meridian-impact",
      "parentId": "meridian-fellowship",
      "label": "Impact Statement",
      "maxWords": 250,
      "banEmDash": true,
      "body": "Our clinic workflow reduced patient intake wait times by 34 percent..."
    }
  ]
}
```

> **Expert Annotation**:
> - **Normalized IDs**: Dropping `meridian-fellowship` flips ONE field (`status: "archived"`). The dashboard hides it behind `Show archived (1)`, alerts stop firing, and `CORE_MEMORY.md` drops it from active priorities automatically.
> - **Dependency Graph**: `meridian-budget-portal` (`dependsOn: ["meridian-primary"]`) automatically shows *"Waiting on: Submit primary fellowship application"*, while `meridian-primary` inherits urgency and displays *"Unlocks: supplemental budget form"*.
> - **Integer Cents**: `grossCostCents` (1200000) minus grants computes `$0` net out-of-pocket identically in UI, CLI, and Markdown with zero float rounding bugs.

---

## Step 3: Pure Core -> Dual Consumption (Dashboard UI + Auto-Generated `CORE_MEMORY.md`)

On every edit in the local web UI (`http://127.0.0.1:4310`), `saveStoreAtomic()` runs:
1. `StoreSchema.parse(nextState)` (rejects bad dates or circular `dependsOn`).
2. Writes `store.json.<pid>.<ts>.tmp` in `data/private/` -> `fsync()` -> Windows-safe retry `rename()`.
3. Calls `renderMemoryMarkdown(valid, todayIso)` and atomically overwrites `CORE_MEMORY.md`.

**Resulting Layer 1 Dashboard View (Calm Non-Coder UX)**:
- **Red Blocker Banner (Always Visible)**: `1 Blocked Outreach: Jordan Lee (Meridian) — Email bounced, needs alternate address`
- **Today's Top 3 Actions**:
  1. `Due in 5 days · Dec 3` — Submit primary fellowship application *(Unlocks supplemental budget form)*
  2. `Fix Draft` — Impact Statement (`269 / 250 words · 3 em-dashes · 1 placeholder`) -> click opens Layer 2 drawer with live badge + 1-click Copy button
  3. `Follow up` — Confirm reference letter status
- **Active Programs List**: Clean status pills (`Blocked`, `Action Needed`, `Ready`), **0 archived items cluttering the view** (`Show archived (3)` toggle in header), and a 3-card side-by-side comparison tab showing aligned Net Cost (`$0` green badge).

---

## Step 4: Parity Audit Before Cutover *(Why: Guarantees Zero Missed Deadlines)*

Before retiring `data/private/legacy-v1/`, a 40-line verification script compares parsed legacy deadlines and counts against `data/private/store.json`:
- Legacy active targets: `11` -> v2 active: `11` (3 dropped mapped to `archived`) — **PASS**
- Next-14-day deadlines: `6/6` exact `YYYY-MM-DD` matches — **PASS**
- `npm run sync -- --check` exits `0` (zero Markdown drift) — **PASS**
- `gitleaks` + `node scripts/check-pii.mjs` exits `0` on `rebuild/v2` — **PASS** -> merge to `main`.
