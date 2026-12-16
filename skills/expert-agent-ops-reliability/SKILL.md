---
name: expert-agent-ops-reliability
description: >-
  Evidence-backed architecture and engineering system for building automatic,
  zero-friction Antigravity reliability systems: Config Doctor and skill A/B
  eval harnesses (skill-studio), mechanical proof-carrying coding verification
  hooks (proof-engine), anti-bloat session reflexion and learning loops
  (reflexion-engine), and staleness-aware per-repo memory (repo-cortex).
license: MIT
metadata:
  created_by: expertise-engine
  version: "1.0.0"
  last_verified: "2026-11-28"
  freshness: "high"
---

# Antigravity Agent Ops & Reliability Engineering

## How to Use This Knowledge Base (Selective Loading)

1. Read [INDEX.md](INDEX.md) first and load **only** the 1–3 modules required for the active task.
2. Check [LEARNINGS.md](LEARNINGS.md) for verified Antigravity runtime, Windows `cmd /c` hook, and silent-failure gotchas.
3. Apply rules directly into plugin manifests, `hooks.json`, `rules/AGENTS.md`, Python CLIs, and eval harnesses — never lecture on theory.
4. Do not re-search settled Antigravity customization or reliability fundamentals; verify only new runtime schema changes.
5. Before shipping any reliability plugin or customization, run the 12-point audit workflow in [workflows/build-and-audit-agent-ops.md](workflows/build-and-audit-agent-ops.md).

## Core Operating Principles

- **One Coherent Plugin Per System, Always Auto-Loaded `[PROVEN]`**: Install each reliability system as its own global plugin under `~/.gemini/config/plugins/<name>/` (enabled by default, no manual commands required) so users can toggle each system independently without all-or-nothing breakage, while keeping each plugin 100% self-contained with zero cross-plugin Python import dependencies.
- **Mechanical Hooks Over Model Promises `[PROVEN]`**: Never rely on an agent's text claim ("I checked the config", "tests passed"). Enforce verification mechanically through lifecycle hooks (`SessionStart`, `PostToolUse`, `Stop`) backed by deterministic exit codes, working-tree hashes, and atomic proof receipts.
- **Fail-Open, Sub-200ms, Loop-Proof Hooks `[PROVEN]`**: Antigravity hooks run synchronously via `cmd /c` on Windows (`sh -c` on Unix) and block the agent loop. Every hook MUST wrap execution in `try/except`, emit valid camelCase JSON to stdout, finish in `<200ms`, and check `continuationActive` + `terminationReason == "NO_TOOL_CALL"` before returning `"decision": "continue"` on `Stop`.
- **Anti-Bloat Routing & Twice-Corrected Promotion `[CONSENSUS]`**: Never dump every single-session mistake into always-on global rules (which exhausts Antigravity's 20,000-token rules budget and triggers lost-in-the-middle drift). Route domain lessons to `expert-*/LEARNINGS.md`, repo quirks to `repo-cortex`, and promote global rules/hooks only after `>=2` deduplicated occurrences (`Jaccard < 0.75`) or explicit user confirmation.
- **Zero-Pollution Per-Repo Memory `[CONSENSUS]`**: Store canonical per-repo `cortex.json` and auto-generated `SUMMARY.md` (`<=120` lines, `DO NOT EDIT`) under `~/.gemini/antigravity/agent-ops/repos/<repo-id>/` using Windows-safe atomic writes (`temp + fsync + retry os.replace`) so opening a repo never dirties `git status` or leaks secrets/PII into commits.
- **Benchmark Skills Like Code `[PROVEN]`**: Validate every skill with isolated offline A/B subagent runs (with-skill vs. baseline, fixed model), grading both objective assertion pass rate and trajectory efficiency (`1–3` modules loaded, `0` redundant web searches).

## Critical Decision Rules

| Situation | Decision / Default | Escape Hatch / Exception |
| :--- | :--- | :--- |
| Native plugin needs lifecycle hooks | Place `hooks.json` directly at `<plugin_dir>/hooks.json` (never `hooks/hooks.json`) | Only imported Claude/Gemini extensions stage `hooks/hooks.json` via `agy plugin install` |
| Writing hook commands for Windows + Unix | Use `python scripts/hook.py <event>` (relative to plugin root; zero third-party deps) | Never use `./script.sh` or bare `.py` file associations under Windows `cmd /c` |
| `Stop` hook detects unverified code edits | Return `{"decision":"continue","reason":"..."}` **at most once** when `terminationReason == "NO_TOOL_CALL"` and `continuationActive == false` | Always return `{}` on `USER_CANCELED`, `ERROR`, `MAX_INVOCATIONS`, `continuationActive == true`, or non-code turns |
| Session hits friction/retry or user correction | Classify scope: domain -> `expert-*/LEARNINGS.md`; repo -> `repo-cortex`; cross-project -> `reflexion/queue.json` proposal | Auto-write only secret-scanned, deduplicated (`Jaccard < 0.75`) entries; require `>=2` sightings for global rule promotion |
| Repo memory needs fast startup briefing | Auto-index on `SessionStart` if missing or stale (`git HEAD` + manifest hashes changed), inject `<=20`-line briefing | Skip indexing if workspace is empty, filesystem root, or home directory itself |
| Rule files approach context limits | Keep each plugin's `rules/AGENTS.md` under 45 lines (`<2.5 KB`); audit total rules under 70% of 20,000-token budget | Move detailed procedures to `skills/<name>/SKILL.md` and `references/` (progressive disclosure) |

## High-Impact Gotchas & Common Failure Modes

- **Silent Plugin & Field Drops**: Two plugins with the same `plugin.json` `"name"` silently drop the second plugin; unknown top-level keys in `plugin.json` are silently discarded; `hooks/hooks.json` in a native plugin is silently ignored.
- **Hook Event Schema Mismatch**: `PreToolUse` and `PostToolUse` MUST use grouped `[{"matcher": "...", "hooks": [...]}]`, whereas `SessionStart`, `PreInvocation`, `PostInvocation`, and `Stop` MUST use flat handler arrays `[{"type": "command", "command": "..."}]`. Mixing these silently breaks hooks.
- **Infinite `Stop` Hook Loop**: Returning `{"decision": "continue"}` without checking `continuationActive` and a per-turn reminder counter traps the agent forever.
- **Vacuous "Tests Passed" Illusions**: `pytest` returning exit code `5` (0 tests collected), Jest/Vitest printing "no tests found", editing code *after* the last passing test, or weakening existing assertions creates false green signals.
- **Stray Stdout Breaking Hook JSON**: Any `print()` debug line or unhandled traceback on stdout invalidates the hook JSON response. Always suppress/redirect internal output and emit exactly one JSON object.
- **Direct File Overwrites on Windows**: Plain `open(..., "w")` truncates JSON stores on crash and triggers `PermissionError` under Defender/indexer locks. Always use same-dir temp file + `fsync` + bounded retry `os.replace`.

## Quick Module Router

- **Full Knowledge Map**: [INDEX.md](INDEX.md)
- **Verified Runtime Learnings**: [LEARNINGS.md](LEARNINGS.md)
- **End-to-End Build & 12-Point Audit Workflow**: [workflows/build-and-audit-agent-ops.md](workflows/build-and-audit-agent-ops.md)
- **Plugin Blueprint Template**: [templates/antigravity-plugin-blueprint.md](templates/antigravity-plugin-blueprint.md)
- **Annotated Safe Stop Hook Example**: [examples/safe-stop-hook-pattern.md](examples/safe-stop-hook-pattern.md)
