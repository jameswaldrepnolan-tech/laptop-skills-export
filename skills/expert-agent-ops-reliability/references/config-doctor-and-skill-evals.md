# Reference: Config Doctor & Skill A/B Eval Harnesses (`skill-studio`)

## 1. Why Antigravity Configs Fail Silently `[PROVEN]`

Antigravity prioritizes graceful degradation: malformed customizations are frequently dropped without crashing the chat. A Config Doctor must detect every silent-drop mechanism deterministically:

| Surface | Silent Failure Mode | Deterministic Check |
| :--- | :--- | :--- |
| **Plugin Manifest (`plugin.json`)** | Unknown top-level keys are silently ignored; duplicate `name` across two plugins silently drops the second plugin; URL/absolute `logo` renders blank; >3 `suggestedPrompts` are silently truncated. | Validate strict allowlist (`name`, `displayName`, `description`, `version`, `author`, `homepage`, `repository`, `logo`, `suggestedPrompts`, `disabled`), global `name` uniqueness, relative existing logo file, prompt count `<=3`. |
| **Plugin Hooks Placement** | Native plugins with `hooks/hooks.json` instead of `<plugin>/hooks.json` load zero hooks with no warning. | Flag any `hooks/hooks.json` inside a plugin containing `plugin.json`. |
| **Hook Event Schema (`hooks.json`)** | `PreToolUse`/`PostToolUse` expect `[{"matcher":"...","hooks":[...]}]`; `SessionStart`/`PreInvocation`/`PostInvocation`/`Stop` expect flat `[{"type":"command","command":"..."}]`. Wrong nesting or invalid regex silently skips the hook. | Validate exact structure per event type, compile every `matcher` with `re.compile()`, and verify `command` script targets exist. |
| **Windows Hook Execution (`cmd /c`)** | Hooks execute via `cmd /c` on Windows with CWD = directory containing `hooks.json`. Commands starting with `./script.sh` or unquoted paths containing spaces fail silently or hang. | Flag POSIX-only `./` prefixes or `.sh` scripts on Windows; verify `python scripts/...` invocation with a live synthetic-stdin smoke test (`--live-hook-test`). |
| **Skills (`SKILL.md`)** | Missing YAML frontmatter, invalid kebab-case `name`, `name != parent_dir`, description >1024 chars, broken relative links, `SKILL.md` >500 lines, or duplicate skill names across roots. | Parse frontmatter, enforce Agentskills spec regex `^[a-z0-9]+(-[a-z0-9]+)*$`, resolve every relative markdown link, scan for secrets. |
| **Rules (`GEMINI.md`, `AGENTS.md`, plugin `rules/`)** | Per-file silent truncation at **24,000 bytes** (24 KB); aggregate always-on rules demoted to path pointers past **20,000 tokens**. | Measure byte size per rule file (`WARN >= 18KB`, `ERROR > 24KB`) and aggregate estimated tokens (`chars / 4`, `WARN >= 14,000`, `ERROR >= 19,000`). |
| **Expertise Registry Drift** | New `expert-*` directories omitted from `expertise-engine/INDEX.md`, stale TTLs (`high=30d`, `medium=90d`, `low=365d`), or missing `evals/benchmark.json`. | Cross-check filesystem vs `INDEX.md`, check TTL freshness, and offer safe `--fix` registry sync. |

## 2. Live Hook Smoke-Testing Contract `[PRACTITIONER]`

Static JSON validation catches syntax errors but misses runtime import errors, slow hooks, and stray stdout prints. Config Doctor's `--live-hook-test` must:
1. Spawn each enabled hook command from its `hooks.json` parent directory using the OS shell (`cmd /c` on Windows, `sh -c` on Unix) with a hard 3-second timeout and `AGENT_OPS_DRY_RUN=1`.
2. Pipe a realistic camelCase payload matching the event (`conversationId`, `workspacePaths`, `cwd`, `hookEventName`, plus `toolCall` for tool hooks or `continuationActive: true` for `Stop` hooks).
3. Assert: `returncode == 0`, stdout parses cleanly via `json.loads()`, elapsed time `< 1000ms` (`WARN > 500ms`), and `Stop` with `continuationActive: true` never returns `"decision": "continue"`.

## 3. Benchmarking Skills Like Code (`bench.py`) `[PROVEN]`

Frontier agent-harness benchmarks show scaffolding/skill changes swing accuracy by 10–30 points — and poorly written skills can *hurt* performance by bloating tokens or causing loops. Every skill benchmark must measure:
1. **Isolated Offline A/B Comparison**: Hold the underlying model fixed; run identical prompts with-skill (`SKILL.md` + selective `INDEX.md` modules) vs. baseline (no skill access, 0 web searches).
2. **Objective Binary Assertions**: Countable, verifiable checks per prompt (never vague "looks good"). Compute `pass_rate = passed / total` and `lift = with_skill - baseline`.
3. **Trajectory Efficiency**: Record `files_read` count (target `1–3` modules), `web_searches` (`0` for settled domain tasks), and failure/regression notes.
4. **Machine-Readable Artifact (`evals/benchmark.json`)**: Standardized schema compatible with `expertise_cli.py list` (`with_skill.pass_rate`, `baseline.pass_rate`, per-test assertion matrix, timestamp).

## 4. Sources
- Antigravity Customization System Docs (`agy-customizations/docs/{rules,skills,plugins,hooks}.md`)
- Anthropic & OpenAI Agent Eval Harness Practices (offline golden tasks, trajectory grading, cost-to-performance tradeoffs)
