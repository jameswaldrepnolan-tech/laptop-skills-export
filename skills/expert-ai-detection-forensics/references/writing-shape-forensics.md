# Writing Shape Forensics: Macro, Micro & Collocation Rules

## 1. Breaking Macro-Discourse Shape

LLMs default to symmetrical **PEEL blocks**: `Thesis-echo topic sentence -> Evidence A -> Evidence B -> Neat wrap-up summary`.

- **Vary Paragraph Weight**: Mix short 70-100 word analytical turns with denser 160-230 word evidence blocks (`para_cv >= 0.18`). Never split every argument into identical 140-160 word chunks.
- **Open on Concrete Actors, Laws, or Dates**: Instead of `"Railroad lending followed a similar pattern of limited economic return"`, open with `"Hoover signed the RFC Act promising to halt agricultural and industrial deflation by shoring up the railroads (Hoover)."`
- **Drop the Wrap-Up Bow**: Stop at least half of all paragraphs immediately after the evidence or historian's finding lands. Ban paragraph-ending summary starters (`Taken together`, `Ultimately`, `Overall`, `Across the`, `In short`, `As a result`, `Clearly,`, `Therefore,`, `Thus,`).
- **Weave Counter-Arguments Organically**: Do not quarantine counter-evidence in a predictable `"Some historians argue X. However, most historians..."` template every time; embed it where the chronology or evidence naturally collides.

## 2. Breaking Micro-Syntactic Symmetry

RLHF models overuse balanced binary clauses that create a hypnotic, machine-readable cadence:

- **Ban Binary Antithesis**: Eliminate `neither X nor Y`, `not only X but also Y`, and dramatic two-beat closers (`Could slow panic for a moment. Could not deliver lasting recovery.`).
- **Cap Contrast Clauses (`while`, `yet`, `whereas`, `although`)**: Keep mid-sentence contrast pivots to at most 1 per ~220 words. Use direct periods, causal links (`because`, `since`), or sequential sentences instead.
- **Break Consecutive Same-Word Openers**: Never start two sentences in a row with the same word (e.g., `His... His...` or `The... The...`).
- **Mix Clause Architecture**: Follow a 26-word multi-clause historical sentence with a plain 7-word factual statement, then a 15-word quotation or citation.

## 3. Purging LLM Academic Collocations

Even without `delve` or `tapestry`, detectors spot RLHF's favorite "safe" academic word pairs:

| Ban (RLHF Default Collocation) | Replace With (Concrete / Direct) |
| :--- | :--- |
| `taken together` | Omit or state the specific link directly |
| `played out in practice` / `in practice` | `when loans were issued` / `under those terms` |
| `fell short of` | `missed` / `did not meet` |
| `reinforces that point` | `supports that finding` / omit |
| `on the ground` | `inside Nevada` / `at local banks` |
| `structural flaws` / `exposing a gap` | `lending limits` / `widening the gap` |
| `adds real weight` / `on paper` | `strengthens the study` / `under the statute` |
| `lived human cost` / `a clearer view of` | `daily hardship` / `showed how` |
| `at launch` / `similar pattern` | `in January 1932` / state the next sector directly |
