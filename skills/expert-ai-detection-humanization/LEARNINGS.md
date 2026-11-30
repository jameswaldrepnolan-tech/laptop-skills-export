# Learnings Log — AI Detection & Humanization Science

Verified discoveries, domain traps, and refinements promoted from research and real audits.

## Verified Learnings

### 1. Disciplined Formal Student Prose Triggers Perplexity False Positives
- **Date**: 2026-11-30 | **Status**: `[PROVEN]`
- **Pattern**: Authentic high-scoring formal academic essays (e.g., IB TOK essays) naturally exhibit steady medium sentence lengths (CV ~0.28–0.30), zero contractions, and formal signposts (`However,`, `Therefore,`, `Nevertheless,`).
- **Rule**: Never treat low burstiness or formal transitions alone as proof of AI in formal academic prose, and when writing personal/college essays for a student with a formal academic baseline, intentionally widen sentence-length variance (CV ≥ 0.36) while keeping their exact punctuation fingerprint and plain vocabulary.
- **Evidence**: Liang et al. (*Patterns*, 2023) + quantitative profiling of authentic 1,456-word IB TOK sample (CV=0.287, 0 em-dashes, 0 semicolons, 0 Tier-1 AI words).

### 2. Deep Syntactic Tells Outlast Superficial Lexical/Punctuation Bans
- **Date**: 2026-11-30 | **Status**: `[PROVEN]`
- **Pattern**: Banning `delve` and em-dashes alone still leaves text easily flagged by both neural sliding-window detectors (Pangram, Turnitin AIW-2) and expert human readers.
- **Rule**: Always audit and rewrite negative parallelisms (`not just X, but Y`), superficial `-ing` participial tack-ons, rule-of-three runs, and balanced RLHF conclusions *before* surface word polish.
- **Evidence**: Wikipedia `WP:AISIGNS` (Oct–Nov 2026) and Turnitin AIR-1 paraphraser-detection architecture.

### 3. Admissions Officers Detect Cross-File Coherence Failures More Than Detector Scores
- **Date**: 2026-11-30 | **Status**: `[CONSENSUS]`
- **Pattern**: A hyper-lyrical, thesaurus-heavy Common App essay paired with plain 150-word Activity descriptions creates an immediate credibility gap.
- **Rule**: Anchor every college and scholarship essay to the student's quantitative `user-voice-metrics.json` (punctuation, word complexity, directness) and verified personal micro-details.
- **Evidence**: Alvero et al. (2024–2025, 150k+ essays) and 2025–2026 selective admissions commentary.
