# Workflow: Audit Configs & Benchmark Any Skill

## Part A: Config Doctor Audit
1. Run `python3 ~/.gemini/skills/skill-studio/scripts/ag_doctor.py audit --workspace .`
2. Fix all `[FAIL]` errors immediately (YAML frontmatter, broken links, secrets, invalid hook schema, `AGENTS.md` ≥200 lines).
3. Review `[WARN]` items (trigger collisions, nested rule folders, Lint/Skill Leakage, missing IDE hook fallback).
4. If any global skill was edited, sync it via `update_skill(name=..., skill_dir=...)`.

## Part B: Universal Offline A/B Skill Benchmark
1. Ensure `<skill_dir>/evals/evals.json` has 2–3 realistic prompts (core task, critique/fix, edge case) with objective, countable assertions.
2. Spawn parallel offline `research` subagents per test case:
   - **With-skill**: Reads `SKILL.md` + `INDEX.md`, loads only 1–3 relevant modules, reports `FILES_READ`.
   - **Baseline**: Answers the exact same prompt with zero skill access.
3. Grade strictly with concrete evidence (no benefit of the doubt). Compute pass-rate delta and hallucination delta.
4. Fix gaps in `SKILL.md` / `references/`, save results to `evals/benchmark.json`, re-run `ag_doctor.py audit`, and sync via `update_skill`.
