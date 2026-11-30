# Expertise Engine — Knowledge Map & Subject Registry

Use this file to locate the exact module or installed subject package you need without loading unrelated files.

## 1. Engine Modules

| File | Load When... | Keywords |
| :--- | :--- | :--- |
| [workflows/acquire-expertise.md](workflows/acquire-expertise.md) | Building a new subject expertise package from scratch | acquire, become an expert, research subject, new domain |
| [workflows/apply-expertise.md](workflows/apply-expertise.md) | Executing a task in a domain where an expertise package exists | apply, use expertise, retrieve, quality review, checklist |
| [workflows/update-and-learn.md](workflows/update-and-learn.md) | Updating an existing subject or capturing post-task discoveries | update knowledge, refresh, self-improvement, learnings, triage |
| [workflows/evaluate-expertise.md](workflows/evaluate-expertise.md) | Testing whether a subject package actually improves task performance | evaluate, evals, benchmark, test tasks, quality control |
| [references/research-strategy.md](references/research-strategy.md) | Planning research depth, grading source quality, or deciding when to stop | sources, evidence tiers, stopping rules, consensus, research efficiency |
| [references/knowledge-architecture.md](references/knowledge-architecture.md) | Structuring modules, enforcing line/token budgets, or organizing references | progressive disclosure, architecture, token budget, indexing, modular |
| [references/security-and-trust.md](references/security-and-trust.md) | Vetting external GitHub skills/repos, handling untrusted web text, or auditing before write | security, prompt injection, secrets, external skills, vetting |
| [examples/hvac-conversion-outline.md](examples/hvac-conversion-outline.md) | Needing a concrete model of how to structure and selectively load a subject package | example, outline, modular structure, selective retrieval |
| [LEARNINGS.md](LEARNINGS.md) | Reviewing proven engine-level adjustments before modifying the engine | learnings, mistakes, gotchas, engine improvements |

## 2. Templates (Used by `expertise_cli.py scaffold` or Manual Authoring)

| Template | Purpose |
| :--- | :--- |
| [templates/subject-SKILL.md.tmpl](templates/subject-SKILL.md.tmpl) | Concise subject `SKILL.md` with triggers, decision rules, and module router |
| [templates/subject-INDEX.md.tmpl](templates/subject-INDEX.md.tmpl) | Searchable keyword-to-module index for a subject package |
| [templates/subject-LEARNINGS.md.tmpl](templates/subject-LEARNINGS.md.tmpl) | Structured log for verified discoveries, corrections, and hypotheses |
| [templates/reference-module.md.tmpl](templates/reference-module.md.tmpl) | Subdomain deep-dive template with evidence tiers, gotchas, and sources |
| [templates/eval-suite.json.tmpl](templates/eval-suite.json.tmpl) | Realistic test prompts and objective assertions for quality control |

## 3. Installed Subject Expertise Packages

> Keep this table updated whenever a new `expert-<subject-slug>` package is created or updated. You can also run `python3 scripts/expertise_cli.py list` for a live filesystem view. Paths below use `~/.gemini/skills/` (Antigravity Cloud/VM) — on local IDE/CLI installs, substitute `~/.gemini/config/skills/`.

| Subject Slug | Title | Core Subdomains | Last Verified | Path |
| :--- | :--- | :--- | :--- | :--- |
| `antigravity-prompting` | Antigravity Prompting | Prompt patterns & verification, Rules/Skills/Hooks & context, Multi-agent & CLI modes | 2026-11-28 | `~/.gemini/skills/expert-antigravity-prompting` |
| `agent-self-improvement` | Agent Session Post-Mortem & Self-Improvement Systems | Trajectory mining & failure taxonomy, Primitive routing & Antigravity hooks/rules, Anti-bloat & provenance memory, CLI & HITL eval loop | 2026-11-28 | `~/.gemini/skills/expert-agent-self-improvement` |
| `ai-detection-humanization` | AI Detection & Humanization Science | Automated detectors (Pangram, Turnitin, GPTZero), Human/editorial & admissions detection, Voice matching & computational stylometry | 2026-11-30 | `~/.gemini/skills/expert-ai-detection-humanization` |
