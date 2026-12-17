# How Modern AI Detectors Work (2025-2026 Evidence)

## 1. Neural Discourse & Structural Classifiers

- **Pangram 4 / EditLens (`[PROVEN]`, arXiv:2607.27183 & arXiv:2510.03154)**:
  - Moves beyond raw perplexity/burstiness. Trains on pre-2021 human text paired with synthetic AI "mirror" drafts and hard negatives.
  - Uses **sliding-window token inference + Linear-Chain Conditional Random Fields (CRF)** to score local spans and **EditLens bucketed regression** to quantify light/moderate/heavy AI polishing.
  - Catches paraphrased AI text because word swaps leave macro-discourse flow, connective syntax, and RLHF clause geometry intact. Only **heavy structural rewriting** shifts the text out of its manifold.
- **Turnitin (`[CONSENSUS]`)**:
  - Academic-tuned classifier scanning sentence-level and paragraph-level predictability signatures common in student LLM submissions.
  - Known false-positive risk on clean, formal, non-native, or Grammarly-smoothed human essays because textbook academic structure resembles LLM training data.
- **GPTZero & Originality.ai (`[PROVEN]`)**:
  - Hybrid pipelines combining **perplexity** (next-token surprise), **burstiness** (sentence-length and perplexity variance), and fine-tuned transformer classifiers that highlight uniform or predictable spans.

## 2. Zero-Shot Curvature & Ratio Detectors

- **Fast-DetectGPT (`[PROVEN]`, ICLR 2024)**: Measures *conditional probability curvature*—whether chosen words sit at predictable local probability peaks. Disrupted by non-canonical clause order, varied embedding depth, and concrete phrasing.
- **Binoculars (`[PROVEN]`, ICML 2024)**: Compares perplexity vs. cross-perplexity across paired models. Weakened by asymmetric paragraph lengths, varied transitions, and non-linear discourse progression.
- **RAID Benchmark (`[PROVEN]`)**: Over 10M documents across models and attacks showed commercial 99%-claim detectors drop sharply under structural rewriting and domain shifts, yet light synonym-swapping alone fails against modern neural classifiers.

## 3. Practical Truth & False-Positive Protection

- **No tool can truthfully guarantee 100% pass rates across all detectors forever (`[PROVEN]`)**: Even unaided human students trigger false flags when using rigid 5-paragraph templates or AI grammar polishers (e.g., Grammarly Rewrite).
- **Airtight Defense (`[PRACTITIONER]`)**: Combine (1) deep structural shape-breaking + (2) real human edit/version history in Google Docs or Word.
