---
name: webappautomationexpert
description: Distilled operational expertise for designing, running, optimizing, troubleshooting, and evolving cloud-first autonomous web application development systems in Google Antigravity.
metadata:
    category: autonomous-dev
    freshness: high
    last_verified: "2026-11-30"
license: MIT
---

# Web App Automation Expert (`/webappautomationexpert`)

Operational playbook for building and running high-leverage, zero-cost, cloud-native autonomous software engineering engines in Google Antigravity (specifically tuned for $20/mo Google AI Pro + GitHub + Linux cloud hosting).

---

## 1. Core Architecture: Hybrid Cloud Control + Execution Planes

Separate **deterministic 0-token infrastructure** from **LLM reasoning**:

1. **Repo-as-State Control Plane (GitHub):** All persistent queues, specs, decisions, telemetry, baseline context, rules, subagents, and skills live in versioned repo files (`.gameplan-engine/`, `.agents/`, `docs/`). Every cloud session starts cold from Git with zero laptop dependency.
2. **Always-On 0-Token Automation Layer (GitHub Actions + Production VM):**
   - CI quality gates (`typecheck`, unit/integration tests, production build, mobile Playwright E2E).
   - Scheduled health/deploy checks, telemetry rollups, backlog hygiene, and anomaly alerts.
   - Live production control plane (`/admin/os` on Oracle Always Free VM) for mobile idea capture, live funnel/error telemetry, and SMTP email alerts.
3. **Autonomous Coding Plane (Antigravity Remote Agents — Cloud):**
   - Runs in Google-managed Ubuntu 24.04 cloud VMs with GitHub attached. Continues when laptop/browser is closed (`/goal`).
   - Reads compact state -> selects/evaluates highest-ROI task -> plans -> implements -> runs deterministic verification + browser/visual QA -> ships to `main` -> updates state + self-audit -> loops within budget.

**Design Principle:** Build the *smallest* architecture that reliably ships exceptional software. Never add multi-agent theater where one disciplined agent + deterministic scripts produce cleaner code at 1/4 the tokens.

---

## 2. Antigravity Capabilities & Verified Limits (Nov 2026)

Use verified capabilities; never architect around assumed features:

| Capability | Verified Status (Paid Google AI Pro) | Operational Rule |
|---|---|---|
| **Remote Agents (Cloud VM)** | Runs Ubuntu 24.04 with GitHub repo + `gh` CLI; persists across pause/resume; survives laptop sleep | Primary coding runtime. Never hardcode local Windows/macOS paths (`C:\...`). |
| **Repo Customizations** | `GEMINI.md`, `.agents/rules/*.md`, `.agents/skills/<name>/SKILL.md`, `.agents/agents/<name>.md`, `.agents/hooks.json` | Commit all customizations in repo so every cloud session inherits them identically. |
| **Subagents (`invoke_subagent`)** | Built-in (`research`, `self`, `teamwork`) + custom `.agents/agents/*.md` + `define_subagent` | In Cloud Remote Agents, ALWAYS use `Workspace: "inherit"` (`branch`/`share` unsupported). Verify exact tool names in YAML frontmatter (misspelled tool names can hang subagents). |
| **Models & Quotas** | Paid Pro includes `Orchestrator` (Neon/Carbon planner + Hydrogen executor), `Gemini 4 Neon`, `Gemini 4 Carbon`, `Gemini 4 Hydrogen`, `Claude Sonnet/Opus 5.5`. **Two separate quota buckets**: Gemini group vs Claude/GPT group (each has 5-hour rolling + 7-day weekly caps). Retiring Nov 30, 2026: Argon, 3.8 Flash, Claude 4.6, GPT-OSS-120b. | Keep AI Credit Overages = `Never` ($0 spend). Reserve headroom for user chats and Reel workflows. Never reference retiring models. |
| **Scheduled `/automation`** | **Desktop App only** (`~/.gemini/config/sidecars/`), NOT cloud cron | Do NOT rely on `/automation` for laptop-free operation. Put 24/7 cron schedules in **GitHub Actions** and **Oracle VM** jobs; use `/goal` + resumable checkpoints for cloud agent sprints. |
| **Headless Cloud Trigger API** | No public REST API to spawn a Google AI Pro Remote Agent from external webhooks; no BYOK | Never claim GitHub Actions spawns Antigravity cloud sessions directly. Use GitHub Actions for 0-token continuous QA/triage/alerts + one-line `/goal` kickoff or App `/automation` when desktop is open. |

