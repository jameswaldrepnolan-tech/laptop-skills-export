---
name: expert-learn
description: Acquire deep expertise in a new subject (/expert-learn <subject>). Researches primary sources, builds a modular expert-<subject> package, validates it, runs offline A/B evals, and registers it globally.
metadata:
    command_type: acquire
    parent_skill: expertise-engine
    category: knowledge-management
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---
# `/expert-learn <subject>` — Acquire New Subject Expertise

Execute `~/.gemini/skills/expertise-engine/workflows/acquire-expertise.md` for the requested subject:

1. Scope the subject slug, practical deliverables, 3–6 high-leverage subdomains, and freshness tier (`high`/`medium`/`low`).
2. Check `expertise_cli.py list` so you don't duplicate an existing package; inspect any relevant GitHub skills safely (`references/security-and-trust.md`).
3. Run targeted Tier 1–2 research (`references/research-strategy.md`) and stop once authoritative sources converge.
4. Scaffold with `expertise_cli.py scaffold <slug> ...`, synthesize concise modular files (`SKILL.md`, `INDEX.md`, `LEARNINGS.md`, `references/`, `workflows/`, `templates/`, `examples/`).
5. Validate with `expertise_cli.py validate`, run offline A/B evals (`workflows/evaluate-expertise.md`), save `evals/benchmark.json`, register via `save_skill`, and update `expertise-engine/INDEX.md`.

## When NOT to Use

Do NOT use `/expert-learn` for one-off questions that will not recur or when an up-to-date `expert-*` package already covers the subject (use `/expert-update` instead).

> **Path Portability:** In Antigravity Cloud/VM, global skills live under `~/.gemini/skills/`. On local IDE/CLI installs, substitute `~/.gemini/config/skills/`.
