# Shared asset library

Reusable assets for every video in this project. Before making or downloading a logo, sound or bed, look here first.
After a project, copy anything that will likely come up again into the right folder and add a row below.
The original logo files the owner supplied are kept untouched in `logos/originals/`.
Also here: `fonts/` (Anton + Inter woff2 with fonts.css, plus Archivo-Variable and its italic for dark-story reels, OFL) and `library/` (Mixkit music and SFX, local only, see library/LICENSES.md).

## logos/  (square, trimmed, transparent PNG, ~4% padding)
| File | What | Size | Notes |
|---|---|---|---|
| github.png | GitHub Octocat mark, black | 552 | from 25231.png |
| github-white.png | same, white | 552 | for dark grounds |
| openai-chatgpt.png | OpenAI / ChatGPT knot, black | 2048 | from ChatGPT-Logo.png |
| openai-chatgpt-white.png | same, white | 2048 | for dark grounds |
| claude.png | Claude spark, orange | 2048 | from Claude_AI_symbol.svg.webp |
| gemini.png | Gemini sparkle, gradient | 756 | from gemini-google-icon...webp |
| meta.png | Meta infinity symbol, blue gradient | 1243 | Wikimedia Commons Meta Platforms logo SVG, rendered |
| astryx.png | Astryx symbol, #225bff | 2048 | astryx.atmeta.com/favicon.svg, rendered |
| google.png | Google "G", 4 colours | 994 | Wikimedia Commons Google G logo SVG, rendered |
| antigravity.png | Google Antigravity icon, gradient | 436 | antigravity.google/press (official press assets) |
| codex.png | OpenAI Codex cloud icon with prompt, cut out (transparent) | 480 | supplied by the user (EGM reel) |
| google-g.png | Google "G", four colours, transparent | 1500 | supplied by the user (EGM reel) |

## sfx/  (ElevenLabs sound generation)
| File | Use | Peak offset (s) |
|---|---|---|
| ui-pop-soft.mp3 | element pops in | 0.055 |
| ui-click-tactile.mp3 | cursor click / pin | 0.306 |
| hit-soft-boom.mp3 | soft hit on a key word | 0.677 |
| ui-swipe-slide.mp3 | panel slides | 0.005 |
| whoosh-airy-a.mp3 | camera move / transform | 0.25 |
| whoosh-airy-b.mp3 | alt whoosh | 0.15 |
| impact-smash-glass.mp3 | smash word / big reveal | 0.005 |
| riser-reverse-cymbal.mp3 | build into a drop | 2.656 |
| scissors-snip.mp3 | cut / trim | 0.075 |
| ui-seal-confirm.mp3 | confirm / saved | 0.742 |
| ui-card-open-swoosh.mp3 | card opens | 0.005 |
| ui-notification-ping.mp3 | notification | - |
| clock-ticks-tense.mp3 | time pressure | - |
| chaos-papers-swirl.mp3 | mess / clutter | - |
| pull-in-reverse-whoosh-thump.mp3 | things pulled into a centre | - |
| cards-tumble-fall.mp3 | items fall away | - |
| keyboard-typing-short.mp3 | typing (house style avoids it) | - |
Place audio at start = hit time - peak offset.

## music/  (ElevenLabs Music)
| File | Mood |
|---|---|
| calm-build-to-groove-100bpm-67s.mp3 | calm intro, builds, groove drop ~28 s |
| tense-to-drop-tech-124bpm-44s.mp3 | tense tech, drop, energetic |
| upbeat-tech-pluck-120bpm-61s.mp3 | upbeat tech reel, drums from bar 1, plucky arp, beats at 0.055 + 0.5n s (Astryx reel) |
| playful-curious-pluck-104bpm-61s.mp3 | playful, curious explainer bed: sparse 4 s intro, light groove, thins out at the end so it loops (EGM reel) |
| dark-minimal-groove-95bpm-56s.mp3 | dark-story / EarnEdits bed: hypnotic minimal groove, muted warm kick, dark pad, sub bass; 0.52 s silent lead-in, content to 52.8 s (Knight Capital v4). Mix about 9 dB under the VO. |
| premium-saas-launch-110bpm-30s.mp3 | polished SaaS launch bed, airy pads + plucks, steady energy (shape drops/lifts yourself with a lowpass + volume crossfade, see the Quillra project) |

## brands/
| Folder | Contents |
|---|---|
| meta/ | meta-lockup.png/.svg (symbol + wordmark), meta-wordmark-dark.png, meta-wordmark-white.png |
| egm/ | Elephant-Goldfish Model marks: egm-elephant (blue), egm-goldfish (orange), egm-mark (both) as PNG + SVG, from the repo's assets/icon.svg (Apache 2.0) |
| astryx/ | astryx-wordmark-blue.png, astryx-wordmark-white.png (keyed from the official README banner), astryx-symbol.svg, astryx-banner.jpg |

