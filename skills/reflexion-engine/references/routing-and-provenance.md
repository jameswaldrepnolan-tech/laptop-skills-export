# Routing, Provenance & Anti-Bloat Reference

## 1. Promotion & Recurrence Gate
- **1st sighting (low/medium severity)**: Store in `.agents/debrief/candidates.json` (`recurrence_count: 1`). Do NOT add to `AGENTS.md`.
- **≥2nd sighting OR high severity** (data loss, secret leak, weakened test assertion, broken prod deploy): Eligible for promotion via HITL diff approval.
- **One-off typo / transient network flake / unverified guess**: Discard immediately.

## 2. Anti-Smell Gate (`arXiv:2606.15828`)
Before proposing any edit to `AGENTS.md`:
1. Line budget: warn ≥150 lines, block ≥200 lines unless paired with a 1-in/1-out prune.
2. Zero **Lint Leakage** (formatting/indent/imports → linter/hook).
3. Zero **Skill Leakage** (multi-step workflows → `SKILL.md` / `expertise-engine`).
4. Zero **Conflicting Instructions** (replace/merge existing rules; never append contradictions).
5. Zero **Blind References** (every file link needs a 1-line "why/when to read" pitch).

## 3. Antigravity Target Hygiene
- **Hooks (`.agents/hooks.json`)**: Pair critical `PreToolUse`/`PostToolUse` hooks with a git pre-commit or CI fallback (IDE desktop builds may not fire hooks). Always add a re-entrancy env guard (`DEBRIEF_HOOK_ACTIVE=1`) to `Stop` hooks.
- **Rules (`.agents/rules/*.md`)**: Keep flat in `.agents/rules/`, snake_case `trigger:`, quote globs starting with `*`.
- **`expertise-engine`**: Route cross-repo domain lessons via `expertise_cli.py learn` + `update_skill`.
