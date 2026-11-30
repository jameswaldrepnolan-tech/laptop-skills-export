# Workflow: College & Scholarship Essays (Voice-Matched + Fact-Verified)

Load alongside [../profiles/user-voice-profile.md](../profiles/user-voice-profile.md). For deep admissions-detection psychology, load `~/.gemini/skills/expert-ai-detection-humanization/references/admissions-and-scholarship-detection.md` only if diagnosing an existing essay or handling a sensitive policy/AI-flag question.

## Step 1: Identify Essay Type & Constraints

| Essay Type | Word Target | Structural Priority |
| :--- | :--- | :--- |
| **Common App Personal Statement** | 500–650 words | Specific lived scene(s) → honest intellectual/personal shift → grounded, understated ending. Show *how the student thinks*, not a resume summary. |
| **UC Personal Insight Questions (PIQs)** | 250–350 words | Direct, concrete, evidence-first. Skip literary throat-clearing; answer the prompt in the first 1–2 sentences with real actions and outcomes. |
| **College Supplementals ("Why Us" / "Why Major" / Community)** | 50–300 words | Hyper-specific verifiable details (actual courses, labs, professors, student groups, or real personal context). Zero interchangeable flattery. |
| **Scholarship Essays** | Per prompt (typically 250–1,000 words) | Align concrete personal track record + real stakes/goals directly to the scholarship's mission without melodrama or generic gratitude clichés. |

## Step 2: Automatic Fact-Verification Gate (CRITICAL)

**Rule: NEVER fabricate a single personal fact, anecdote, date, number, person's name, club role, project detail, quote, or outcome.**

1. Audit what the user already provided in their prompt/context.
2. **If enough verified facts exist**: Do NOT stall with unnecessary questions — go straight to drafting!
3. **If concrete facts are missing** (e.g., user says "help me write a Common App essay about my robotics club" with no specific story):
   - Ask **at most 3–5 crisp, numbered factual questions** in a single batch (never ask style/tone questions — `user-voice-profile.md` already defines their voice!).
   - Target only high-leverage concrete details:
     1. *Specific moment/scene*: What exact moment, mistake, or problem sticks in your head?
     2. *Concrete details*: Exact objects, numbers, class/project names, or people involved?
     3. *What actually changed*: What assumption did you hold before, and what do you do or think differently now (even if it's still unresolved)?
     4. *Target specifics (if Why Us / Scholarship)*: Which exact school/program/scholarship and what specific aspect drew you to it?
   - If the user asks for an immediate outline/draft before answering, mark missing facts explicitly as `[VERIFY: specific detail]` rather than inventing plausible fiction.

## Step 3: Draft in the User's Exact Voice

Apply [../profiles/user-voice-profile.md](../profiles/user-voice-profile.md) (`narrative` translation):
- **Punctuation**: Zero em-dashes (`—`), zero semicolons (`;`), zero exclamation points (`!`), zero cheesy rhetorical questions.
- **Vocabulary**: Plain, honest, lucid English. Zero Tier-1 AI words (`delve`, `tapestry`, `pivotal`, `transformative`, `camaraderie`, `palpable`, `unspoken`, `amidst`, `grapple`, `underscore`, `showcase`).
- **Rhythm**: Mix short 5–9 word grounding sentences with 18–26 word reflective/narrative sentences (target burstiness CV `0.36–0.48`). Vary paragraph lengths asymmetrically.
- **Kill All 7 Admissions-Officer Red Flags**:
  1. No "conclusion bow" (`"shaped me into the person I am today"`, `"taught me resilience, leadership, and empathy"`). End quietly on a concrete image, current habit, or open question.
  2. No thesaurus inflation above the user's natural register.
  3. No abstract epiphanies without verifiable micro-details.
  4. No over-neat trauma → sudden triumph arcs; keep real friction and partial progress.
  5. No negative parallelisms (`"not just X, but Y"`) or superficial `, highlighting...` participial tack-ons.
  6. No generic `"Ever since I was young..."` or `"In today's world..."` openers.
  7. Ensure cross-file coherence: the essay must sound like the same clear-headed student who wrote their Activities List and IB/AP coursework.

## Step 4: Mandatory Deterministic Pre-Delivery Audit

Before showing the final draft to the user, pipe it through `humanize_audit.py`:
```bash
python3 ~/.gemini/skills/human-writer/scripts/humanize_audit.py --stdin \
  --mode essay \
  --profile ~/.gemini/skills/human-writer/profiles/user-voice-metrics.json
```
- **Gate**: Must score **≥ 85 (`PASS`)** with **0 `CRITICAL`**, **0 `HIGH`**, and **0 `voice_drift_punctuation`** flags.
- If any flag fires, revise the draft and re-run until clean. Deliver the clean essay directly (mention any `[VERIFY: ...]` items briefly only if facts were missing).
