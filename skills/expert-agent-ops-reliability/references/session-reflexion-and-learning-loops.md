# Reference: Session Reflexion & Anti-Bloat Learning Loops (`reflexion-engine`)

## 1. Verbal Reinforcement Learning Without Context Bloat `[PROVEN]`

The Reflexion paradigm (Shinn et al.) improves agents without weight updates by converting external evaluator failures (tool errors, compiler failures, user corrections) into concise episodic lessons. However, naive self-improvement loops fail in production due to **rule bloat**:
- Appending every one-off hiccup to `GEMINI.md` or always-on rules quickly degrades instruction adherence ("lost-in-the-middle"), introduces contradictions, and burns Antigravity's 20,000-token rules budget.
- Solutions require three mechanisms: **Signal Filtering**, **Scope-Based Routing**, and **Deduplicated Promotion**.

## 2. High-Signal Friction Detectors (What to Capture) `[PRACTITIONER]`

Capture ONLY concrete, evidence-backed failure/correction signals — ignore routine passing calls to keep hook overhead near zero (`<30ms`):

1. **Tool Error -> Recovery Chains**: A `PostToolUse` event fails (`error` non-empty), followed later in the same session by a successful call on the same tool/workspace. The pair `(failed_attempt, working_fix)` is high-signal evidence.
2. **Retry Loops**: `>=2` consecutive failures on the same tool or command family.
3. **Explicit User Corrections**: `lastUserInput` contains clear corrective cues (`"don't do"`, `"stop doing"`, `"no, I meant"`, `"wrong"`, `"actually,"`, `"never use"`, `"instead of"`), stored with secret redaction.
4. **Verification / Config Catches**: Failures flagged by `proof-engine` or `skill-studio`.

## 3. Scope-Based Routing Matrix (Where Each Lesson Goes) `[CONSENSUS]`

Never dump everything into one file. Route every distilled lesson to the narrowest scope that solves it:

| Lesson Scope | Examples | Destination | Auto-Apply Policy |
| :--- | :--- | :--- | :--- |
| **Domain / Methodology** | API quirk, cold-calling objection handling, scholarship rule, hook schema trap | `~/.gemini/config/skills/expert-<slug>/LEARNINGS.md` (via `expertise_cli.py learn`) | Auto-append if verified + secret-free + non-duplicate (`Jaccard < 0.75`) |
| **Single-Repo Quirk** | Build needs `NODE_OPTIONS`, tests require `python -m pytest`, port conflict | Repo Cortex (`~/.gemini/antigravity/agent-ops/repos/<id>/cortex.json` gotchas) | Auto-append if verified + secret-free + non-duplicate |
| **Cross-Project Behavior / Preference** | Formatting rule, tool guardrail, recurring multi-repo mistake | `~/.gemini/antigravity/agent-ops/reflexion/proposals.md` (staged) | **Twice-Corrected Rule**: promote to global rule/hook ONLY after `>=2` independent session sightings OR explicit user request |
| **Transient / External Outage** | Network timeout, one-off typo, rate limit | Discard (do not persist) | Never promote |

## 4. Deduplication & Pruning Mechanics `[PROVEN]`

Before inserting any candidate into `queue.json`, `LEARNINGS.md`, or `cortex.json`:
1. **Normalize & Tokenize**: Lowercase, strip punctuation, remove stopwords, extract alphanumeric token set `T`.
2. **Jaccard Similarity Check**: `sim = |A & B| / |A | B|`. If `sim >= 0.75` against any existing entry in the target destination:
   - Do **not** create a duplicate row.
   - Instead, increment `occurrences += 1` and update `last_seen` on the existing entry!
   - When a staged cross-project proposal hits `occurrences >= 2`, mark it `status = "ready_for_promotion"`.
3. **Secret Redaction Gate**: Run regex secret scanner before writing ANY session text or lesson to disk; redact matched tokens to `[REDACTED_SECRET]` and refuse to promote entries containing raw credentials.
4. **Capped Startup Injection**: On `SessionStart`, inject at most **2** concise bullets (`<400` chars total) of workspace-relevant recent lessons or ready proposals — never dump the whole queue.

## 5. Non-Blocking `Stop` Hook Rule `[PROVEN]`

`reflexion-engine`'s `Stop` hook must **NEVER** block the user's turn (`decision: "continue"`). It runs silently in `<100ms` when `terminationReason == "NO_TOOL_CALL"` and `fullyIdle == true`, synthesizes session telemetry into `queue.json` / `cortex.json`, and always returns `{}`.

## 6. Sources
- Shinn et al., *Reflexion: Language Agents with Verbal Reinforcement Learning* (arXiv:2303.11366)
- Context Engineering Best Practices ("Twice-Corrected" rule, Jaccard deduplication thresholds, progressive disclosure)
