# Reference: Research Strategy & Evidence Discipline

Use this reference when planning research for a new subject or resolving a complex knowledge gap.

## 1. Source Quality Hierarchy

Prioritize higher tiers first; stop once higher-tier sources answer the decision-critical questions:

| Tier | Source Types | Best Used For |
| :--- | :--- | :--- |
| **Tier 1 (Primary)** | Official specs/docs, peer-reviewed research/meta-analyses, empirical benchmark datasets, regulatory texts, source code | Ground truth, technical mechanics, statistical benchmarks |
| **Tier 2 (Practitioner)** | Proven industry practitioners with verifiable track records, postmortems, real case studies with numbers, curated open-source skills | Decision heuristics, edge cases, failure modes, workflows |
| **Tier 3 (Community)** | High-signal engineering/practitioner forums, GitHub issues/discussions, teardowns | Undocumented gotchas, version regressions, real-world friction |
| **Tier 4 (Avoid / Verify)** | SEO listicles, generic AI-generated blogs, affiliate content, unsubstantiated social posts | Never rely on alone; corroborate with Tier 1–2 or discard |

## 2. Evidence Labeling Standard

Every non-trivial claim in `references/` must carry an explicit confidence label so future execution knows how heavily to weight it:

- `[PROVEN]` — Backed by primary data, reproducible benchmark, official specification, or peer-reviewed study.
- `[CONSENSUS]` — Broad agreement across multiple independent Tier 1–2 practitioners.
- `[PRACTITIONER]` — Credible field-tested tactic from experienced operators, context-dependent.
- `[DEBATED]` — Legitimate disagreement among experts; state both positions and when each applies.
- `[HYPOTHESIS]` — Plausible but unverified; must be tested before treating as a rule.

Also explicitly document **Outdated / Superseded Advice** (tactics that used to work or still dominate generic blog posts but fail today).

## 3. Research Efficiency & Stopping Rules

Optimize for **information value per tool call**, not volume of pages read:

1. **Map first (1–2 search batches)**: Run 3–5 targeted queries to identify the best primary sources, open-source skills, and key subdomains.
2. **Read selectively**: Browse only the highest-authority 3–6 URLs that directly answer unanswered decision questions. Do not read 20 overlapping articles saying the same thing.
3. **Narrow to gaps**: Run follow-up queries *only* for specific unresolved questions, conflicting claims, or missing edge cases.
4. **Stop on convergence**: When 2–3 independent high-tier sources agree on the same principles and no major decision question remains open, stop researching immediately.
5. **Avoid unnecessary delegation**: Do research directly unless a task genuinely needs parallel deep exploration across completely separate large codebases.
6. **Distill, never dump**: Save actionable principles, decision tables, gotchas, and source URLs — never raw transcripts or copy-pasted articles.

## 4. Freshness Decision Matrix

Do not re-research settled knowledge. Check freshness only when it changes outcomes:

- **Refresh required**: APIs/SDKs, platform algorithms (SEO, ad platforms), pricing/regulations, AI models/tooling, security advisories.
- **Rarely needs refresh**: Core psychology, math/statistics, negotiation structure, fundamental software architecture, classic copywriting mechanics.
