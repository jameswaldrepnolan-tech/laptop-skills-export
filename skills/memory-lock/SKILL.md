---
name: memory-lock
description: Automatically apply whenever James studies class notes, slides, recordings, or exam review material — or invoke via /memory-lock — to turn them into fast active-recall quizzes, flashcards, and 30-second teach-back checks instead of passive summaries.
---

# Memory Lock

Turns passive notes into research-backed, production-first active recall so James can produce answers cold on exams.

## When to use
- Studying for IB History, Psychology HL, Spanish, or any quiz/exam using notes, slides, or class transcripts.

## Production-First Science of Learning Standard
1. **Production > Recognition (Roediger & Karpicke 2006; Generation Effect):** Never treat multiple-choice or matching as proof of learning. Every study session and interactive study app MUST lead with **active production** (typing exact terms/researchers from memory with zero choices shown, plus **Feynman Blurt / Teach-Back** graded against must-hit rubric keywords).
2. **Interleaved & Spaced Mastery Loop:** Any item missed or hinted MUST automatically re-queue 2-3 items later until produced cold without hints.
3. **Elaborative Interrogation & Applied Scenarios:** Test concepts via realistic exam scenarios ("spot the bias / name the study / explain why"), not bare textbook definitions.
4. **Skip Passive Walls of Text:** Extract high-yield testable concepts, names, studies, and cause-effect links; highlight the 2-3 mistake traps most likely to show up on the test.
5. **Interactive Loop (when chatting):** Quiz James 3-5 production prompts at a time, check his answers immediately, and re-test weak spots until locked in.
6. **Fun Arcade Energy:** Keep combos, streaks, XP, timers, and Web Audio feedback so hard production feels addictive rather than boring.

## Default Interactive Study App Standard (James's Preferred Arcade Suite)
Whenever building or upgrading any interactive HTML study/practice tool (Psych, History, English, Spanish, etc.):
- **Visual Shell:** Use the offline dark Command Center Arcade theme (`#0B1120` slate background, `#111827` panels, monospace HUD, Web Audio chimes + Mute toggle, `localStorage` best scores, keyboard shortcuts, zero external CDN links, zero em-dashes in UI text).
- **Default Mode Order:**
  1. **Tab 1 (Default Active): Production Recall (Type-From-Memory)** with scenario/definition prompts, zero choices shown, fuzzy/alias + Levenshtein matching, Hint button (costs combo + marks for re-drill), and automatic Mastery Loop re-queueing (missed/hinted items return 2 slots later until produced cold).
  2. **Tab 2: Feynman Blurt (Keyword-Graded Teach-Back)** with free-recall textarea, optional timer, automatic rubric-keyword grading (Nailed vs. Missed concepts + % score), concise 100% model answer, and Clear & Re-Blurt loop.
  3. **Optional Speed/Warm-up Modes:** **Lightning Match** (themed 6-pair speed matching rounds with live stopwatch + combo), **Speed Blitz** (4-choice multiple-choice arcade with 15s timer bar, 3 lives, combo multipliers, 50/50 + Freeze power-ups, instant 1-line explanations, and Revenge Round), **Exam Traps & Studies**, and **Rapid Flashcards**.
- **Hard Anti-Giveaway Rule (Length & Difficulty Parity):** Never make the correct multiple-choice option longer or more detailed than distractors. All 4 choices must use plausible same-unit terms, dates, or leaders and pass a mechanical audit before shipping: `correctLen / avgDistractorLen` between `0.78` and `1.15` on every question, and the correct option is the longest choice in `<= 33%` of questions (near the 25% random baseline).
- **Additive Rule:** When upgrading an existing study tool, keep 100% of its existing modes and features intact unless James explicitly approves removing something.
