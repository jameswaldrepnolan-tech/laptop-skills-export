# Agent Session Post-Mortem & Self-Improvement Systems — Knowledge Map

Read this index first and load **only** the 1–3 modules required for the active task.

| File | Load When... | Keywords |
| :--- | :--- | :--- |
| [references/trajectory-mining-and-failure-taxonomy.md](references/trajectory-mining-and-failure-taxonomy.md) | Designing transcript parsers, git/log miners, loop detectors, or error-lifecycle attribution | transcript.jsonl, transcript_full.jsonl, failure taxonomy, TrajDebug, TrajAD, retry loop, churn, root cause |
| [references/primitive-routing-and-antigravity-targets.md](references/primitive-routing-and-antigravity-targets.md) | Mapping lessons to Hooks, Rules, Skills, `expertise-engine`, or Regression Tests; configuring `.agents/hooks.json` | routing matrix, hooks.json, PreToolUse, PostToolUse, Stop, IDE hooks bug, AGENTS.md, .agents/rules, expertise_cli.py |
| [references/anti-bloat-and-provenance-memory.md](references/anti-bloat-and-provenance-memory.md) | Preventing Catastrophic Remembering, auditing `AGENTS.md` configuration smells, or designing provenance ledgers & pruning gates | catastrophic remembering, configuration smells, lint leakage, skill leakage, context bloat, provenance ledger, pruning, recurrence |
| [references/cli-architecture-and-eval-loop.md](references/cli-architecture-and-eval-loop.md) | Designing `debrief_cli.py`, human-in-the-loop `/debrief` approval UX, secret hygiene, or closed-loop regression evals | debrief_cli.py, CLI architecture, HITL approval, secret scan, prompt injection, A/B eval, regression |
| [workflows/design-and-run-debrief.md](workflows/design-and-run-debrief.md) | Building a `/debrief` engine from scratch, running a post-mortem, or auditing an existing self-improvement pipeline | workflow, checklist, build plan, debrief execution, quality gate |
| [templates/provenance-ledger-and-debrief-report.md](templates/provenance-ledger-and-debrief-report.md) | Needing copy-ready JSON schema for the provenance ledger or markdown format for `/debrief` approval proposals | template, ledger schema, debrief report, diff proposal |
| [examples/debrief-routing-walkthrough.md](examples/debrief-routing-walkthrough.md) | Needing a concrete annotated walkthrough routing real session failures to Hook, Rule, `expertise-engine`, and Discard | example, walkthrough, routing, hook vs rule |
| [LEARNINGS.md](LEARNINGS.md) | Checking verified field discoveries, edge cases, and active hypotheses | learnings, gotchas, updates |
