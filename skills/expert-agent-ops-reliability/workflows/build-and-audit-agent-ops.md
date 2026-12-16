# Workflow: Build & 12-Point Audit for Antigravity Agent-Ops Plugins

Use this workflow whenever building or updating an automatic Antigravity reliability plugin (`skill-studio`, `proof-engine`, `reflexion-engine`, `repo-cortex`, or similar).

## Build Steps

1. **Confirm Zero Name Collisions**: Query Antigravity's `GetAllPlugins` RPC (or `agy plugin list`) and confirm no existing plugin uses the target `name` or directory slug.
2. **Scaffold Plugin Root**: Create `~/.gemini/config/plugins/<dir>/` containing ONLY used files: `plugin.json`, `hooks.json`, `rules/AGENTS.md`, `skills/<name>/SKILL.md`, and `scripts/`.
3. **Implement Zero-Dependency Python Engine**: Use Python 3 stdlib only, Windows-safe atomic writes (`tempfile + fsync + retry os.replace`), secret scanning before every write, and fail-open JSON hook stdout.
4. **Author Lean Always-On Rules (`rules/AGENTS.md`)**: Keep each plugin's `AGENTS.md` under 45 lines (`<2.5 KB`), plain Markdown with NO frontmatter, focused exclusively on automatic triggers and plain-English user communication.
5. **Write Automated Unit & Integration Tests**: Cover normal paths, edge cases, Windows `cmd /c` hook execution with synthetic camelCase JSON payloads, corrupt-state recovery, secret redaction, and `Stop` loop-breaker guards.
6. **Live-Verify Plugin Discovery**: Query `GetAllPlugins` and `agy plugin list` to prove Antigravity discovered the plugin enabled with its exact `skills`, `rules`, and `hooks` (`hooksJson` non-empty).

## 12-Point Pre-Delivery Quality Checklist

- [ ] **1. Manifest Compliance**: `plugin.json` contains ONLY allowed Antigravity fields (`name`, `displayName`, `description`, `version`, `author`, `suggestedPrompts`, optional `logo`), `suggestedPrompts` has <=3 items, and `name` is globally unique.
- [ ] **2. Root `hooks.json` Placement**: `hooks.json` sits directly at `<plugin_dir>/hooks.json` (never `hooks/hooks.json`).
- [ ] **3. Event Shape Compliance**: `PreToolUse`/`PostToolUse` use grouped `[{"matcher", "hooks"}]`; `SessionStart`/`PreInvocation`/`PostInvocation`/`Stop` use flat handler arrays.
- [ ] **4. Windows `cmd /c` Live Smoke Test**: Every hook command executes via `cmd /c` from the plugin root, exits `0`, emits valid single-object camelCase JSON to stdout, and completes in `<500ms`.
- [ ] **5. Loop-Proof `Stop` Guard**: Any `Stop` hook immediately returns `{}` on `continuationActive == true`, any `terminationReason != "NO_TOOL_CALL"`, or `reminded_count >= 1`.
- [ ] **6. Fail-Open Discipline**: Malformed stdin, missing files, or exceptions never emit stack traces to stdout; hooks return `{}` cleanly and log diagnostics to a separate log file.
- [ ] **7. Windows-Safe Atomic Persistence**: All JSON/Markdown state writes use same-directory temp file + `fsync` + retry `os.replace`.
- [ ] **8. Secret & PII Hygiene**: Every persisted state/memory/learning entry passes secret regex redaction; zero hardcoded secrets exist in plugin files.
- [ ] **9. Zero Git Pollution**: Automatic session/repo memory writes outside tracked git repositories (`~/.gemini/antigravity/agent-ops/`) unless the user explicitly exports.
- [ ] **10. Rules Budget Hygiene**: Every `rules/AGENTS.md` is `<2.5 KB` and aggregate always-on rules stay well under 70% of Antigravity's 20,000-token budget.
- [ ] **11. Live Runtime Discovery**: `GetAllPlugins` confirms `disabled: false`, `isGlobal: true`, non-empty `skills`, `rules`, and `hooksJson`.
- [ ] **12. Full Test Suite Green**: Every unit, integration, and live-hook test passes with non-zero test count verified.
