# Smart Auto-Pipeline & Auto-Learn Workflow

Run this workflow automatically whenever drafting, rewriting, or polishing written content for James across any project.

## Phase 1: Route the Gear & Load Only What's Needed

1. Classify the deliverable into one of the 3 Gears:
   - **Gear 1 (Casual / Social):** Reels scripts, social posts, hooks, captions, casual DMs, humor pieces.
   - **Gear 2 (Polite / Emails):** Coach emails, recommender asks, admissions emails, cold outreach, business emails. (Run mandatory Gmail + iCloud Mail prior-contact check first.)
   - **Gear 3 (Polished / Essays):** College supplements, merit portals, scholarships, formal statements. (Load `expert-admissions-essay-craft` + workspace locked facts first; respect strict zero-AI rules.)
2. Load [references/voice-fingerprint-and-gears.md](../references/voice-fingerprint-and-gears.md) and check [LEARNINGS.md](../LEARNINGS.md) for recent voice upgrades.
3. **Hook Trigger (Mandatory Whenever a Piece Needs a Hook):** If the deliverable needs an opening hook, subject line, first line, headline, or first-3-second video opener, load [references/human-hook-craft.md](../references/human-hook-craft.md) and apply the Gear-specific delivery rule:
   - **Gear 1 (Social / Reels / Ads / Landing Pages):** Deliver **3 distinct data-backed hook options** (different psychological mechanisms; stack Visual + On-Screen Text + Spoken Audio for video) + highlight the **#1 pick** with a 1-line reason.
   - **Gear 2 (Emails / Outreach / Cold Calls):** Put the **single best hook** straight into the draft (1-4 word peer-like subject line + zero-template signal-based first line; respects their time).
   - **Gear 3 (Essays / Scholarships / 2-Min Videos):** Put the **single best hook** straight into the draft (drops straight into a specific, grounded human moment; zero dramatic "essay theater").
   - Run the **5-Second Human Hook Quality Gate** (zero fake hype / bro-marketing, read-aloud check, concrete specificity, honest payoff, gear boundary check) before shipping.

## Phase 2: Draft in James's Voice

1. Write directly in the selected Gear using the balanced 5-trait signature (dry wit scaled to Gear, short punchy lines, self-aware humility, natural flow, grounded specifics).
2. Enforce all universal hard bans immediately: zero em-dashes (`—` / `--`), zero AI staging (`Not X, just Y`, dramatic one-line closers, forced triads), zero AI buzzwords.

## Phase 3: Mandatory Deep Anti-AI Scrub (`humanizer`)

1. Apply the `humanizer` skill (§1-§26 pattern check + the **5-Move Deep Human Rewrite Protocol** in `humanizer/references/anti-ai-forensics.md`) to every draft before showing it to James.
2. Run `python "~/.gemini/config/skills/humanizer/scripts/score_human.py"` on Gear 2/3 drafts and require `verdict == "PASS"` (`score <= 10`, `burstiness_stdev >= 6.0`, zero participial-tail spam, zero formulaic paragraph openers, zero wrap-up-bot endings, zero dropped facts).
3. Verify that removing AI tells did not flatten James's natural rhythm or drop any factual detail.

## Phase 4: Conditional 3-Expert Audit (High-Stakes Pieces)

Trigger the full **3-Expert Audit** automatically for **all Gear 3 essays/scholarships**, **major Gear 1 scripts/launches**, and **high-stakes Gear 2 emails** (coaches, admissions, recommenders, big outreach). Skip for quick casual DMs or routine short replies so speed stays high.

1. **Audience / Goal Critic:** Checks prompt/goal alignment, specificity, persuasion/clarity, and zero-overlap rules (for college packets).
2. **Pro Humanizer & James-Voice Critic:** Checks alignment against [references/verified-human-samples.md](../references/verified-human-samples.md) and [LEARNINGS.md](../LEARNINGS.md), ensuring zero em-dashes, zero AI tells, and proper Gear boundaries.
3. **Fact & Integrity Checker:** Verifies every real-world fact, number, timeline, and locked constraint (no invented scenes, no inflated claims, no AI mentions in college/scholarship writing).

## Phase 5: Automatic Self-Improvement (Auto-Learn Protocol)

Whenever James:
- Edits or corrects a draft (`"nah I'd say it like this"`, `"too formal"`, `"make it punchier"`), OR
- Drops a raw thought, joke, or real writing sample (`"save this to my voice"`, `"this is how I think"`):

1. **Verify Human Provenance:** Confirm the phrasing came directly from James (never log AI-generated text).
2. **Extract the Durable Pattern:** Identify the exact phrasing habit, humor move, or boundary and which Gear(s) it applies to.
3. **Update Silently:** Append the new rule to [LEARNINGS.md](../LEARNINGS.md) (and, if it's a strong raw quote, add it to [references/verified-human-samples.md](../references/verified-human-samples.md)) without interrupting James or bloating `GEMINI.md`.
4. **Dedup & Hygiene:** Never store secrets/PII, and merge duplicate patterns rather than repeating them.
