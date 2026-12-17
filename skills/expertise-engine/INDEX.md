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

> Keep this table updated whenever a new `expert-<subject-slug>` package is created or updated. You can also run `python scripts/expertise_cli.py list` for a live filesystem view.

| Subject Slug | Title | Core Subdomains | Last Verified | Path |
| :--- | :--- | :--- | :--- | :--- |
| `cold-calling-local` | Local Business Website Cold Calling | Gatekeeper/Opener, Discovery/Revenue Leak, Pre-Built Sample Close, Objection Detours | 2026-11-28 | `~/.gemini/config/skills/expert-cold-calling-local` |
| `merit-aid-and-scholarships` | Merit Aid, Net-Price Stacking & Scholarship Strategy ($0 FAFSA) | Stacking/Displacement, Full-Ride & CSS Traps, External Scholarship ROI, Award Comparison & Appeals | 2026-11-28 | `~/.gemini/config/skills/expert-merit-aid-and-scholarships` |
| `ncaa-distance-recruiting` | NCAA & NAIA Distance Running Recruiting Playbook | Post-House Roster Rules, TFRRS Benchmarking & Spring PRs, Coach Outreach Cadence, Calls/Visits & Aid Leverage | 2026-11-28 | `~/.gemini/config/skills/expert-ncaa-distance-recruiting` |
| `admissions-essay-craft` | Selective Admissions & Full-Ride Scholarship Essay Craft | Narrative Architecture, Merit & External Essays, Authentic Voice & Zero-AI Integrity, Modular Story Bank & Limits | 2026-11-28 | `~/.gemini/config/skills/expert-admissions-essay-craft` |
| `local-first-personal-crm` | Local-First Personal CRM & Zero-Drift Dashboard Architecture | SSOT Data & Atomic Writes, Deterministic Validators & Alerts, Non-Coder Dashboard UX, Git & PII Hygiene | 2026-11-28 | `~/.gemini/config/skills/expert-local-first-personal-crm` |
| `antigravity-prompting` | Antigravity Prompting | Prompt patterns & verification, Rules/Skills/Hooks & context, Multi-agent & CLI modes | 2026-11-28 | `~/.gemini/config/skills/expert-antigravity-prompting` |
| `agent-ops-reliability` | Antigravity Agent Ops & Reliability Engineering | Config Doctor & Skill Evals, Proof-Carrying Hooks, Anti-Bloat Reflexion, Per-Repo Cortex | 2026-11-28 | `~/.gemini/config/skills/expert-agent-ops-reliability` |
| `agent-self-improvement` | Agent Session Post-Mortem & Self-Improvement Systems | Transcript Mining, Failure Taxonomy, Rule/Hook/Skill Promotion, Provenance Ledgers | 2026-11-28 | `~/.gemini/config/skills/expert-agent-self-improvement` |
| `james-voice` | James Nolan Personal Voice & Smart Writing Pipeline | 3-Gear Tone Router (Casual/Social, Polite/Emails, Polished/Essays), Verified Human Samples, Smart Auto-Pipeline, Auto-Learn | 2026-12-03 | `~/.gemini/config/skills/expert-james-voice` |
| `ib-spanish-b` | IB Spanish B SL (Sra. Villamil — Nivel 5) | 7.5-Min Oral #2 Rubric, 13 Subthemes (Planeta + Org. Social), IB 7 Grammar Matrix, 4-Step Escritura & Handwriting Notes | 2026-12-03 | `~/.gemini/config/skills/expert-ib-spanish-b` |
| `short-form-reels` | Short-Form Reels Growth & Retention | Dramatized Rejection Hooks, Timed Rehooks (4s/9s), Native Creator Production, Zero-Pitch Caption/Pinned-Comment Funnel | 2026-12-07 | `~/.gemini/config/skills/expert-short-form-reels` |
| `ib-psych-hl-culture-attachment` | IB Psychology HL Extension: Culture & Attachment | Culture Attachment Notes | 2026-12-02 | `~/.gemini/config/skills/expert-ib-psych-hl-culture-attachment` |
| `ib-psych-hl-motivation` | IB Psychology HL Extension: Motivation — Three Needs Theory | Motivation Notes | 2026-12-06 | `~/.gemini/config/skills/expert-ib-psych-hl-motivation` |
| `ai-detection-forensics` | AI Detection Forensics & Writing Shape Mastery | Pangram 4 / EditLens, Turnitin, GPTZero, Fast-DetectGPT, Binoculars, Macro/Micro Shape & Collocations | 2026-12-16 | `~/.gemini/config/skills/expert-ai-detection-forensics` |
