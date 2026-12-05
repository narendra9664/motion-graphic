# Knight Capital: EarnEdits 12-beat storyboard (v4, 22 Nov 2026)

9:16 · 1080×1920 · ~46 s · grounds: `OBSIDIAN` #050507 · `CRIMSON` #5C0508→#0D0102 · `GRAPH` #E5E5E3 + 1px #D2D2CE grid.
Timecodes are estimates from the measured 3.5 words/s pace; they lock to `vo/words.json` once the VO exists.
12 beats in 10 shots: beats 7–9 share one unbroken camera move, as the rules require.

## Beat table

| # | Time | Voice | Ground | Real subject (cutout) | Z-stack and motion | Transition out | Sound |
|---|---|---|---|---|---|---|---|
| 1 | 0.0–4.6 | "One forgotten piece of code took forty-five minutes to nearly destroy a Wall Street giant." | CRIMSON | Stressed trader, oversize noir cutout bleeding off the bottom edge (`trader-final.png`, have) | **Sandwich #1:** ground → giant white condensed "45:00" behind → trader cutout with deep contact shadow, slow parallax drift → Inter Bold "One forgotten piece of code." + sub-caption "Knight Capital · 1 Aug 2012" → 1px concentric target circles drawing around his head | **Focal zoom-through** into the "0" of 45:00 (`expo.inOut`) | music in; pop on caption |
| 2 | 4.6–8.8 | "In twenty-twelve, Knight Capital handled one in ten American stock trades." | OBSIDIAN | NYSE façade cutout floating, glossy floor reflection (**needed:** cut out from `nyse-columns` source or a new licensed photo) | Emerges from the "0" as a hairline ring around the façade. Glass stat card glides in: "1 in 10" (Inter Bold 220px) + "U.S. stock trades · SEC ¶11". Vertical hairline rails frame the façade | **Crimson bar wipe**, vertical, left → right | click-soft on card |
| 3 | 8.8–13.6 | "So when new software went out to eight servers, nobody noticed one got skipped." | GRAPH | Eight real 1U server-blade cutouts in an isometric stack with contact shadows (**needed:** one licensed server-blade photo, cut out once, repeated as a set) | Hairline index ticks 01–08 down the side. A crimson hairline sweeps blade by blade: 01–07 get a small crimson check; 08 stays grey, with a 1px bracket and Inter caption "08 · skipped" | **Focal zoom-through** into blade 08 | 7 soft key-press ticks, −26 dB |
| 4 | 13.6–19.8 | "That server still held Power Peg, abandoned since two thousand three, and the new code reused its switch." | CRIMSON | Blade 08, large and dark, floating with a soft shadow (same cutout, hero scale) | **Sandwich #2:** giant white condensed "POWER PEG" behind the blade → glass chip "Dormant since 2003" → second glass card "New code · RLP" with a 1px hairline arrow from it to the blade's switch | **DOF rack glide:** blade scales past camera into blur(12px) | ping on the arrow landing |
| 5 | 19.8–22.4 | "Ninety-seven warning emails arrived that morning," | OBSIDIAN | Frosted email cards (UI, allowed) | **2.5D floating UI stack:** glass email cards glide in on staggered Z, subject "SMARS · Power Peg disabled", timestamps from 08:01; Inter counter ticks 01 → 97 on a glass badge | **Focal zoom-through** into the red "unread" dot on the top card | ui-notification-ping, −26 dB, every ~8 cards |
| 6 | 22.4–24.4 | "…and nobody acted on them." | OBSIDIAN | Anonymous office worker, halftone portrait (**needed:** a new licensed photo, a different person from beat 1) | **Halftone portrait** (`dither.mjs`, black / bone / crimson): the red dot becomes their glowing white eyes; two glass email cards drift slowly through the head (surreal collage), unopened | **Hard contrast flip:** 1 frame, black → GRAPH, on "nine-thirty" | **impact-bass #1** on the flip |
| 7 | 24.4–27.2 | "At nine-thirty, the old code woke up…" | GRAPH | Crimson 3D sphere (the dead code) on a rounded black track (diagram, allowed) | **Continuous camera begins.** Step "1" hairline label + glass card "09:30:00 · market opens". The sphere starts rolling down a serpentine 7px black track; the camera follows | none: the camera keeps moving | soft pop on step 1 |
| 8 | 27.2–30.4 | "…and traded on its own, four million times." | GRAPH | same shot | Step "2": the sphere loops a tight switchback; glass counter rolls 0 → 4,000,000 "executions" + sub-caption "154 stocks · 397M shares · SEC ¶1" | none | soft pop on step 2 |
| 9 | 30.4–34.4 | "Engineers rushed a fix, but rolling back the healthy servers spread it to all eight." | GRAPH | same shot | Step "3": a glass card "Rollback ↺" sits on the track, and the sphere passes straight through it. The track splits into 8 hairline branches that turn crimson one by one on "all eight". The camera pulls back to reveal the whole serpentine (~8 s tracking + 2 s reveal, zero cuts) | **Crimson bar wipe**, horizontal, top → bottom | 8 quick soft ticks on the branches |
| 10 | 34.4–39.4 | "When it stopped, Knight had lost four hundred and sixty million dollars." | OBSIDIAN | Real $100 bills, a few cutouts fanned and floating with a floor reflection (`bill-100.png`, have) | Inter Bold counter −$0 → −$460,000,000 + sub-caption "1 Aug 2012 · in 45 minutes"; bills drift apart slowly on Z. Music drops out 39.0–39.4 | **DOF rack glide:** bills blur past camera | **impact-bass #2** on "sixty million"; music silence 0.4 s |
| 11 | 39.4–42.4 | "No hacker, no villain, just proof…" | CRIMSON | SEC Release 34-70694 page as a clean floating paper card, 3D-tilted, soft shadow (real PDF crop once you save it; Tinos stand-in otherwise) | Inter "No hacker." / "No villain." with 1px hairline strike-throughs drawing across; a translucent crimson highlight bar slides over the verbatim line "a simple double-check … could have … averted the events of August 1" (SEC ¶41) on the card | **Crimson bar wipe**, vertical, right → left (to OBSIDIAN) | click-soft on each strike |
| 12 | 42.4–46.0 | "…the most dangerous thing in a company is…" | OBSIDIAN | Blade 08, tiny and centred, its status LED glowing crimson | Concentric 1px target circles converge on the LED; the camera pushes in. **Loop return:** the last 0.4 s scales the crimson LED to fill the frame, landing on beat 1's exact framing (crimson ground, "45:00", trader), so frame 0 continues the motion | **Focal zoom-through** into beat 1 (loop) | soft airy whoosh, −26 dB (1 of 2 max) |

