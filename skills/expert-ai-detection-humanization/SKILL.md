---
name: expert-ai-detection-humanization
description: Deep domain expertise on how AI-generated writing is detected across automated statistical/neural detectors (Pangram, Turnitin AIW-2/AIR-1, GPTZero, Binoculars, Fast-DetectGPT, SynthID), human/editorial readers, and college admissions officers, plus evidence-backed humanization mechanics and computational stylometry. Use when researching, diagnosing, or auditing AI writing detection vectors, false positives, or stylometric voice matching.
metadata:
    created_by: expertise-engine
    category: writing-and-detection
    freshness: high
    last_verified: "2026-11-30"
    version: 1.0.0
license: MIT
---

# AI Detection & Humanization Science — Subject Expertise

> **Last Verified**: 2026-11-30 | **Freshness Tier**: `high` (re-verify automated detector benchmarks every 30–90 days)

## Core Operating Principles

1. **Detection Is Multi-Layered**: Text is evaluated simultaneously by statistical/neural classifiers (sliding-window predictability & burstiness), sharp human readers (~90% accuracy on structural/RLHF tells), and institutional coherence checks (cross-file voice consistency in admissions). Fixing only surface buzzwords fails.
2. **Structure Beats Synonym-Swapping**: Paraphraser detectors (Turnitin AIR-1 + bypasser models) specifically catch intact AI clause skeletons with swapped words. Legitimate humanization works top-down: verified specifics → asymmetric structure → varied rhythm → voice alignment.
3. **Never Use Adversarial Evasion Tricks**: Zero-width Unicode characters, Cyrillic/Greek homoglyphs, deliberate typos, and commercial "AI humanizer" spinners either fail modern classifiers or trigger immediate academic-integrity flags.
4. **False Positives Hit Disciplined Prose Hardest**: Formal academic writing (e.g., IB/AP essays with low burstiness CV and zero contractions) and ESL prose suffer high false-positive rates (up to 61% on TOEFL in Liang et al.) on single-model perplexity detectors.
5. **Admissions Officers Catch Credibility Gaps, Not Just Scores**: Selective colleges rely primarily on cross-file coherence (essay vs. activities list vs. supplementals) and authentic 17–18-year-old voice. Never inflate vocabulary above the student's real profile or fabricate micro-details.

## Quick Routing Matrix (Load Only 1–2 Modules via [INDEX.md](INDEX.md))

| Task / Question | Module to Load |
| :--- | :--- |
| How Pangram, Turnitin AIW-2/AIR-1, GPTZero, Binoculars, Fast-DetectGPT, SynthID, or false positives work | [references/automated-detectors-and-metrics.md](references/automated-detectors-and-metrics.md) |
| Lexical tells (Kobak et al. / PNAS), `WP:AISIGNS` structural tells (negative parallelism, participial tack-ons, rule of three) | [references/human-and-editorial-detection.md](references/human-and-editorial-detection.md) |
| Common App, UC PIQs, supplementals, scholarship committees, Alvero homogenization study, AO red flags | [references/admissions-and-scholarship-detection.md](references/admissions-and-scholarship-detection.md) |
| Stylometric features (MTLD, burstiness CV, punctuation fingerprint) & translating academic voice → personal essay | [references/stylometry-and-voice-matching.md](references/stylometry-and-voice-matching.md) |
| Evidence-backed rewrite hierarchy vs. anti-patterns that backfire | [references/humanization-mechanics-and-anti-patterns.md](references/humanization-mechanics-and-anti-patterns.md) |
| End-to-end diagnosis, rewrite, and Python stylometric audit procedure | [workflows/humanize-and-audit.md](workflows/humanize-and-audit.md) |

## Critical Gotchas

- **Superficial em-dash bans are insufficient**: Models fluctuate on em-dashes, but negative parallelisms (`not just X, but Y`), `, highlighting...` participial tack-ons, and balanced RLHF conclusions persist across generations.
- **Short text (<250–300 words) detector scores are statistically noisy**: Do not overreact to a single detector score on a 150-word supplemental; focus on voice coherence and concrete specificity.
- **Pair with `human-writer` for active drafting**: For auto-triggered human writing, voice profiling, and college/scholarship essay drafting with fact verification, use `~/.gemini/skills/human-writer/`.

## Module Index & Learnings

- Full routing index: [INDEX.md](INDEX.md)
- Verified discoveries & traps: [LEARNINGS.md](LEARNINGS.md)

> **Path Portability:** In Antigravity Cloud/VM, global skills live under `~/.gemini/skills/`. On local IDE/CLI installs, substitute `~/.gemini/config/skills/`.
