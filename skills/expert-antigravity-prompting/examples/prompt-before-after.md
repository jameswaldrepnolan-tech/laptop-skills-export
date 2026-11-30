# Annotated Example: Weak vs. Expert Antigravity Prompt

## Weak Prompt (Common Failure Modes)

> "Fix the checkout page bug where discounts don't apply properly and make sure it looks good on mobile. Use /fast mode."

**Why this fails in Antigravity:**
1. **Removed command**: `/fast` was removed in CLI v1.1.0.
2. **Unpinned context**: Agent wastes turns grepping the repo to locate checkout, discount logic, and styles.
3. **No verification loop**: Agent may write plausible code that breaks TypeScript, misses edge cases, or leaves mobile overflow broken.
4. **No assertion guardrail**: Agent might loosen an existing failing test to make the suite pass.

---

## Expert Antigravity Prompt

> `/plan`
>
> **Goal:** Fix stacked promo-code discount calculation in checkout so percentage discounts apply after fixed-amount coupons without going below $0, and fix the mobile summary card overflow at 375px width.
>
> **Context:**
> - Inspect `@src/checkout/pricing.ts`, `@src/checkout/pricing.test.ts`, and `@src/components/OrderSummary.tsx`.
> - Ground dependencies and scripts in `@package.json`.
> - *(Screenshot of 375px overflow pasted via `Ctrl+V`)*
>
> **Constraints:**
> - Do NOT change the `CheckoutTotals` public response type.
> - Do NOT weaken or delete any existing assertions in `@src/checkout/pricing.test.ts`.
>
> **Verification:**
> 1. Run `npm run typecheck` and `npm test` — add regression tests for stacked fixed + percentage codes and negative-clamp to `$0`.
> 2. Start the local dev server and use `/browser` to verify the checkout page at 1280px and 375px viewports with zero console errors and zero horizontal overflow.

**Why this works:**
- `/plan` forces an inspectable implementation plan before any file edits.
- `@` mentions eliminate blind codebase discovery.
- Pasted visual evidence grounds the CSS fix.
- Explicit assertion lock + 3-layer verification (`typecheck` → `unit tests` → `/browser`) prevents silent regressions and broken renders.
