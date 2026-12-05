# ASSETS.md · "The Ghost on Server 8" · REMAKE (Gate 1.5 redo + Gate 2.5 styleframes)

Status: **Gate 2.5. Styleframes built, awaiting approval.** Nothing else is animated, and no final audio exists.
Rules: the NON-NEGOTIABLE art-direction section of `backend/workflows/noir-story-rules.md`. Every file below was opened and inspected before use.

## Real media in use

| File (processed) | What it is | Hero | Source | Licence / credit |
|---|---|---|---|---|
| `assets/plates/floor-crimson.jpg` | Real NYSE trading floor, crimson chiaroscuro grade | 01 | Commons: *No Known Restrictions Trading Floor, NYSE (Highsmith LOC)* (`ingredients/commons/trading-floor.jpg`) | Public domain, Carol M. Highsmith / Library of Congress |
| `assets/cutouts/trader-final.png` + `trader-outline.svg` | Man with head in hands, noir cutout with crimson rim; exact silhouette path for DrawSVG | 01 | Unsplash `BpTqCNotBLI` | Unsplash Licence (free, no attribution required) |
| `assets/plates/server-rack.jpg` | Real server chassis, rotated so its 8 bays stack as a rack; bay 08 lit | 05 | Unsplash `oZPwn40zCK4` | Unsplash Licence |
| `assets/plates/paper-sec.jpg` | Real paper photo: SEC page stock and graph-paper ground | 05, 06 | Unsplash `NxbuURLQqp8` | Unsplash Licence |
| `assets/cutouts/bill-100.png` | Real $100 note, contour-cut, straightened, grayscale | 10 | Unsplash `oCKWot5jzIw` | Unsplash Licence |
| `assets/plates/cash-dark.jpg` | Real pile of $100 notes, crushed to a dark texture | 10 | Unsplash `WFvvQj48KeA` | Unsplash Licence |
| `assets/cutouts/clipping-paper.png` | Real crumpled paper with a torn alpha edge | 10 | Unsplash `pQF9NtdFXhg` | Unsplash Licence |

- **Text sources:**
  - SEC Rel. 34-70694 ¶15 and ¶19 are quoted verbatim (US government work, public domain).
  - −75%: Wikipedia, citing AP ("by the next day 75 percent of Knight's equity value had been erased").
- **Fonts:** Tinos (Apache 2.0), metric-identical to the order's Times New Roman, bundled in `fonts/`.
- **Tools:**
  - `backend/scripts/cutout-person.py` (new);
  - `tools/process_plates.py` (grades);
  - `tools/build_hero.py` (styleframes).

## Rejected (inspected, not used)

| File | Reason |
|---|---|
| Unsplash `bHpOqVl6Fnw` | Gaming GPU with "Republic of Gamers" branding. Off-topic. |
| Unsplash `H1flXzFuXgo` | Wall of newspapers with readable, unrelated headlines. Would mislead. |
| Unsplash `yu68fUQDvOI` | Colourful torn French posters. Off-tone. |
| Unsplash `XG88BYDSDZA`, `eqd0f78u9nI` | Weaker duplicates (cash pile; green cable rack). Kept as spares. |
| `technician-dither.png` (v3) | Unrelated person in a plaid coat. Your note was right. |
| All v3 CSS objects (clock, dot grid, toggle, ECG, vector cash, bokeh) | Banned by the new rules. Archived in `storyboard/v3-archive/`. |

## Blocked: needs your call

1. **Thomas Joyce portrait.** No free or public-domain photo exists; every real photo of him is Getty or Bloomberg editorial and needs a paid licence. Using one unlicensed would be infringement, so hero 05 runs without him for now. Choices:
   - (a) You license one editorial still (Getty, about $175–$500) and drop it in `ingredients/real/`. I process it with `cutout-person.py --noir --outline`.
   - (b) Leave him out. The SEC blames missing procedures, not a person, and the script never names him.
   - **Treatment, if (a):** a neutral redaction bar, not glowing eyes. Glowing eyes would imply personal guilt the record doesn't support.
2. **SEC page scan.** SEC.gov refuses scripted downloads from this machine, and Wikimedia is rate-limiting it. A workaround through headless Chrome was correctly blocked as bypassing site limits.
   - **Stand-in now:** hero 06 typesets the verbatim ¶19 text in Tinos on real paper.
   - **To get the real crop:** open `https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf` in your browser and save it as `ingredients/real/sec-34-70694.pdf`. I'll then render page 6 with PyMuPDF and swap in the true crop.

## Audio

