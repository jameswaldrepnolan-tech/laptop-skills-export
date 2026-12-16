# Antigravity Agent Ops & Reliability Engineering — Knowledge Index

Read this index first and load **only** the 1–3 files needed for the current task.

## References (Subdomain Deep Dives)

| File | Scope | Load When... (Keywords & Situations) |
| :--- | :--- | :--- |
| [references/config-doctor-and-skill-evals.md](references/config-doctor-and-skill-evals.md) | Antigravity config schema rules, silent-failure detectors, rule budget math, and offline A/B skill benchmarking (`skill-studio`) | config doctor, skill-studio, plugin.json, hooks.json, rules budget, silent failure, skill eval, benchmark, A/B testing |
| [references/proof-and-verification-gates.md](references/proof-and-verification-gates.md) | Mechanical proof receipts, working-tree fingerprinting, vacuous-test detection, test-tampering guards, and safe `Stop` hook gating (`proof-engine`) | proof-engine, verification gate, stop hook, false positive, hallucinated tests, working-tree hash, pytest exit 5, syntax check |
| [references/session-reflexion-and-learning-loops.md](references/session-reflexion-and-learning-loops.md) | Friction/retry signal capture, verbal RL synthesis, Jaccard deduplication, scope routing, and anti-bloat rule promotion (`reflexion-engine`) | reflexion-engine, post-mortem, self-improvement, learning loop, rule bloat, deduplication, twice-corrected, LEARNINGS.md |
| [references/repo-cortex-memory-architecture.md](references/repo-cortex-memory-architecture.md) | Per-repo canonical `cortex.json`, derived `SUMMARY.md`, git/manifest staleness invalidation, zero-git-pollution storage, and `SessionStart` injection (`repo-cortex`) | repo-cortex, per-repo memory, codebase map, staleness hash, SessionStart briefing, zero git pollution, command discovery |

## Workflows (Execution Procedures & Checklists)

| File | Scope | Load When... (Keywords & Situations) |
| :--- | :--- | :--- |
| [workflows/build-and-audit-agent-ops.md](workflows/build-and-audit-agent-ops.md) | Step-by-step build, Windows hook live-testing, language-server discovery verification, and 12-point pre-delivery audit | build plugin, audit hooks, live verify, GetAllPlugins, end-to-end test, shipping reliability systems |

## Templates & Examples

| File | Scope | Load When... (Keywords & Situations) |
| :--- | :--- | :--- |
| [templates/antigravity-plugin-blueprint.md](templates/antigravity-plugin-blueprint.md) | Exact directory layout, valid `plugin.json`, `hooks.json`, and concise `rules/AGENTS.md` skeleton | scaffold plugin, manifest fields, hooks.json template, plugin rules |
| [examples/safe-stop-hook-pattern.md](examples/safe-stop-hook-pattern.md) | Annotated Python `Stop` hook showing loop-proof guards, Windows atomic state I/O, and fail-open JSON output | stop hook example, continuationActive, fail-open, Windows cmd /c |

## Continuous Learnings

| File | Scope | Load When... |
| :--- | :--- | :--- |
| [LEARNINGS.md](LEARNINGS.md) | Verified runtime discoveries, Windows hook traps, and live Antigravity RPC notes | Before editing any hook, plugin manifest, or shared state file |
