# Annotated Example: Modular Subject Package (`expert-hvac-websites`)

This example illustrates how a real subject package stays token-efficient while driving expert execution.

## 1. Directory Layout (Modular, Never Monolithic)

```text
~/.gemini/skills/expert-hvac-websites/
├── SKILL.md                              # ~120 lines: triggers, core rules, gotchas, router
├── INDEX.md                              # ~45 lines: keyword -> file table
├── LEARNINGS.md                          # Verified post-launch findings
├── references/
│   ├── buyer-psychology-emergency.md     # Emergency repair vs. replacement intent split
│   ├── conversion-copy-trust.md          # Above-the-fold CTA, licensing, reviews, financing
│   ├── local-seo-gbp.md                  # Service-area pages, LocalBusiness schema, GBP signals
│   └── mobile-speed-accessibility.md     # Core Web Vitals, click-to-call, WCAG contrast
├── workflows/
│   └── build-hvac-landing-page.md        # Step-by-step build + 12-point pre-delivery checklist
├── templates/
│   └── emergency-landing-wireframe.md    # Section-by-section conversion wireframe
├── examples/
│   └── hero-before-after.md              # Annotated weak generic hero vs. high-converting hero
└── evals/
    └── evals.json                        # 3 realistic test prompts + objective assertions
```

## 2. How Selective Retrieval Works in Practice

Suppose the user says: *"Improve the hero section of our AC repair page so mobile visitors actually call."*

1. Antigravity sees `expert-hvac-websites` in its skill list and reads `SKILL.md` + `INDEX.md` (~165 lines total).
2. From `INDEX.md`, it selects **only**:
   - `references/buyer-psychology-emergency.md`
   - `references/conversion-copy-trust.md`
   - `examples/hero-before-after.md`
3. It **skips** `references/local-seo-gbp.md`, `templates/`, and unrelated files — saving ~60%+ context tokens.
4. It **does not** search the web because the loaded modules already answer emergency mobile hero conversion.
5. It directly rewrites the hero (sticky click-to-call, response-time promise, transparent dispatch fee, nearby trust badge, 48px+ tap targets) and checks its work against `workflows/build-hvac-landing-page.md` before responding.
