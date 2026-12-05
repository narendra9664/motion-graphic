# Dark Story Rules: EarnEdits Studio Noir (override the SaaS defaults for `dark-story-reel` only)

These rules apply only to the `dark-story-reel` pipeline (business, tech, AI and fintech stories). Where they conflict with `house-rules.md`, these win for dark-story reels. The hard rules at the bottom always carry over.

**Direction (22 Nov 2026, owner brief):** match the exact visual, pacing and audio DNA of EarnEdits, pushed slightly darker and more mysterious. Clean studio canvases, cut-out real subjects floating in space, Swiss editorial type, frosted-glass proof, smooth magnetic transitions, a calm intimate narrator and a minimalist groove. This replaces the earlier "gritty true-crime newspaper scrapbook" direction (torn clippings, typewriter boxes, full-bleed graded photo plates, whip-blur cuts, trailer drone).

## 1. Format lock (non-negotiable)
- **Aspect ratio:** 9:16 vertical ONLY (`1080×1920`, 30 fps) for Instagram Reels and YouTube Shorts.
- **Folder:** `content/<date>-<slug>/` only. Never generate 16:9 or 1:1 exports in this pipeline.
- **Runtime:** 45–52 s, strict.
- **UI safe zone:** keep all readable text, evidence and key numbers inside the box x 64–920, y 220–1520 (`top: 220px`, `bottom: 400px`, `left: 64px`, `right: 160px`), so platform captions and buttons never cover them.

## 2. Clean studio canvases ONLY
- **Three grounds, nothing else behind text.** Every scene sits on exactly one of these:

  | Ground | Spec |
  |---|---|
  | `OBSIDIAN` | velvety pitch black `#050507` (a barely-there radial lift to `#0B0B0F` behind the subject is allowed) |
  | `CRIMSON` | rich matte crimson, radial `#5C0508` centre to `#0D0102` edge |
  | `GRAPH` | stark architectural light-grey `#E5E5E3` with a crisp 1px `#D2D2CE` grid (no blur, dust, smudge, grain or bokeh) |

- **Per-story accent (owner, 23 Nov 2026):** the colour ground and accent may change per story to fit its subject (e.g. deep violet for an AI startup, cobalt for a bank, toxic green for crypto). Keep the same structure: one pitch-black ground, one rich saturated radial colour ground (centre colour → near-black edge), the light-grey GRAPH paper, and one accent used for hairlines and highlights. Reserve red for losses or warnings if it isn't the main accent. Note the palette in the storyboard.
- **Banned:** busy full-bleed photographs behind text (trading floors, server rooms, cash textures, city canyons), bokeh/particle circles, dust overlays, heavy film grain, grey smudges. A real photo appears only as a cut-out subject or inside a clean framed card, never as wallpaper.
- **Every subject is a real cutout.** People, server blades, currency, hardware, devices and 3D objects are cleanly cut out (`backend/scripts/cutout-person.py` or `npx hyperframes remove-background`) and floated in studio space with:
  - a realistic soft contact shadow (layered `drop-shadow`, wide and low-opacity, offset down); or
  - a glossy floor reflection (flipped copy, `opacity` 0.12–0.2, masked with a vertical fade).
- **Hairline geometry for editorial precision.** Razor-thin `1px` architectural lines: diagonal guides, vertical framing rails, concentric target circles around the focal point, tick marks, measurement brackets. Hairlines are `rgba(255,255,255,0.14)` on dark grounds and `#1A1A1A` at 40% on `GRAPH`. Draw them on with DrawSVG; never thicker than 1.5px.
- **Hard ban on drawn real-world objects.** Never draw people, cash, clocks, servers, buildings, switches, phones, ECG lines or dot grids in HTML/CSS/SVG. If the script names a real object, show a real cutout or a photoreal / matte-3D render of it. HTML/CSS is for type, hairlines and glass cards only.
- **Depth.** Oversize hero cutouts may bleed past the frame edge. No shot leaves more than 30% of the frame as unintended void. Negative space on a clean ground is deliberate, so it must be composed around hairlines and the focal subject, not left as an accident.

