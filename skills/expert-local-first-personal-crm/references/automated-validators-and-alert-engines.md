# Automated Validators, Deadline Graphs & Alert Engines

**Evidence Basis**: Gary Bernhardt *Boundaries* ("Functional Core, Imperative Shell"), pure domain-modeling practices, ISO-8601 calendar-day arithmetic, and deterministic unit testing.

## 1. Functional Core, Imperative Shell (`[PROVEN]`)

Never scatter validation checks, urgency rules, or money formulas across React components, Express routes, and Markdown templates. That guarantees the dashboard says "Due in 3 days" while the CLI or `CORE_MEMORY.md` says "Due in 4 days" `[PRACTITIONER]`.

- **Functional Core (`src/core/`)**: 100% pure TypeScript/JS functions. Zero disk I/O, zero network, zero DOM/React imports, and **zero calls to `new Date()` or `Date.now()`**. Pass `todayIso: string` (`YYYY-MM-DD`) explicitly as an argument `[PROVEN]`.
- **Imperative Shell (`src/io/`, `src/server/`, `src/ui/`)**: Reads files, grabs today's local calendar date once at the boundary, passes immutable data + `todayIso` into `src/core/`, and renders or persists the result.
- **Payoff**: Unit tests run in milliseconds with zero mocks, and UI, CLI, and generated Markdown views share bit-identical math `[PROVEN]`.

## 2. Text, Draft & Style Validation Guards

Personal CRMs often hold outreach emails, application essays, or portal fields that get pasted into strict external forms. Run deterministic checks on every draft:

| Check Type | Exact Rule | Severity / UI Treatment |
| :--- | :--- | :--- |
| **Word Count** | `text.trim() ? text.trim().split(/\s+/).length : 0` | Green (`<= 95%` max), Amber (`95–100%` or below min), Red (`> max`) |
| **Character Count** | Explicit mode flag: `withSpaces` (`text.length`) vs `withoutSpaces`; normalize `\r\n` -> `\n` so Windows CRLF doesn't add phantom characters `[PRACTITIONER]` | Show exact remaining chars (e.g., `482 / 500 chars`) |
| **Em-Dash / Typography Guard** | Regex `/\u2014|\u2013|--/` (catches `—`, `–`, and double hyphens `--`) when target style bans dashes or AI-tell punctuation | Warning badge with exact match count + 1-click highlight |
| **Unfinished Placeholder Guard** | Regex `/\b(TODO|TBD|FIXME|XXX)\b|\[(?:INSERT|NAME|DATE|LINK)[^\]]*\]/i` | **Hard Error** — blocks "Ready to Submit" status |
| **Jargon / Tone Guard** | Optional domain denylist (case-insensitive word-boundary regex) | Soft warning listing matched terms |

**Key Rule `[PRACTITIONER]`**: Validators must **never block saving a draft in progress**. Separate *Save Validity* (schema valid -> always saveable) from *Submission Readiness* (all hard guards green -> unlocks "Ready" pill).

## 3. Calendar-Day Arithmetic & 7-Day Rolling Urgency Windows

### Eliminate UTC Midnight Off-By-One Bugs `[PROVEN]`
In JavaScript, `new Date("2026-12-01")` parses as `2026-12-01T00:00:00.000Z`. In US timezones (UTC-5 to UTC-8), `.getDate()` returns **November 30**, breaking "Due Today" and 7-day alerts.

**Fix**: Represent date-only deadlines as `YYYY-MM-DD` strings and convert via UTC epoch-day integers:
```ts
export function toEpochDay(isoDate: string): number {
  const [y, m, d] = isoDate.split("-").map(Number);
  return Math.floor(Date.UTC(y, m - 1, d) / 86_400_000);
}
export function daysUntil(dueIso: string, todayIso: string): number {
  return toEpochDay(dueIso) - toEpochDay(todayIso);
}
```

