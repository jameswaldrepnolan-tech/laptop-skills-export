---
name: expert-learn
description: >-
  Acquire deep expertise in a new subject (/expert-learn <subject>). Researches
  primary sources, builds a modular expert-<subject> package, validates it, runs
  offline A/B evals, and registers it globally.
license: MIT
metadata:
  parent_skill: expertise-engine
  command_type: acquire
---

# `/expert-learn <subject>` — Acquire New Subject Expertise

Execute `~/.gemini/config/skills/expertise-engine/workflows/acquire-expertise.md` for the requested subject:

1. Scope the subject slug, practical deliverables, 3–6 high-leverage subdomains, and freshness tier (`high`/`medium`/`low`).
2. Check `expertise_cli.py list` so you don't duplicate an existing package; inspect any relevant GitHub skills safely (`references/security-and-trust.md`).
3. Run targeted Tier 1–2 research (`references/research-strategy.md`) and stop once authoritative sources converge.
4. Scaffold with `expertise_cli.py scaffold <slug> ...`, synthesize concise modular files (`SKILL.md`, `INDEX.md`, `LEARNINGS.md`, `references/`, `workflows/`, `templates/`, `examples/`).
5. Validate with `expertise_cli.py validate`, run offline A/B evals (`workflows/evaluate-expertise.md`), save `evals/benchmark.json`, register via `save_skill`, and update `expertise-engine/INDEX.md`.
