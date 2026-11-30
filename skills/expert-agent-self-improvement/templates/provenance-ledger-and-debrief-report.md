# Templates: Provenance Ledger & `/debrief` Proposal Report

## 1. Outcome-Grounded Provenance Ledger (`.agents/debrief/provenance.json`)

Keep this file outside always-on prompt context (never inline verbose provenance inside `AGENTS.md`).

```json
{
  "schema_version": 1,
  "rules": [
    {
      "rule_id": "R-001",
      "status": "promoted",
      "target_primitive": "hook",
      "target_file": ".agents/hooks.json#protect-migrations",
      "fallback": ".git/hooks/pre-commit",
      "failure_mode": "Agent edited already-applied SQL migration instead of creating a new migration file.",
      "hypothesis": "Blocking write_to_file/replace_file_content on existing db/migrations/*.sql prevents destructive schema drift.",
      "outcome": "Verified: blocked 2 accidental edits across 4 subsequent sessions; 0 false positives.",
      "recurrence_count": 3,
      "referenced_paths": ["db/migrations/"],
      "added_date": "2026-11-28",
      "last_validated": "2026-11-28"
    }
  ],
  "candidates": [
    {
      "candidate_id": "C-004",
      "failure_mode": "Used pnpm test instead of pnpm test:unit causing slow e2e startup.",
      "recurrence_count": 1,
      "first_seen": "2026-11-28",
      "promote_at": 2
    }
  ]
}
```

## 2. Human-in-the-Loop `/debrief` Approval Proposal

```markdown
# Session Debrief Proposal

**Mined Sources:** `transcript.jsonl` (48 turns, 2 truncated lines expanded from `transcript_full.jsonl`) + `git diff` (6 files)
**Budget Check:** `AGENTS.md` is currently **118 / 200 lines** (PASS — 0 smells detected)

## Proposed Promotions (Reply `approve all`, `approve 1,2`, or `demote <id>`)

| ID | Trigger Step (Wasted Turns) | Target Primitive | Budget Impact | Proposed Action |
| :---: | :--- | :--- | :--- | :--- |
| **1** | Hardcoded `~/.gemini/config/skills` path (4 turns) | `expertise-engine` (`LEARNINGS.md`) | 0 always-on lines | Run `expertise_cli.py learn` + `update_skill` |
| **2** | Edited `migrations/001_init.sql` directly (6 turns) | Hook (`.agents/hooks.json`) + pre-commit fallback | 0 always-on lines | Add `protect-migrations` `PreToolUse` hook |
| **3** | One-off typo in `pytest -k` flag (1 turn) | **Discard** | 0 | Do not store |

### Exact Diff Previews
*(Include exact unified diff or exact CLI command for each item 1..N before applying.)*
```
