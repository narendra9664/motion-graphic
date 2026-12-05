---
name: dark-story-reel
description: "Produces dark, mysterious 9:16 vertical Reels/Shorts (45–52s) telling unheard stories of business, technology, AI and fintech in the true EarnEdits look: deep wine studio grounds, real photos turned into floating halftone cutouts, a condensed serif that pushes in toward camera, red hand-drawn marker notes, printed paper proof cards, transform transitions (zoom-through, red wave wipe, bar wipe, contrast flip, DOF glide), a calm intimate narrator and a minimalist dark groove. Enforces primary-source research before scripting, a styleframe gate before animating, and vertical-only output."
---

# Dark Story Reel Pipeline: EarnEdits Studio Noir (9:16 Vertical Only)

**Studio Rule Precedence:** follow universal rules in `backend/workflows/house-rules.md` and the style contract in `backend/workflows/noir-story-rules.md`. Where third-party skills (`hyperframes`, `animated-diagrams`, `media-use`, `saas-motion-kit`) disagree, `noir-story-rules.md` wins.

**STRICT FORMAT CONTRACT:** this skill belongs to Frontend 1 (`content/`). Every project MUST be `1080×1920` (9:16 vertical), 45–52 s, for Reels & Shorts. Refuse or warn before creating any 16:9 composition inside `content/`.

**The look in one line:** a real photo turned cream/ink halftone floating on a deep wine ground with grain, vignette and dust, a giant serif word behind it, uppercase serif words pushing in on the voice, red marker boxes/arrows/handwritten notes, and printed paper cards carrying the proof. No glass cards, no Inter headlines, no line charts. Reference reels: `reference/earnedits/`; reference build: `content/2026-11-28-openai-breakout/tools/build_breakout.py`.

---

## Gate 0 — Channel voice (one-time)

The channel narrator is permanent. If `EARN_VOICE` in `backend/scripts/voiceover.mjs` is empty:
1. List the account's voices (`GET /v1/voices`) and shortlist 3 calm, intimate, warm, close-mic conversational male narrators (essay / storytelling tone; not trailer, not newsreader).
2. Render one ~5 s sample line from each with `node backend/scripts/voiceover.mjs sample.txt <dir> <voiceId> --preset earn` (the ASR check runs automatically).
3. Send the samples, STOP for the owner's pick, then set `EARN_VOICE` to that id.

---

## Gate 1 — Mandatory Deep Research Dossier (`RESEARCH.md`) & Script (`SCRIPT.md`)

**NEVER write a script from model memory or a single Wikipedia summary.** Before drafting a spoken line, run a structured research pass (Firecrawl / web search) across at least **4 distinct sources**, prioritising primary records.

### Step 1A: Deep Research Protocol (save to `RESEARCH.md`)
1. **Primary records and artifacts:** SEC filings, court dockets, patents, commits, post-mortems, memos, earnings transcripts, archived contemporaneous news. Record exact URLs, dates, figures and verbatim quotes.
2. **The unheard angle:** what mainstream summaries get wrong or omit; the obscure engineer, loophole, memo or mechanism that actually caused the event.
3. **Timeline of escalation:** a timestamped chronology with verified numbers, so diagrams are factually airtight.
4. **Fact-check and myth filter:** flag viral myths; mark proven vs. alleged.
5. **Visual proof inventory:** 5–7 real on-screen artifacts (figures, filing IDs, 6–10 word verbatim quotes, timestamps, system steps) for printed paper cards, marker notes and the physical data moment.

### Step 1B: Smooth Hypnotic Script (save to `SCRIPT.md`, 45–52 s / 115–125 words)
- **Rhythm:** smooth, flowing, conversational sentences, like a calm friend telling you something unsettling. NEVER choppy staccato fragments. Join beats with "but", "so", "which meant". Vary sentence length.
- **Spine (12 beats):**
  - **0–4 s, the anomaly (hook):** a paradox or impossible number in one flowing sentence. No greetings, no "Today we're…", never "You see".
  - **4–16 s, the hidden mechanism:** the obscure person, dormant code or backroom decision, anchored in a real artifact.
  - **16–38 s, the escalation:** how it spread, with one `[CONTRAST FLIP]` where an overlooked proof changes everything; the 6–8 s continuous-camera physical data moment lives here.
  - **38–52 s, the reframe and loop:** a quotable thesis line (optionally after `[SILENCE 0.4s]`), with the last words flowing grammatically into the first line.
- Calm narrators read ~3.4 words/s inside a sentence, so 120 words ≈ 35–38 s of speech; the rest is breath between sentences. Mark `[BREATH]`, `[CONTRAST FLIP]`, `[EVIDENCE: <citation>]`, `[SILENCE 0.4s]` inline.

