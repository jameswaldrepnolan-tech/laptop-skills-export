# Reflexion Engine — Verified Learnings

## Verified Learnings

### 2026-11-29 — `[VERIFIED]` Graceful fallback when transcript.jsonl is absent
- **Pattern / Failure Mode**: In fresh Cloud VM sessions, `.system_generated/logs/transcript.jsonl` may not yet be flushed to disk.
- **Rule / Correction**: `debrief_cli.py mine` automatically falls back to `git log -n 20 -p` and `git diff` instead of aborting.
- **Evidence**: Verified directly on this Antigravity Cloud VM.

### 2026-11-29 — `[VERIFIED]` Outcome + recurrence_count required in provenance ledger
- **Pattern / Failure Mode**: Narrative-only comments without verified outcomes increase prompt bloat (+70% in `arXiv:2608.11095`), and dropping `recurrence_count` loses 37% of bloat reduction.
- **Rule / Correction**: `debrief_cli.py ledger record` requires `--failure-mode`, `--hypothesis`, and `--outcome`, and tracks `recurrence_count` in `.agents/debrief/provenance.json` outside always-on context.
- **Evidence**: Empirically proven in `arXiv:2608.11095`.

## Active Hypotheses

*(None yet.)*
