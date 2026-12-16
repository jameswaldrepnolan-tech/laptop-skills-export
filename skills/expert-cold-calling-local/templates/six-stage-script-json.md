# Template: 6-Stage Cold Call Script JSON & Live Turn Format

Use this skeleton when generating personalized scripts for local businesses (`generateScriptsBatch`) or single-turn live coaching replies (`/api/coach`).

## 1. Batch Script JSON Schema

```json
{
  "id": "<lead-id>",
  "gatekeeper": "Hey there—quick question, am I speaking with the owner, or who looks after the Google listing for [Business]?",
  "opener": "Oh awesome—hey, it's just James. I'll be totally honest, this is a quick cold call—can I get 20 seconds, and you can tell me to hang up if it's useless?",
  "hook": "Appreciate it. I saw [Business] on Google with [X] stars, but [specific mobile/website flaw]. How are new customers in [City] finding you right now—mostly word of mouth?",
  "question": "Word of mouth is the best. When someone in [City] searches Google on their phone, do you feel like a couple good jobs a month slip to the next [trade]?",
  "close": "That's actually why I called—I already mocked up a simple phone page for [Business] so those jobs stay with you. Got 5 minutes tomorrow at 10 or 2 to see it?",
  "confirm": "Awesome, I've got you down for tomorrow! Is this the best cell number to text you a quick reminder in the morning? Talk tomorrow!",
  "angle": "Website Fix (<specific issue>)"
}
```

## 2. Angle Selection Rules

- **Website Fix** (`none`, `broken`, `outdated`): Stage 3 cites missing/broken/hard-to-use mobile site -> Stage 4 quantifies lost Google searchers -> Stage 5 offers pre-built phone page mockup.
- **Missed-Call Fix** (`modern` / working site): Stage 3 asks what happens to calls while hands are full on a job -> Stage 4 asks how often callbacks lose to the next shop on Google -> Stage 5 offers pre-built missed-call text-back example.

## 3. Single-Turn Live Coach Format

- Output ONLY the exact spoken words to read aloud (no quotes, no bullet lists, no stage headers).
- Formula: `[3–5 word mirror of what they just said]` + `[1 short stage-advancing question]` (<= 24 words total).