## 3. Swiss editorial typography
- **Banned:** torn beige newspaper clippings, distressed typewriter boxes, rubber stamps, red marker scribbles, scrapbook clutter.
- **Main kinetic copy:** `Inter` variable (`backend/assets/fonts/inter-variable-*.woff2`, family `inter-variable`). Sentence case, Regular/Medium/Bold (400/500/700), tight tracking `letter-spacing: -0.03em` (set statically; never animate letter-spacing), line-height 1.05–1.15.
- **Sub-captions:** a tiny muted editorial line under the main copy (Inter 500, 24–28px, `opacity: 0.55`, tracking -0.01em), e.g. source, date, unit.
- **Z-depth anchors only:** tall tight condensed uppercase (`Archivo` 800–900 condensed or `Anton`) is reserved for giant 1–3 word anchors placed BEHIND foreground cutouts. Never for sentences.
- **Frosted-glass UI cards** for evidence badges, alerts, terminals, charts and floating 2.5D proof:
  - `background: rgba(255,255,255,0.06)` on dark grounds, `rgba(255,255,255,0.55)` on `GRAPH`;
  - `backdrop-filter: blur(20px) saturate(140%)`, `border: 1px solid rgba(255,255,255,0.12)`;
  - radius 22–28px, a soft long shadow, Inter type inside;
  - `JetBrains Mono` is allowed only inside a terminal/log card.
- **Max 3 type voices** per reel: Inter, one condensed display face, and (inside terminal cards only) JetBrains Mono. No serif italics.
- **Primary documents** (SEC filings, dockets) appear as crisp clean floating paper cards rendered from the real PDF (PyMuPDF `fitz`), with a soft shadow and a subtle 3D tilt, never torn or distressed. Highlight a line with a clean crimson hairline underline or a translucent crimson highlight bar, not a marker scribble.

## 4. Pacing and the signature visual mix
- **11–13 distinct visual worlds in 45–52 s**: a completely new visual concept every 3–4 s.
- **Never repeat a subject, photo, cutout or composition.** The three grounds rotate (they are the canvas, not the content), but no cutout, card or layout is used as the main visual twice. Ground order should alternate; never the same ground three scenes running.
- **Mandatory set in every reel:**
  1. **2 Z-depth cutout sandwiches:** giant red or white condensed type behind an isolated dark cutout/portrait (ground → giant word → cutout with contact shadow, own parallax drift).
  2. **1 engraved/halftone real-person portrait** (`.claude/skills/media-use/scripts/dither.mjs`) with glowing white eyes OR a surreal editorial collage detail (e.g. a server blade replacing the eyes, a glass card slicing the head).
  3. **1 frosted 2.5D floating UI stack:** terminal / alert / chart glass cards gliding cleanly into frame with staggered Z-depth.
  4. **1 physical data moment** (owner, 23 Nov 2026: "stop making those graphs of lines"): show the key numbers with real objects, never a line chart or a sphere rolling on a track. Example: 22 real $100 bill cutouts (1 bill = $10M) drop into a grid as a counter climbs, then 17 fall out of frame, leaving red ghost marks. Shoot it on `GRAPH` (or another ground) with one continuous camera move. **Banned:** serpentine track/line diagrams, MotionPath line graphs, line charts.
- **Holds:** the main readable line holds ≥ 1.2 s. Micro-flashes of 0.18–0.35 s are allowed only as quiet accents, not as strobe jolts.
- **Deterministic motion:** every animation, including hairline draws, reflections, parallax and object drops, lives in the scene's single paused GSAP timeline. Never CSS `@keyframes … infinite` or `requestAnimationFrame` loops.

## 5. EarnEdits transitions (smooth, magnetic, intentional)
- **Banned:** repetitive horizontal whip-blurs, loud whooshes between scenes, white strobe flashes, lazy crossfades, slideshow hard cuts between unrelated scenes.
- **Zero blank/void frames.** Frame 0 of every scene in `index.html` is fully populated. Mounts overlap (~0.3–0.5 s on alternating tracks) so the screen never drops to empty black or maroon.
- **The 5 signature mechanics.** Never use the same one twice in a row:
  1. **Focal zoom-through / match cut:** push straight into one focal point (an eye, a glowing crimson bar, a silhouette) with `expo.inOut`, emerging inside the next scene with matching scale momentum.
  2. **Crisp crimson bar / mask wipe:** a razor-sharp matte crimson vertical or horizontal geometric wipe that sweeps cleanly across the frame to flip between `OBSIDIAN` and `GRAPH`.
  3. **Clean hard contrast flip:** an instant 1-frame snap from velvet black straight onto bright `GRAPH`, anchored by one clean bass thump. No white strobe.
  4. **Depth-of-field rack glide:** outgoing foreground elements scale gently past camera into soft blur (`blur(12px)`, `opacity: 0`) while incoming glass cards or cutouts glide into sharp focus (`power4.out`).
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
  - subtle tactile micro-SFX at low volume (−22 to −28 dB): `click-soft`, `pop`, `ping`, `key-press`, `ui-click-tactile`, `ui-pop-soft`, `ui-notification-ping` on glass-card reveals, hairline draws and each object landing;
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
- Typing/click micro-SFX under glass terminal cards are an explicit exception to the house "no typing sounds" rule.
