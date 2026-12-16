# Execution Learnings & Verified Domain Traps

Track counterintuitive findings, recent cycle policy shifts, and eval-discovered nuances here.

## 2026-11-28 — Initial Research Discoveries

- **[PROVEN] Common App Additional Information Cap Cut More Than Half**: Common App reduced the Additional Information box from 650 words down to **300 words** and introduced a separate **250-word Challenges & Circumstances** box. Legacy advice telling students to put a 500-word explanation or extra essay in Additional Information is now outdated and breaks character/word limits.
- **[PROVEN] Common App Explicitly Defines Substantive AI Writing as Fraud**: Under Common App terms covering 1,000+ colleges, submitting substantive AI-generated essay output as one's own work constitutes application fraud (grounds for admission rescission or expulsion). Programs like Taco Bell Live Más additionally reserve rights to inspect working drafts and demand supervised writing samples.
- **[PROVEN] Vanderbilt Does Not Track Demonstrated Interest**: Unlike many private universities, Vanderbilt explicitly states it does not track demonstrated interest (campus visits/emails). Flattering tour-guide "Why Us" phrasing earns zero credit; essays must prove concrete community contribution under Vanderbilt's "positive advocacy" model.
- **[PROVEN] Live Más Ignores GPA/Test Scores and Requires a Last-12-Month Action Proof**: Many students waste 45 seconds of their 2-minute Taco Bell Live Más video reciting high school resumes or childhood backstory. Official criteria explicitly require **one concrete action taken in the past 12 months** toward your passion plus what you learned.
- **[PRACTITIONER] Em-Dashes Are a High-Frequency LLM Tell**: Even when banned vocabulary (`delve`, `tapestry`, `foster`) is removed, repeated em-dashes (`—`) immediately trigger "AI-edited" intuition in veteran admissions readers. Enforcing a strict 0-em-dash policy cleanly eliminates that structural tell.

## 2026-11-28 — Offline A/B Eval Insights

- **[PROVEN] Baseline Models Miss 2025-2026 Common App Box Restructuring**: In offline A/B testing, the baseline model missed both the **300-word Additional Information cap** (reduced from 650w) and the dedicated **250-word Challenges & Circumstances box**, misrouting injury context into Additional Info instead of quarantining it cleanly.
- **[PRACTITIONER] Video B-Roll & Copyright Safety**: Adding 2-3 brief B-roll clips showing hands-on work while avoiding copyrighted background tracks boosts authenticity on 2-minute passion videos (Live Más / Hunt) without needing studio production.

## 2026-11-29 — Authentic Student Voice Refinements

- **[PRACTITIONER] Ban Forced Metaphors, IB Level-Label Spam & AI Staging**: Real high schoolers do not write forced analogies ("fix a fence with a hammer", "building a cleaner machine", "redraw the map") or repeat "Standard Level / Higher Level" before every IB course name. Combine `expert-admissions-essay-craft` with `humanizer` rules (cut `Not X, just Y`, `quietly`, `actually` spam, one-line dramatic closers, and stiff phrasing like "evening problem sets") so scholarship essays stay strategic while reading 100% student-authored.

