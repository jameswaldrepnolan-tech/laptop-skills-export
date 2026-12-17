# Deep Anti-AI Forensics & Human Cadence Protocol

AI detectors and teachers do not just look for buzzwords like `delve` or `tapestry`. They catch **synthetic rhythm, academic inflation, participial tails, and neat-bow wrap-ups**. Apply these 5 moves on every Gear 2/3 draft before shipping.

## The 5-Move Deep Human Rewrite Protocol

1. **Vocabulary Downgrade (Anti-SAT-Inflation)**
   - Swap LLM-default formal verbs/nouns for concrete everyday student phrasing:
     - `observed` -> `saw`
     - `bypassing` -> `skipping`
     - `inferred` -> `guessed`
     - `addressed this anomaly` -> `ran into a problem`
     - `carries a real trade-off` -> `has clear downsides`
     - `exposes a major limit` -> `shows a big limit`
     - `contested` -> `debated`

2. **Kill Participial Tails**
   - AI loves tacking `, showing how...`, `, forcing scientists to...`, `, arguing that...`, `, improving...` onto the end of sentences.
   - Split them into two direct sentences. Keep at most 1 participial tail per ~250 words.

3. **Break Paragraph Symmetry & Kill "Wrap-Up Bot" Endings**
   - Do NOT make every paragraph the same length (target paragraph CV >= 0.14).
   - Do NOT end every paragraph with a neat thesis-restating summary sentence (`"This shows that exploring the counterintuitive..."`). Sometimes stop right after the point lands.

4. **Inject Real Burstiness (`stdev >= 6.5`)**
   - Mix short 4–9 word punch sentences (`"Physics does not have that problem."`, `"That still did not settle it."`) with longer 22–30 word explanations.
   - Target `>= 12%` short sentences (`<= 9 words`) on essays and long-form pieces.

5. **Kill Formulaic Signposting & Template Repetition**
   - Never open paragraphs with `However,`, `Therefore,`, `Moreover,`, `Furthermore,`, `Ultimately,`, `Overall,`, or `At the same time,`.
   - Vary sentence openers and break repeated verb stems (`shows` / `forces` / `exploring`) across adjacent paragraphs.

6. **Break Macro & Micro Writing Shape (Pangram 4 / Turnitin Defense)**
   - Break identical PEEL paragraph blueprints: open body paragraphs with concrete actors, dates, or statutes rather than thesis-echo topic sentences, and stop at least half of all paragraphs right after the evidence lands.
   - Eliminate balanced binary clauses (`neither X nor Y`, `X, while Y`, `X, yet Y`, dramatic two-beat closers) and purge RLHF academic collocations (`taken together`, `played out in practice`, `fell short of`, `structural flaws`, `on the ground`).
   - Full detector & shape reference: [expert-ai-detection-forensics](../../expert-ai-detection-forensics/SKILL.md).

## Formal-Plain IB Register (Gear 3 / IB Essays)

Never cheat AI detection by dumbing prose down into casual slang (`weird`, `gear`, `stuff`, `pretty well`, `people cared`, contractions). Use `--mode ib` on `score_human.py` to enforce the **Formal-Plain IB Sweet Spot**:

| Too AI-Inflated (Ban) | Too Casual for IB (Ban in Gear 3/IB) | Formal-Plain IB Sweet Spot (Target) |
| :--- | :--- | :--- |
| `addressed this anomaly` | `weird result` | `unexpected result` |
| `bypassing normal checks` | `better gear` | `better instruments` |
| `carries a real trade-off` | `people cared` | `drew wide attention` |
| `exposes a major limit` | `pretty well` / `a lot of` / `small fixes` | `skipped peer review` / `gradual adjustments` |
