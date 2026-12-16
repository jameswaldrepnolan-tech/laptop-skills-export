# Reference: Token-Efficient Knowledge Architecture

Use this reference when designing, splitting, or auditing a subject expertise package (`expert-<subject-slug>`).

## 1. Progressive Disclosure (Three-Level Loading)

Every expertise package follows the open Agent Skills specification (`agentskills.io`) to minimize context bloat:

| Level | Files | Budget | When Loaded |
| :--- | :--- | :--- | :--- |
| **Level 1 (Metadata)** | `SKILL.md` YAML frontmatter (`name` + `description`) | ~100 tokens | Always in system discovery list |
| **Level 2 (Core Router)** | `SKILL.md` body + `INDEX.md` | `SKILL.md` < 250 lines ideal (500 max); `INDEX.md` < 150 lines | When the subject activates |
| **Level 3 (On-Demand Modules)** | `references/`, `workflows/`, `templates/`, `examples/`, `LEARNINGS.md` | < 300 lines per file | Only the 1–3 files relevant to the active task |

## 2. Standard Subject Package Layout

```text
~/.gemini/config/skills/expert-<subject-slug>/
├── SKILL.md                 # Frontmatter, core principles, critical decision rules, gotchas, router
├── INDEX.md                 # Searchable keyword/situation map to every file
├── LEARNINGS.md             # Verified post-execution discoveries, corrections, hypotheses
├── references/              # One focused file per subdomain (<300 lines each)
│   └── <subdomain>.md
├── workflows/               # Task-specific step-by-step procedures & quality checklists
│   └── <task>.md
├── templates/               # Reusable deliverable templates
│   └── <deliverable>.md
├── examples/                # High-quality annotated examples (showing WHY choices work)
│   └── <example>.md
└── evals/
    ├── evals.json           # Realistic test prompts + objective assertions
    └── benchmark.json       # Verified A/B pass-rate summary
```

## 3. Content Placement Rules

- **Put in `SKILL.md`**: Trigger description, 5–8 non-negotiable operating principles, critical decision rules that apply to *every* task in the domain, high-impact gotchas, and pointers to `INDEX.md` / `workflows/`.
- **Put in `references/`**: Subdomain deep dives, empirical benchmarks, consensus vs. debate, edge cases, and source links. If a file exceeds ~300 lines, split it by subtopic and add a short table of contents.
- **Put in `workflows/`**: Repeatable multi-step procedures and pre-delivery quality checklists.
- **Put in `templates/`**: Concrete output skeletons (agents pattern-match templates far more reliably than prose descriptions).
- **Put in `examples/`**: Annotated good (and optionally bad-vs-good) examples explaining *why* expert choices were made.
- **Put in `LEARNINGS.md`**: Proven execution discoveries, mistakes + corrections, and tagged `[HYPOTHESIS]` notes.

## 4. Retrieval Discipline

- Keep all file references **one level deep** from `SKILL.md` or `INDEX.md` (avoid nested chains of A -> B -> C).
- Every row in `INDEX.md` must specify:
  1. Relative path
  2. One-line scope description
  3. Concrete trigger keywords & user situations ("Load when...")
- On any task, load `INDEX.md` first, pick the minimum set of files needed, and stop loading.

## 5. Agent Skills Specification Constraints

Validated automatically by `scripts/expertise_cli.py validate`:
- `name`: 1–64 chars, lowercase `a-z`, `0-9`, `-` only; no leading/trailing/consecutive hyphens; must match parent directory name.
- `description`: 1–1,024 chars, non-empty; describes both capability and trigger contexts.
- All relative markdown links in `SKILL.md` and `INDEX.md` must resolve to existing files.
