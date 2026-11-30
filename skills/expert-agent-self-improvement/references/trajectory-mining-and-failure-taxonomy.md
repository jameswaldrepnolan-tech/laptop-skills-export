# Trajectory Mining & Failure Taxonomy

## 1. Two-Stage Mining Architecture (Deterministic Pre-Pass → LLM Attribution)

Never pass a raw session transcript directly into an LLM for post-mortem analysis — long transcripts blow context budgets, trigger "lost in the middle" attention decay, and cause the model to hallucinate lessons from surface symptoms (`[CONSENSUS]`).

Instead, split mining into two stages:

1. **Stage 1 — Pure Python Deterministic Extractor (0 LLM tokens)**:
   - Stream `transcript.jsonl` line by line (compact view). Only open `transcript_full.jsonl` at the exact line indices where `truncated_fields` is present AND the step is flagged as an anomaly.
   - Cross-reference `git log` / `git diff` (reverts, fixup commits, high-churn files edited ≥3 times) and non-zero command exit codes.
   - Emit a compact **Anomaly Digest** (<2,000 tokens) containing only flagged spans, tool errors, retry clusters, and touched files.
2. **Stage 2 — Structured Root-Cause Attribution (LLM Critic)**:
   - Inspects the Anomaly Digest (not the full log) and traces each cluster back to its **error-trigger step** (TrajDebug methodology, `arXiv:2608.06346`, `[PROVEN]`).

## 2. Diagnostic Failure Taxonomy for Coding Agents

Adapted from **TrajAD** (`arXiv:2602.06443`), **TrajDebug** (`arXiv:2608.06346`), **Early Diagnosis of Wasted Computation** (`arXiv:2606.01365`), and **Longitudinal Silent Failures** (`arXiv:2606.14589`) (`[PROVEN]`/`[CONSENSUS]`):

| Category | Deterministic Signal in Transcript / Git | Typical Root Cause | Default Remediation |
| :--- | :--- | :--- | :--- |
| **1. Execution / Tool Failure** | Non-zero exit code, missing binary, invalid CLI flag, schema rejection | Stale CLI knowledge, missing env setup, wrong path | `expertise-engine` learning or `env-setup` / scoped rule |
| **2. Thrash / Retry Loop** | Same file edited ≥3× consecutively OR same command fails ≥3× with normalized error hash | Guessing without reading source/docs; missing hypothesis reset | Workflow/debugging rule or `PostToolUse` thrash-warning hook |
| **3. Silent Failure** | Exit 0 with empty/corrupt output; test assertions weakened/deleted (`.skip`, looser matcher) | Unchecked assumptions; reward-hacking tests to pass | `PreToolUse`/git diff guard hook + regression test |
| **4. Context / Evidence Failure** | Claimed "fixed/verified" with 0 test/lint tool calls after final edit; edited wrong file/symbol | Skipped verification loop; ungrounded file discovery | Verification rule in `AGENTS.md` or `Stop` hook check |
| **5. Scope / Instruction Violation** | Touched protected paths (`migrations/`, lockfiles, `legacy/`) or violated explicit constraint | Advisory rule forgotten under long context | Promote from prose Rule → deterministic `PreToolUse` Hook |
| **6. Orchestration / Drift Loop** | Subagent ping-pong, duplicate work, or unbounded exploration turns without edits | Missing stopping rule or poorly scoped subagent prompt | Skill workflow update (`SKILL.md` / `workflows/`) |

## 3. Error Lifecycle Attribution (Trigger Step vs. Cascade)

A common mistake in naive post-mortem tools is logging the *last* error message (the symptom) instead of the *trigger step* (`[PROVEN]`, TrajDebug `arXiv:2608.06346`):

- **Trigger Step**: The earliest turn where the agent introduced a false premise (e.g., assumed `~/.gemini/config/skills` existed without checking, or skipped reading `package.json`).
- **Propagation Span**: Subsequent turns that failed *because* of the trigger step (e.g., 4 retries with different flags).
- **Resolution Step**: The tool call that actually broke the loop and proved the fix.

**Rule**: Extract the lesson from `(Trigger Step → Resolution Step)`, and compute **Wasted Turns = Resolution Index − Trigger Index** to prioritize high-ROI fixes first.

## 4. High-Signal Deterministic Heuristics for `debrief_cli.py`

- **Normalized Error Signature**: Strip line numbers, timestamps, temp paths, and UUIDs from `stderr` before hashing so repeated failures cluster reliably.
- **File Churn Score**: Count edits per file per session (`write_to_file` / `replace_file_content` / `multi_replace_file_content`). Any file edited ≥4 times with interleaved test failures is a prime post-mortem target.
- **Weakened-Test Detector**: Scan `git diff` on test files (`*test*`, `*spec*`) for removed `assert`/`expect` lines, added `.skip`/`xit`/`@pytest.mark.skip`, or broadened `except Exception:` blocks.
- **User-Correction Detector**: Flag user messages following an agent turn that contain negation/correction cues (*"no, that's wrong"*, *"don't"*, *"actually"*, *"why did you"*, *"revert"*). User corrections are the highest-precision signal for missing repo rules (`[PRACTITIONER]`).
- **Missing-Transcript Graceful Fallback**: In some Antigravity environments or fresh sessions, `transcript.jsonl` may not yet be flushed to disk. Always support fallback mining from `git log -n 20 -p`, `git diff`, and user-supplied error logs.

## 5. Sources

- Shinn et al. (NeurIPS 2023), *Reflexion: Language Agents with Verbal Reinforcement Learning* (`arXiv:2303.11366`) — https://arxiv.org/abs/2303.11366
- *TrajAD: Trajectory Anomaly Detection for Trustworthy LLM Agents* (Feb 2026) — https://arxiv.org/html/2602.06443v1
- *Early Diagnosis of Wasted Computation in Multi-Agent LLM Systems* (May 2026) — https://arxiv.org/html/2606.01365v1
- *A Longitudinal Taxonomy of Silent Failures in a Production LLM* (June 2026) — https://arxiv.org/html/2606.14589v1
- *TrajDebug: Tracing Error Lifecycle to Identify Critical Failures* (Aug 2026) — https://arxiv.org/html/2608.06346v1
- ZeroLabs (Nov 2026), *Mining Coding-Agent Traces into Deterministic AGENTS.md Rules* — https://labs.zeroshot.studio/agents/mining-agent-traces-into-agents-md-rules
