---
name: human-writer
description: Auto-activates whenever writing, drafting, editing, or rewriting human-facing prose so it sounds authentically human and matches the user's personal voice. Automatically routes to specialized workflows for college Common App essays, supplemental essays, UC PIQs, scholarship essays, emails, cover letters, articles, and de-AI rewrites, enforcing a strict fact-verification gate and running deterministic stylometric audits before delivery.
metadata:
    category: writing
    freshness: high
    last_verified: "2026-11-30"
license: MIT
---

# Human Writer & Personal Essay Voice Engine

Automatically activates on **any** task that produces human-facing prose (essays, Common App, supplementals, UC PIQs, scholarship essays, emails, cover letters, articles, messages, bios, letters, speeches, or rewrites) — no manual slash command needed.

## Smart Task Auto-Router (Load ONLY What This Task Needs)

Classify the writing task immediately and read **only** the 1–2 matching files (do not load unrelated workflows):

| Detected Task | Files to Load |
| :--- | :--- |
| **College Common App, Supplemental, UC PIQ, or Scholarship Essay** | [profiles/user-voice-profile.md](profiles/user-voice-profile.md) + [workflows/college-scholarship-essay.md](workflows/college-scholarship-essay.md) |
| **General Human Writing** (email, cover letter, article, post, bio, message, letter, report) | [workflows/general-human-writing.md](workflows/general-human-writing.md) (+ [profiles/user-voice-profile.md](profiles/user-voice-profile.md) if first-person) |
| **Humanize / De-AI an Existing Draft** | Run `scripts/humanize_audit.py` first + [workflows/rewrite-and-de-ai.md](workflows/rewrite-and-de-ai.md) |
| **Calibrate Voice** (user shares new writing samples of their own) | Run `scripts/voice_profiler.py --merge` → update [profiles/user-voice-profile.md](profiles/user-voice-profile.md) |
| **Deep AI-Detection Diagnosis / Detector Science Question** | Route to `~/.gemini/skills/expert-ai-detection-humanization/INDEX.md` |

## Universal Non-Negotiable Rules (Always Active)

1. **Automatic Fact-Verification Gate**:
   - **NEVER fabricate** personal anecdotes, dates, numbers, names, club roles, awards, quotes, or outcomes.
   - Ask minimal, batched factual questions (max 3–5 crisp questions) **only** when concrete personal facts are genuinely missing and needed for authenticity.
   - **Never** ask unnecessary style/tone questions when [profiles/user-voice-profile.md](profiles/user-voice-profile.md) already defines the user's voice.
   - If the user wants a fast structural draft before answering, mark missing facts explicitly as `[VERIFY: ...]`.
2. **Hard Anti-AI-Slop Invariants**:
   - **Zero** Tier-1 excess LLM words (`delve`, `tapestry`, `pivotal`, `paramount`, `underscore`, `showcase`, `foster`, `transformative`, `groundbreaking`, `camaraderie`, `palpable`, `unspoken`, `amidst`, `grapple`, `seamlessly`, `multifaceted`, `testament`).
   - **Zero** negative parallelisms (`"not just X, but Y"`), superficial `-ing` participial tack-ons (`, highlighting...`), stock AI openers (`"In today's fast-paced world..."`), or cliché moral-bow closers (`"shaped me into the person I am today"`).
   - **Zero** adversarial evasion gimmicks (never use zero-width characters, Unicode homoglyphs, deliberate typos, or synonym-spinning).
3. **User Punctuation & Voice Anchor**:
   - Respect [profiles/user-voice-metrics.json](profiles/user-voice-metrics.json) (e.g., `0.0` em-dashes/1k, `0.0` semicolons/1k, plain lucid English without thesaurus inflation).
4. **Deterministic Pre-Delivery Audit**:
   - Before delivering any essay, cover letter, article, or draft ≥150 words, run:
     ```bash
     python3 ~/.gemini/skills/human-writer/scripts/humanize_audit.py --stdin \
       --mode <essay|academic|general> \
       --profile ~/.gemini/skills/human-writer/profiles/user-voice-metrics.json
     ```
   - Require **`PASS` (score ≥ 85)** with **0 `CRITICAL`/`HIGH` flags** before presenting the final draft.

## Helper CLIs & Index

- **Stylometric & AI-Tell Auditor**: `scripts/humanize_audit.py`
- **Personal Voice Profiler**: `scripts/voice_profiler.py`
- **Full Module Map**: [INDEX.md](INDEX.md)

> **Path Portability:** In Antigravity Cloud/VM, global skills live under `~/.gemini/skills/`. On local IDE/CLI installs, substitute `~/.gemini/config/skills/`.
