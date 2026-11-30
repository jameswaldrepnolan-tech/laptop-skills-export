# Proof Engine — Verified Learnings

## Verified Learnings

### 2026-11-29 — `[VERIFIED]` Check both staged and unstaged git diffs
- **Pattern / Failure Mode**: Running only `git diff` misses staged changes (`git diff --cached`), while running only `git diff HEAD` fails in brand-new repos with no commits yet.
- **Rule / Correction**: Combine `git diff HEAD` when `HEAD` exists, falling back cleanly to `git diff` + `git diff --cached` in unborn repositories.
- **Evidence**: Verified across both committed and initial-commit git repositories.

## Active Hypotheses

*(None yet.)*
