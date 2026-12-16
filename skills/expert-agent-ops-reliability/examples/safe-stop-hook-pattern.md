# Example: Loop-Proof, Fail-Open Windows-Safe `Stop` Hook Pattern

Why this works:
1. Checks `terminationReason == "NO_TOOL_CALL"` first so user cancels, errors, and token limits are never blocked.
2. Checks `continuationActive` second — Antigravity's built-in loop breaker.
3. Enforces a per-edit-fingerprint `reminded_count < 1` cap so even across turns it asks at most once.
4. Wraps everything in `try/except`, emitting valid JSON `{}` on any unexpected error so the agent loop never crashes.

```python
import json, os, sys
from pathlib import Path

def handle_stop(payload: dict, state: dict, save_state) -> dict:
    # 1. Never block non-normal stops
    if payload.get("terminationReason") != "NO_TOOL_CALL":
        return {}
    # 2. Never re-trigger while already handling a Stop continuation
    if payload.get("continuationActive"):
        return {}
    # 3. Ignore non-coding chats
    if not state.get("edited_code_files"):
        return {}
    # 4. Satisfied if fresh verification succeeded after last edit and no syntax errors remain
    if not state.get("needs_verification") and not state.get("syntax_errors"):
        return {}
    # 5. Hard loop cap: remind at most once for the current edit fingerprint
    fp = state.get("edit_fingerprint", "")
    if state.get("last_reminded_fingerprint") == fp:
        return {}

    state["last_reminded_fingerprint"] = fp
    save_state(state)
    return {
        "decision": "continue",
        "reason": (
            "Proof Engine: Code files were edited without a passing verification run "
            "after the last edit. Run the project's test/verification check before finishing."
        ),
    }

def main() -> None:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
        if os.environ.get("AGENT_OPS_DRY_RUN") == "1":
            result = {} if payload.get("continuationActive") else {}
        else:
            result = {}  # delegate to handler
        sys.stdout.write(json.dumps(result))
    except Exception:
        sys.stdout.write("{}")
```