### Step 1C: 12-beat storyboard draft (save to `storyboard/STORYBOARD.md`)
Present it with the script (see Gate 2 for the columns), so the owner approves words and pictures together.

> **STOP — GATE 1 APPROVAL:** present `RESEARCH.md`, `SCRIPT.md` and the storyboard. Do not proceed until `"approved"`.

---

## Gate 1.5 — Cut-out Asset Manifest (`ASSETS.md`)

1. Check `backend/assets/` first for reusable cutouts, logos, SFX and fonts.
2. Every subject the script names is a **real cutout** floated on a studio ground: people, hardware, currency, devices, documents. Sources: licensed or public-domain photography (Unsplash/Pexels licence, Commons, LoC), real primary-document PDFs (rendered with PyMuPDF `fitz`, never retyped), or photoreal / matte-3D renders from Canva or Higgsfield. No full-bleed photo plates behind text.
3. **Cut out:** `python backend/scripts/cutout-person.py in.jpg out.png [--noir] [--outline out.svg]` for people and objects (or `npx hyperframes remove-background`). Inspect the edges at 100%; reject halos, missing limbs and desk remnants.
4. **Halftone portrait:** `node .claude/skills/media-use/scripts/dither.mjs --input cut.png --out halftone.png --palette "#050507,#E5E5E3" --point-size 3` (add `#5C0508` for a crimson duotone), then reapply the alpha.
5. **Inspect** every download and cutout with the image-reading tool. Reject off-topic, blurry, under-600px, watermarked or badly cut files and log each rejection with its reason. Record source URL, licence and credit for every file.
6. **Save:** cutouts in `assets/cutouts/`, document cards in `assets/docs/`. Never draw a real-world object in CSS/SVG as a stand-in.

---

## Gate 2 — EarnEdits Storyboard (`storyboard/STORYBOARD.md`)

A numbered table of **11–13 scenes** (a new visual world every 3–4 s). Each row MUST specify:
- **Shot # and timecode** (mapped to script beats).
- **Voice line.**
- **Ground:** `WINE` | `WINE-DARK` | `PAPER` (PAPER for the contrast flip and at most one more beat).
- **Subject:** the real cutout / document card file (no subject repeats).
- **Z-stack:** ground → giant serif word (if any) → halftone cutout with shadow → serif copy + label → red marker / paper card → vignette + grain.
- **Motion:** the GSAP mechanic (serif push-in words, marker DrawSVG, paper card slide + typing, parallax drift, objects dropping into a grid, counter).
- **Transition into the next shot:** one of the 5 mechanics (focal zoom-through, crimson bar wipe, hard contrast flip, DOF rack glide, continuous camera move), never the same twice in a row.
- **Sound:** micro-SFX or one of the 2 `impact-bass` turns.

The table must visibly contain the **mandatory set**: 2 Z-depth cutout sandwiches, 1 halftone real-person portrait (glowing eyes or surreal collage detail), 1 frosted 2.5D UI stack, 1 physical data moment made of real objects (no line or track diagrams) with a 6–8 s continuous camera move, and a 0.4 s loop return into Scene 01's framing.

> **STOP — GATE 2 APPROVAL:** present `ASSETS.md` + the storyboard. Do not build scenes until `"approved"`.

---

## Gate 2.5 — Styleframe Gate (never animate blind)

1. Build ONLY the 3 hero scenes (normally: the hook sandwich, the halftone portrait, the physical data moment). Use real VO timings if the VO exists; otherwise placeholder timing.
2. Export stills with `npx hyperframes snapshot --at <hero moments>`. Open every still and check:
   - wine (or paper) ground with vignette, grain and specks; no wallpaper photo;
   - every subject is a real photo turned halftone, floating with a shadow;
   - giant serif word sits behind the cutout (sandwich beats);
   - uppercase serif lines fit inside 1080 px at their final size;
   - red marker notes read clearly; paper cards look printed, not UI;
   - no accidental void over 30%; text inside the safe zone.
3. Fix and re-snapshot until the stills pass, then present them with `ASSETS.md`.

> **STOP — GATE 2.5 APPROVAL:** do not build the remaining scenes, generate final VO/music or render the full reel until the owner says `"approved"`.

---

## Gate 3 — Voiceover & Picture Pass (VO-locked, only after Gate 2.5 approval)

1. Scaffold via `node backend/scripts/new-project.mjs content <slug> --style dark-story` (creates `content/<date>-<slug>/` at `1080×1920`).
2. Voiceover: `node backend/scripts/voiceover.mjs vo/script.txt vo earn` → `vo/vo.mp3`, `vo/words.json`, `vo/asr.json`. A failed ASR check (exit 2) means regenerate; never ship it. Open or tighten breaths between sentences to land 45–52 s; never use atempo above 1.06.
3. Build each scene in `compositions/scene-XX.html`, locked to `vo/words.json`:
   - one paused GSAP timeline per scene (`window.__timelines["scene-XX"]`);
   - mounts overlap 0.3–0.5 s on alternating tracks; frame 0 of every scene is populated;
   - `DrawSVGPlugin` from `vendor/gsap/` for marker strokes (no line/track diagrams);
   - reuse `sw()`, `finish()`, `hand_rect()` and the `enter_*`/`leave_*` helpers from the reference build; check seams frame by frame (no empty ground > 0.2 s).
