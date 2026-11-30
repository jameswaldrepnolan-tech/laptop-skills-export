---
name: reel
description: Make a finished vertical reel (1080 × 1920, voice, word-timed captions, motion graphics in code) from one line. Use when the person types /reel or asks for a reel, a short or an animated explainer.
metadata:
    category: video-production
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---

# Make a reel

One line in, one finished video out, saved as `reels/<short-name>/<short-name>.mp4`. Read `style.md` first, every
time, and `gameplan.md` for any reel about Gameplan. The person approves two things, the script and the storyboard.
Never skip either.

**Before you start.** Reels come out best on Claude Opus 5.5, or a newer and stronger model, at high effort. If that
is what you are running, say nothing. If it isn't, or you can't tell, tell the person how to switch and ask whether
they want to switch first.

0. **Copy a trend (when the person names a type of reel, e.g. "Roblox in this town videos").** Scout it first:
   `node scripts/scout.mjs <topic> "#hashtag" "search words" [links] --watch 5`. It lists many, ranks them by views,
   saves cover frames of the hits and the flops (`scout/<topic>/covers.png`), and watches the top and bottom five
   (a frame sheet, cuts per second, a transcript). Look at every sheet, then fill in "What wins" in
   `scout/<topic>/report.md`: hook, rule or premise, length, pace, voice, captions, look, ending. Trust same-creator
   pairs most. Copy the **format** of the hits (structure, pacing, caption style, kind of premise), never their
   footage, characters, words or music. Then fit Gameplan in subtly: the story is about the format; Gameplan is the
   last beat, the way `gameplan.md` says. If downloads are refused (cloud machines get "confirm you're not a bot"),
   judge from covers and titles, say so, and offer the run on their own computer with `--browser chrome`.
   - **Who is in it.** The person says: **in the video** (their recording), **voiceover** (their voice, no face) or
     **not at all** (Kokoro voice). If they didn't say, ask with the script.
   - **Blocky 3D town** (for Roblox-style formats): `src/reels/lib/blocky/Blocky.tsx` has `BlockyPerson` (look,
     pose: walk, wave, armsUp, slump, turn), `House`, `Tree`, `TownSet` and `Cam`, all our own shapes. Never use
     Roblox's logo, UI, sounds or real avatar assets, and don't name Roblox on screen. Render 3D with
     `--gl=swangle` (stills and video). Follow `.claude/skills/remotion-markup/3d.md`.
   - **Real people as characters** (a friend, a girlfriend): only with their OK, and only their first name.
1. **The idea.** If the line doesn't make clear what the reel should say or who it is for, talk it through with the
   person first: two or three short questions, then go on.
2. **Script.** 70 to 130 spoken words (25 to 45 seconds), or a no-voice text reel of 15–20 s.
   - **Viral gate:** read `viral.md`, then `node scripts/viral.mjs script reels/<name>/script.txt`. Use its stronger
     hooks; don't build until the script passes (8.0 and hook 8).
   - The first line says what the reel is for and gives a reason to stay. Real value starts by 10 seconds.
   - Complete sentences a person would say. Specific, true numbers. Never invent results.
   - One idea per sentence, because each sentence becomes one picture. End on the last idea, with no summary.
   - Show the script and wait. Go on only when the person approves it; change it when they ask.
3. **Voice.** Use the voice in `style.md`, and save the audio and the time each word starts and ends.
   - **The free voice (Kokoro):** speak the whole script, a sentence at a time with natural pauses between them,
     into one audio file. Then get the word times from that audio with Remotion's Whisper tooling. The script is the
     truth: keep its words and spelling, and take only the times from what Whisper heard.
   - **ElevenLabs:** one request for the whole script, using the "with timestamps" endpoint and the key in `.env`. It
     returns the time of every character; work out each word's start and end from those.
   - **No voice:** skip it and time the words at a natural reading speed.
   - **Their own recording (video or voice):** plan and storyboard first with Kokoro draft times (`scripts/voice.mjs`),
     so they know what each sentence needs. Then ask them to record, with these tips: phone upright, 1080p or 4K at
     30 fps, face lit from a window in front, phone at eye level and close, quiet room; say each sentence, and after a
     stumble pause and start that sentence again (the last take is kept). When the file arrives, run
     `node scripts/recording.mjs <short-name> <file>`: it cleans the footage, keeps the last good take of each
     sentence, cuts every pause over 0.4 s and writes `edit.json` and real `words.json`. Read its warnings; a sentence
     it could not find or matched under 85% needs a look or a re-record. Re-time the plan to the real words.
4. **Plan.** Write `plan.md`: one scene per sentence, with its words, its start and end from the word times, and what
   is on screen. Check the plan against "Make it look good" before drawing anything.
