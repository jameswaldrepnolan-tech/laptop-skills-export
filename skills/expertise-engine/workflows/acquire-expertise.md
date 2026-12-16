# Workflow: Acquire Subject Expertise

Use this workflow when the user asks to become an expert in a new subject or build a reusable expertise package.

## Progress Checklist

- [ ] Step 1: Scope the subject, objective, and high-leverage subdomains
- [ ] Step 2: Check for existing local expertise and vetted GitHub skills/resources
- [ ] Step 3: Conduct targeted, high-signal research (see [../references/research-strategy.md](../references/research-strategy.md))
- [ ] Step 4: Scaffold the modular package (`expert-<subject-slug>`)
- [ ] Step 5: Synthesize actionable knowledge into modular files
- [ ] Step 6: Validate structure, budgets, and security (`expertise_cli.py validate`)
- [ ] Step 7: Run quality control evaluation ([evaluate-expertise.md](evaluate-expertise.md)) and fix gaps
- [ ] Step 8: Register the package in Antigravity and `expertise-engine/INDEX.md`

---

## Step 1: Scope the Subject

Before searching anything, define:
1. **Subject slug**: lowercase hyphenated identifier (e.g., `cold-calling-local`, `hvac-conversion-websites`). Package name will be `expert-<subject-slug>`.
2. **Practical objective**: What real deliverables or decisions will this expertise drive?
3. **Subdomains (3–6 max)**: Identify only the subdomains that materially affect execution. Skip encyclopedic trivia.
4. **Freshness sensitivity**: Does this field change rapidly (e.g., APIs, ad platforms, AI frameworks) or slowly (e.g., copywriting fundamentals, thermodynamics)? Record this so future tasks know when to refresh.

## Step 2: Check Existing Assets First

1. Run `python ~/.gemini/config/skills/expertise-engine/scripts/expertise_cli.py list` to verify no overlapping package already exists. If one exists, switch to [update-and-learn.md](update-and-learn.md) instead of duplicating.
2. Search GitHub/web briefly for existing open-source Agent Skills or authoritative practitioner guides on this subject.
3. **Security Gate**: Before reusing anything from an external repo or skill, follow [../references/security-and-trust.md](../references/security-and-trust.md) — inspect all files, never blindly run scripts, and adapt only verified high-signal patterns.

## Step 3: Targeted, High-Signal Research

Load [../references/research-strategy.md](../references/research-strategy.md) if needed. Key discipline:
- Start with 3–5 broad, high-signal queries to map authoritative primary sources (official docs, peer-reviewed studies, benchmark reports, top practitioners, real case studies).
- Narrow to the specific unanswered questions that change decisions or execution.
- Explicitly capture:
  - **Consensus** vs. **active disagreements**
  - **Outdated advice** that still circulates online
  - **Common failure modes & gotchas**
  - **Evidence tier** for every major claim (`[PROVEN]`, `[CONSENSUS]`, `[PRACTITIONER]`, `[DEBATED]`, `[HYPOTHESIS]`)
- **Stop early when diminishing returns hit**: Once top independent sources converge on the same principles and edge cases, stop searching and start synthesizing. Never dump raw browsing history.

## Step 4: Scaffold the Package

Run:
```bash
python ~/.gemini/config/skills/expertise-engine/scripts/expertise_cli.py scaffold <subject-slug> \
  --title "<Human Title>" \
  --description "<Trigger-rich description: what it does + when to use it>"
```

This creates `~/.gemini/config/skills/expert-<subject-slug>/` with the full modular structure.

## Step 5: Synthesize Actionable Knowledge

Follow [../references/knowledge-architecture.md](../references/knowledge-architecture.md) budgets:
- **`SKILL.md` (<250 lines ideal, <500 max)**: Trigger-rich frontmatter, core operating principles, critical decision rules, gotchas, and a concise pointer to `INDEX.md`. Never put the full reference encyclopedia here.
- **`INDEX.md`**: Every module in `references/`, `workflows/`, `templates/`, and `examples/` with 1-line summary + trigger keywords/situations.
- **`references/<subdomain>.md`**: One focused file per subdomain (<300 lines each). Include actionable principles, evidence-graded claims, decision tables, edge cases, and source URLs.
- **`workflows/<task>.md`**: Step-by-step execution procedures and pre-delivery quality checklists.
- **`templates/`**: Reusable deliverable templates (scripts, outlines, schemas, briefs).
- **`examples/`**: 1–2 annotated high-quality examples showing *why* expert choices were made.
- **`LEARNINGS.md`**: Initialized with any surprising discoveries or traps found during research.

**Rule of Thumb**: For every paragraph you write, ask *"Would a generalist agent get this wrong without this?"* If not, cut it.

## Step 6: Validate Structure & Security

Run:
```bash
python ~/.gemini/config/skills/expertise-engine/scripts/expertise_cli.py validate \
  ~/.gemini/config/skills/expert-<subject-slug>
```
Fix any frontmatter errors, broken relative links, line-budget violations, or secret-scan warnings before proceeding.

## Step 7: Validate Real Performance (Quality Control)

Never claim expertise just from reading. Run [evaluate-expertise.md](evaluate-expertise.md):
1. Create 2–3 realistic test tasks (including at least 1 edge case) in `evals/evals.json`.
2. Execute them using isolated offline A/B subagents (with-skill vs. baseline).
3. Grade outputs against objective assertions and the domain checklist.
4. Fix any gaps, missing decision rules, or bloated/unclear sections discovered during testing, and save `evals/benchmark.json`.

## Step 8: Register & Index

1. Register the new skill with Antigravity's `save_skill(skill_dir="~/.gemini/config/skills/expert-<subject-slug>", overwrite=True)` tool (if available) and confirm it appears in `list_skills`.
2. Add a 1-row entry to `~/.gemini/config/skills/expertise-engine/INDEX.md` under **Installed Subject Expertise Packages**.
3. Report concisely to the user: package path, subdomains covered, key decision rules learned, and eval pass results.
