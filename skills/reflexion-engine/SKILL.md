---
name: reflexion-engine
description: Session Post-Mortem and Self-Improvement Engine (/debrief). Automatically use after resolving a difficult multi-turn bug, retry loop, or user correction, at the end of a significant coding session, or when asked to run a post-mortem, debrief, or audit rule bloat. Mines session transcripts and git history deterministically, routes verified lessons to tests, hooks, expertise-engine, or scoped rules without bloating AGENTS.md, and maintains an outcome-grounded provenance ledger.
metadata:
    category: self-improvement
    freshness: high
    last_verified: "2026-11-29"
license: MIT
---
# Reflexion Engine — Session Post-Mortem & Self-Improvement (`/debrief`)

Closes the feedback loop between daily Antigravity sessions and your tests, hooks, `expertise-engine` packages, and rules — while preventing *Catastrophic Remembering* and `AGENTS.md` context bloat.

## When to Auto-Activate (No Slash Command Needed)

Activate automatically whenever:
- A session just resolved a painful multi-turn failure, retry loop (≥3 attempts), or explicit user correction.
- Finishing a major milestone or coding session where durable repo or domain lessons emerged.
- Auditing `AGENTS.md` / `.agents/rules/` for bloat, contradictions, or stale rules (`/debrief-audit`).

## Core Operating Principles

1. **Deterministic Pre-Pass First (0 LLM Tokens)**: Run `debrief_cli.py mine` to extract a compact Anomaly Digest (<2,000 tokens) from `transcript.jsonl` (escalating to `transcript_full.jsonl` only for flagged `truncated_fields`) or `git log`/`git diff` fallback — never dump raw transcripts into an LLM.
2. **Trace Trigger Steps, Not Stack Traces**: Attribute every failure to the earliest wrong premise (Trigger Step → Resolution Step) and rank by wasted turns.
3. **Lowest-Context, Highest-Enforcement Routing**:
   1. **Regression Test / Eval Case** (0 always-on tokens)
   2. **Deterministic Hook** (`.agents/hooks.json` + git pre-commit / CI fallback for IDE users; 0 always-on tokens)
   3. **`expertise-engine` Learning** (`expertise_cli.py learn` + `update_skill`; 0 always-on tokens)
   4. **Scoped Rule** (`.agents/rules/<name>.md` flat dir, snake_case `trigger: glob`, quoted `*` globs)
   5. **Root Rule** (`AGENTS.md`, strictly <200 lines total, 0 configuration smells)
   6. **Discard** (one-off typos, transient flakes, unverified guesses)
4. **Human-in-the-Loop Diff Approval**: Never auto-mutate `AGENTS.md`, `.agents/rules/*.md`, or `.agents/hooks.json` silently. Present exact diffs and budget impact for approval first.
5. **Outcome-Grounded Provenance Ledger**: Record `failure_mode`, `hypothesis`, `outcome`, and `recurrence_count` in `.agents/debrief/provenance.json` (excluded from always-on context). Hold 1st-sighting low/medium lessons in `candidates.json` until seen ≥2 times.

## Helper CLI (`scripts/debrief_cli.py`)

Zero-dependency Python 3 CLI (on Windows or local IDE/CLI, use `python` if `python3` is unavailable and resolve from `~/.gemini/skills/` or `~/.gemini/config/skills/`):

```bash
# Stage 1: Mine transcript.jsonl (or git fallback) into a compact, secret-redacted Anomaly Digest
python3 ~/.gemini/skills/reflexion-engine/scripts/debrief_cli.py mine --repo .

# Run AGENTS.md 6-smell & .agents/rules/ syntax gate before promoting any rule
python3 ~/.gemini/skills/reflexion-engine/scripts/debrief_cli.py smell-check --repo .

# Record a candidate or promoted rule with outcome-grounded provenance (secret-audited)
python3 ~/.gemini/skills/reflexion-engine/scripts/debrief_cli.py ledger record --repo . \
  --id R-001 --target-primitive hook --target-file ".agents/hooks.json#protect-migrations" \
  --failure-mode "Edited existing migration" --hypothesis "PreToolUse veto prevents drift" \
  --outcome "Blocked test edit; CI passed" --severity high

# Audit provenance ledger for deleted-file drift, stale rules, and AGENTS.md bloat
python3 ~/.gemini/skills/reflexion-engine/scripts/debrief_cli.py ledger audit --repo .

# Archive a pruned rule cleanly to .agents/debrief/archive.md
python3 ~/.gemini/skills/reflexion-engine/scripts/debrief_cli.py ledger archive --repo . \
  --id R-001 --reason "Superseded by native framework check"
```

## Module Index (Load On Demand Only)

- **Map**: [INDEX.md](INDEX.md)
- **End-to-End Debrief & Audit Workflow**: [workflows/run-debrief.md](workflows/run-debrief.md)
- **Routing, Provenance & Anti-Bloat Reference**: [references/routing-and-provenance.md](references/routing-and-provenance.md)
- **HITL Proposal Template**: [templates/debrief-proposal.md](templates/debrief-proposal.md)
- **Learnings Log**: [LEARNINGS.md](LEARNINGS.md)

## When NOT to Use

Do NOT use after routine, smooth single-turn tasks with no errors, retries, or user corrections.
