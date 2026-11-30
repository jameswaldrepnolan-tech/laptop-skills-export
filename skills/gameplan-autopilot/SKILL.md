---
name: gameplan-autopilot
description: Run GamePlan's bounded, cloud-native autonomous software development loop (sync, discover, prioritize, plan, implement, verify, 390px visual QA, fresh review, PR-first CI ship, retro, and crash-safe checkpointing).
metadata:
    category: autonomous-dev
    freshness: high
    last_verified: "2026-11-30"
license: MIT
---

# GamePlan Autonomous Development Loop (`/gameplan-autopilot`)

Execute real, tested, high-leverage improvements to GamePlan autonomously in Antigravity Cloud without requiring founder approval for routine `$0` work.

Load `/webappautomationexpert` when making architectural/routing/engine decisions. Load `frontend-design` before reshaping any user-facing UI.

---

## Hard Constraints (Never Violate)
1. **Free Athlete Tier Mandatory:** Never paywall or weaken the `$0` student-athlete experience.
2. **Pre-March 1, 2027 Spend Freeze:** `$0.00` spend only. Block any spend idea unless Council proves completely necessary + `<= $25` -> hold + run `engine.mjs alert` with exact dollar figures.
3. **Never Auto-Post Social Media:** Keep Reel workflows in `Claude-tools` human-approved.
4. **PR-First Autonomous Shipping:** Never push untested feature/bug edits straight to `main`. Always ship via `ship.mjs` (feature branch -> PR -> green `ci.yml` -> autonomous squash-merge).
5. **Single-Writer Rule:** `MAX_CONCURRENT_WRITERS = 1`. Always pass `Workspace: "inherit"` to `invoke_subagent`.
6. **Quota Headroom (5h + 7d Weekly % Remaining):** Always respect BOTH the rolling 5-hour cap AND the 7-day weekly **% remaining** meter (as shown in Antigravity: `100%` = full fresh week, `25%` = 25% left). Pause routine autonomous sprints at **`<= 25%` remaining** (reserving `>= 25%` for James & Reels; urgent/P0 hard-stops at `<= 10%` remaining). Cap tasks per sprint to `budget.maxTasksPerSprint` (`2` in `normal` `>50%` left, `1` in `conserve` `36–50%` left or `critical` `26–35%` left, `0` at `<=25%` left). Whenever James reports his meter (e.g. `"I'm at 25%"` = 25% remaining), calibrate immediately via `node .gameplan-engine/engine.mjs quota --remaining-pct <N> [--resets-in-days <D>] [--bucket all|gemini|claude]` (or 1-tap in `/admin/os`).
7. **Honesty:** Never fabricate analytics, tests, or visual inspection. Never weaken/skip/delete a failing test to pass.

---

## Bounded Autonomous Execution Loop

### Step 1: Boot & Crash Recovery (0 LLM tokens)
```bash
node .gameplan-engine/engine.mjs status
git status -sb
```
- If `active_task` is non-null (`phase !== "idle"`), **resume** from `handoff.json` and the existing branch rather than starting a new task.
- If the founder mentioned his Antigravity weekly meter (e.g., `25%` remaining), calibrate first:
  `node .gameplan-engine/engine.mjs quota --remaining-pct <N> [--resets-in-days <D>] [--bucket all|gemini|claude]`

### Step 2: Sync Control Plane & 5h + Weekly Budget Gate
```bash
node .gameplan-engine/engine.mjs next
```
- Checks live `https://gameplanapp.duckdns.org/api/health`, pulls `/admin/os` inbox, phone weekly quota calibration, durable 7d token ledger, & scrubbed errors, enforces 5h + 7d weekly % remaining + daily pacing gates, and ranks open `engine:queued` GitHub Issues.
- If `budget.allowed === false` (5h cap, 7d weekly `<=25%` remaining reserve floor, 7d dispatch cap, or 24h daily pacing cap): checkpoint state cleanly and stop.
- If `live_health.ok === false`: prioritize diagnosing the live outage immediately (or alert founder if infrastructure-level).

### Step 3: Evidence-Based Discovery (Only if queue is empty & `budget.skipDiscovery === false`)
- If `budget.skipDiscovery === true` (`critical` mode, `26–35%` remaining): **skip speculative discovery** and only ship queued bugs, P0 overrides, or `>=65`-score tasks so weekly reserve lasts until reset.
- Read `.gameplan-engine/state/baseline.json` (never rescan the whole repo!).
- Only invoke read-only `scout` subagent (`Workspace: "inherit"`) if discovering across >3 files.
- Evaluate candidates strictly against GamePlan's **3 North-Star Gates**:
  1. Zero-typing speed to *"Done at"* (reject non-bug ideas that add required typing!)
  2. *"Goals -> calendar"* core loop & daily usefulness
  3. Calm parent visibility & organic team spread
