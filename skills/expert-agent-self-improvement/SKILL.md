---
name: expert-agent-self-improvement
description: Expert guidance for designing, building, and auditing coding-agent session post-mortem and self-improvement engines (/debrief, reflexion loops) for Google Antigravity. Use when building transcript miners, failure taxonomies, rule/hook/skill promotion routers, anti-bloat provenance ledgers, or preventing Catastrophic Remembering in AGENTS.md, .agents/rules, .agents/hooks.json, and expertise-engine.
metadata:
    freshness: high
    last_verified: "2026-11-28"
    parent_skill: expertise-engine
    subject: agent-self-improvement
    category: agent-engineering
license: MIT
---
# Agent Session Post-Mortem & Self-Improvement Systems — Expert Package

## How to Use This Knowledge Base (Selective Loading)

1. Read [INDEX.md](INDEX.md) first and load **only** the 1–3 modules required for the active design, build, or audit task.
2. Apply principles directly to the architecture, CLI, hook, rule, or `/debrief` workflow — do not dump theory.
3. Do not re-search settled empirical findings unless checking for a newer Antigravity IDE/CLI hooks release.
4. Before finishing any self-improvement engine build or audit, run the quality checklist in [workflows/design-and-run-debrief.md](workflows/design-and-run-debrief.md).

## Core Operating Principles

1. **Deterministic Pre-Pass Before LLM Reflection**: Mine `transcript.jsonl`, `git diff`/`git log`, and tool exit codes with a zero-dependency Python CLI first to isolate retry loops, churn, and error triggers — never feed a raw multi-megabyte transcript into an LLM.
2. **Trace Error Lifecycle, Not Just Last Stack Trace**: Attribute failures to the *trigger step* (first wrong assumption, stale context, hallucinated flag) rather than the downstream cascading symptom.
3. **Human-in-the-Loop Promotion Gate**: Propose surgical diffs and require explicit user approval before mutating `AGENTS.md`, `.agents/rules/*.md`, or `.agents/hooks.json`. Auto-writing unvetted reflections causes rule bloat and contradictory instructions.
4. **Route to the Lowest-Context, Highest-Enforcement Primitive**: Prefer a deterministic hook or regression test over always-on prose; prefer an on-demand skill or `expertise-engine` learning over root `AGENTS.md`.
5. **Prevent Catastrophic Remembering with Outcome-Grounded Provenance**: Every promoted rule must record *why* it was added, its *outcome*, and its *recurrence count* in a separate sidecar ledger (invisible to always-on context) so future audits can prune it in $O(1)$ instead of $O(2^{|D|})$.
6. **Enforce Anti-Smell Hygiene on Every Promotion**: Never promote Lint Leakage, Skill Leakage, Blind References, or >200-line Context Bloat into `AGENTS.md`.

## Critical Decision Rules

| Observed Failure Pattern | Default Target Primitive | Escape Hatch / Exception |
| :--- | :--- | :--- |
| Hard safety, secret, or lint/format boundary that must hold 100% | **Hook** (`.agents/hooks.json` `PreToolUse`/`PostToolUse`) + git/CI fallback | If running in Antigravity IDE (where hooks may not fire), pair with git pre-commit hook or CI check |
| Standing repo-wide invariant (<15 lines, applies to almost every task) | **Root Rule** (`AGENTS.md`, keep <200 lines total) | If it only applies to specific file paths, use a glob-scoped `.agents/rules/*.md` |
| File-type or subsystem convention (e.g., `src/db/**`, `*.test.ts`) | **Scoped Rule** (`.agents/rules/<name>.md` with `trigger: glob`) | Quote globs starting with `*` (`globs: "*.ts"`) and keep flat in `.agents/rules/` |
| Reusable domain knowledge, tool gotcha, or cross-repo pattern | **`expertise-engine` Learning** (`expertise_cli.py learn`) | Log as `--status HYPOTHESIS` on first sighting; promote to `VERIFIED` on confirmed fix |
| Concrete code bug, edge case, or weakened-assertion regression | **Regression Test / Eval Case** (repo test suite or `evals/evals.json`) | Never put bug-specific prose in `AGENTS.md` if a unit test can lock it down |
| One-off typo, transient network flake, or unverified guess | **Discard** (do not store) | Log in session summary only; never pollute durable memory |

## High-Impact Gotchas

- **Antigravity IDE vs. CLI Hooks Gap**: On public Antigravity IDE / 2.0 desktop builds (e.g., IDE 1.107 / v2.1.1), `PreToolUse`/`PostToolUse`/`Stop` hooks may **silently not fire** even with valid `.agents/hooks.json` — they execute reliably in `agy` CLI. Always verify hook firing or pair critical guardrails with a git pre-commit / CI fallback.
- **Narrative-Only Provenance Backfires**: Recording *why* an instruction was tried *without* its verified outcome makes prompt bloat **worse** (+70% excess size in `arXiv:2608.11095` ablations). Always store `outcome` + `recurrence_count` in the provenance ledger.
- **Transcript Truncation Trap**: `transcript.jsonl` truncates large tool payloads (`truncated_fields`); parse `transcript.jsonl` first and read only the matching line numbers from `transcript_full.jsonl` on demand.
- **Silent Rule Discard**: `.agents/rules/*.md` requires snake_case `trigger:` (`always_on`, `model_decision`, `glob`, `manual`), quoted `*` globs, and flat placement under `.agents/rules/`.
- **Secret Leakage into Memory**: Transcripts and error logs often contain tokens, URLs, or `.env` values. Always run a deterministic secret scanner before writing any rule, ledger, or `LEARNINGS.md` entry.

## Quick Module Router

- **Full Knowledge Map**: [INDEX.md](INDEX.md)
- **Learnings & Gotchas Log**: [LEARNINGS.md](LEARNINGS.md)
- **Build & Debrief Workflow + Checklist**: [workflows/design-and-run-debrief.md](workflows/design-and-run-debrief.md)