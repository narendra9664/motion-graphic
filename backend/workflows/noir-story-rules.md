# Dark Story Rules: EarnEdits Studio Noir (override the SaaS defaults for `dark-story-reel` only)

These rules apply only to the `dark-story-reel` pipeline (business, tech, AI and fintech stories). Where they conflict with `house-rules.md`, these win for dark-story reels. The hard rules at the bottom always carry over.

**Direction (29 Nov 2026, owner-approved):** match the REAL EarnEdits look, measured from their reels in `reference/earnedits/` (frame sheets + cut detection): a deep wine studio ground, black-and-white halftone cutouts, a condensed high-contrast serif that pushes in toward camera, red hand-drawn marker notes, and transform-based transitions (EarnEdits hard-cuts only ~7 times in 27 s). Calm intimate narrator and minimalist groove stay. This replaces the 22 Nov "Inter + frosted glass" version (archived in `content/2026-11-21-knight-capital-440m/storyboard/v3-archive/noir-story-rules-inter-glass-2026-11-22.md`) and the older newspaper-scrapbook direction. Reference build: `content/2026-11-28-openai-breakout/tools/build_breakout.py` (CSS kit, `sw()`, `finish()`, `hand_rect()`, `enter_*`/`leave_*` transitions).

## 1. Format lock (non-negotiable)
- **Aspect ratio:** 9:16 vertical ONLY (`1080×1920`, 30 fps) for Instagram Reels and YouTube Shorts.
- **Folder:** `content/<date>-<slug>/## 2. Studio grounds and halftone subjects
- **Grounds** (every scene sits on one):

  | Ground | Spec |
  |---|---|
  | `WINE` (default) | radial `#8C1622` centre → `#4E0912` → `#1C0307` edge |
  | `WINE-DARK` | radial `#4A0A12` → `#22040A` → `#080102` (data moments, the "lights out" turn) |
  | `PAPER` | warm cream radial `#F2EBDE` → `#CBBDA6`, ink-black type; used for the hard contrast flip and one sandwich |

- **Atmosphere on every scene:** radial vignette, static film grain (SVG turbulence, overlay ~0.22), 5–8 soft dust specks drifting up. (This overrides the old "no grain/bokeh" ban.)
- **Per-story palette:** wine is the house default; the ground hue may change per story if the owner asks, keeping the same structure (saturated radial + dark variant + paper) and one red marker accent.
- **Every subject is a real photo turned halftone:** cut out (`npx hyperframes remove-background`, OpenCV fixes), then `python backend/scripts/halftone.py in.png out.png [cell 6–9] [mix .55] [contrast 1.35] [maxw]` → cream `#EDE6DA` / ink `#141012` dot screen at 45°, alpha kept. Float it with a soft shadow, a slow drift and a small rotation. Rectangular photos (documents, sheets) may stay rectangular as tilted cards.
- **Glow accents:** red screen-blended glows on eyes, LEDs and lights (white core → `#FF3B47` → transparent).
- **Hard ban on drawn real-world objects** still stands: people, money, servers, locks, devices are real photos. CSS draws only type, paper cards, marker strokes, glows and grain.
- **No void frames:** no scene shows an empty ground for more than ~0.2 s; objects arrive with the transition.

## 3. Typography and marks
- **Display serif:** Fraunces variable (`backend/assets/fonts/Fraunces-Variable.woff2`), weight 800, `font-variation-settings: "opsz" 144`, UPPERCASE, line-height .9, cream `#EDE3D1` with a soft warm glow (`text-shadow: 0 0 34px rgba(255,214,196,.28)`); ink `#1A0F10` and no glow on PAPER.
- **Mixed sizes:** headline lines mix big words (100–150 px) with small connecting words (52–64 px) in the same line, centred. Keep every line inside 1080 px (check at its final size).
- **Word reveal:** each word pushes in from `scale 1.9, blur 14px, opacity 0` → 1 in 0.42 s `expo.out`, synced to its VO word start (−0.05 s); clear the filter after.
- **Giant sandwich word:** 200–400 px serif behind a floating cutout (e.g. SANDBOX, PASS).
- **Red marker (`#FF3B47`):** hand-drawn boxes (`hand_rect`), circles, arrows, strike-throughs and underlines drawn on with DrawSVG; Caveat handwriting notes (64–92 px) revealed left-to-right with a clip.
- **Labels:** tiny Fraunces 700 caps, letter-spacing .14em, 21–24 px, opacity .7 (source, date, "verbatim").
- **Documents and verbatim quotes:** a cream printed paper strip/card, slightly rotated, JetBrains Mono inside, typed on per character; damning phrases get a red marker underline after they finish typing.
- **Banned:** frosted-glass cards, UI chrome, Inter/sans headline copy, line charts.

