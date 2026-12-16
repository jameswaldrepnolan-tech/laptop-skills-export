# Learnings Log — Antigravity Agent Ops & Reliability Engineering

Append verified discoveries via `expertise_cli.py learn` after real builds, audits, or post-mortems.

## Verified Entries

### 2026-11-28 — `[VERIFIED]` Native Plugins Must Place `hooks.json` at Plugin Root
- **Pattern / Failure Mode**: Placing hooks at `<plugin_dir>/hooks/hooks.json` in a native Antigravity plugin causes Antigravity to load the plugin with `hooks: false` and zero error output.
- **Rule / Correction**: Always place `hooks.json` directly at `<plugin_dir>/hooks.json` and verify via `GetAllPlugins` that `hooksJson` is non-empty.
- **Evidence**: Official Antigravity `agy-customizations/docs/plugins.md` specification.

### 2026-11-28 — `[VERIFIED]` `expertise-engine/INDEX.md` Drifts Unless Audited
- **Pattern / Failure Mode**: Creating new `expert-*` skills on disk without updating `expertise-engine/INDEX.md` leaves 4 of 5 installed packages unlisted in the central registry table.
- **Rule / Correction**: Make Config Doctor (`skill-studio`) cross-check `~/.gemini/config/skills/expert-*` against `expertise-engine/INDEX.md` and offer safe `--fix` table synchronization.
- **Evidence**: Observed live in `~/.gemini/config/skills/` on 2026-11-28 (5 `expert-*` directories installed, only 1 listed in `INDEX.md`).

### 2026-11-28 — `[VERIFIED]` Never Hand-Edit `~/.gemini/config/config.json`
- **Pattern / Failure Mode**: Editing `config.json` directly bypasses Antigravity's live reload and risks clobbering concurrent `userSettings` or permission grants.
- **Rule / Correction**: Place global plugins in `~/.gemini/config/plugins/<dir>/` (enabled by default without touching `config.json`), and link users to `[<name>](customization://<dir>)` for toggling.
- **Evidence**: Official Antigravity `plugin/SKILL.md` lifecycle guidelines.
