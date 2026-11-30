---
name: reelgrowthautomationexpert
description: Operational expertise for Gameplan's autonomous cloud Instagram Reels growth, high-craft Remotion production, visual QA, publishing, and analytics loop (@game_planai).
metadata:
    category: growth-and-video
    freshness: high
    last_verified: "2026-11-30"
license: MIT
---

# Reel Growth Automation Expert (`@game_planai`)

## 1. Instagram Reels Algorithm & Breakout Mechanics (2026)
- **Top 3 Ranking Signals:** Watch time / completion rate, **DM Sends (shares per reach)**, and **Saves** (likes matter far less for non-follower breakout).
- **1.3-Second Fixation Window:** Frame 0 MUST deliver immediate visual intrigue + safe-zone hook headline + spoken hook on word 1. Zero logo intros, zero slow fade-ins.
- **Skip Rate Penalty:** If viewers swipe away in < 3s, distribution stalls. Open in the middle of relatable tension, not with "Hey guys, today I want to show you..."
- **Non-Follower Breakout:** Reels test on a small pool first. To break out from a small account (`@game_planai`), design every Reel around one shareable trigger: *"Who would send this to a teammate or parent, and why?"*
- **Optimal Cadence & Windows (US Student-Athletes & Parents):**
  - Quality > volume: 3–4 high-craft Reels/week.
  - **Athlete windows:** 3:30–5:00 PM ET (post-school/pre-practice) & 8:00–10:00 PM ET (homework/wind-down).
  - **Parent windows:** 7:00–8:30 AM ET (morning coffee/commute) & 7:30–9:30 PM ET (evening check-in).

## 2. Audience Targeting Matrix
Rotate intentionally across 4 cohorts (never repeat the same cohort or visual template twice in a row):
1. **Broad Student-Athletes (HS & College):** 6am practice + late bus + 11:59pm Canvas deadline + "what time are you done?"
2. **Sport-Specific Niches:** XC/Track (meets, splits, early long runs), Soccer/Basketball/Volleyball (tournament weekends, club travel, late coach texts), Swim (5am pool), Football (film + lift + practice).
3. **Academic-Heavy Athletes (AP/IB/Honor Roll):** Lab reports, exam weeks, fitting study blocks around 3-hour practice.
4. **Sports Parents (Paying Decision-Makers):** "Stop asking 'when are you done?'", Sunday week-ahead, 9 PM "Tomorrow" email, juggling multi-kid club schedules.

## 3. Hook Formulas, Retention Pacing & Anti-Slop Rules
- **Length:** 25–45 seconds (**70–130 spoken words**).
- **Pacing:** 0.5–0.75 cuts/sec. Never static > 1.0s. Max 2 moving elements at once.
- **Proven Hook Structures:**
  - *Specific Credibility + Chaos:* "I ran a 2:56 marathon in high school and I still couldn't figure out when I'd be done tonight."
  - *Group Chat / Coach Text Chaos:* "Every coach thinks their app is the only app you check."
  - *Painful Time Math:* "Practice moved to 6am, lab report due at midnight, and my mom just texted 'when are you done?'"
  - *Parent Relief:* "Parents of student-athletes: you don't need 4 group chats to know when practice ends."
- **Anti-Slop / Truthfulness Rules (`gameplan.md`):**
  - Creator voice: James Nolan — relaxed, witty teammate tone. Short sentences. Real details.
  - NEVER corporate, salesy, or AI-sounding ("revolutionize", "streamline", "game-changer", "unlock").
  - ONLY show/claim features LIVE in Gameplan right now (`Screenshot Import -> Add all`, `Today "Done at"`, `Goals -> Calendar`, `Connect your apps`, `Parent share page / 9pm Tomorrow email`, `Study blocks`, `Sleep nudges`, `Team links`).
  - NEVER say "download on the App Store", NEVER quote prices, NEVER invent user counts/testimonials, NEVER show real competitor logos or real people's private data.

## 4. Visual Craft Standards (`style.md` + Scene Primitives)
- **Palette:** Ink `#08110B`, White `#F5F7F4`, Accent Green `#2BEA6A`, Quiet `rgba(245,247,244,0.4)`.
- **Typography:** Archivo (`Archivo-latin.woff2`), headlines weight 900 condensed uppercase, captions weight 700, smallest text >= 44px.
- **Safe Zones (1080x1920):** Top `220px`, Bottom `420px`, Right `140px` clear of essential text/UI.
- **Visual Variety:** Use `src/reels/lib/scenes/` primitives (`KineticHook`, `PhoneChatCard`, `RealAppShowcase`, `DoneAtReveal`, `SplitBeat`, `EndCtaSting`) + real `390px` app captures (`GamePlan/e2e/reel-shots.ts` or live `https://gameplanapp.duckdns.org` captures).
- **Audio:** Voice leveled to `-14 LUFS` (`voice.mjs` or `recording.mjs`), subtle SFX cues (`sfx.mjs`: `tick`, `pop`, `thud`, `check`, `swish`), optional low music bed (`soundtrack.mjs` at -22dB under voice).
- **Logo Rule:** `GameplanLogo` ONLY at the end of the Reel.

## 5. Cloud Pipeline, Visual QA & Failure Recovery (0 LLM Tokens)
- **Cloud Render:** GitHub Actions `render-reel.yml` (`ubuntu-latest`) runs Kokoro TTS + Whisper timing + Remotion 1080x1920 30fps MP4 + `check.mjs` + Frame 0 PNG extraction.
- **Mandatory Visual QA Gate:** Inspect `frame0.png` and `check/sheet.png` + `check/report.json`:
  - Zero dead spots > 1.0s
  - Audio covers last word + loudness >= -17 LUFS
  - Safe-zone compliance (no text under IG UI)
  - Frame 0 has immediate hook + visual contrast
  - Cap automated fix/re-render retries at **2** to protect quota.

## 6. Publishing, Comment-to-DM Funnel & Analytics Loop
- **CTA:** `"Comment PLAN and I'll send you the link"` (paired with `GamePlan/server/routes/instagram.ts` DM auto-reply).
- **Spam-Safe Comment-to-DM:** Use specific keyword (`PLAN`), vary public comment replies, respect Meta's 24-hour messaging window, never send unsolicited DMs.
- **Operating Modes (`config.json`):**
  - `approval` (default): Email MP4 + caption + QA score to founder (`cloud-email.mjs`) + show in `/admin/os`. Reply `POST` or click Approve -> triggers `publish-reel.yml`.
  - `auto`: Reels passing all checks + QA >= 9.0/10 publish automatically via Instagram Graph API resumable upload (`rupload.facebook.com` -> poll `FINISHED` -> `media_publish`), with Zapier webhook fallback.
- **Feedback Loop:** `analytics.mjs` pulls IG Insights (views, reach, avg watch time, shares/sends, saves, comments) + Gameplan `/api/admin/stats` signups, updating cohort/hook/format weights in `playbook.json`.

## When NOT to Use

Do NOT use for general web app engineering or non-video marketing tasks; never auto-publish Reels without explicit founder approval.
