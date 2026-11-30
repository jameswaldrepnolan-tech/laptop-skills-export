# Workflow: Scoped Recall, Remembering & Session Handoff

## 1. Before Editing Files in a Repo with `.agents/memory/`
```bash
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py recall --repo . --files "<file1,file2>"
```
*(Omit `--files` to auto-match against current `git status` modified files.)* Read only the returned ADRs and Landmines.

## 2. Recording a New Decision or Landmine
Whenever a non-obvious architectural choice is finalized or a painful repo-specific landmine is uncovered:
```bash
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py remember --repo . \
  --type decision --title "<Title>" --summary "<1-line rule>" \
  --rationale "<Why this choice was made>" --globs "<path/glob/**>"
```

## 3. Generating a Pre-`/compact` or End-of-Day Handoff
```bash
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py handoff --repo . \
  --goal "<Current objective>" --done "<Verified completed work>" \
  --next "<Exact next step>" --blockers "<Open questions or none>"
```

## 4. Periodic Drift Check
```bash
python3 ~/.gemini/skills/repo-cortex/scripts/cortex_cli.py drift --repo .
```
Update or archive any `[DRIFTED]` or `[ORPHANED]` entries so institutional memory never goes stale.