y documents** (SEC filings, dockets) appear as crisp clean floating paper cards rendered from the real PDF (PyMuPDF `fitz`), with a soft shadow and a subtle 3D tilt, never torn or distressed. Highlight a line with a clean crimson hairline underline or a translucent crimson highlight bar, not a marker scribble.

## 4. Pacing and the signature visual mix
- **11–13 distinct visual worlds in 45–52 s**: a completely new visual concept every 3–4 s.
- **Never repeat a subject, photo, cutout or composition.** The three grounds rotate (they are the canvas, not the content), but no cutout, card or layout is used as the main visual twice. Ground order should alternate; never the same ground three scenes running.
- **Mandatory set in every reel:**
  1. **2 Z-depth cutout sandwiches:** giant cream/ink serif type behind an isolated dark cutout/portrait (ground → giant word → cutout with contact shadow, own parallax drift).
  2. **1 halftone portrait** (`backend/scripts/halftone.py`) with glowing red eyes OR a surreal editorial collage detail (e.g. a server blade replacing the eyes, a paper strip slicing the head).
  3. **1 printed-document moment:** a paper card or strip (directory listing, report, verbatim quote) slides up and types on, with red marker on the key phrase.
  4. **1 physical data moment** (owner, 23 Nov 2026: "stop making those graphs of lines"): show the key numbers with real objects, never a line chart or a sphere rolling on a track. Example: 22 real $100 bill cutouts (1 bill = $10M) drop into a grid as a counter climbs, then 17 fall out of frame, leaving red ghost marks. Shoot it on `WINE-DARK` (or another ground) with one continuous camera move. **Banned:** serpentine track/line diagrams, MotionPath line graphs, line charts.
- **Holds:** the main readable line holds ≥ 1.2 s. Micro-flashes of 0.18–0.35 s are allowed only as quiet accents, not as strobe jolts.
- **Deterministic motion:** every animation, including hairline draws, reflections, parallax and object drops, lives in the scene's single paused GSAP timeline. Never CSS `@keyframes … infinite` or `requestAnimationFrame` loops.

## 5. EarnEdits transitions (smooth, magnetic, intentional)
- **Banned:** repetitive whip-blurs, loud whooshes between scenes, lazy crossfades, slideshow hard cuts between unrelated scenes.
- **Zero blank/void frames.** Frame 0 of every scene in `index.html` is fully populated. Mounts overlap (~0.3–0.5 s on alternating tracks) so the screen never drops to empty black or maroon.
- **The 5 signature mechanics.** Never use the same one twice in a row:
  1. **Focal zoom-through:** the outgoing camera scales ×5–8 into one focal point (a red LED, a folder name, a full stop) with `power3.in`; the next scene opens with a circular iris from that same point and settles from scale 1.35.
  2. **Red wave wipe / bar wipe:** the incoming scene is revealed by a wavy clip edge riding a red `#B3121F` band (EarnEdits signature), or by a clean vertical cream/red bar sweeping left → right.
  3. **Clean hard contrast flip:** an instant snap from dark wine onto `PAPER` (brief 0.28 s flash decay), anchored by one bass thump.
  4. **Depth-of-field rack glide:** outgoing foreground elements scale gently past camera into soft blur (`blur(12px)`, `opacity: 0`) while the incoming scene or cutouts glide into sharp focus (`power4.out`).
  5. **Unbroken continuous camera move (Act 3):** zero cuts for 6–8 s. One continuous camera move across the physical data moment (push, glide or pull-back) while objects arrive and leave.
