---
name: expert-eval
description: >-
  Rigorously test and benchmark an expertise package (/expert-eval <subject>).
  Runs isolated offline A/B subagent evals (with-skill vs. baseline), grades
  objective assertions, fixes weaknesses, and saves evals/benchmark.json.
license: MIT
metadata:
  parent_skill: expertise-engine
  command_type: evaluate
---

# `/expert-eval <subject>` — Benchmark & Quality Control

Execute `~/.gemini/config/skills/expertise-engine/workflows/evaluate-expertise.md`:

1. Load `~/.gemini/config/skills/expert-<subject>/evals/evals.json` (or draft 2–3 realistic test prompts + objective assertions if missing).
2. Spawn parallel offline `research` subagents for each case: **with-skill** (selective retrieval only, reporting `FILES_READ`) vs. **baseline** (no skill access).
3. Grade every assertion strictly with concrete evidence, compute pass rates and delta, and check selective-retrieval efficiency.
4. Fix any gaps, hallucinations, or extra insights discovered (promote via `expertise_cli.py learn`), save results to `evals/benchmark.json`, run `expertise_cli.py validate`, and sync via `update_skill`.
