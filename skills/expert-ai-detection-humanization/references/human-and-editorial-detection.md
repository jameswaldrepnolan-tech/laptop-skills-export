---
title: "Human, Editorial & Linguistic AI Detection Tells"
subject: "ai-detection-humanization"
last_verified: "2026-11-30"
freshness_tier: "high"
---

# Human, Editorial & Linguistic AI Detection Tells

Casual readers detect AI text barely above chance (~50–57%), but **trained editors, teachers, Wikipedia patrollers, and admissions readers achieve ~90% detection accuracy with ~3.3% false positives** (`[PROVEN]`, 2025 expert-annotator studies cited in `WP:AISIGNS`). They do not rely on a single buzzword — they spot **statistical regression to the mean** and **RLHF structural artifacts**.

## 1. The Root Mechanism: Regression to the Mean

LLMs predict high-probability continuations smoothed by RLHF toward broadly palatable, polite, encyclopedic prose. As `Wikipedia:Signs of AI writing` observes: LLMs erase unusual, sharp, specific facts and replace them with inflated, generic importance claims ("shouting louder that a portrait is important while the portrait blurs into a generic sketch") (`[CONSENSUS]`).

## 2. Empirical Lexical Tells (Style Words vs. Content Words)

Kobak et al. (*Science Advances*, 2025, 15M+ abstracts) proved that post-2022 excess LLM vocabulary is **66% verbs and 18% adjectives** — floating *style words* rather than topic *content words* (`[PROVEN]`). Reinhart & Brown (PNAS) further quantified 80×–330× overrepresentation in narrative continuations:

| Tier | Empirical Overrepresentation | High-Risk Words (Cut or Replace with Specifics) |
| :--- | :--- | :--- |
| **Tier 1 (Hard Ban in Natural Prose)** | 80×–330× human rate (`[PROVEN]`) | `delve`, `groundbreaking` (330×), `advancements` (277×), `grapple` (131×), `fleeting` (124×), `ignite` (122×), `unspoken` (102×), `amidst` (90–100×), `vibrant` (92×), `cacophony` (89×), `camaraderie`, `palpable`, `solace`, `tapestry`, `indelible`, `testament`, `underscore`, `showcase`, `pivotal`, `paramount`, `interplay`, `intricate`, `multifaceted`, `myriad`, `plethora`, `beacon`, `crucible`, `realm`, `nuanced`, `foster`, `spearhead`, `bolster`, `embark`, `transformative`, `synergy`, `paradigm`, `holistic`, `seamlessly`, `meticulously` |
| **Tier 2 (Density-Limited)** | High cluster tell (`[CONSENSUS]`) | `moreover`, `furthermore`, `additionally`, `ultimately`, `crucial`, `vital`, `comprehensive`, `robust`, `dynamic`, `enhance`, `empower`, `streamline`, `leverage`, `resonate`, `landscape`, `ecosystem`, `framework`, `journey`, `catalyst`, `cornerstone` |

## 3. Deep Structural & Syntactic Tells (Outlast Word Bans)

Per `WP:AISIGNS` (2025–2026), superficial tells like em-dashes fluctuate across model updates, while **deep syntactic habits persist across almost all LLMs** (`[PROVEN]`):

1. **Negative Parallelisms**: `"It is not just X, but also Y"`, `"It wasn't merely X; it was Y"`, `"Less about X and more about Y"`. Fix: State what it *is* directly.
2. **Superficial Participial (`-ing`) Tack-Ons**: Attaching a vague significance clause to the end of a factual sentence: `"...attended the clinic, highlighting the enduring power of community."` Fix: Delete the tack-on or give a concrete consequence in its own sentence.
3. **Rule of Three (Tricolon Addiction)**: Defaulting to three-item lists (`"clarity, precision, and empathy"`) in paragraph after paragraph. Fix: Use 1, 2, or 4 items, or concrete specifics instead of abstract triads.
4. **Undue Emphasis on Significance & Legacy**: Puffing mundane details with `"serves as a testament to"`, `"marks a pivotal shift"`, `"reflects a broader trend"`, `"setting the stage for"`. Fix: Let the concrete fact carry its own weight.
5. **Avoidance of Simple Copulatives (`is`/`are`)**: Substituting `"serves as"`, `"stands as"`, `"functions as"`, `"represents"`, `"boasts"` where a human simply writes `"is"` or `"has"`.
6. **RLHF "Both-Sides" Hedging**: Reflexively balancing every claim (`"While there are valid arguments on both sides, ultimately it depends on context"`). Note: Reinhart/Brown found LLMs use *ordinary* hedges (`about`, `almost`, `something like`) at only 50–67% of human rates, while overusing *discursive* hedges (`"It is worth noting that"`, `"One might argue"`).
7. **Stock Openers & Closers**:
   - *Openers*: `"In today's fast-paced/digital/ever-evolving world"`, `"In the realm of"`, `"When it comes to"`, `"At its core"`, `"Picture this:"`, `"Imagine a world where"`.
   - *Closers*: `"Ultimately, X depends on Y"`, `"Only time will tell"`, `"The journey is just beginning"`, `"shaped me into the person I am today"`.

## 4. Cognitive & Epistemic Tells (What Sharp Human Readers Feel)

- **Zero Lived Friction**: Everything resolves neatly; failures immediately turn into clean moral lessons. Real humans retain minor unresolved annoyances, half-answers, and awkward specifics.
- **Telling Emotions Instead of Concrete Micro-Scenes**: Writing `"I felt a palpable sense of accomplishment"` instead of `"My hands still smelled like solder flux when I locked the lab door at 6:15."`
- **Uniform Information Density**: Every sentence is polished to the exact same medium-high formality. Real human writing breathes — dense explanatory sentences alternate with blunt, short observations.

## Sources

- Wikipedia:Signs of AI writing (`WP:AISIGNS`, updated Oct–Nov 2026): https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Kobak et al., *Delving into LLM-assisted writing through excess vocabulary* (*Science Advances*, 2025): https://www.researchgate.net/publication/393334463_Delving_into_LLM-assisted_writing_in_biomedical_publications_through_excess_vocabulary
- Cambridge *English Today*, *Synthetic English and LLM-mediated writing* (Nov 2026): https://www.cambridge.org/core/journals/english-today/article/synthetic-english-and-llmmediated-writing-a-research-agenda-for-register-variation-and-enregisterment/94035FF85346EF6B14B1260780D0F0C9