- **Seamless loop return:** the final 0.4 s scales or wipes straight into the exact opening framing of Scene 01, so the loop point is barely noticeable.

## 6. Voice: calm, intimate, conversational
- **Script rhythm:** smooth, flowing, conversational sentences that carry the viewer forward. NEVER choppy staccato fragments ("No hacker. No rogue trader."). One idea per sentence; vary length; join beats with "but", "so", "which meant".
- **Length:** 115–125 words for the 45–52 s runtime. Calm narrators read about 3.4 words/s inside a sentence (measured 22 Nov 2026), so 120 words is roughly 35–38 s of speech: the runtime is reached with real breaths between sentences (line breaks, opened or tightened in the VO edit), not by slowing the voice.
- **Narrator:** `node backend/scripts/voiceover.mjs script.txt vo earn` (the `earn` preset):
  - the permanent channel voice: Jonathan `eocOcfJL8piTXLNNpSCR` (`EARN_VOICE` in `voiceover.mjs`, owner's pick 22 Nov 2026), calm, intimate, warm, close-mic; never a loud trailer voice or a stiff newsreader;
  - `eleven_multilingual_v2`, stability 0.52, similarity 0.78, style 0.18, speed 1.0;
  - gentle "intimate" chain (highpass 70 Hz, +1.5 dB @180 Hz, −1 dB @3 kHz, +1 dB air @10 kHz, 2:1 compression).
- **Mandatory ASR check:** the preset transcribes the take with ElevenLabs `scribe_v1` and aligns it to the script. Any invented or dropped word (a "Freeza"-style glitch) fails the run (exit code 2, report in `vo/asr.json`). Never ship a failed take; regenerate it.
- **Loop line:** the last sentence flows grammatically into the first line. Trim in the silence after the last word, never mid-syllable, and confirm the tail in the ASR report.

## 7. Minimalist sound design
- **Music bed:** one sleek, hypnotic, minimalist dark electronic / ambient groove from `backend/scripts/music.mjs`: ~95 BPM, soft muted warm kick, dark moody synth pad, sub bass. Zero loud trailer percussion, no risers, no orchestral hits. Ducked under the VO (audible, never buried).
- **Optional:** one 0.35–0.5 s music drop-out before the thesis line.
- **SFX diet:**
  - subtle tactile micro-SFX at low volume (−22 to −28 dB): `click-soft`, `pop`, `ping`, `key-press`, `ui-click-tactile`, `ui-pop-soft`, `ui-notification-ping` on paper-card reveals, marker draws and each object landing;
  - `impact-bass` ONLY on the 2 biggest narrative turns (one of them is usually the hard contrast flip);
  - no whooshes on cuts. A soft airy whoosh (`whoosh-airy-a/b`, ≤ −24 dB) is allowed under a focal zoom-through, max 2 per reel.
- **Master** −14 LUFS / −1.5 dBTP via `backend/scripts/finish-audio.mjs`.

## 8. Gates, inspection and real people
- **Inspect every asset** (downloads and cutouts) with the image-reading tool. Reject off-topic, blurry, under-600px, watermarked or badly cut files and log each rejection in `ASSETS.md`.
- **Gate 2.5 Styleframe Gate:** build only the 3 hero scenes first, snapshot them, inspect them, then STOP for the owner's "approved" before building the rest or generating final audio.
- **Real people:** portraits only from licensed or public-domain sources, credited in `ASSETS.md`. On a named real person, use the surreal-collage variant rather than glowing eyes unless the record establishes culpability; glowing eyes are fine on anonymous or representative figures.
- **Audio hygiene:** never claim a music bed exists until it is mixed in; run `silencedetect` and the ASR report after every splice or tempo change.

## Hard rules carried over
- Never write "You see".
- Every claim sourced; allegations about real people attributed, never stated as fact.
- Master the final render to −14 LUFS / −1.5 dBTP.
- Typing/click micro-SFX under typed paper strips are an explicit exception to the house "no typing sounds" rule.