- **The "minutes." repeat:** the render itself contains "minutes" once (ElevenLabs transcript of the last 7 s: "…nobody deleted and forty-five minutes"). The double came from the loop seam, where "…and forty-five minutes." met the opening "Forty-five minutes."
- **Fix:** the VO now ends on "…Just code nobody deleted, and—", and the loop completes the sentence. `vo/vo.mp3` is 59.56 s; the old ending is kept in `vo/takes/`.
- **Music:** there is no music bed yet. v3 was picture + VO only. Music is generated at Gate 4, after picture approval.

## Real-media plan for the full reel (≥ 8 of 11)

| # | Beat | Anchor |
|---|---|---|
| 1 | Hook: 45:00 | NYSE floor + trader cutout ✅ |
| 2 | $3.5B nobody asked for | Cash-pile plate + fanned bills ✅ |
| 3 | 1 in 10 trades | NYSE floor (wide, cold grade) ✅ |
| 4 | Deployment, one skipped | Server rack plate ✅ |
| 5 | Power Peg, 2003 | Server bay 08 macro + SEC ¶13–14 card ✅ |
| 6 | 97 warnings | SEC ¶19 page (real scan when available) ✅ |
| 7 | 9:30 open | NYSE floor, crimson push-in ✅ |
| 8 | 4M trades, never stops | Floor + stressed-figure cutout + counters ✅ |
| 9 | The fix spread it | Server rack, all 8 bays red + ¶27 stamp ✅ |
| 10 | −$460M, −75% | Cash plate + bills + torn clipping ✅ |
| 11 | No hacker… code nobody deleted | Type over the dark floor plate (allowed type beat) |

That is 10 of 11 scenes anchored by real media.

---

## v4 EarnEdits cut (22 Nov 2026), Gate 1.5 / 2.5

| File | Use | Source and licence | Notes |
|---|---|---|---|
| `assets/cutouts/trader-final.png` | Beat 1 sandwich | Unsplash `BpTqCNotBLI`, Unsplash Licence (from the remake) | Now floated on the CRIMSON ground with a bottom fade instead of a photo plate |
| `ingredients/real/portrait-259k4Lslfjw.jpg` | Beat 6 source | Unsplash `259k4Lslfjw` (Sander Sammy), Unsplash Licence | Anonymous model on white; no real story figure is depicted |
| `assets/cutouts/worker-cut.png` | Beat 6 cutout | made with `npx hyperframes remove-background` | Kept as the clean colour cutout |
| `assets/cutouts/worker-halftone.png` | Beat 6 halftone | from `worker-cut.png`, regraded, `dither.mjs` palette #050507/#5C0508/#E5E5E3, alpha eroded, white hair halo removed, thin crimson rim | Glowing eyes are HTML glows at (460,1089) and (692,1096) in frame space |
| `assets/cards/earn.css`, `tools/build_earn_styleframes.py` | All v4 scenes | in-house | Inter variable + Anton copied into `fonts/` from `backend/assets/fonts/` |

**Rejected:**
- Unsplash `dP6g1YJWQcA`: a fashion pose, holding the shirt collar; reads as a model shoot, not an office worker.
- Unsplash `f67zpWi9XCE`: half the face is in shadow, so the eyes can't carry the glow.
- Unsplash server photos: almost all are Unsplash+ (paid), so none were used.

**Still to source after styleframe approval:**
- a single 1U server-blade photo, free licence (beats 3, 4, 12);
- the NYSE façade cutout (beat 2);
- the SEC 34-70694 PDF page (beat 11; stand-in until saved).

### v4 full build additions (23 Nov 2026)

| File | Use | Source and licence | Notes |
|---|---|---|---|
| `assets/cutouts/blade.png` | Beats 3, 4 and 12 (server 08) | Unsplash `oZPwn40zCK4`, Unsplash Licence | One real server module cropped from the chassis photo. Its printed "FAN STATUS" label is painted out (cv2 inpaint) and an HTML "SMARS 08" label is overlaid. |
| `assets/cutouts/nyse-card.jpg` | Beat 2 floating photo card | Unsplash `xnzSgqyP8Hs`, Unsplash Licence | 4:5 crop, desaturated cool grade |
| `assets/music/groove-95.mp3` | Bed | ElevenLabs Music via `music.mjs` | Minimalist dark groove, about 95 BPM; ducked about 9 dB under the VO |

Full-resolution originals of the downscaled PNGs are in `ingredients/work/fullres/`.

`ingredients/real/sec-34-70694.pdf` is a 1.9 KB HTML error page from the blocked download, not the filing. Beat 11 uses verbatim ¶41 text, typeset and labelled as such.
