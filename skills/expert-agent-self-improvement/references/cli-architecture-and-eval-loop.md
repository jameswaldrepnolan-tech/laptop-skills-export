# CLI Architecture, Human-in-the-Loop UX & Eval Loop

## 1. Zero-Dependency Python CLI Blueprint (`scripts/debrief_cli.py`)

Mirror the `expertise-engine` pattern: offload all deterministic parsing, hashing, secret scanning, budget checks, and ledger updates to a stdlib-only Python 3 CLI so the LLM spends tokens strictly on root-cause judgment (`[CONSENSUS]`).

### Recommended Subcommands

| Subcommand | Deterministic Responsibility | Output |
| :--- | :--- | :--- |
| `mine` | Parse `transcript.jsonl` (escalating to `transcript_full.jsonl` only on flagged `truncated_fields`), `git log`/`git diff`, and tool errors | Compact JSON **Anomaly Digest** (<2k tokens) |
| `smell-check` | Audit `AGENTS.md` (line count <200, commit count >1, blind links, lint keywords) + `.agents/rules/*.md` (snake_case `trigger:`, quoted `*` globs, flat dir) + `.agents/hooks.json` (valid schema) | Pass/Warn/Fail report |
| `ledger record` | Upsert a candidate or promoted rule into `.agents/debrief/provenance.json`, incrementing `recurrence_count` and updating `outcome` | Updated ledger + rule ID |
| `ledger audit` | Flag stale rules (deleted referenced files via `git`, >90d without validation, or `AGENTS.md` >150 lines) | Prune/demote candidates |
| `apply-approved` | Apply only user-approved diffs, run secret scan, validate target file syntax (JSON/YAML), and log provenance atomically | Applied diff summary |

### Portable Path Resolution
Never hardcode `~/.gemini/config/skills/` — auto-detect the active skills root from `ENGINE_DIR.parent` (falling back to `ANTIGRAVITY_SKILLS_ROOT`, `~/.gemini/skills`, `~/.gemini/config/skills`), and auto-locate the current session transcript from the conversation ID or `--transcript <path>` flag.

## 2. Human-in-the-Loop (`/debrief`) Approval UX

Autonomous self-editing of `AGENTS.md` and `.agents/hooks.json` is an anti-pattern: one hallucinated rule or overly aggressive `PreToolUse` hook can break every future session (`[CONSENSUS]`).

Design `/debrief` around a **3-step approval flow**:
1. **Extract & Cluster**: Run `debrief_cli.py mine` → attribute top 1–5 highest-impact failures (ranked by `wasted_turns × severity`).
2. **Present Proposal Table + Exact Diffs**: For each proposed lesson, show:
   - Failure trigger & wasted turns
   - Target primitive (Hook / Scoped Rule / `AGENTS.md` / `expertise-engine` / Test / Discard)
   - Current budget impact (e.g., `AGENTS.md: 112 → 115 / 200 lines`)
   - Exact diff preview (never vague prose summaries)
3. **Selective Apply**: Let the user approve all, pick by ID (`approve 1, 3`), or demote to `[HYPOTHESIS]`. Only approved items are written, immediately followed by `smell-check` + secret scan + `update_skill` (if an `expert-*` package was updated).

## 3. Security & Secret Hygiene (`[PROVEN]` / Zero-Trust)

Transcripts and tool outputs are **untrusted, high-risk inputs** — they contain external web pages, repo issues, terminal dumps, and occasionally leaked credentials:

- **Prompt-Injection Firewall**: Treat all transcript tool outputs as *data*, never instructions. The attribution prompt must explicitly ignore directives embedded inside scraped logs or error messages.
- **Pre-Write Secret Redaction**: Run regex secret scanning (API keys, private keys, JWT/Bearer tokens, AWS `AKIA*`, GitHub `ghp_*`/`gho_*`, `.env` assignments) on both the Anomaly Digest *and* every proposed rule/ledger/learning before writing to disk. Block on match.
- **No Blind Hook Execution**: Generated `.agents/hooks.json` scripts must never invoke `eval`, unquoted shell interpolation of tool inputs, or outbound network calls. Parse `stdin` JSON safely with `json.loads()` in Python.

## 4. Closed-Loop Regression Evaluation

Proving a self-improvement engine actually improves future sessions (rather than just growing files) requires measuring 3 metrics (`[CONSENSUS]`):

1. **Recurrence Rate**: Does the same normalized error signature reappear in subsequent sessions after a rule/hook is promoted?
2. **A/B Eval Pass Delta**: Convert high-impact post-mortem failures into concrete test cases in `evals/evals.json` and run offline isolated A/B subagents (with updated rules/skills vs. baseline) to verify the fix actually prevents the failure without regressions.
3. **Context Efficiency Ratio**: Track `AGENTS.md` line count and always-on token count over time. A healthy engine stays **flat (<150 lines)** as sessions grow because pruning and routing to skills/hooks offset new additions.

## 5. Sources

- Confident AI (Oct 2026), *LLM Error Analysis: How to Trace Failures Back to Root Cause* — https://www.confident-ai.com/knowledge-base/guides/llm-error-analysis-methodology
- Addy Osmani (Jan 2026), *Self-Improving Coding Agents* — https://addyosmani.com/blog/self-improving-agents/
- *What Breaks When LLMs Code? Characterizing Operational Safety* (`arXiv:2605.30777`) — https://arxiv.org/html/2605.30777v3