## images/
| File | What |
|---|---|
| nyse-facade-4x5.jpg | New York Stock Exchange facade with flags, 960x1200, cool desaturated grade, for a floating photo card. Unsplash `xnzSgqyP8Hs` (Unsplash Licence) |
Empty for now: add reusable photos and backgrounds here.

## characters/  (cut-out, transparent PNG, 1080 px; made with Canva generate-image + HyperFrames remove-background)
| File | What |
|---|---|
| elephant-clay-pencil-paper.png | friendly blue-grey clay elephant, standing, pencil in trunk, holding a paper |
| goldfish-clay-side.png | friendly orange clay goldfish, side view facing left, big eye |

## brands/autonomous-buddy/
| File | What |
|---|---|
| avatar-rebuilt.svg | the user's profile mark rebuilt in SVG (3 rounded white-to-black gradient bars forming a triangle on black). Replace with the original file when the user provides it. |

## cutouts/  (real-photo cutouts, transparent PNG, for dark-story / EarnEdits reels)
| File | What | Source |
|---|---|---|
| server-module.png | single rack server module front, metal grille + status LED (LED at 10.5%/6.8% of width/height), printed label painted out; 640 px | Unsplash `oZPwn40zCK4` |
| usd-100-bill.png | real $100 bill, straightened, 1200 px | Unsplash `oCKWot5jzIw` |
| stressed-man-noir.png | anonymous man, head in hands, noir grade with crimson rim, 1340 px (desk masked off) | Unsplash `BpTqCNotBLI` |
| anon-man-frontal-cut.png | anonymous man, frontal head-and-shoulders, colour cutout | Unsplash `259k4Lslfjw` |
| anon-man-halftone-crimson.png | same, dithered halftone (#050507 / #5C0508 / #E5E5E3), dark eye sockets for glowing-eye overlays at (460,1089)/(692,1096) when placed at left -210, top 640, width 1500 | Unsplash `259k4Lslfjw` |
All Unsplash Licence: free for commercial use, no attribution required (credited anyway in the project's ASSETS.md). Anonymous people only; never present them as a named real person.
| hooded-dev-laptop.png | anonymous hooded developer typing at a laptop, face shadowed, cool grade (wall clock masked out) | Unsplash `sDWFII7EBkU` |
| engineer-glasses-cut.png | anonymous engineer in glasses, 3/4 view, colour cutout | Unsplash `uvUMP4FtEXw` |
| engineer-glasses-halftone-violet.png | same, violet halftone (#06040C / #4B1FA6 / #ECE8F4) with violet rim; eye glows sit at (438,1051)/(692,1015) when placed at left -260, top 560, width 1500 | Unsplash `uvUMP4FtEXw` |
| unicorn-gold.png | golden unicorn figurine ("unicorn valuation" visual), background removed by hand | Unsplash `-l_EZkgghrg` |
| vault-wheel-round.png | round cutout of a steel bank-vault locking wheel, 680 px (shows "Mosler Safe Co." on the dial) | Unsplash `3wPJxh-piRw` |

### Added 29 Nov 2026 — true EarnEdits look (OpenAI breakout reel). Halftones are cream/ink (#EDE6DA / #141012), made with `backend/scripts/halftone.py in.png out.png [cell] [mix] [contrast] [maxw]`
| File | What | Source |
|---|---|---|
| server-halftone.png | server-module.png as cream/ink halftone, 640 px (LED top-left) | Unsplash `oZPwn40zCK4` |
| engineer-halftone-ink.png | anonymous engineer in glasses, profile, cream/ink halftone; glasses glow at (250-480, 560-700) when placed left -10, top 470, width 1100 | Unsplash `qLypTcjzTmA` |
| knob-clean-cut.png / knob-halftone.png | black rotary knob, "TONE" label inpainted out, colour cut + halftone | Unsplash `4IeVPAlwz0Y` |
| padlock-open-cut.png / padlock-halftone.png | open padlock with key ring (shackle rebuilt by mask), colour cut + halftone | Unsplash `iC4BsZQaREg` |
| answer-sheet-halftone.png | bubble answer sheet crop (rectangular, not cut out), halftone, 1200 px | Unsplash `cbEvoHbJnIE` |
| robot-halftone.png | AI-generated cyborg head and shoulders, halftone 1500 px; red eye glows at (357,957)/(599,928) when placed left -93, top 520, width 1500. **User-supplied Freepik image: check its licence/attribution before reuse.** | Freepik `188544-36457` (user download) |
Fonts added to `fonts/`: Fraunces-Variable (display serif, use weight 800, opsz 144), Caveat-Variable (red marker notes), JetBrainsMono-Regular — all OFL.
