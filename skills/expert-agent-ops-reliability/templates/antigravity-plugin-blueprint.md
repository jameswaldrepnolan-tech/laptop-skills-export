# Template: Antigravity Automatic Reliability Plugin Blueprint

## Directory Layout

```text
~/.gemini/config/plugins/<plugin-slug>/
├── plugin.json
├── hooks.json
├── rules/
│   └── AGENTS.md
├── skills/
│   └── <plugin-slug>/
│       └── SKILL.md
└── scripts/
    ├── <engine>.py
    ├── hook.py
    └── test_<engine>.py
```

## `plugin.json` (Allowed Fields Only)

```json
{
  "name": "<plugin-slug>",
  "displayName": "<Human Display Name>",
  "description": "<One or two crisp sentences stating what it automates and when it helps.>",
  "version": "1.0.0",
  "author": "antigravity-user",
  "suggestedPrompts": [
    "<Starter prompt 1>",
    "<Starter prompt 2>",
    "<Starter prompt 3>"
  ]
}
```

## `hooks.json` (Strict Event Shapes)

```json
{
  "<plugin-slug>-lifecycle": {
    "SessionStart": [
      {
        "type": "command",
        "command": "python scripts/hook.py session-start",
        "timeout": 10
      }
    ],
    "PostToolUse": [
      {
        "matcher": "write_file|edit_file",
        "hooks": [
          {
            "type": "command",
            "command": "python scripts/hook.py post-tool",
            "timeout": 10
          }
        ]
      }
    ],
    "Stop": [
      {
        "type": "command",
        "command": "python scripts/hook.py stop",
        "timeout": 10
      }
    ]
  }
}
```

## `rules/AGENTS.md` (<45 Lines, No Frontmatter)

- Keep plain Markdown (no YAML frontmatter).
- State **when** the agent must run the bundled script automatically without waiting for a user command.
- Keep user-facing output in plain English (no jargon unless asked).
- Point to `skills/<plugin-slug>/SKILL.md` for full procedures.
