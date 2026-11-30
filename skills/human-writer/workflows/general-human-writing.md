# Workflow: General Human-Sounding Writing

Use this workflow for emails, cover letters, articles, blog posts, social posts, bios, recommendation drafts, speeches, and non-essay prose. Load [../profiles/user-voice-profile.md](../profiles/user-voice-profile.md) when writing in the user's first-person voice.

## Step 1: Match Register & Audience (Without Losing Human Cadence)

| Format | Natural Human Mechanics | What to Cut Immediately |
| :--- | :--- | :--- |
| **Emails / Messages** | Get to the point in sentence 1. Short paragraphs (1–3 sentences). Contractions natural. Direct sign-off. | `"I hope this email finds you well"`, `"I am writing to express"`, `"Please do not hesitate to reach out"`, `"Thank you in advance for your time and consideration"`. |
| **Cover Letters / Cold Outreach** | Open with a concrete connection or specific problem you solved. Tie 1–2 real facts to the recipient's work. Stay under 300 words. | `"I am thrilled to apply for"`, `"dynamic, fast-paced environment"`, `"proven track record of synergy"`, `"uniquely positioned to contribute"`. |
| **Articles / Blog Posts / Reports** | Commit to a clear thesis. Use concrete examples, numbers, and named sources. Vary paragraph and section lengths asymmetrically. | `"In today's ever-evolving landscape"`, `"Let's dive in"`, `"Conclusion"` summary bows, RLHF both-sides filler (`"Ultimately, it depends on your needs"`). |
| **Bios / Profiles / Social Posts** | Plain verbs (`built`, `runs`, `studies`). Concrete work over hype adjectives. Short punchy rhythm. | `"Passionate innovator"`, `"visionary leader"`, `"passionate about leveraging X to drive Y"`. |

## Step 2: Fact-Verification Check

- Never invent personal credentials, metrics, employers, dates, or quotes.
- If a critical factual detail is missing (e.g., recipient name, specific project metric, date), either ask 1–3 ultra-brief questions OR insert an explicit `[FILL IN: ...]` placeholder if the user wants a fast ready-to-edit draft.

## Step 3: Core Humanization Rules

1. **Zero Tier-1 AI words** (`delve`, `tapestry`, `pivotal`, `paramount`, `underscore`, `showcase`, `foster`, `seamlessly`, `robust`, `multifaceted`, `transformative`).
2. **Zero structural AI tells**: no `"not just X, but Y"` negative parallelisms, no `, highlighting...` / `, underscoring...` participial tack-ons, no rule-of-three addiction.
3. **Plain copulatives**: use `is`/`are`/`was`/`has` instead of `serves as`/`stands as`/`represents`.
4. **Rhythm variance**: alternate short punchy sentences (5–10w) with longer explanatory sentences (18–26w); target burstiness CV ≥ 0.35.
5. **Respect user punctuation DNA** (if first-person): avoid em-dashes (`—`) and semicolons (`;`) unless the genre explicitly requires them.

## Step 4: Deterministic Pre-Delivery Audit (for drafts ≥ 150 words)

```bash
python3 ~/.gemini/skills/human-writer/scripts/humanize_audit.py --stdin \
  --mode general \
  --profile ~/.gemini/skills/human-writer/profiles/user-voice-metrics.json
```
Fix any `HIGH`/`MEDIUM` flags before delivering. For short emails/messages (<150 words), run a quick mental check against Step 1 & Step 3 without slowing down.
