---
title: "Computational Stylometry & Personal Voice Matching"
subject: "ai-detection-humanization"
last_verified: "2026-11-30"
freshness_tier: "medium"
---

# Computational Stylometry & Personal Voice Matching

Matching a specific person's writing voice requires modeling their **measurable syntactic habits**, not just adding vague adjectives like "casual" or "conversational."

## 1. The Stylometric Features That Identify an Author

Forensic linguistics and authorship attribution research (Burrows' Delta, 2024–2026 stylometry benchmarks) show that individual authors have remarkably stable subconscious fingerprints (`[PROVEN]`):

| Feature Family | What to Measure | Why It Matters for Voice Cloning |
| :--- | :--- | :--- |
| **Function-Word Distribution** | Relative frequencies of closed-class words (`that`, `which`, `because`, `however`, `instead`, `rather`, `still`, `though`, `can`, `not`). | Topic-independent; strongly separates one human author from both other humans and LLMs (`[PROVEN]`). |
| **Sentence-Length Distribution** | Mean, median, standard deviation, burstiness CV (`std/mean`), and % short (≤10w) / medium (11–22w) / long (≥23w). | LLMs regress toward a narrow 16–22 word band with low variance; matching the author's real cadence makes prose feel instantly familiar. |
| **Punctuation Fingerprint** | Rates per 1,000 words of em-dashes (`—`), semicolons (`;`), colons (`:`), parentheses, commas, questions, and exclamations. | One of the fastest human-perceived voice breaks: if an author uses `0.0` em-dashes/1k and `0.0` semicolons/1k, inserting them immediately exposes ghostwriting (`[PRACTITIONER]`). |
| **Lexical Complexity & MTLD** | Average word length, % of 7+ letter words, and bidirectional MTLD (length-invariant lexical diversity, McCarthy & Jarvis 2010). | Prevents "thesaurus inflation" (writing 1–2 grade levels above the author's real register). |
| **Contraction & First-Person Rate** | Contractions per 1k words and first-person pronoun cadence (`I`, `my`, `we`). | Separates formal analytical prose (`0.0/1k`) from narrative/conversational prose (`8–25/1k`). |
| **Signature Discourse Moves** | Habitual sentence openers (`"This means that..."`, `"Rather than..."`, `"Still,..."`) and how the author introduces counterarguments or evidence. | Preserves the author's actual *thinking pattern*, not just surface vocabulary. |

## 2. Cross-Register Voice Translation (Academic → Personal Essay)

Often a student's longest writing sample is a formal analytical essay (e.g., IB TOK, AP Lang, research paper), while their target deliverable is a **personal narrative** (Common App, UC PIQ, scholarship essay). Naive voice cloning fails in two opposite ways:
- **Failure Mode A (Too Stiff)**: Copying formal academic markers (`0` contractions, `"Furthermore,"`, `"This demonstrates that..."`) verbatim into a Common App essay makes it sound like a lab report about their own life.
- **Failure Mode B (Complete Voice Erasure)**: Throwing away the academic sample and switching to generic "lyrical college essay" prose (em-dashes, poetic metaphors, dramatic fragments) destroys their authentic voice.

### How to Translate Register While Preserving DNA (`[PRACTITIONER]`)

| Element | Keep Constant Across Registers (Core DNA) | Adapt for Personal Narrative / Essay |
| :--- | :--- | :--- |
| **Punctuation Fingerprint** | If baseline uses `0` em-dashes / `0` semicolons, keep them at `0` (or near `0`). | Allow occasional natural parentheses or colons only if they fit naturally. |
| **Vocabulary Plainness** | Keep their exact lexical honesty — clear, direct English without thesaurus showboating. | Swap academic meta-verbs (`demonstrates`, `establishes`) for concrete action verbs (`showed`, `broke`, `changed`). |
| **Reasoning Pattern** | Preserve how they build logic (claim → concrete example → nuance/limit → grounded takeaway). | Ground the logic in lived scenes and specific moments rather than published studies. |
| **Sentence Burstiness** | Keep their natural clear clause structure (not convoluted). | Lower minimum sentence length: add natural 5–9 word anchor sentences so CV rises from ~0.28–0.30 (formal) to ~0.36–0.48 (narrative). |
| **Contractions & Transitions** | Keep plain transitions they actually use (`Instead,`, `Still,`, `Rather than...`). | Introduce natural contractions (`didn't`, `wasn't`, `I've`) moderately; drop heavy essay signposts (`Therefore,`, `Nevertheless,`, `Overall,`). |

## 3. Operationalizing Voice Profiles

Always extract quantitative baselines via `scripts/voice_profiler.py` rather than eyeballing style, and verify every final draft against the stored `user-voice-metrics.json` via `scripts/humanize_audit.py --profile ...`.

## Sources

- *A stylometric machine learning framework for authorship attribution* (Frontiers in AI, Sep 2026): https://pmc.ncbi.nlm.nih.gov/articles/PMC13547265/
- *Stylometry recognizes human and LLM-generated texts in short passages* (arXiv:2507.00838, Jul 2025): https://arxiv.org/html/2507.00838v2
- LADAL, *Computational Literary Stylistics* (Sep 2025): https://ladal.edu.au/tutorials/litsty/litsty.html
