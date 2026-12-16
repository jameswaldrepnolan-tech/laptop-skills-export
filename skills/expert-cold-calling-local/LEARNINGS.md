# Local Business Cold Calling — Verified Learnings

Only durable, active call-floor rules. Superseded early drafts have been cleared to prevent bloat.

## Active Verified Rules

### 2026-12-15 — `[VERIFIED]` "Real James" Zero-Gimmick Honest Student Opener
- **Pattern / Failure Mode**: Playful gimmicks like *"you want the good news or the bad news?"* felt rehearsed on the phone and caused nerves/early hang-ups ("Not Interested" fast).
- **Rule / Correction**: Lead as yourself—a straight-shooting high school student in/from Florida, zero tricks: *"Hey, I'm James. I'll be totally honest, this is a cold call. Hang up if you're on a job. I'm a high school student [in/from] Florida building simple one-page websites for [trade] guys..."*
- **Evidence**: Direct founder feedback (15-call batch review) + `solo-call-desk/script-engine.mjs`.

### 2026-12-14 — `[VERIFIED]` Playful Disarming Honesty + "Land the Plane" Pause (Kill Clinical Stiffness)
- **Pattern / Failure Mode**: Over-polite, clinical phrasing (`"Totally fair"`, `"Yeah, that makes total sense"`, `"All good, I'll let you go"`) felt neutral and robotic instead of fun, high-energy, and human.
- **Rule / Correction**: Use Owen Santos's playful 3-beat opener (`1A` confirm name -> `1B` *"good news or bad news?"* -> `1C` honest cold-call reveal + concrete Google proof) and **land the plane**: pause 1-2 seconds after the joke/reveal so they can laugh with you before asking the next question. Keep objections varied, smiling, and low-pressure (`"Would you be mad if..."`, `"No sweat at all!"`).
- **Evidence**: Owen Santos live cold-call breakdown (`@_owensantos_` / `Dg6BpiABdmC`) + James Nolan voice calibration; deployed across `solo-call-desk/script-engine.mjs`, `opener-auditor.mjs`, `index.html`, `phone.html`, and `expert-cold-calling-local/SKILL.md`.

### 2026-12-14 — `[VERIFIED]` Ban "Quotes" & Clipped Fragments; Speak Like a Normal Human
- **Pattern / Failure Mode**: Saying `"quotes"`, `"quote page"`, `"nowhere to send job photos"`, and clipped telegraphic fragments (`"Intentional, or just slammed?"`, `"Handle quotes by phone?"`) sounded stiff and unnatural on live calls. To tradesmen, "quote" means a formal binding contract, not an initial inquiry.
- **Rule / Correction**: Use everyday trade language (`"estimates"`, `"ballpark"`, `"text you what they need"`, `"no link or page on Google"`), normal conversational glue words (`"yeah"`, `"honestly"`, `"so"`, `"just"`), relaxed pacing with longer pauses after they talk (Gong Labs data), and a low-friction offer to text a free rough version instead of pushing a stiff 5-minute calendar slot upfront.
- **Evidence**: Direct founder feedback + contractor subreddit analysis (`r/handyman`, `r/lawncare`, `r/sweatystartup`) + Gong Labs cold-call research; deployed permanently across `solo-call-desk/script-engine.mjs`, `opener-auditor.mjs`, and `expert-cold-calling-local/SKILL.md`.

### 2026-12-14 — `[VERIFIED]` Strict 15–150 Google Reviews + No-Website Sweet Spot (Zero 0-Review or Franchise Junk)
- **Pattern / Failure Mode**: YellowPages scraping dumped 261 zero-review listings into `leads.json`, and uncapped Google Maps scrapes let 1,000+ review franchises slip in.
- **Rule / Correction**: Filter strictly for **15 to 150 Google reviews**, **4.3+ stars**, **No Website** (top priority) or **Social-Only**, real local 10-digit phone (no toll-free), and zero national franchises or retail/mower repair shops via `scripts/scrape-gmaps-leads.py` ($0 local Playwright scraper).
- **Evidence**: Cleaned 303 out-of-range leads + 7 non-service shops and replaced with 176 verified sweet-spot leads across EST, CST, MST, PST, and HST.

### 2026-12-12 — `[VERIFIED]` No Bait-and-Switch or Permission-Begging on Line 1
- **Pattern / Failure Mode**: Opening with *"Are you taking on more customers?"* felt like a bait-and-switch, and *"quick question"* / *"got 15 seconds?"* sounded like an amateur telemarketer.
- **Rule / Correction**: Always use a clean 2-beat human opener (`"Hey, is this [ShortBiz]?"` -> STOP & WAIT -> relaxed Google-page observation). Never claim a mockup is already made before they say yes; offer to mock up a free rough version tonight.
- **Evidence**: Live call-floor testing by James + enforced in `opener-auditor.mjs`.

### 2026-12-09 — `[VERIFIED]` Honest Solo Pricing & Brand Isolation
- **Pattern / Failure Mode**: Pitching complex monthly retainers or hiding age/solo status triggered skepticism.
- **Rule / Correction**: Client-facing brand is **Nolan Local Web** (never leak DialFloor). Own being a student from Florida honestly when asked. Lead with **$497 one-time, $0/month hosting + free 5-star review QR card**; backup **$0 down + $99/mo** only on cash pushback.
- **Evidence**: Founder strategy alignment + `BUSINESS_GOALS.md`.