## Checks against the rules

| Rule | Where |
|---|---|
| 2 Z-depth cutout sandwiches | beats 1 ("45:00" + trader) and 4 ("POWER PEG" + blade 08) |
| 1 halftone real-person portrait, glowing eyes / collage | beat 6: anonymous worker, so glowing eyes are allowed; no named person is depicted |
| 1 frosted 2.5D UI stack | beat 5 (97 email cards) |
| 1 GRAPH MotionPath sphere diagram, continuous camera 6–8 s | beats 7–9: ~8 s tracking + 2 s reveal, zero cuts |
| 5 transition mechanics, no back-to-back repeat | zoom → wipe → zoom → DOF → zoom → flip → continuous → wipe → DOF → wipe → zoom (loop) |
| Ground never 3× running | C · O · G · C · O · O · G · G · G · O · C · O (beats 7–9 are one shot) |
| impact-bass only twice | beat 6/7 flip, beat 10 loss |
| No wallpaper photos, no torn paper, no whip-blurs | all subjects are cutouts or cards on clean grounds |
| Seamless loop | beat 12 LED → beat 1 framing; "…a company is…" → "One forgotten piece of code…" |

## Assets for Gate 1.5

| Asset | Status |
|---|---|
| Trader cutout (beat 1) | have, `assets/cutouts/trader-final.png` |
| $100 bill cutout (beat 10) | have, `assets/plates/bill-100.png` |
| NYSE façade cutout (beat 2) | **needed:** cut out from the Unsplash `KMAED5u3-Xk` columns photo, or a new licensed photo |
| 1U server-blade cutout (beats 3, 4, 12) | **needed:** one licensed photo of a single server unit, cut out |
| Anonymous worker portrait for halftone (beat 6) | **needed:** one licensed Unsplash portrait, cut out + dithered |
| SEC 34-70694 page (beat 11) | stand-in until `ingredients/real/sec-34-70694.pdf` is saved |
| Music: 95 BPM minimalist dark groove | after Gate 2.5 |

## Hero styleframes proposed for Gate 2.5
1. **Beat 1:** hook sandwich ("45:00" + trader on CRIMSON).
2. **Beat 6:** halftone portrait with glowing eyes and email cards.
3. **Beat 8:** GRAPH sphere diagram mid-roll (step 2 with the counter).
