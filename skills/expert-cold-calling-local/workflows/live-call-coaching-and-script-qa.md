# Workflow: Live Call Coaching & Script Quality Assurance

Use this workflow whenever generating personalized scripts, coaching a live cold call, or auditing Cold Caller prompts.

## Part 1: Selective Retrieval During a Live Call

Never dump the entire package into a live prompt. Load **only** the 1–2 modules matching the exact call state:

1. **Stage 1 (`gatekeeper`) or Stage 2 (`opener`)** -> Load `references/gatekeeper-and-opener.md`
2. **Stage 3 (`hook`) or Stage 4 (`question`)** -> Load `references/discovery-and-revenue-leak.md`
3. **Stage 5 (`close`) or Stage 6 (`confirm`)** -> Load `references/sample-close-and-booking.md`
4. **Any detected pushback / detour** -> Load `references/objection-detours.md` (and prefer 0ms deterministic bridge lines first!)
5. **Always include** compact top rules from `SKILL.md` + up to 3 recent `[VERIFIED]` rules from `LEARNINGS.md`.

## Part 2: 8-Point Pre-Delivery Script Quality Checklist

Before finalizing any AI-generated script, live coach reply, or prompt revision, verify every single check:

- [ ] **1. No-Speech Rule**: Every spoken turn is 1–2 short sentences (ideally <= 24 words).
- [ ] **2. Zero Tech Jargon**: Contains zero banned words (`AI`, `automation`, `CRM`, `funnel`, `SaaS`, `SEO`, `digital marketing`, `lead generation`).
- [ ] **3. Mirror First**: Any reply to a prospect begins with a 3–5 word mirror/label of what they actually said.
- [ ] **4. Single Stage-Advancing Question**: Ends with ONE clear question that unlocks the next flowchart stage — never two competing questions.
- [ ] **5. No Banned Openers or "Website" on Line 1**: Never say *"website"*, *"web builder"*, *"Did I catch you at a bad time?"*, or *"How are you?"* on Line 1.
- [ ] **6. Multi-Opener + Critic >=8/10 Gate**: Generate 5 opener candidates, score with the independent Critic (`solo-call-desk/script-engine.mjs`), and rewrite anything under 8/10.
- [ ] **7. Live Micro-Commitment + 10-Sec Reminder**: Get a live *"yes"* SMS reply while on Call 1 and schedule the 10-second 30-min pre-call reminder for Call 2.
- [ ] **8. Clean Lock-In**: Confirm the exact tomorrow slot and exit warmly.

## Part 3: Post-Call Learning Triage

After a calling block or notable call outcome:
- Only log durable, reusable patterns (e.g., a new recurring objection wording or a higher-converting phrase) to `LEARNINGS.md` via `expertise_cli.py learn`.
- Tag single-call guesses as `--status HYPOTHESIS`; promote to `--status VERIFIED` only after repeat confirmation across multiple calls.
- Never log personal phone numbers, client addresses, API keys, or private PII into `LEARNINGS.md`.