---

## 3. Model Routing & Delegation Strategy

### Model Selection Matrix
- **`flash_lite` / `flash` (`Gemini 4 Hydrogen`):** Backlog triage, file discovery, test authoring for clear specs, mechanical refactors, doc updates, log summarization, small well-scoped bug fixes.
- **`Orchestrator` (`Gemini 4 Neon` planner + `Hydrogen` executor) or `inherit`:** Default for standard multi-file features, full-stack changes, and UI polish.
- **`pro` (`Gemini 4 Neon High/Extra` or `Claude Opus/Sonnet 5.5`):** Hard architectural decisions, subtle concurrency/state bugs, security audits, critical code review, and **2nd retry escalation** after a failed attempt.
- **Bucket & weekly awareness (% remaining):** Track BOTH rolling 5-hour AND 7-day weekly **% remaining** (matching Antigravity's meter: `100%` = fresh week, `25%` = 25% left) across separate Gemini and Claude 5.5 buckets. When weekly quota drops to `36–50%` remaining (`conserve`), downshift non-deep standard tasks to `fast` and cap sprints to `1` task. At `26–35%` remaining (`critical`), allow only verified bugs / P0 / `>=65`-score work and skip speculative discovery. At `<=25%` remaining on Gemini, automatically fail over to Claude 5.5 ONLY if Claude has independent headroom (`>35%` remaining); otherwise pause routine autonomous runs to preserve `>=25%` weekly reserve for founder chats & Reels.

### Delegation Rules
1. **Single-writer invariant (`MAX_CONCURRENT_WRITERS = 1`):** Never let two subagents edit the same codebase concurrently in `inherit` workspace mode.
2. **Parallelize ONLY read-only or strictly disjoint tasks:** e.g., parallel read-only `research` scout + independent security/UX audit after edits, NEVER two subagents scanning the whole repo or editing overlapping files.
3. **Structured handoffs:** Subagents return compact JSON or <=25-line markdown (files, root cause, verdict, exact action items). Ban multi-page narrative reports.
4. **Reuse idle subagents:** Use `send_message` to continue work with an idle subagent rather than spawning a fresh one.

---

## 4. Token & Context Optimization (Zero Quality Loss)

1. **Compact Ground-Truth First:** Read `.gameplan-engine/state/baseline.json` (or `docs/research/BRIEF_APP.md`) + active task card (~1–2K tokens) instead of scanning directories or re-reading docs.
2. **Surgical File Reads:** Locate symbols with `rg` first; read only required line ranges (`StartLine`/`EndLine`). Never re-read a file already in context.
3. **Deterministic 0-Token Scripts:** Move all repeatable work out of LLM turns:
   - `verify.mjs` (typecheck + targeted/full Vitest `--reporter=dot` + build) -> 4-line PASS summary or capped failure tail.
   - `ship.mjs` (full verify + Playwright check + commit + merge/push + state update + baseline refresh).
   - `engine.mjs` (scoring, policy guard, deduplication, 5h + 7d weekly quota budget gate, calibration, state checkpointing).
4. **Progressive Skill Disclosure:** Keep always-loaded `GEMINI.md` ultra-short (<80 lines). Put specialist playbooks in `.agents/skills/` or `docs/` loaded strictly on demand.
5. **Context Compaction Rules:** Before checkpointing or compacting long sessions, persist a structured handoff (`.gameplan-engine/state/handoff.json`) that NEVER loses:
   - `active_task_id`, `phase`, `branch`, `files_changed`, `key_decisions`, `last_verify_result`, `remaining_steps`, `hard_constraints`, `next_command`.
6. **Dual-Window Quota Budget & Weekly Pacing (5h + 7d % Remaining):**
   - **5-hour rolling cap:** `4` dispatches (`normal`, `>50%` remaining), tightening to `2` (`conserve`, `36–50%` remaining) and `1` (`critical`, `26–35%` remaining).
   - **7-day weekly reserve floor:** Pause routine autonomous sprints at **`<=25%` remaining** (`>=25%` weekly reserve for James & Reels); hard-stop even urgent/P0 runs at **`<=10%` remaining**; rolling 7d dispatch safety cap (`18` routine / `22` urgent).
   - **Daily pacing guard:** Divide autonomous headroom above the 25% floor (`remainingPct - 25`) by days until reset (`safeDailyBudgetPct`) and cap rolling 24h autonomous burn to `min(headroom, max(5%, 1.4 × safeDaily))` when `>1.25` days remain, preventing early-week bursts from starving the rest of the week.
   - **Hybrid tracking + 1-tap calibration:** Because consumer Google AI Pro exposes no public quota REST API, combine automatic real token logging (`agy --output-format json` + per-tier dispatch fallback, persisted across `git reset` via `/admin/os` SQLite) with instant founder calibration (`engine.mjs quota --remaining-pct <N>` or `/admin/os` **Weekly Token Quota Remaining** card) that auto-expires on `resetAt` or after 7 days.

---

## 5. Autonomous Development Loop & Prioritization

Every autonomous cycle follows a bounded, resumable state machine:
`IDLE -> SYNC -> DISCOVER -> EVALUATE -> SELECT -> PLAN -> IMPLEMENT -> VERIFY -> INSPECT -> SHIP -> RETRO -> CHECKPOINT`

### Evidence-Based Product Intelligence
Rank opportunities using real evidence (never fabricated analytics):
1. **Production telemetry** (funnel drop-offs, CTA clicks, retention gates, failed jobs, error counts from live server when reachable; explicitly mark `unavailable` if unreachable).
2. **Founder inbox** (`/admin/os` tasks & overrides — `founder_override` always jumps queue).
3. **CI / live-check / test / eval signals** (failing tests, OCR eval misses, E2E regressions, latency).
4. **Code & UX audits** (real 390px rendered journeys, missing states, accessibility, core value gaps).
5. **Product plan & competitor edge** (`docs/PLAN.md`, `docs/COUNCIL-LOG.md`, verified competitor weaknesses — differentiate, never blindly copy).

### Multi-Factor Priority Score (0–100)
`Score = (UserImpact*3.0 + CoreGoalAlignment*2.5 + Severity*2.0 + EvidenceConfidence*1.5 + Differentiation*1.0) - (Complexity*1.5 + RegressionRisk*1.5 + MaintenanceBurden*1.0) + RotationBonus`
- Apply **Area Rotation** (penalize areas touched in last 2 ships unless a bug/override) to avoid tunneling on one screen.
- Apply **Anti-Duplication** against `baseline.json` + recent git commits so already-built features are never rebuilt.
- Apply **Hard Policy Gates** (e.g., $0 spend freeze, free-tier preservation, no key-blocked integrations, no auto social posting).

---

## 6. Software, Testing, Security & Design Quality Gates

Code compiling is NEVER "done." Every shipped change must pass the right-sized gate:

1. **Type & Static Gate:** `tsc --noEmit` (zero errors).
2. **Unit & Integration Gate:** Targeted Vitest while iterating; full Vitest suite (`--reporter=dot`) before ship. **Never weaken, skip, or delete a failing test to pass.** Investigate and fix root causes.
3. **Production Build Gate:** `npm run build` clean.
4. **Browser & Visual QA Gate (mandatory for any UI/flow change):**
   - Run Playwright at mobile viewport (`390px`), verifying zero console errors, zero 5xx responses, zero horizontal overflow (`scrollWidth <= 390`), >=44px tap targets.
   - Capture and **visually inspect actual rendered screenshots** using `view_file` on PNGs before approving UI work. Check loading, empty, success, and error states.
5. **Design Craft Gate (Anti-Slop):**
   - Honor the app's intentional visual identity (tokens, typography, hierarchy, restraint).
   - Reject generic AI tells: uniform SaaS card grids, decorative gradients, ALL-CAPS eyebrows everywhere, meaningless KPI tiles, placeholder copy, cramped mobile text.
6. **Security & Data Safety Gate:**
   - Validate all inputs; parameterized SQL only; never expose secrets/tokens; auth + ownership checks on every private route; reversible/additive DB migrations only (never drop user data tables).

---

## 7. Failure Recovery & Loop Breakers

- **Repeated failure breaker:** If the same test/build failure occurs **2 times** without progress, STOP editing, run root-cause analysis (escalate to `pro` model), or revert to clean branch, mark task `blocked` with failure category (`env`, `spec_gap`, `regression`, `quota`, `quota_weekly`, `key_blocked`), and move to the next independent task.
- **Interrupted session recovery:** On startup, inspect `git status` + `.gameplan-engine/state/handoff.json`. Resume any `in_progress` checkpoint cleanly rather than restarting from scratch.
- **Quota exhaustion recovery (5h & Weekly):** Save checkpoint + push branch/state immediately. For 5h hits, set a 5h cooldown (`cooldown_reason: "quota_5h"`). For weekly hits, mark the exhausted bucket at `<=25%` remaining, set cooldown until `reset_at` (or 24h fallback, `cooldown_reason: "quota_weekly"`), fail over to the alternate bucket if independently above `35%` remaining, and auto-unlock cleanly once `reset_at` passes or founder recalibrates via CLI / `/admin/os`.
- **Deployment safety:** Never force-push `main`. Push only after full green verify. Monitor live `/api/health` version match (`live-check.yml`) after deploy.

---

## 8. Self-Improvement Protocol

After every 5 completed tasks (or after any regression/failed task), run a compact **Engine Retro**:
- Review `.gameplan-engine/state/metrics.jsonl` (ship rate, first-pass test rate, retries, failure categories, estimated tokens/task, regressions).
- Adjust **one** concrete bottleneck at a time (e.g., refine a noisy prompt, add a missing pre-check, tune model tiering, update baseline map).
- **Never** rewrite the whole system on a whim. Test engine script changes with unit tests (`tests/engine.test.ts`) before committing, and keep Git rollback trivial.

---

## 9. When NOT to Use Agents, Subagents, or Expensive Models

- **Never use an LLM** for: running tests, parsing test summaries, computing priority scores, checking live `/api/health`, git staging/pushing, schema/policy validation, or generating file maps.
- **Never run full multi-agent Council** for: clear bug fixes, copy/spacing tweaks, adding test coverage, or $0 roadmap items already designed in `docs/PLAN.md`. Reserve full multi-perspective review for architecture shifts, paid/pricing decisions, new major user flows, or spend exceptions.
- **Never spawn subagents** for single-file edits or quick lookups (`rg` + `view_file` is 5x cheaper and faster).

---

## 10. Evaluating New Automation Techniques

Adopt a new tool, model, hook, or workflow ONLY if it passes all 5 checks:
1. **Verified real capability** in the target cloud environment (tested, not hype/blog-only).
2. **Measurable gain:** Cuts token usage >=15%, reduces defect/retry rate, or unlocks genuine autonomy.
3. **Cost compliant:** Fits `$0` constraint (or strictly within existing subscription quota).
4. **Cloud-portable:** Zero dependency on local laptop or interactive GUI clicks.
5. **Reversible:** Isolated behind versioned config/scripts with an automated test and clean revert path.
