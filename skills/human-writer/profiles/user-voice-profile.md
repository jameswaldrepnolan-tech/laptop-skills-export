# Personal Voice Profile (Calibrated from User Writing Sample)

> **Baseline Source**: 1,456-word authentic IB Theory of Knowledge (TOK) essay (`academic` register) | **Last Updated**: 2026-11-30  
> **Machine-Readable Metrics**: [user-voice-metrics.json](user-voice-metrics.json)

## 1. Core Syntactic DNA (Keep Constant Across ALL Writing)

- **Punctuation Fingerprint (CRITICAL)**:
  - **Em-dashes (`—`)**: `0.0 / 1k` → **NEVER use em-dashes** in this user's voice. Use commas, parentheses (sparingly), or a clean period instead.
  - **Semicolons (`;`) & Colons (`:`)**: `0.0 / 1k` → Avoid semicolons and dramatic colons. Prefer two clear sentences or comma-joined clauses.
  - **Exclamation marks (`!`) & Rhetorical questions (`?`)**: `0.0 / 1k` → Keep prose composed and understated; avoid breathless exclamations or cheesy rhetorical questions (`"And honestly? It changed everything."`).
  - **Commas**: `41.9 / 1k` → Clean, standard clause punctuation.
- **Lexical Honesty (Zero Thesaurus Showboating)**:
  - Uses clear, direct, unpretentious English (`"seems obvious"`, `"created a problem"`, `"straightforward assumption"`, `"does not automatically make it valuable"`).
  - **Zero** Tier-1 AI hype words (`delve`, `tapestry`, `pivotal`, `transformative`, `profound`, `underscore`, `showcase`).
  - Explains sophisticated ideas plainly rather than hiding behind inflated adjectives.
- **Cognitive & Reasoning Style**:
  - Naturally thinks in **claim → concrete example → nuance / boundary condition → grounded conclusion**.
  - Comfortable acknowledging limits (`"does not automatically..."`, `"should not be treated as a universal..."`, `"depends on..."`) without sounding wishy-washy.
  - Direct causal/explanatory phrasing: `"This means that..."`, `"Rather than..."`, `"Instead,..."`, `"At the same time,..."`.

## 2. Quantitative Baseline (`academic` Register)

- **Sentence Rhythm**: Mean `18.7 words` | Median `19.0` | Std `5.4` | Burstiness CV `0.287` | Range `10–35 words`
- **Paragraph Rhythm**: Mean `145.6 words` | Std `25.2` | CV `0.173`
- **Lexical**: Avg word length `6.11` | MTLD `140.08` | Contractions `0.0 / 1k`
- **Authentic Academic Transitions**: `However,`, `Therefore,`, `Rather than...`, `Instead,`, `As a result,`, `At the same time,`, `Nevertheless,`, `Overall,`

## 3. Cross-Register Translation: College & Scholarship Essays (`narrative` Mode)

When writing **Common App Personal Statements, UC PIQs, Supplementals, or Scholarship Essays**, keep the Core Syntactic DNA above while shifting from formal IB essay to authentic 17–18-year-old personal voice:

| Dimension | Academic Baseline | College / Scholarship Essay Adaptation |
| :--- | :--- | :--- |
| **Punctuation** | 0 em-dashes, 0 semicolons, 0 colons | **Keep 0 em-dashes, 0 semicolons.** Plain periods and commas only. |
| **Vocabulary** | Lucid, plain, analytical | **Keep plain & direct.** Swap meta-verbs (`demonstrates`, `establishes`) for concrete verbs (`showed`, `stuck`, `broke`, `made me rethink`). |
| **Sentence Burstiness** | CV `0.287` (steady 10–35w) | **Widen to CV `0.36–0.48`**: mix short 5–9 word grounding sentences with 18–26 word narrative/reflective sentences so prose breathes naturally and never triggers uniform-rhythm detectors. |
| **Contractions** | `0 / 1k` | **Moderate (`5–15 / 1k`)** in personal statements/supplementals (`didn't`, `wasn't`, `I've`) so it sounds like a real teenager, not a textbook. (Lower in formal scholarships if appropriate.) |
| **Transitions** | `Therefore,`, `Nevertheless,`, `Overall,` | **Drop heavy essay signposts.** Use natural narrative pivots (`Instead,`, `Still,`, `At first,`, `By the end of...`, or clean scene cuts). |
| **Voice Tone** | Calm, logical, measured, honest | **Reflective, observant, quietly sharp.** No melodrama, no fake epiphany bows, no forced humor. Let real details and honest thinking carry the weight. |

## 4. Refining This Profile

Whenever the user shares a new personal essay, email, or casual writing sample, run:
```bash
python3 ~/.gemini/skills/human-writer/scripts/voice_profiler.py <sample.txt> \
  --register <narrative|casual|professional|academic> \
  --out-json ~/.gemini/skills/human-writer/profiles/user-voice-metrics.json \
  --merge
```
Then update Section 2/3 above with the newly calibrated register metrics.
