---
name: prompt-master
description: Automatically apply whenever James gives a short, rough, or slightly ambiguous request — or invoke via /prompt-master when writing or improving a prompt for any AI tool — to silently extract intent, target, format, constraints, and success criteria on the first try.
---

# Prompt Master

Turns rough, short, or casual requests into crystal-clear execution on the first try—saving back-and-forth turns and wasted tokens.

## Mode A: Auto-Background (Default for Rough Requests)
When James gives a brief, casual, or slightly ambiguous request in chat:
1. Silently extract the 9 intent dimensions:
   - **Task**: specific action (convert vague verbs into concrete deliverables).
   - **Target**: where the output goes (this chat, a file, an app, or an external tool).
   - **Output format**: shape, length, structure, or filetype.
   - **Constraints**: scope limits, budget ($0 default), voice/tone, safety gates.
   - **Input & Context**: existing files, project state, and prior session decisions.
   - **Audience**: who reads it (James = plain English, zero coding jargon; customers = real human voice).
   - **Success criteria & Examples**: how we verify it worked.
2. If all critical dimensions can be inferred safely from context, execute cleanly on the first try without nagging.
3. Only if a critical choice is genuinely ambiguous (and guessing wrong would waste real work), ask at most 2-3 short plain-English questions.

## Mode B: Explicit Prompt Generation (`/prompt-master`)
When James asks to write, fix, or improve a prompt for a specific AI tool (Claude, ChatGPT, Midjourney, Cursor, video AI, etc.):
1. Confirm the target AI tool if unclear (ask at most 3 clarifying questions).
2. Prefer simple, reliable techniques (clear role, concrete constraints, examples, verification criteria) over bloated meta-frameworks.
3. Never request hidden chain-of-thought or pad with prompting theory.
4. Output:
   - A single copy-paste-ready prompt block.
   - `Target: [tool name]` and one plain-English sentence on what was optimized and why.
   - A 1-2 line setup note only if genuinely needed.
