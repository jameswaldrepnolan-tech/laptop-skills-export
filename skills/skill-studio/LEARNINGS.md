# Skill Studio — Verified Learnings

## Verified Learnings

### 2026-11-29 — `[VERIFIED]` Auto-detect global skills root across Cloud/VM and local installs
- **Pattern / Failure Mode**: Hardcoding `~/.gemini/config/skills` breaks on Antigravity Cloud/VM where skills sync to `~/.gemini/skills`.
- **Rule / Correction**: Resolve skills root from `ANTIGRAVITY_SKILLS_ROOT` → `Path(__file__).resolve().parent.parent.parent` → `~/.gemini/skills` → `~/.gemini/config/skills`.
- **Evidence**: Verified on Cloud VM where all user skills live under `/home/antigravity/.gemini/skills/`.

## Active Hypotheses

*(None yet.)*