### Standard Urgency Buckets `[PRACTITIONER]`
Compute urgency deterministically from `delta = daysUntil(dueIso, todayIso)` (ignoring completed/archived items):
- `overdue`: `delta < 0` (Priority 1 — red)
- `due_today`: `delta === 0` (Priority 2 — red)
- `urgent_7d`: `1 <= delta <= 7` (Priority 3 — amber; the core **7-day rolling urgency window**)
- `upcoming_30d`: `8 <= delta <= 30` (Priority 4 — neutral)
- `later`: `delta > 30` or no due date (Priority 5 — muted)

## 4. Multi-Part Deadline Dependency Graphs

Real-world workflows have chained milestones (e.g., *Submit Primary Form* -> unlocks *Secondary Portal* -> due 14 days later; *Request Reference* due 10 days before *Final Submission*). Flat deadline lists miss this and surface child tasks while hiding the prerequisite that unlocks them `[PRACTITIONER]`.

### Pure Dependency-Graph Rules `[CONSENSUS]`
1. **Explicit `dependsOn: string[]` IDs**: Each milestone references prerequisite task IDs.
2. **Cycle Detection at Validation Time**: Run a DFS cycle check in `validateStore()` — reject circular dependencies (`A -> B -> A`) before saving.
3. **Effective Urgency Propagation**: If Task B (`due in 5 days`) depends on incomplete Task A (`no due date` or `due in 20 days`), Task A inherits an **effective deadline** of `min(A.dueDate, B.dueDate)` and is tagged `unlocks: [B.id]`.
4. **Blocked-By-Prereq State**: Task B is automatically marked `waiting_on_prerequisite` until all `dependsOn` tasks have `status === "done"`, preventing wasted work on locked portals.

## 5. Surfacing External Blockers (Bounced Emails & Stalled Dependencies)

The most dangerous silent failure in personal CRMs is an **external stall** (a bounced outreach email, an unreceived portal login, a missing verification document) buried inside a generic `"in_progress"` or `"waiting"` status `[PRACTITIONER]`.

- **First-Class Blocker Schema**: Model `blocker?: { kind: "bounced_email" | "missing_doc" | "portal_locked" | "awaiting_reply"; summary: string; detectedAt: string; retryAfterDays?: number }`.
- **Automatic Escalation Rules**:
  - `bounced_email` -> Immediate **Critical Blocker** (Priority 0, surfaces *above* routine 7-day tasks with action: "Find alternate address & resend").
  - `awaiting_reply` with `daysSince(lastContactedIso, todayIso) >= followUpThresholdDays` (e.g., 7 days) -> Auto-promotes to `needs_followup` action card.
- **Zero-Hiding Guarantee**: Blockers are returned by `getActiveAlerts(store, todayIso)` and pinned to Layer 1 of both the dashboard and `CORE_MEMORY.md` until explicitly resolved.

## 6. Pure Financial & Comparison Math

When a personal CRM compares offers, budgets, grants, or net out-of-pocket costs:
- **Integer Cents or Explicit Dollar Rounding**: Store currency in whole cents (`amountCents: z.number().int()`) or round every intermediate sum with `Math.round()` to prevent IEEE-754 float drift (`0.1 + 0.2 = 0.30000000000000004`) `[PROVEN]`.
- **Return Full Breakdown Objects**: Never return a bare number. Return `{ grossCost, guaranteedAid, conditionalAid, externalAid, netCost, warnings }` so the UI can render transparent tooltips without re-implementing arithmetic.
- **Edge-Case Unit Test Matrix**: Every calculator must have automated tests covering: `$0` cost, aid exceeding gross cost (cap net cost at `$0` or flag refundable surplus explicitly), missing/TBD fields (flag `estimated: true` rather than silently treating `null` as `$0`), and conditional vs. guaranteed awards.

## Sources
- Gary Bernhardt, *Boundaries* (SCNA 2012 — Functional Core, Imperative Shell): https://www.destroyallsoftware.com/talks/boundaries
- MDN Web Docs, JavaScript `Date` ISO-8601 parsing behavior: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/parse
