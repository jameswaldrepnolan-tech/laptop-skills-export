# Subdomain: Prompt Patterns & Verification Loops

**Last Verified**: 2026-11-28 | **Scope**: Structuring Antigravity prompts, grounding context, and preventing hallucinations with layered verification.

## Actionable Principles

- `[PROVEN]` **Embed the verification command in the prompt**: The single highest-leverage reliability upgrade is naming the exact test, lint, build, or browser check the agent must run and pass after edits.
- `[PROVEN]` **Partition complex work into Explore → Plan → Execute**: Ask the agent to inspect how the target subsystem works and produce a reviewable implementation plan (`/plan`) before editing files.
- `[PROVEN]` **Pin exact files with `@` mentions**: Typing `@` autocompletes canonical workspace paths, narrowing reasoning boundaries and avoiding wasteful grep/find loops.
- `[PROVEN]` **Attach visual evidence for UI bugs**: Paste screenshots or screen recordings (`Ctrl+V` — PNG, JPEG, WebP, MP4, MOV, WebM, etc.) directly into the prompt box instead of describing visual layout issues in prose.
- `[PROVEN]` **Ground against primary manifests**: Reference `package.json`, `pyproject.toml`, or official docs/MCP servers so the agent doesn't invent outdated flags or nonexistent APIs.
- `[CONSENSUS]` **Specify what NOT to change**: Explicit scope boundaries (e.g., "do not modify public API signatures or loosen existing test assertions") prevent over-eager refactoring.

## 4-Layer Verification Loop

Combine fast deterministic checks with live runtime inspection:

| Layer | Catches | Antigravity Prompt Pattern |
| :--- | :--- | :--- |
| **1. Typecheck & Lint** | Syntax errors, bad imports, type mismatches | "Run `tsc --noEmit` and `eslint` (or `go vet` / `ruff`) after edits." |
| **2. Unit Tests** | Logic regressions, data-transform bugs | "Write/update unit tests first; run `npm test` / `pytest` and iterate until green." |
| **3. Live Browser Check** | Blank renders, broken layouts, 404s, console errors | "Start the dev server and use `/browser` to verify zero console errors and no horizontal overflow on desktop and mobile." |
| **4. Independent Review** | Weakened assertions, missed edge cases, scope creep | "Inspect test diffs first in Review (`/diff`), or use `/swarm` with a cross-model `@verifier`." |

## Consensus vs. Disagreements

- **Consensus**: Verification-first prompts + Explore→Plan→Execute outperform long, overly rigid step-by-step micro-instructions because modern agentic models reason better when given clear goals, constraints, and pass/fail checks.
- **`[DEBATED]` One-shot vs. iterative prompting**: Some practitioners prefer mega-prompts with every detail upfront; official Antigravity guidance favors `/grill-me` or `/plan` upfront so ambiguities are resolved before code edits begin.
- **Outdated / Superseded Advice**: Repeating "think step by step" or pasting entire files into chat (replaced by `@path` mentions, `/plan`, and `/boost`).

## Edge Cases & Failure Modes

- **Silently weakened tests**: Agent passes a failing test by editing or deleting the assertion. *Fix*: Explicitly forbid loosening assertions and review test diffs first.
- **Unit tests pass but UI is broken**: Mocks hide DOM/CSS/WebGL/asset bugs. *Fix*: Always add a `/browser` check for frontend tasks.
- **No test suite exists yet**: Direct the agent to write a minimal reproduction test *before* implementing the fix.

## Primary Sources

- [CLI Best Practices | Google Antigravity Docs](https://antigravity.google/docs/cli/best-practices/) — Explore→Plan→Execute, verification loops, `@` mentions, visual evidence.
- [Verification and Guardrails | Google Antigravity Docs](https://antigravity.google/docs/learn/verification-and-guardrails/) — 4-layer verification, failure modes unit tests miss, anti-hallucination habits.
- [Prompting and Interaction | Google Antigravity Docs](https://antigravity.google/docs/cli/prompting/) — Multiline (`Shift+Enter`, `Ctrl+J`, `\`), `$EDITOR` (`Ctrl+G`), media pasting.