4. Render picture + VO, then QA:
   - `npx hyperframes check` (zero layout/contrast/overflow errors);
   - `node backend/scripts/motion-profile.mjs` (no dead flatlines > 1.2 s);
   - `node backend/scripts/watch-video.mjs` on a 540×960 proxy (Gemini critique of smoothness, depth and readability).

> **STOP — GATE 3 APPROVAL:** present render + QA report. Fix flagged shots before audio.

---

## Gate 4 — Minimalist Sound & −14 LUFS Master

1. Music: one bed via `backend/scripts/music.mjs`, e.g. "sleek hypnotic minimalist dark electronic ambient groove, 95 BPM, soft muted warm kick, dark moody analog synth pad, deep sub bass, no risers, no trailer percussion, no orchestral hits". Duck it under the VO; it must stay audible.
2. SFX diet:
   - micro-SFX at −22 to −28 dB on paper-card reveals, marker draws and each object landing (`click-soft`, `pop`, `ping`, `key-press`, `ui-click-tactile`, `ui-pop-soft`, `ui-notification-ping`);
   - `impact-bass` ONLY on the 2 biggest narrative turns;
   - no whooshes on cuts; max 2 soft airy whooshes (≤ −24 dB) under focal zoom-throughs.
3. Optional 0.35–0.5 s music drop-out before the thesis line.
4. Master via `backend/scripts/finish-audio.mjs` to `renders/<slug>-social.mp4` at **−14 LUFS / −1.5 dBTP**.

> **STOP — GATE 4 APPROVAL & CLOSE-OUT:** deliver `-social.mp4`. Copy reusable cutouts, document cards, music beds and SFX back to `backend/assets/` and update its README index.

---

## Studio implementation notes
- **Style contract:** `backend/workflows/noir-story-rules.md` (grounds, halftone subjects, serif type, red marker, paper cards, mandatory set, 5 transitions, voice, sound).
- **Grounds (CSS):**
  - `WINE`: `background:radial-gradient(85% 55% at 50% 46%, #8C1622 0%, #4E0912 48%, #1C0307 100%)`;
  - `WINE-DARK`: `background:radial-gradient(75% 48% at 50% 50%, #4A0A12 0%, #22040A 52%, #080102 100%)`;
  - `PAPER`: `background:radial-gradient(90% 60% at 50% 45%, #F2EBDE 0%, #E4DAC9 68%, #CBBDA6 100%)`.
- **Halftone:** `python backend/scripts/halftone.py cut.png out.png 7 .55 1.35 1200` (cream/ink dots, alpha kept).
- **Contact shadow:** `filter: drop-shadow(0 40px 40px rgba(0,0,0,.45)) drop-shadow(0 8px 10px rgba(0,0,0,.35))`, plus an elliptical blurred shadow div under floating objects.
- **Floor reflection:** a flipped copy (`transform: scaleY(-1)`) at opacity 0.15 with `mask-image: linear-gradient(to bottom, rgba(0,0,0,.6), transparent 40%)`.
- **Physical data moment:** use real cutouts as units (e.g. `backend/assets/cutouts/usd-100-bill.png`, 1 bill = $10M). Give each a cheap `box-shadow` rather than a `filter` (dozens of filtered images stall the renderer). Drop them in with `back.out` staggers, and remove losses with gravity (`y` + rotation, `power2.in`), leaving faint red ghosts.
- **Fonts:** Fraunces-Variable (display serif, 800, opsz 144), Caveat-Variable (marker notes) and JetBrainsMono-Regular (paper cards) ship in `backend/assets/fonts/`; copy them into the project's `fonts/` and declare them with `@font-face` (StaticGuard needs local files).
- **Timeline contract:** each scene is a `<template>` whose paused timeline is registered as `window.__timelines["scene-XX"]`; `index.html` mounts scenes with `data-composition-src`, `data-start`, `data-duration`, `data-track-index`.
- **Never animate `letter-spacing`** (lint error); animate transforms instead.
- **Primary-document crops:** render the real PDF page with PyMuPDF (`fitz`) at 3× and crop; float it as a clean card.
- **Safe-zone overlay:** add class `show` to the `.safe-guide` div in `index.html` while building; remove it before rendering.
- **Typing/click micro-SFX** under typed paper strips are an explicit exception to the house "no typing sounds" rule.
