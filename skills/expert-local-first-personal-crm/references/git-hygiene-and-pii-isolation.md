# Git Hygiene, Safe Workspace Rebuilds & PII Isolation

**Evidence Basis**: Git object-history immutability rules, Gitleaks shift-left secret scanning best practices, and local-first private/fixture data separation patterns.

## 1. The Core Split: Committed Code & Fixtures vs. Gitignored Private Data

Personal CRMs hold highly sensitive PII: legal names, personal emails, phone numbers, home addresses, financial/aid numbers, private notes, and account/portal details. Never mix these into tracked application code `[CONSENSUS]`.

| Directory / File | Tracked in Git? | Purpose & Rules |
| :--- | :--- | :--- |
| `src/`, `schema/`, `tests/`, `scripts/` | **YES** | Application code, Zod schemas, pure validators, UI, and derived-view renderer. Zero hardcoded personal names, emails, or real figures. |
| `data/example/` | **YES** | Realistic **100% synthetic** demo dataset (`store.example.json`) powering unit tests, screenshots, and demo mode. Use obviously fictional names (`Alex Rivera`, `alex@example.test`, `555-0100`). |
| `data/private/` | **NO (gitignored)** | Live canonical store (`store.json`), pre-migration snapshots (`backups/`), and local SQLite files (`*.sqlite*`). |
| `CORE_MEMORY.md` (if generated from live PII) | **NO (gitignored)** | Auto-generated AI memory view built from `data/private/`. Commit `CORE_MEMORY.example.md` instead if documenting the format. |
| `.env`, `.env.*` (except `.env.example`) | **NO (gitignored)** | API keys, SMTP/Gmail config, local secrets. |

## 2. Safe Git Workflow for Rebuilding an Unversioned Live Workspace

When a user already has an unversioned folder full of messy live Markdown/JSON files and active upcoming deadlines, **never** run `git init && git add .` blindly and **never** edit live files in place `[CONSENSUS]`.

### 6-Step Zero-Data-Loss Rebuild Protocol `[PRACTITIONER]`
1. **Immutable Pre-Flight Backup (Outside Git First)**:
   Copy the entire existing folder to a timestamped archive outside the repo (or inside a pre-ignored `backups/v1-archive-YYYYMMDD-HHMMSS/` folder) *before* running any Git or migration command. Verify file count and byte size match.
2. **Write `.gitignore` BEFORE `git add`**:
   Initialize Git (`git init -b main`) and create `.gitignore` first so `data/private/`, `backups/`, `*.db`, `*.sqlite*`, `.env*`, and PII-bearing legacy files/generated views are excluded from commit #1 `[PROVEN]`.
   - *Decision Fork for Legacy v1 Files*:
     - If the workspace will **ever** be pushed to a remote or shared: move legacy PII files into gitignored `data/private/legacy-v1/` (read-only) and commit only clean scaffolding + `.gitignore` + `data/example/` as the `v1-baseline` commit/tag on `main`.
     - If the repo is strictly **local-only (no remote)** and the user wants a Git safety snapshot of v1 before refactoring: verify `git remote -v` is empty, tag `v1-local-only-private`, and NEVER push that repo; better yet, still prefer the clean split + external zip backup so the repo stays push-safe forever.
3. **Verify Staged Files Before Commit #1**:
   Run `git status --ignored` and `git diff --cached --stat`. Confirm zero private emails, phone numbers, or `data/private/` paths are staged. Commit `chore: v1 baseline & PII-safe gitignore` on `main` and tag `v1-baseline`.
4. **Build v2 on an Isolated Branch (`rebuild/v2`)**:
   Run `git checkout -b rebuild/v2`. Keep all legacy v1 files completely **read-only** while building the schema, importer, validators, and dashboard on `rebuild/v2`.
5. **Run Automated v1-vs-v2 Parity Audit Before Cutover**:
   Import a *copy* of the legacy v1 files into `data/private/store.json`, then run a parity check script verifying:
   - 100% of active records accounted for (zero silent drops).
   - 100% of urgent/upcoming deadlines (especially next 14 days) match legacy dates exactly.
   - 100% of blockers and notes migrated cleanly.
6. **Clean Merge & Freeze Legacy**:
   Only after parity passes 100% and the 10-point QA checklist passes, merge `rebuild/v2` into `main` (fast-forward or squash), keep the timestamped v1 backup archive intact for 30+ days, and generate fresh `CORE_MEMORY.md`.

## 3. Baseline `.gitignore` for Local-First Personal CRMs

```gitignore
# Live private data & backups (NEVER commit)
data/private/
backups/
*.sqlite
*.sqlite3
*.db
*.db-wal
*.db-shm
*.tmp

# Generated AI memory views built from private data
CORE_MEMORY.md

# Secrets & environment files
.env
.env.*
!.env.example
*.pem
*.key

# Build, dependencies & OS noise
node_modules/
dist/
.next/
.DS_Store
Thumbs.db
```

## 4. Automated Pre-Commit & CI Secret + PII Guards

Human discipline fails under deadline pressure. Automate a two-layer "shift-left" barrier `[PROVEN]`:

1. **Layer 1 — Gitleaks Pre-Commit Hook (Secrets)**:
   Configure `.pre-commit-config.yaml` with `gitleaks` so every `git commit` scans staged changes for API keys, bearer tokens, private keys, and high-entropy secrets. Narrow `.gitleaks.toml` allowlists strictly to `data/example/.*` and `tests/fixtures/.*` — never blanket-ignore `src/` `[CONSENSUS]`.
2. **Layer 2 — Custom Staged PII Guard (`scripts/check-pii.mjs`)**:
   Gitleaks catches credentials, **not** personal emails, phone numbers, or real street addresses `[PRACTITIONER]`. Run a fast pre-commit check against `git diff --cached` that blocks commits if staged non-example files contain:
   - Any path under `data/private/` or `backups/`
   - Real email addresses outside `@example.com` / `@example.test` / `@example.org` (RFC 2606 reserved domains)
   - North American phone patterns outside `555-01xx` (RFC-style fictional range) or SSN patterns (`\b\d{3}-\d{2}-\d{4}\b`)
   - Configured private denylist strings (e.g., personal domain or family surname loaded from a gitignored local `.pii-denylist` file — never commit the denylist itself!)
3. **CI / Push Safety Net**:
   If pushing to GitHub, run `gitleaks-action` + `node scripts/check-pii.mjs --all` in CI to catch any `--no-verify` bypasses. If a secret ever leaks to a remote, **rotate the credential immediately** before rewriting history (`git-filter-repo`) `[PROVEN]`.

## Sources
- Gitleaks Documentation & Pre-Commit Integration: https://github.com/gitleaks/gitleaks
- RFC 2606, *Reserved Top Level DNS Names* (`example.com`, `.test`): https://datatracker.ietf.org/doc/html/rfc2606
- Git Tools — Rewriting History & `git-filter-repo`: https://github.com/newren/git-filter-repo
