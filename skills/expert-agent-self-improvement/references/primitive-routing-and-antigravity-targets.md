# Primitive Routing & Antigravity Targets

## 1. The Golden Routing Rule

Never default to appending every lesson to `AGENTS.md`. Always route a verified lesson to the **lowest-context, highest-enforcement primitive** that solves the failure class (`[CONSENSUS]`):

| Priority | Target Primitive | When to Choose | Context Cost | Enforcement |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Regression Test / Eval Case** | Concrete code bug, edge case, or skill regression | 0 always-on tokens | 100% deterministic (CI/test) |
| **2** | **Deterministic Hook** (`.agents/hooks.json` + git/CI fallback) | Hard boundary (secrets, protected paths, formatter/linter, no-skip-tests) | 0 always-on tokens | 100% deterministic (CLI/git) |
| **3** | **Expertise Engine Learning** (`expertise_cli.py learn`) | Reusable domain knowledge, tool/API gotcha, cross-repo pattern | 0 always-on tokens (loaded on demand) | Guided via selective retrieval |
| **4** | **Scoped Rule** (`.agents/rules/<name>.md`, `trigger: glob`) | Convention or invariant scoped to specific file types/directories | Loaded only when matching files open | Advisory (high relevance) |
| **5** | **Root Rule** (`AGENTS.md`) | Repo-wide architectural invariant or critical build/test command (<200 lines total) | Always-on every turn | Advisory (decays with bloat) |
| **6** | **Discard** | One-off typo, transient network/API flake, unverified guess | 0 | None |

## 2. Antigravity Hooks: Exact Schema & Critical Platform Gotchas

### Supported Lifecycle Events (`[PROVEN]`, Antigravity Docs)
1. `SessionStart` — runs once when a new conversation starts (flat handler list).
2. `PreInvocation` — runs before each model call (flat handler list).
3. `PreToolUse` — runs before a tool executes; can **veto/block** the tool call (`matcher` regex + `hooks` array).
4. `PostToolUse` — runs after a tool completes; can auto-format, lint, or emit diagnostic warnings (`matcher` regex + `hooks` array).
5. `PostInvocation` — runs immediately after each model response (flat handler list).
6. `Stop` — runs when the execution loop terminates (flat handler list).

### Hook File Locations & Schema Rules
- **Workspace**: `<project_root>/.agents/hooks.json`
- **Global**: `~/.gemini/config/hooks.json`
- **Plugin**: `<plugin_dir>/hooks.json`
- **Legacy trap**: `~/.gemini/antigravity-cli/settings.json` is **NOT** loaded for hooks (`[PROVEN]`).
- **Handler contract**: Only `type: "command"` is supported (`sh -c` on Linux/macOS, `cmd /c` on Windows), default `timeout: 30` seconds, JSON payloads over `stdin`/`stdout`, top-level keys are hook names (not wrapped in an extra `hooks` root object).

```json
{
  "protect-migrations": {
    "PreToolUse": [
      {
        "matcher": "write_to_file|replace_file_content",
        "hooks": [
          {
            "type": "command",
            "command": "python3 .agents/scripts/protect_paths.py",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

### Critical Platform Gotcha: IDE vs. CLI Execution Gap (`[PRACTITIONER]`, Aug 2026)
Multiple independent reproductions on Antigravity IDE / 2.0 desktop builds (e.g., IDE 1.107 / v2.1.1) confirmed that `PreToolUse`, `PostToolUse`, and `Stop` hooks in `.agents/hooks.json` **execute reliably in `agy` CLI (`antigravity-cli`), but may silently fail to fire in the IDE host dispatcher**.

**Mandatory Design Mitigation for `/debrief` Engines:**
- When `/debrief` generates a critical safety/lint hook in `.agents/hooks.json`, ALSO offer a **git pre-commit / CI fallback** (or verify hook execution with a quick smoke test) so guardrails do not silently vanish for IDE users.

## 3. Antigravity Rules: Exact Constraints

- **Flat directory scan**: Only immediate `.md` children of `.agents/rules/` are auto-scanned (nested subfolders are ignored unless registered in `.agents/rules.json`).
- **Strict YAML frontmatter**: Missing frontmatter or camelCase (`alwaysOn`, `modelDecision`) causes **silent discard**. Always use snake_case `trigger:` (`always_on`, `model_decision`, `glob`, `manual`).
- **Glob quoting**: Quote any glob starting with `*` (`globs: "*.ts, *.tsx"`), or YAML parses `*` as an alias anchor.

## 4. Integrating Directly with `expertise-engine`

When a session uncovers a reusable domain lesson (not repo-specific):
1. Search existing packages: `python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py search "<keywords>"`
2. If a matching `expert-<subject>` exists, append via the secret-audited CLI:
   ```bash
   python3 ~/.gemini/skills/expertise-engine/scripts/expertise_cli.py learn \
     ~/.gemini/skills/expert-<subject> \
     --title "<Short Title>" --pattern "<Trigger failure mode>" \
     --rule "<Concrete correction>" --evidence "<Session verification>" \
     --status VERIFIED
   ```
3. Sync the updated skill with `update_skill` so it persists across Antigravity sessions.
4. If no matching package exists and the domain will recur, suggest `/expert-learn <subject>` instead of stuffing domain knowledge into repo `AGENTS.md`.

## 5. Sources

- Google Antigravity Docs, *Hooks* — https://antigravity.google/docs/hooks/
- Google AI Developers Forum (Aug 2026), *Do Antigravity IDE / 2.0 actually execute plugin hooks?* — https://discuss.ai.google.dev/t/do-antigravity-ide-2-0-actually-execute-plugin-hooks-pretooluse-posttooluse-or-is-that-cli-only-right-now/176814
- Symposium Docs, *Antigravity CLI Configuration Structure* — https://symposium.dev/design/agent-details/antigravity-cli.html
- Google Cloud Community (June 2026), *A Developer's Guide to Agent Hooks in Antigravity CLI* — https://medium.com/google-cloud/a-developers-guide-to-agent-hooks-in-antigravity-cli-4c1440febd11