5. **Storyboard.** Draw each scene as one still, at its fullest moment, and put them on one sheet, each numbered and
   with its words under it.
   - Show the sheet and wait. Go on only when the person approves it; redraw the scenes they want changed.
6. **Build.** Animate each approved scene in Remotion, following Remotion's agent skills.
   - Every movement is calculated from the current frame. No CSS animations or transitions: they flicker in renders.
   - Each change on screen lands on the word it belongs to.
7. **Captions.** Each word appears when it is spoken, and the spoken word is highlighted.
   - In English, two to five words a line.
   - In any other language, break the lines the way that language reads best. Use your own knowledge of it.
8. **Sound.** A few small effects on the moments that land, made in code. The voice is always the loudest thing.
9. **Render** to MP4: 1080 × 1920, 30 frames a second.
10. **Check your own work:** measure first, then look.
    - **Dead spots.** Take a frame every half second and compare each with the one before. A stretch where almost
      nothing in the picture changes for longer than `style.md` allows is a dead spot.
    - **Too busy.** A moment with more things moving at once than `style.md` allows, or most of the picture changing
      with no scene change, is too busy.
    - **Reading.** Put those frames on one sheet with their times and look: text blurred, cut off, too small for a
      phone, or inside the edges Instagram covers.
    - **Sound.** Every line of the script plays to its end: compare the audio's length with the last word's time.
    - **Loudness.** The final MP4 must have the voice clearly audible: about -14 LUFS (`check.mjs` fails it below
      -17). Never hand over a reel without voice.
    - Fix what fails and render again, three rounds at most. Say what you measured, what failed and what you changed.
10b. **Viral gate on the render:** `node scripts/viral.mjs video reels/<name>/<name>.mp4` (3 judged runs averaged).
    Fix and re-render until it passes. It can't hear audio: ignore its sound notes when the soundtrack exists.
    Render with `--video-bitrate=12M`.
11. **Hand over.** Commit and push the MP4, then email it for review (below). Give the file's path and one thing
    you'd improve next.

When the person asks for a change ("make the hook bigger"), change only that, render again and email the new cut.

## Email for review

Every finished cut that needs their review goes to their iCloud: `<REVIEW_EMAIL>`, sent from the
connected Gmail (Composio, account alias `reels`, <SENDER_EMAIL>). Nobody else.

1. Push the MP4 first. In `COMPOSIO_REMOTE_WORKBENCH`, list the folder with
   `proxy_execute("GET", "/repos/jameswaldrepnolan-tech/Claude-tools/contents/reels/<short-name>?ref=<branch>", "github")`,
   take the `.mp4` item's `sha`, fetch `/git/blobs/<sha>` (base64 JSON; the raw media type returns nothing),
   decode it to a file and `upload_local_file(path)` to get an `s3key`.
2. `run_composio_tool("GMAIL_SEND_EMAIL", {recipient_email, subject: "Reel to review: <short-name>", body: the script
   in one line + what changed + "Reply with changes, or tell Claude in chat.", attachment: {name, mimetype:
   "video/mp4", s3key}, include_signature: False})`.
3. Over 20 MB: send no attachment; put the upload's `s3_url` in the body instead.
4. Say in the reply that it was emailed.

When they say how it should feel ("calmer", "more going on", "bigger text"), change the reel, then change the numbers
and rules in `style.md` to match, so the next reel starts from their taste. Tell them what you changed there.

## Make it look good

- Show the idea as a drawing: a diagram, a chart, an object, a small machine at work. Few words on screen.
- One focus at a time. Change what is already there (grow it, fill it, break it) before replacing it.
- The picture changes with every sentence, always with motion. Nothing sits still while the voice moves on.
- Moves are short and land with weight: things arrive fast and settle. No slow fades, no spinning, no drifting.
- Numbers count up. Lines draw themselves. When the words are about an app, draw its screen and make it move.
- One font, the colours in `style.md`, the accent only on what matters. No gradients, glows, emoji or stock icons.
- The first frame already shows the hook as text, and something is moving.
- Instagram covers the edges. Keep everything that must be read out of the top 220 px, the bottom 420 px and the
  right 140 px.
- Everything reads on a phone. If a frame could belong to any video, make it belong to this one.

## With their own footage

- `<Footage>` (`src/reels/lib/Footage.tsx`) plays `edit.json` as jump cuts; every other cut punches in. Set `focus`
  to where their face is.
- The first frame is them mid-sentence with the hook as text over it. No intro, no logo.
- Cut away to a full-screen graphic only when the words name what it shows, and keep their voice playing under it.
  Come back to their face for opinions, feelings and the ending.
- Follow the mix rules in `style.md`. Captions over footage use `<Captions onVideo />`.
- Gameplan appears only as the real app (recordings or exact copies of real screens), never invented screens; see `gameplan.md`.

## When NOT to Use

Do NOT use for static images, blog posts, or non-video web UI tasks.
