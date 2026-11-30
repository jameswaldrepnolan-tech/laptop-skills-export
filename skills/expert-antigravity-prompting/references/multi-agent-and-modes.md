# Subdomain: Multi-Agent Orchestration, Slash Commands & Execution Modes

**Last Verified**: 2026-11-28 | **Scope**: Choosing the right Antigravity slash command, orchestration pattern, CLI execution mode, and safety guardrails.

## Slash Command & Orchestration Decision Table

| Command / Pattern | Horizon | Best For | Key Mechanism |
| :--- | :--- | :--- | :--- |
| **`/grill-me`** | Minutes | Ambiguous specs, architecture decisions | Interactive Q&A interview before any implementation |
| **`/plan`** | Minutes | Complex multi-file changes | Produces reviewable Implementation Plan artifact; pauses for approval before edits |
| **`/goal`** | Minutes–Hours | Well-defined long-running tasks | Runs autonomously to completion without intermediate pauses |
| **Background Subagents** | Seconds–Minutes | Focused side tasks (research, tests, `/browser`) | Runs asynchronously and reports back to parent agent |
| **`/boost`** *(paid)* | Seconds–Hours | **Depth**: hard bugs, race conditions, algorithms, tight refactors | Iterative implement → challenge → fix → verify loop across isolated contexts |
| **`/swarm`** | Minutes–Hours | **Breadth**: independent parallel work across files/packages/tests | Named workers + dedicated `@verifier` on a live message board |
| **`/teamwork`** *(paid)* | Hours–Days | Multi-milestone projects, repo migrations, deep research | Upfront scoping interview + Sentinel/Orchestrator + milestone audit gates |
| **`/run-workflow`** | Variable | Repeatable scripted multi-agent pipelines | `phase()`, `agent()`, `parallel()`, `pipeline()`, `await trajectory()` |
| **`/schedule`** | Delayed/Cron | Recurring checks or delayed one-shot runs | Cron or delayed execution |

## CLI Execution Modes (`Shift+Tab` to Cycle)

Cycle live mid-session (`default > accept-edits > auto > plan`) or pass `--mode=<mode>`:

| Mode | File Edits | Shell Commands | Best For |
| :--- | :--- | :--- | :--- |
| **`default`** | Interactive diff approval (`1` accept, `2` reject, `Tab` reject+instruct, `f` full diff) | Prompts for approval | Sensitive code, careful refactors |
| **`accept-edits`** | Auto-approved inside workspace (including subagents) | Prompts for approval | Trusted iteration while guarding shell |
| **`auto`** *(default where supported)* | Auto-approved inside workspace | Runs in OS sandbox; safe host commands auto-evaluated; irreversible actions prompt | High-velocity autonomous dev |
| **`plan`** | Read-only exploration + plan artifact | Read-only | Unfamiliar codebases, complex designs |

## Guardrails Priority & Headless Automation

- `[PROVEN]` **Permissions priority**: Conflicting rules always evaluate **`Deny > Ask > Allow`** across `read_file`, `write_file`, `command`, `read_url`/`execute_url`/`download_url`, and `mcp`.
- `[PROVEN]` **Standing Deny rules**: Always protect destructive paths regardless of mode (`command(rm -rf)`, `command(sudo)`, `write_file(.git/)`, `write_file(~/.ssh)`).
- `[PROVEN]` **Headless one-shot CLI**: Use `agy -p "<prompt>"` for git hooks, CI scripts, and shell pipelines.

## Edge Cases & Failure Modes

- **Using `/swarm` for tightly coupled bugs**: Workers collide on shared logic. *Fix*: Use `/boost` for depth, `/swarm` for separable breadth.
- **Expecting `sandbox` in `Shift+Tab`**: Sandbox is an OS containment setting (`--sandbox` or `enableTerminalSandbox: true`), not a mode (`auto` enables it automatically).
- **Pending edit stalls**: In `default` mode, pressing `Esc` does NOT dismiss a pending file edit preview; accept (`1`), reject (`2`), or press `Shift+Tab` to switch to `accept-edits`/`auto`.

## Primary Sources

- [Teamwork Agent Teams | Google Antigravity Docs](https://antigravity.google/docs/teamwork/) — Decision comparison across Subagents, `/boost`, `/swarm`, and `/teamwork`.
- [Choose an Execution Mode | Google Antigravity Docs](https://antigravity.google/docs/cli/modes/) — `default`, `accept-edits`, `auto`, `plan`, and common mistakes.
- [Dynamic Workflows (`/run-workflow`) | Google Antigravity Docs](https://antigravity.google/docs/dynamic-workflows/) — Script building blocks.
- [Verification and Guardrails | Google Antigravity Docs](https://antigravity.google/docs/learn/verification-and-guardrails/) — `Deny > Ask > Allow`, sandbox, and surface guardrails.
