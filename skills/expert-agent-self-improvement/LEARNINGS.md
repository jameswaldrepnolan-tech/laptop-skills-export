# Agent Session Post-Mortem & Self-Improvement Systems — Learnings Log

Capture only durable, non-obvious discoveries from real execution. Promote to `[VERIFIED]` only when backed by concrete verification (passing check, observed outcome, or primary source).

## Verified Learnings

### 2026-11-29 — `[VERIFIED]` Graceful fallback when transcript.jsonl is absent or unflushed
- **Pattern / Failure Mode**: In fresh Antigravity Cloud VM sessions, transcript.jsonl may not yet exist on disk at .system_generated/logs/transcript.jsonl.
- **Rule / Correction**: debrief_cli.py mine must gracefully fall back to git log/git diff and user-provided error logs instead of failing when transcript.jsonl is absent.
- **Evidence**: Directly verified on this Cloud VM where .system_generated/logs/transcript.jsonl returned ENOENT mid-session.

### 2026-11-29 — `[VERIFIED]` Guard Stop hooks against re-entrancy and file-edit hooks against shell bypass
- **Pattern / Failure Mode**: Stop hooks that invoke an agent/CLI without a re-entrancy env flag can recurse infinitely; PreToolUse file-edit matchers can be bypassed via shell commands (sed -i, mv, python -c).
- **Rule / Correction**: Always set a re-entrancy guard env var (e.g., DEBRIEF_HOOK_ACTIVE=1) in Stop hooks, and pair file-edit PreToolUse hooks with git pre-commit / CI checks for defense in depth.
- **Evidence**: Identified during offline A/B eval case 2 and verified against Antigravity command-hook execution semantics.

## Active Hypotheses

*(Tentative observations awaiting real-world validation — tag `[HYPOTHESIS]`.)*
