# Workflow: Design, Build & Audit a `/debrief` Self-Improvement Engine

Use this workflow when building a Session Post-Mortem & Self-Improvement Engine for Antigravity, or when running/auditing one on a real repository.

## Phase 1: Architecture & Build Sequence

1. **Scaffold the Skill + Helper CLI**
   - Create `reflexion-engine` (or `debrief-engine`) with `SKILL.md` (<250 lines), `INDEX.md`, `scripts/debrief_cli.py` (Python 3 stdlib only), and slash-command wrappers (`/debrief`, `/debrief-audit`).
   - Implement portable skills-root auto-detection (`ENGINE_DIR.parent` fallback) and graceful transcript fallback (`transcript.jsonl` → `git log`/`git diff` when transcript is absent).
2. **Build Deterministic Stage-1 Mining (`debrief_cli.py mine`)**
   - Stream `transcript.jsonl`; escalate to `transcript_full.jsonl` only for flagged lines with `truncated_fields`.
   - Detect normalized error clusters, ≥3× retry loops, ≥4× file churn, weakened test diffs, unverified completion claims, and user-correction turns.
   - Output a compact Anomaly Digest (<2,000 tokens) after running secret redaction.
3. **Implement Primitive Routing & Smell Gate (`debrief_cli.py smell-check`)**
   - Route lessons in strict priority order: **Regression Test → Hook (+ git/CI fallback) → `expertise-engine` (`expertise_cli.py learn`) → Scoped `.agents/rules/*.md` → Root `AGENTS.md` → Discard**.
   - Block all 6 `AGENTS.md` smells (Lint Leakage, >200-line Context Bloat, Skill Leakage, Conflicting Instructions, Init Fossilization, Blind References) and enforce snake_case `trigger:` + quoted `*` globs in `.agents/rules/*.md`.
4. **Wire Outcome-Grounded Provenance Ledger (`.agents/debrief/provenance.json`)**
   - Record `rule_id`, `failure_mode`, `hypothesis`, `outcome`, `recurrence_count`, `target_file`, `added_date`, and `last_validated` in a sidecar file excluded from always-on context.
   - Enforce the recurrence/severity gate: 1-off low-severity friction stays in `candidates.json` (`recurrence_count: 1`) until seen ≥2 times.
5. **Wire Human-in-the-Loop Approval (`/debrief`) & Pruning (`/debrief-audit`)**
   - Always present exact diffs + budget impact before mutating any config file.
   - Support `/debrief-audit` to detect code-reference drift via `git log` and archive obsolete rules to `.agents/debrief/archive.md`.

## Phase 2: Pre-Delivery Quality Checklist

Before delivering or approving any self-improvement engine design or `/debrief` run, verify every item:

- [ ] **Two-stage mining**: Deterministic Python CLI extracts a compact Anomaly Digest before any LLM reflection (no raw transcript dumps).
- [ ] **Error lifecycle**: Lessons target the *trigger step*, not the downstream stack-trace symptom.
- [ ] **Anti-bloat gate**: `AGENTS.md` stays <200 lines (warn at 150); zero Lint Leakage, Skill Leakage, Blind References, or contradictory rules introduced.
- [ ] **Outcome-grounded provenance**: Sidecar ledger stores `failure_mode`, `hypothesis`, `outcome`, AND `recurrence_count` (never narrative-only comments without outcomes).
- [ ] **Antigravity hook realism**: `.agents/hooks.json` uses valid top-level named hook schema (`PreToolUse`/`PostToolUse` with `matcher` + `hooks`, `type: "command"`) AND pairs critical guardrails with a git pre-commit / CI fallback due to the IDE vs. CLI hooks execution gap.
- [ ] **Antigravity rule syntax**: Any generated `.agents/rules/*.md` file is flat in `.agents/rules/`, uses snake_case `trigger:`, and quotes globs starting with `*`.
- [ ] **Human-in-the-loop & security**: Exact diffs shown for approval; secret scanner runs before any write; transcript tool outputs treated strictly as untrusted data.
- [ ] **`expertise-engine` sync**: Domain learnings use `expertise_cli.py learn` + `update_skill` instead of bloating repo `AGENTS.md`.
