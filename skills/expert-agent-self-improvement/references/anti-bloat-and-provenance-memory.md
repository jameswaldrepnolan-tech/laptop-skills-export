# Anti-Bloat & Provenance-Backed Memory

## 1. The Core Threat: Catastrophic Remembering (`[PROVEN]`)

In *Why Does CLAUDE.md Keep Growing? Catastrophic Remembering in Agentic Coding* (Chakrabarti, Aug 2026, `arXiv:2608.11095`), analysis of **247,694 instruction lifetimes across 1,867 GitHub repositories** proved why naive self-improvement loops degrade over time:

- **Unbounded Ratchet**: Agent config files more than triple over their lifetime (**+226%** instruction count, **+4.9 net instructions/commit**; median 39 instructions, 90th percentile 131).
- **The Mechanism**: Appending a rule is $O(1)$, but once the *reason* a rule was added is forgotten, proving it is safe to delete without regression costs $O(2^{|D|})$. Consequently, **deletion hazard falls with instruction age** (`-0.032/commit`) and drops even faster across multiple authors (`beta = -0.021`).
- **Bulldozing Doesn't Fix It**: 76.8% of instruction deletions happen in wholesale rewrites — and files regrow back to **91.5%** of their pre-rewrite size within **10 commits**.
- **The Proven Fix — Outcome-Grounded Provenance**:
  - Store **why** each rule exists, **what happened** when it was applied, and its **recurrence count** in metadata **excluded from the model's always-on prompt** (e.g., a sidecar `.agents/debrief/provenance.json` ledger, NOT verbose prose inside `AGENTS.md`).
  - In controlled maintenance benchmarks, outcome-grounded provenance cut excess prompt bloat by **99.3%** (`+211.3%` → `+1.4%`) and improved real-world instruction-following by up to **23.1%**.
  - **Critical Ablation Trap**: Recording narrative attempts *without* outcomes performed **worst** (`+70.0%` bloat), and omitting `recurrence_count` alone lost **37%** of the bloat reduction.

## 2. The Six `AGENTS.md` Configuration Smells (`[PROVEN]`)

In *Configuration Smells in AGENTS.md Files* (dos Santos et al., June 2026, `arXiv:2606.15828`), **91 of 100** top open-source repositories had at least one of six smells. Your `/debrief` engine MUST run a pre-promotion smell gate to block introducing any of them:

| Smell | Prevalence | Deterministic / Automated Gate | Corrective Action |
| :--- | :---: | :--- | :--- |
| **1. Lint Leakage** | 62% | Reject style/formatting/naming/import-order prose | Route to linter/formatter (`ruff`, `biome`, `eslint`) or `PostToolUse` hook |
| **2. Context Bloat** | 42% | Hard warning at **150 lines**, hard gate at **200 lines** in `AGENTS.md` | Prune stale rules using provenance ledger or move to scoped `.agents/rules/` |
| **3. Skill Leakage** | 35% | Reject multi-step workflows (testing, scaffolding, PR/release steps) in `AGENTS.md` | Extract into an on-demand `SKILL.md` or `expertise-engine` package |
| **4. Conflicting Instructions** | 28% (16% conf.) | Check proposed rule against existing `AGENTS.md` + `.agents/rules/*.md` for path/tool contradictions | Replace or merge the older rule; never append a contradicting rule |
| **5. Init Fossilization** | 24% | Flag `AGENTS.md` with 1 commit while repo has >50 subsequent commits | Schedule a targeted `/debrief-audit` against recent git history |
| **6. Blind References** | 16% | Reject bare links (`See docs/x.md`) with no "why/when to read" description | Require a 1-line trigger pitch explaining *when* the agent should load the file |

*Co-occurrence insight*: `Conflicting Instructions + Skill Leakage → Context Bloat` with **83% confidence (1.81× lift)**. Blocking Skill Leakage and contradictions prevents Context Bloat at the source.

## 3. Promotion, Pruning & Demotion Lifecycle Gates

A self-improvement engine must delete and demote as rigorously as it promotes:

### Promotion Gate (Before Adding Any Rule/Hook)
1. **Verified Root Cause**: The failure was reproduced and the fix was verified in-session (unverified ideas go to `LEARNINGS.md` as `[HYPOTHESIS]`, never to `AGENTS.md`).
2. **Recurrence or Severity Threshold**:
   - Low/medium friction seen **once** → log in `.agents/debrief/candidates.json` (`recurrence_count: 1`). Do NOT add to `AGENTS.md` yet.
   - Seen **≥2 times** across sessions OR **high-severity** (data loss, secret leak, silent test weakening, broken prod deploy) → eligible for promotion.
3. **Smell & Budget Check**: Must pass all 6 smell checks and keep `AGENTS.md` <200 lines (if at budget, require a **1-in, 1-out** prune/merge).
4. **Provenance Record Required**: Every promoted rule gets an ID (`R-014`) linked in `.agents/debrief/provenance.json` with `failure_mode`, `hypothesis`, `outcome`, `recurrence_count`, `target_file`, `added_date`, and `last_validated`.

### Pruning & Demotion Gate (`/debrief-audit`)
- **Code-Reference Drift**: CLI checks `git log` — if files/symbols referenced by a rule were deleted or renamed, flag for immediate archive/update.
- **Model-Obsolescence Pruning**: Periodically (e.g., after major model upgrades or every 90 days), archive rules whose `recurrence_count` never increased and whose failure mode is now handled natively by the model (recall Anthropic removed >80% of Claude Code's system prompt on newer models without regression, `[PRACTITIONER]`).
- **Archive, Don't Destroy**: Move pruned rules to `.agents/debrief/archive.md` with their provenance record so maintainers can verify if a regression ever reappears.

## 4. Sources

- Chakrabarti (Aug 2026), *Why Does CLAUDE.md Keep Growing? Catastrophic Remembering in Agentic Coding* (`arXiv:2608.11095`) — https://arxiv.org/abs/2608.11095
- dos Santos et al. (June 2026), *Configuration Smells in AGENTS.md Files* (`arXiv:2606.15828`) — https://arxiv.org/html/2606.15828v3
- Addy Osmani (Aug 2026), *Audit Your Agent Files* — https://addyosmani.com/blog/audit-your-agent-files/
- *Self-Improving AI Coding Agents Through Accumulated Behavioral Rules* (July 2026, `arXiv:2607.13091`) — https://arxiv.org/html/2607.13091v1
