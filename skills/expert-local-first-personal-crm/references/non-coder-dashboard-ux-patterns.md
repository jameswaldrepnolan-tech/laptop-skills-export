# Non-Coder Dashboard UX Patterns for Local-First Personal CRMs

**Evidence Basis**: Nielsen Norman Group (NN/g) *Progressive Disclosure* and cognitive-load research, WCAG accessible status-indicator guidelines, and local-first desktop/web ergonomics.

## 1. Calm 2-Layer Progressive Disclosure (`[PROVEN]`)

Non-technical founders, students, and operators open a personal dashboard to answer two immediate questions: **"What needs my attention today?"** and **"Am I on track?"** Kitchen-sink dashboards with 20 cards, raw tables, and filter toolbars trigger decision fatigue and abandonment `[PROVEN]`.

Cap disclosure depth strictly at **2 layers** `[CONSENSUS]`:

| Layer | What Lives Here | Strict Rules |
| :--- | :--- | :--- |
| **Layer 1: Calm Command Overview** (default landing view) | 1. **Critical Blocker Banner** (only rendered if >=1 blocker exists, e.g., bounced email)<br>2. **"Today's Top 3 Actions" Hero** (sorted by priority/urgency)<br>3. **3–4 Plain-English KPI Cards** (e.g., Ready, Due This Week, Blocked, Best Net Cost)<br>4. **Scannable Active List** (status pills + 1-line next step) | - **Never hide critical alerts or blockers** behind a tab or toggle `[PROVEN]`<br>- Cap Top Actions hero at **3 items** (with *"View all N upcoming"* link)<br>- Zero filter toolbars or technical settings visible by default |
| **Layer 2: On-Demand Detail Drawer / Expandable Card** | Full item details, draft editor + copy button, checklist sub-tasks, cost breakdown, contact history | - Opens smoothly in-context (slide-over drawer or accordion) without losing scroll position<br>- Descriptive triggers with strong **information scent** (*"Open Draft & Word Count"*, never vague *"More"* or *"Details"*) `[PROVEN]` |

## 2. Zero Jargon & Zero Raw Data Exposure (`[CONSENSUS]`)

Never leak implementation details into the user interface:

| Never Show Non-Coders | Show Instead |
| :--- | :--- |
| Raw JSON textareas, `schemaVersion: 2`, or UUIDs (`c4a8-9f12`) | Clean form inputs and human titles |
| Enum keys (`bounced_email`, `waiting_on_prereq`, `needs_followup_7d`) | Plain-English pills (`Email bounced`, `Waiting on step 1`, `Follow up this week`) |
| ISO timestamps (`2026-12-04T00:00:00.000Z`) | Relative + friendly date (`In 3 days · Dec 4`) |
| Stack traces or `EPERM` / Zod error arrays | Calm recovery banner: *"Couldn't save right now — click Retry (your last copy is safe)."* |

## 3. High-Leverage Patterns for Non-Technical Operators

### A. Scannable Semantic Status Pills
- Limit active workflow states to **4–5 clear buckets** (e.g., `Blocked`, `Action Needed`, `Waiting`, `Ready`, `Done`).
- Always combine **color + short icon/dot + plain text label** (never rely on color alone — fails colorblind users and slows scanning) `[PROVEN]`.

### B. Default-Hidden Archive / Dropped Toggle
Dropped options, declined offers, or completed past cycles create visual guilt and noise if mixed into active views, yet deleting them destroys historical context `[PRACTITIONER]`.
- Hide `status === "archived" | "dropped"` by default across Layer 1 and comparison views.
- Place a quiet, explicitly labeled toggle in the section header: **`Show archived (4)`**.
- Keep archive/restore reversible in 1 click (never destructive permanent delete as the default action).

### C. Side-by-Side Comparison Cards
When deciding between 2–4 finalists (schools, vendors, clients, or offers):
- Show **at most 3–4 cards side by side** on desktop (stack cleanly on narrow screens).
- Align identical rows horizontally across every card (e.g., Fit Score, Total Cost, Net Out-of-Pocket, Key Trade-off, Next Deadline) so the eye scans horizontally without mental translation `[CONSENSUS]`.
- Highlight the best value per row subtly (e.g., green badge on lowest net cost) and include an explicit *"Estimated"* tag whenever any underlying input is TBD.

### D. One-Click Copy-to-Clipboard With Live Limit Badges
For personal CRMs that feed external portals, email clients, or forms:
- Pair every pasteable draft block with a prominent **Copy** button that copies clean plain text and flashes **`Copied!`** for 2 seconds.
- Display a live validation badge right beside the Copy button:
  - **Green (`238 / 250 words ✓ Ready`)** when within word/char limits and free of placeholders/em-dashes.
  - **Amber (`248 / 250 words · 1 em-dash`)** for soft style warnings.
  - **Red (`271 / 250 words · 21 over limit`)** for hard overflows.
- Always allow copying even on warnings, but clearly display what failed so the user never pastes an over-limit or placeholder-ridden draft into a live form `[PRACTITIONER]`.

## 4. Zero-Friction Local Runtime & One-Command Startup

A non-coder will abandon a local dashboard if starting it requires opening a terminal, typing 3 commands, and hunting for a port `[PRACTITIONER]`.

- **Stack Choice & Loopback Hardening**: Lightweight Node local server (Vite+React static build served by Node/Express/Hono, or Next.js local server) bound strictly to **`127.0.0.1`** (never `0.0.0.0` on public Wi-Fi — prevents LAN exposure of private personal data) `[CONSENSUS]`. On mutation endpoints (`POST`/`PUT`/`DELETE`), also verify `Host` (`127.0.0.1:<port>` / `localhost:<port>`) and `Origin` headers so an unrelated website open in another browser tab cannot trigger localhost CSRF or DNS-rebinding writes `[PROVEN]`.
- **Single-Command / Double-Click Launch**: Provide a root launcher (`start-dashboard.bat` on Windows / `start-dashboard.command` on macOS, plus `npm start`) that executes in order:
  1. Validates/migrates `data/private/store.json` (or boots clean demo mode if requested).
  2. Regenerates `CORE_MEMORY.md` so AI memory is fresh on launch.
  3. Starts the local server on a predictable port (with automatic fallback if busy).
  4. Auto-opens `http://127.0.0.1:<port>` in the default browser.
- **Visible Save Confirmation**: Show a quiet `"All changes saved locally · Synced to AI memory"` indicator in the header so non-coders trust their edits are persisted without hunting for a manual Save button.

## Sources
- Nielsen Norman Group, *Progressive Disclosure*: https://www.nngroup.com/articles/progressive-disclosure/
- Nielsen Norman Group, *Minimize Cognitive Load to Maximize Usability*: https://www.nngroup.com/articles/minimize-cognitive-load/
- W3C WCAG 2.1, *Use of Color (1.4.1)*: https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html
