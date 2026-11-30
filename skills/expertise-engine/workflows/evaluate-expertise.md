# Workflow: Evaluate Expertise Quality Control

Use this workflow before declaring any new `expert-<subject-slug>` package complete, or after major updates. Reading sources does not prove expertise — passing realistic tasks does.

## Step 1: Design 2–3 Realistic Test Tasks (`evals/evals.json`)

Use [../templates/eval-suite.json.tmpl](../templates/eval-suite.json.tmpl) to create 2–3 concrete, realistic prompts a real user would give:
- **Test 1 (Core deliverable)**: Standard high-value task in the domain (e.g., build an HVAC emergency landing page, write a cold call opener for roofing contractors).
- **Test 2 (Diagnosis / Improvement)**: Critique and fix a realistic flawed artifact using domain principles.
- **Test 3 (Edge case / Unusual constraint)**: Ambiguous scenario, conflicting constraints, or domain trap that trips up generalists.

Write **objective, verifiable assertions** for each test (countable, observable, evidence-checkable — avoid vague checks like "output is good").

## Step 2: Run Isolated Offline A/B Evals (With-Skill vs. Baseline)

To prove the package genuinely outperforms base model defaults (without web-search contamination):
1. Spawn parallel offline `research` subagents for each test case in `evals/evals.json`:
   - **With-skill**: Reads `SKILL.md` + `INDEX.md`, loads *only* the 1–2 relevant modules, answers the prompt, and reports `FILES_READ`.
   - **Baseline**: Answers the exact same prompt with no access to the skill directory.
2. Verify selective retrieval: each with-skill run should load only 1–3 modules and perform 0 web searches.

## Step 3: Grade Against Assertions & the 7-Dimension Rubric

Evaluate each output strictly (require concrete evidence for every `PASS`; never give the benefit of the doubt):

1. **Accuracy**: Facts, numbers, and domain mechanics match verified evidence.
2. **Decision Quality**: Choices reflect the package's decision frameworks and trade-offs.
3. **Completeness**: Critical domain elements and checklists are satisfied.
4. **Practicality**: Output is immediately usable, specific, and tailored (not generic theory).
5. **Efficiency**: Completed by loading only 1–3 relevant modules without redundant web searches.
6. **Edge-Case Handling**: Unusual constraints or traps were handled cleanly.
7. **Knowledge Utilization**: The output demonstrably used non-obvious insights from the package rather than generic LLM defaults.

## Step 4: Fix Weaknesses & Record `evals/benchmark.json`

Analyze any failed assertions, hallucinations, or extra insights discovered during the A/B run:
- **Missed a domain rule?** Move critical gotchas into `SKILL.md` or sharpen `INDEX.md` trigger keywords.
- **Generic output?** Replace abstract prose in `references/` with concrete decision tables, scripts, checklists, or annotated examples.
- **Loaded too many files?** Split oversized references (>300 lines) and clarify `INDEX.md` boundaries.
- **Baseline spotted a useful nuance?** Promote it into `references/` and `LEARNINGS.md` via `expertise_cli.py learn`.

Save the verified summary to `evals/benchmark.json` (read automatically by `expertise_cli.py list` and `validate`). Only mark the package **Ready** when all assertions pass and `expertise_cli.py validate` exits `0`.
