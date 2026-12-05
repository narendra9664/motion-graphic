# ASSETS.md · "The Ghost on Server 8"

Gate 1.5 · status: **awaiting approval with the storyboard**

The visual language is a 3-tone engraved dither (`#070709 · #4a4b52 · #E8E6E1`, 3 px points), plus crimson `#DC2626` only for the fault.

## Sourcing note

- **Higgsfield:** tried first, at your request. The account is on the free plan with 0 credits and no trial allowance, so nothing was generated.
- **Canva:** generation quota is exhausted.
- **Fallback:** free archival photos (your choice).
- **Wikimedia:** rate-limited this connection (HTTP 429) on both cash photos, so the cash stack is built in code instead. The two Commons cash files you approved were **not** downloaded.

## Photo plates (full-frame 9:16, dithered)

| File | What it is | Used in | Source | Licence / credit |
|---|---|---|---|---|
| `assets/cutouts/technician-dither.png` | Technician crouched at a server rack, seen from behind (anonymous, matches the script) | Shot 4 "a technician installs new code…" | [Commons: *Technician with laptop working on server rack at NERSC.jpg*](https://commons.wikimedia.org/wiki/File:Technician_with_laptop_working_on_server_rack_at_NERSC.jpg) | **CC0** (no credit required; credited anyway) |
| `assets/cutouts/floor-dither.png` | NYSE trading floor, high angle, motion-blurred crowd | Shot 7 "At 9:30, the market opens" | [Commons: *No Known Restrictions Trading Floor, New York Stock Exchange (Highsmith LOC)*](https://commons.wikimedia.org/wiki/File:No_Known_Restrictions_Trading_Floor,_New_York_Stock_Exchange_(Highsmith_LOC)_(6718386525).jpg) | **Public domain**, Carol M. Highsmith / Library of Congress |

- **Originals:** `ingredients/commons/`.
- **Greyscale 9:16 crops:** `ingredients/work/`.
- **Rejected:** the automatic background cutout of the technician kept only the head. A full-frame plate reads better than a cutout here, and the subject stays faceless.

## Code-built evidence components (`assets/cards/evidence-cards.html`)

All four are self-contained `<section>`s to copy into scenes. Their text comes from the SEC order, a US government work in the public domain.

| Id | Component | Facts on screen | Citation |
|---|---|---|---|
| `cmp-sec-doc` | Paper SEC order: caption, Release 70694 / File 3-15570, ¶15 quote highlighted with redaction bars, and a crimson stamp "THIS ACTION WORSENED THE PROBLEM · ¶27" | verbatim ¶15, ¶27 | S1 |
| `cmp-inbox` | Glass terminal inbox: "SMARS · BNET REJECT", counter **97**, rows "Power Peg disabled", only #001 timed **08:01**, footer "97 MESSAGES · BEFORE 09:30 OPEN · 0 READ" | ¶19 | S1 |
| `cmp-rack` | SMARS cluster: 8 units; 01–07 "NEW CODE" (muted), **08 "POWER PEG"** crimson glow | ¶15–16 | S1 |
| `cmp-cash` | Engraved SVG note bricks with crimson bands; ledger **$3.5B long (80 stocks) / $3.15B short (74 stocks)**; **−$460M+** | ¶17 | S1 |

- **Accuracy guard:** no invented timestamps. Rows 002–097 show `--:--`, because the record gives only 8:01 and "before 9:30".
- **"0 READ" is a dramatisation** of the SEC's "generally did not review them". Change it to "UNREVIEWED" if you want it stricter.

## Reused from the studio library (`backend/assets/`, skill packs)

- **Fonts:** Archivo (local `@font-face`), EB Garamond and JetBrains Mono (auto-embedded).
- **Template:** grain, vignette and film rails from `theme.css`.
- **SFX for Gate 4:**
  - from the media-use pack: `impact-bass-1/2`, `glitch-1..3`, `riser`, `typing`, `click-soft`, `whoosh-cinematic`;
  - from `backend/assets/sfx`: `clock-ticks-tense` (8:01 → 9:30 countdown), `hit-soft-boom`, `ui-notification-ping` (inbox rows).
- **Music:** none yet. A dark ambient bed is generated at Gate 4 with `music.mjs`.

## Not used

- `assets/cutouts/hero.png` is the template's placeholder silhouette and gets removed before render.
- The Canva server-rack image wasn't needed, because the code-built `cmp-rack` carries the "server 8" story more clearly.
