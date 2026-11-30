---
name: skill-studio
description: Antigravity Config Doctor and Skill Studio. Automatically use whenever creating, editing, auditing, linting, debugging, or benchmarking Antigravity skills (SKILL.md), workspace/global rules (AGENTS.md, GEMINI.md, .agents/rules/*.md), or hooks (.agents/hooks.json, ~/.gemini/config/hooks.json), or when diagnosing why a skill, rule, or hook silently failed to trigger or fire.
metadata:
    category: meta-tooling
    freshness: high
    last_verified: "2026-11-29"
license: MIT
---
# Skill Studio — Antigravity Config Doctor & Skill Workbench

Automatically protects Antigravity skills, rules, and hooks from silent failures, context bloat, and trigger collisions, and provides a reusable A/B benchmarking harness for any skill.

## When to Auto-Activate (No Slash Command Needed)

Activate automatically whenever you:
- Create, edit, or refactor any `SKILL.md`, `AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md`, or `.agents/hooks.json`.
- Debug why a rule, skill, or hook did not fire or behaved inconsistently.
- Need to measure always-on context token/line budgets or check for overlapping skill trigger descriptions.
- Want to benchmark any skill (not just `expert-*` packages) with isolated offline A/B subagents.

## Core Operating Principles

1. **Catch Silent Failures Deterministically First**: Always run `ag_doctor.py audit` after modifying any skill, rule, or hook — never eyeball YAML frontmatter, glob quoting, or JSON hook schemas.
2. **Prevent Trigger Collisions**: Every skill's `description` is its auto-routing index. Keep descriptions specific and non-overlapping so Antigravity activates the right skill automatically without ambiguity.
3. **Keep Always-On Context Lean**: Enforce the empirically backed `AGENTS.md` budget (warn ≥150 lines, hard gate ≥200 lines) and eliminate Lint Leakage, Skill Leakage, and Blind References.
4. **Verify Before Declaring Ready**: Any new or significantly changed skill should pass both `ag_doctor.py audit` (0 errors) and an isolated offline A/B eval (`workflows/audit-and-bench.md`).

## Helper CLI (`scripts/ag_doctor.py`)

Zero-dependency Python 3 CLI (auto-detects the active skills root from its own install directory, or via `ANTIGRAVITY_SKILLS_ROOT` / `--skills-root`). On Windows or local IDE/CLI, use `python` if `python3` is unavailable and resolve the script from whichever folder exists (`~/.gemini/skills/` or `~/.gemini/config/skills/`):

```bash
# Full audit of global skills + current workspace rules, AGENTS.md, and hooks
python3 ~/.gemini/skills/skill-studio/scripts/ag_doctor.py audit --workspace .

# Check trigger-description overlap/collisions across all installed skills
python3 ~/.gemini/skills/skill-studio/scripts/ag_doctor.py collisions

# Measure always-on line & token budgets in a workspace
python3 ~/.gemini/skills/skill-studio/scripts/ag_doctor.py budget --workspace .

# Scaffold a new spec-compliant Antigravity skill
python3 ~/.gemini/skills/skill-studio/scripts/ag_doctor.py scaffold <skill-name> \
  --title "<Title>" --description "<Trigger-rich description>"
```

## Critical Silent-Failure Checks Enforced

| Target | Silent Failure Mode Caught | Required Fix |
| :--- | :--- | :--- |
| `.agents/rules/*.md` | Missing frontmatter or camelCase `trigger:` (`alwaysOn`) | Use snake_case: `always_on`, `model_decision`, `glob`, `manual` |
| `.agents/rules/*.md` | Unquoted glob starting with `*` (`globs: *.ts`) | Quote globs: `globs: "**/*.ts, **/*.tsx"` |
| `.agents/rules/<sub/>` | Nested subfolder silently ignored by flat scanner | Place `.md` files directly in `.agents/rules/` |
| `.agents/hooks.json` | Legacy `~/.gemini/antigravity-cli/settings.json` or bad event schema | Use `.agents/hooks.json` or `~/.gemini/config/hooks.json`; pair critical hooks with git/CI fallback for IDE |
| `AGENTS.md` | Context Bloat (≥200 lines), Lint/Skill Leakage, Blind References | Keep <200 lines; move style to linters/hooks and workflows to skills |
| `SKILL.md` | Name/dir mismatch, >500 lines, broken relative links, secrets, trigger overlap | Fix name/links, split references (<300 lines), sharpen description |

## Module Index (Load On Demand Only)

- **Map**: [INDEX.md](INDEX.md)
- **Audit & A/B Benchmarking Workflow**: [workflows/audit-and-bench.md](workflows/audit-and-bench.md)
- **Config Invariants Reference**: [references/antigravity-config-invariants.md](references/antigravity-config-invariants.md)
- **Learnings Log**: [LEARNINGS.md](LEARNINGS.md)

## When NOT to Use

Do NOT use for general application code linting or testing unrelated to Antigravity skills, rules, `AGENTS.md`, or hooks.
