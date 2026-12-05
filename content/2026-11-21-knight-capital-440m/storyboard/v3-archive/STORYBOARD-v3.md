# STORYBOARD.md · "The Ghost on Server 8"

1080×1920 · about 56 s · 12 shots · status: **Gate 2, awaiting approval**

- **Timing:** timecodes are estimates at a slow read (about 2.7 words/s). At Gate 3 every cut is re-locked to `vo/words.json`.
- **Safe zone:** top 220 · bottom 400 · right 160. All text stays inside it.

## Palette arc

```
OBSIDIAN (cold open, 1–5) → EVIDENCE-GRID (proof, 6) → CRIMSON (escalation, 7–8)
→ EVIDENCE-GRID shock flip (contrast flip, 9) → CRIMSON (cost, 10–11) → OBSIDIAN (thesis + loop, 12)
```

- The last frame matches the first: black screen, centred "45:00". The replay then reads as one sentence.

## Shots

| # | Time | Voice line | Mode | Z-depth stack (BG → behind-type → cutout/UI) | Motion and GSAP mechanic | Transition out |
|---|---|---|---|---|---|---|
| 1 | 0.0–2.0 | "Forty-five minutes." | OBSIDIAN | grain + vignette → giant **45:00** (Archivo 360 px) → thin crimson clock ring (SVG) | Ring draws 0→100 % (DrawSVG, 1.8 s); digits scale-slam 1.25→1 on "minutes" | Hard cut on the beat |
| 2 | 2.0–6.6 | "That's how long it took one computer to buy three and a half billion dollars of stock… that nobody had asked for." | OBSIDIAN | dark gradient → "$3,500,000,000" behind-type at 22 % opacity → glass card "BUY · BUY · BUY" order tape scrolling | Counter ticks 0→3.5B on "three and a half billion"; tape rows slide up in a stagger; 1.04 camera push | Zoom-through the "0" of the counter into black |
| 3 | 6.6–10.6 | "August first, 2012. Knight Capital handles one in every ten American stock trades." | OBSIDIAN | 10×10 dot grid of trades → forensic tag "AUG 01 2012 · KNIGHT CAPITAL AMERICAS" → 1 in 10 dots lit paper-white | Dots stagger in from the centre; every 10th dot flips white on "one in every ten" (¶11) | Scale-match: one lit dot grows into server LED |
| 4 | 10.6–15.4 | "In the days before, a technician installs new code on eight trading servers. [PAUSE] One gets skipped." | OBSIDIAN | `technician-dither.png` full-frame with slow 1.00→1.06 Ken Burns → serif caption "27 JUL 2012 →" → `cmp-rack` slides in from the right, 8 units | Units 01–07 tick "NEW CODE" one by one (0.18 s stagger, click-soft); on "skipped" unit 08 stays dark and a mono tag reads "SKIPPED" | Whip-mask right to left, revealing rack close-up |
| 5 | 15.4–20.6 | "On that eighth server sleeps a feature Knight abandoned in 2003. Power Peg. And the new code reuses its on-switch." | CRIMSON (low) | crimson-deep radial → "2003" ghosted behind → unit 08 close-up, crimson glow breathing | Glow pulses on "Power Peg"; a toggle-switch SVG flips, and MorphSVG turns the label "RLP" into "POWER PEG" on "on-switch" (¶13) | Glitch-cut (2 frames RGB split) |
| 6 | 20.6–27.2 | "At 8:01 a.m., the system starts sending a warning. 'Power Peg disabled.' Ninety-seven emails. [PAUSE] Nobody reads them." | EVIDENCE-GRID | paper grid → "08:01" giant behind-type → `cmp-inbox` as 2.5D stacked cards (rotateX 18°) | Rows drop in (typing + ping); the counter runs 1→97 on "Ninety-seven"; on "Nobody reads them" the stack fades to 20 % and the footer reads "0 READ" | Hard contrast flash, white to black |
| 7 | 27.2–31.0 | "At 9:30, the market opens. Two hundred and twelve small orders wake the dead code." | CRIMSON | `floor-dither.png` full-frame, push 1.08 → "09:30" slam → 212 small order chips | Clock-ticks SFX ends on the slam; 212 chips (dots) rain into server 08's slot along MotionPath curves | Zoom into server 08 slot |
| 8 | 31.0–35.6 | "It has forgotten how to count what it has already filled. So it never stops. Four million trades. Three hundred ninety-seven million shares." | CRIMSON | dark → serpentine routing line (SVG) snaking up the frame → stacked counters "4,000,000 EXECUTIONS / 397,000,000 SHARES / 154 STOCKS" | MotionPath order packets loop endlessly along the serpentine line; a "FILLED: —" counter stays frozen while the counters race (¶16–17); camera shake builds (riser) | Hard cut to white (impact-bass) |
| 9 | 35.6–41.4 | "[CONTRAST FLIP] Then the engineers try a fix. They pull the new code from the seven healthy servers. [PAUSE] Now all eight are running the ghost." | **EVIDENCE-GRID shock** | paper white → `cmp-rack` inverted (black on paper) → `cmp-sec-doc` ¶27 stamp | Units 01–07 lose "NEW CODE" one by one (reverse stagger); on "all eight" all units flip crimson together (impact-bass-2); the stamp "THIS ACTION WORSENED THE PROBLEM" slams in at 1.3→1 with rotation (¶27) | Whip-pan down into darkness |
| 10 | 41.4–46.0 | "When it finally stops, Knight has lost more than four hundred and sixty million dollars." | CRIMSON | crimson-deep → `cmp-cash` bricks rising from below → ledger $3.5B / $3.15B → **−$460M+** | Bricks stack with weight (back.out); the ledger draws its rules (DrawSVG); the loss number counts down to −460M on "sixty million" (¶17) | Scale-match: the "M" fills the frame |
| 11 | 46.0–50.0 | "Within a week, it needs a four-hundred-million-dollar rescue just to stay alive." | CRIMSON → OBSIDIAN | dark → forensic tag "AUG 6 2012 · $400M RESCUE · REUTERS" → a single crimson flatline-to-pulse ECG line | The ECG line draws and flatlines, then a single pulse returns on "stay alive" | Fade-free cut; the grain holds |
| 12 | 50.0–56.0 | "No hacker. No rogue trader. Just code nobody deleted, [SILENCE 0.5s] and forty-five minutes." | OBSIDIAN | black → three serif lines, each struck through in turn ("HACKER", "ROGUE TRADER") → "code nobody deleted" stays lit → **45:00** returns | Strikethroughs draw on each "No…"; full drop-out during the 0.5 s silence (only grain); "45:00" slams back identically to shot 1 | **Loop:** the final frame equals frame 1 |

## Coverage check

- **Contrast flip:** shot 9, the core proof reveal. It's the EVIDENCE-GRID shock: all 8 servers turn crimson, plus the ¶27 stamp. EVIDENCE-GRID also appears in shot 6.
- **Mode changes:** every 3.8–6.6 s. Shots 6 and 9 are the longest, because they carry two beats each.
- **Assets used:**
  - technician plate (shot 4) and floor plate (shot 7);
  - all four `cmp-*` components (shots 4, 5, 6, 9, 10);
  - everything else is SVG or type.
- **On-screen facts:** all from RESEARCH.md. The only timestamps are 08:01, 09:30, 27 JUL and AUG 6.
- **Grain and vignette:** on every dark scene, per the noir rules.

## Sound sketch for Gate 4 (placement only)

- **impact-bass:** shots 1, 8→9, 9 "all eight", 12 return.
- **typing / ping:** shot 6 rows.
- **click-soft:** shot 4 unit ticks.
- **clock-ticks:** into shot 7.
- **riser:** shot 8.
- **glitch:** the 5→6 cut.
- **Music:** a dark drone bed with a hard silence at shot 12.
