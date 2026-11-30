# Workflow: Rewrite & De-AI an Existing Draft

Use this workflow whenever the user pastes an existing draft and asks to humanize it, make it sound natural, fix AI tells, or match their own voice.

## Step 1: Run Deterministic Audit First (Never Guess)

Run `humanize_audit.py` on the draft to get objective metrics and line-level tells:
```bash
python3 ~/.gemini/skills/human-writer/scripts/humanize_audit.py --stdin \
  --mode <essay|academic|general> \
  --profile ~/.gemini/skills/human-writer/profiles/user-voice-metrics.json
```
Note the exact score, burstiness CV, longest uniform run, Tier-1/Tier-2 lexical hits, syntactic tells, and voice-drift deltas.

## Step 2: Top-Down Structural Rewrite (Never Synonym-Spin)

Work strictly in this order — **never** do QuillBot-style synonym replacement on an intact AI clause skeleton (caught by Turnitin AIR-1 and human readers):

1. **Substance & Fact Grounding**:
   - Delete floating abstractions (`"a testament to the power of community"`, `"navigating a complex landscape"`).
   - Keep all verified facts intact. If a paragraph is pure vague filler with no real details, ask the user 1–3 targeted factual questions (or flag `[ADD SPECIFIC DETAIL: ...]`).
2. **Structure & Arc**:
   - Kill stock openers (`"In today's world..."`, `"Ever since I was young..."`) and stock closers (`"Ultimately..."`, `"shaped me into the person I am today"`).
   - Break uniform paragraph symmetry; merge or split paragraphs by natural thought weight.
   - Reorder clauses from scratch where sentences follow an LLM template (`Topic → 3 examples → participial tack-on`).
3. **Syntax & Rhythm**:
   - Eliminate all negative parallelisms (`"not just X, but Y"`), superficial `-ing` participial tack-ons, and excessive rule-of-three lists.
   - Replace `serves as`/`stands as`/`represents` with `is`/`are`/`was`.
   - Break runs of ≥4 similar-length sentences by pairing short 5–9 word anchors with longer 18–28 word sentences (target burstiness CV ≥ 0.35).
4. **Voice Alignment**:
   - Align with [../profiles/user-voice-profile.md](../profiles/user-voice-profile.md): strip em-dashes and semicolons if writing in the user's voice; replace thesaurus words with plain, precise English; match register-appropriate contractions.
   - **Never** add deliberate typos, zero-width characters, or homoglyphs.

## Step 3: Re-Audit & Verify Before Delivery

Re-run `humanize_audit.py` on the rewritten text:
- Confirm verdict is **`PASS` (score ≥ 85)** with **0 `CRITICAL`/`HIGH` flags**.
- Deliver the clean rewritten text directly, optionally noting the before → after audit score in 1 concise line if helpful.
