# Local-First Personal CRM & Zero-Drift Dashboard Architecture — Knowledge Index

**Last Verified**: 2026-11-28 | **Freshness Sensitivity**: medium

Use this map to load **only** the 1–3 files relevant to the current task. Never read the entire knowledge base at once.

## Reference Modules (`references/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [references/single-source-of-truth-data-architecture.md](references/single-source-of-truth-data-architecture.md) | JSON+Zod vs SQLite choice, Windows-safe atomic writes, schema versioning/migrations, and Canonical Store -> Generated Markdown view sync | `SSOT`, `JSON vs SQLite`, `atomic write`, `EPERM`, `Zod`, `schemaVersion`, `migrations`, `CORE_MEMORY.md`, `markdown drift`, `derived views` |
| [references/automated-validators-and-alert-engines.md](references/automated-validators-and-alert-engines.md) | Pure functional core validators, word/char/regex style guards (em-dash), deadline dependency graphs, 7-day urgency windows, blocker surfacing, shared financial math | `validator`, `word count`, `em-dash`, `deadline`, `7-day window`, `dependency graph`, `bounced email`, `blocker`, `financial calculator`, `unit tests`, `timezone` |
| [references/non-coder-dashboard-ux-patterns.md](references/non-coder-dashboard-ux-patterns.md) | Calm 2-layer progressive disclosure UI, "Today's Top 3 Actions", status pills, archive toggle, side-by-side comparison cards, copy-to-clipboard badges, 1-click local startup | `dashboard UX`, `non-coder`, `progressive disclosure`, `Top 3 Actions`, `archive toggle`, `comparison cards`, `copy button`, `localhost`, `startup script`, `zero jargon` |
| [references/git-hygiene-and-pii-isolation.md](references/git-hygiene-and-pii-isolation.md) | Safe unversioned workspace rebuild (`main` v1 baseline + `rebuild/v2`), `data/private/` vs `data/example/`, pre-migration backups, gitleaks + PII pre-commit/CI guards | `git init`, `rebuild/v2`, `PII`, `gitignore`, `data/private`, `data/example`, `backup`, `gitleaks`, `pre-commit`, `secret scan`, `unversioned workspace` |

## Workflows & Checklists (`workflows/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [workflows/local-crm-architecture-and-qa.md](workflows/local-crm-architecture-and-qa.md) | 5-phase build/refactor workflow (backup -> schema/validator -> sync -> UI -> audit) + 10-point pre-ship QA checklist | `build workflow`, `refactor plan`, `migration checklist`, `pre-ship QA`, `architecture spec` |

## Templates (`templates/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [templates/ssot-schema-and-validator-patterns.md](templates/ssot-schema-and-validator-patterns.md) | Copy-ready repo layout, Zod discriminated-union schema, Windows-safe atomic writer, pure validator/alert snippet, and Markdown view generator | `template`, `directory layout`, `Zod schema`, `atomic save code`, `CORE_MEMORY generator`, `boilerplate` |

## Annotated Examples (`examples/`)

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [examples/markdown-drift-to-ssot-refactor.md](examples/markdown-drift-to-ssot-refactor.md) | Annotated end-to-end refactor of a 15-file drifted Markdown tracker into a zero-drift SSOT local dashboard + auto-synced memory file | `refactor example`, `15 markdown files`, `duplication`, `drift`, `case study`, `before and after` |

## Learnings & Quality Control

| File | Scope | Load When / Keywords |
| :--- | :--- | :--- |
| [LEARNINGS.md](LEARNINGS.md) | Verified technical gotchas (Windows file locking, UTC date bugs, silent corruption traps, PII leaks) | Before finalizing an architecture spec, migration, or code review |
| [evals/evals.json](evals/evals.json) | 3 realistic offline A/B test tasks and objective grading assertions | When validating or benchmarking this expertise package |