- When live telemetry is sparse, default strictly to: **(a)** verified bugs / runtime errors / test gaps, **(b)** mobile UX friction / speed / accessibility polish, **(c)** already-vetted `$0` gaps in `docs/PLAN.md` & `docs/COUNCIL-LOG.md`.
- Queue the top validated candidate: `node .gameplan-engine/engine.mjs add "<title>" --body "<concise evidence + acceptance criteria>" --feature|--bug`.

### Step 4: Claim & Route Model Tier (Weekly-Aware)
```bash
node .gameplan-engine/engine.mjs start --id GH-<N> --issue <N> --title "<title>" --model <fast|orchestrator|deep> --bucket <gemini|claude>
```
- Follow `routing.tier` & `budget.preferredBucket` (in `conserve`/`critical` mode standard tasks auto-downshift to `fast`; if Gemini drops to `<=25%` remaining while Claude has `>35%` remaining, `budget.mode === "failover_claude"` routes to the separate Claude 5.5 weekly bucket):
  - `fast`: execute directly with minimal turns; skip `scout`/`reviewer` for trivial 1-file test/doc/copy edits.
  - `orchestrator`: standard plan -> build -> verify -> fresh `reviewer` -> ship.
  - `deep`: write explicit design + risk checklist first; require adversarial `reviewer` audit before shipping.

### Step 5: Plan & Implement
- Locate exact files via `rg`; read only needed line ranges (`StartLine`/`EndLine`).
- Keep diffs surgical, cohesive, and free of speculative abstractions.
- Add or update unit/integration tests (`tests/`) covering happy path, edge cases, and regressions. For UI flows, ensure loading, empty, success, and error states work cleanly at `390px` with `>=44px` tap targets.

### Step 6: Verify & Circuit Breaker
- Iterate with narrow tests first:
  `node .gameplan-engine/verify.mjs --files tests/<target>.test.ts`
- Before shipping, run the full gate:
  `node .gameplan-engine/verify.mjs --full`
- **Circuit Breaker:** On any failure, record it via:
  `node .gameplan-engine/engine.mjs record-failure --id GH-<N> --issue <N> --hash <hash> --category <cat> --msg "<short root cause>"`
  - On 1st failure: fix root cause directly.
  - On 2nd failure (different hash): escalate reasoning depth; inspect full stack carefully.
  - If exit code `3` (2 identical failures OR 3 total attempts): **STOP**, revert dirty worktree if broken, leave task `engine:blocked` with diagnostic comment, and move to the next independent task!

### Step 7: Visual & Interactive Browser QA (Mandatory for ANY `web/` change)
```bash
node .gameplan-engine/visual-qa.mjs
```
- Open the generated PNG screenshot(s) in `.gameplan-engine/artifacts/` using `view_file` and **visually inspect** layout, typography, spacing, contrast, mobile fit, and anti-slop polish. Fix anything that looks off before review.

### Step 8: Fresh-Context Adversarial Review (Non-trivial changes)
- Invoke the `reviewer` subagent (`Workspace: "inherit"`) to review `git diff` (and visual screenshots for UI work) with fresh context.
- Address every blocking security, privacy, policy, UX, or regression issue before shipping.

### Step 9: Autonomous PR-First Ship
```bash
node .gameplan-engine/ship.mjs --id GH-<N> --title "<title>" --issue <N> --area <area> --model <fast|orchestrator|deep> --retries <0..2>
```
- Runs full verify + visual QA -> pushes `autopilot/*` branch -> opens PR -> waits for green GitHub Actions `ci.yml` -> autonomously squash-merges to `main` (Oracle Cloud auto-deploys within 10m) -> updates `baseline.json`, `metrics.jsonl`, and `handoff.json`.

### Step 10: Self-Improvement Retro & Stop Condition
```bash
node .gameplan-engine/retro.mjs
```
- If `retroDue === true`, inspect recommendations and apply at most ONE small, test-verified engine improvement.
- If fewer than `budget.maxTasksPerSprint` (`2` in normal mode, `1` in conserve/critical/failover mode) tasks shipped this sprint AND `budget.allowed === true`, return to Step 2 for one more task; otherwise save clean `handoff.json` and end sprint cleanly.

## When NOT to Use

Do NOT use outside the GamePlan repository, or for tasks requiring real-money spend (`> $0`), live billing keys, or unapproved social posting.
