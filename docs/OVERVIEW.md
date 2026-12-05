# Motion Graphic Studio: project overview

_Last updated 22 Nov 2026 · repo: [github.com/narendra9664/motion-graphic](https://github.com/narendra9664/motion-graphic)_

## 1. What it is

Motion Graphic Studio is an AI-run motion graphics studio that lives in one repository. You describe a video in plain English; an AI coding agent (Claude Code or OpenCode) researches it, writes the script, plans a storyboard for your approval, builds every frame as HTML + CSS + GSAP, renders an MP4 with HyperFrames, adds a voiceover, music and sound effects, and masters the audio for social platforms.

It has **one backend and two frontends**:

| | Frontend 1: Content | Frontend 2: Client |
|---|---|---|
| Purpose | Grow the @autonomous.buddy audience | Paid client work |
| Output | 9:16 reels/shorts, 30–90 s, voiceover, loop ending, follow CTA | SaaS explainers, promos, launch films: 30 s 16:9 master + 9:16 and 1:1 cutdowns |
| Folder | `content/<date>-<slug>/` (published) | `client/<client>/<date>-<slug>/` (git-ignored, confidential) |
| Pipeline skill | `content-reel` | `client-video` |

## 2. How a video gets made

Every video goes through four approval gates. Nothing moves to the next gate without the owner's "approved".

1. **Ingredients + script.** The agent asks for the idea, ratio and images, gathers logos and screenshots, writes a sourced script.
2. **Numbered storyboard** (time, voice line, motion, how each shot becomes the next), with styleframes for client work.
3. **Picture pass.** The agent builds and renders the video with voice only, runs the HyperFrames checker, measures motion, and (optionally) has Gemini watch and critique it.
4. **Sound last.** Music bed + SFX placed on the visual beats, mixed to −14 LUFS / −1.5 dBTP.

The owner's style rules live in `backend/workflows/house-rules.md` and override every skill: transforms instead of dissolves, action dead centre, words slide in, backgrounds never stand still, cursor on arcs, nothing important on screen for under ~1.5 s, whooshes only under movement, never the phrase "You see", client work confidential by default.

## 3. Repository layout

```
.claude/skills/        15 skills (loaded automatically by Claude Code and OpenCode)
backend/
  workflows/           house-rules.md, noir-story-rules.md, client-brief.md
  scripts/             new-project, voiceover, music, finish-audio, watch-video, motion-profile
  templates/           reel-9x16, client-16x9, dark-story-9x16 HyperFrames starters
  assets/              shared library (logos, brands, characters, sfx, music, fonts, Mixkit library)
  tests/               smoke + glass-flow test compositions
  engine/              local clone of heygen-com/hyperframes (git-ignored)
content/               audience-growth reels (one folder per video)
client/                client work (git-ignored except its README)
docs/                  user guide PDF + this overview
AGENTS.md, CLAUDE.md   agent instructions (same content)
opencode.json          loads AGENTS.md + house rules in OpenCode
.env.example           key names only; the real .env is git-ignored
```

Each video folder is a self-contained HyperFrames project: `index.html` (root timeline, audio tracks), `compositions/` (one HTML file per scene), `assets/`, `vo/` (script, word timings), `storyboard/`, `SCRIPT.md` or `BRIEF.md`, and `renders/` (git-ignored).

### Content styles
- **Default reels** (`content-reel`): bright motion-graphic explainers for AI tools and trending repos.
- **Dark story reels** (`dark-story-reel`): noir investigative stories, 9:16 only, rules in `backend/workflows/noir-story-rules.md` (they override the house look rules for that pipeline; hard rules carry over).

## 4. Tools and services

### Core engine
| Tool | Version | Role |
|---|---|---|
| **HyperFrames** (HeyGen) | CLI `hyperframes@0.9.53` via `npx` | Renders HTML compositions to MP4; `check` (lint, layout, motion, contrast, craft, audio), `snapshot`, `preview` studio, `capture`, `beats`, `remove-background` |
| **GSAP** | 3.x (bundled per project) | Every animation timeline (one paused timeline per composition) |
| **Node.js** | 22+ | Runs the CLI and the backend scripts |
| **ffmpeg** | 9.x | Loudness normalisation, frame extraction, audio shaping, motion measurement |
| **Google Chrome** | system install | HyperFrames rendering, screenshots, PDF output |

### AI and media services
| Service | Used for | Where the key lives |
|---|---|---|
| **ElevenLabs** | Voiceover with word timestamps (default voice: Liam), music beds, sound effects | `ELEVENLABS_API_KEY` in `.env` |
| **Google Gemini** | `watch-video`: watches reference videos and our renders at 8–10 fps and reports motion; free tier runs on Flash models | `GEMINI_API_KEY` in `.env` |
| **Canva** (connector) | First stop for characters and images (generate, export full-res) | Claude connector |
| **Higgsfield** (optional) | AI images and video clips as ingredients | Claude connector or `@higgsfield/cli` |

### Agent connectors used in sessions
Firecrawl (web research and scraping), Upwork (job search for client work), Apollo (prospecting; free plan blocks its API), vidIQ (YouTube/short-form research), Gmail and Google Drive (only with explicit permission), the built-in browser (previews, screenshots).

### Agents
- **Claude Code** (Claude Pro, $20/month): the main, best-tested route.
- **OpenCode** (free): reads the same `.claude/skills` and `AGENTS.md`; works with free models (GLM-5.3-Flash Free was offered for a limited time and is now listed as deprecated; any "Free" model in `/models` works).

## 5. Backend scripts (`backend/scripts/`)

| Script | What it does |
|---|---|
| `new-project.mjs` | Creates `content/<date>-<slug>` (9:16; `--style dark-story` for the noir template) or `client/<client>/<date>-<slug>` (16:9) from a template with check/snapshot/render/finish commands |
| `voiceover.mjs` | ElevenLabs text-to-speech with timestamps → `vo.mp3` + `words.json` |
| `music.mjs` | ElevenLabs Music: instrumental bed of any length from a prompt |
| `finish-audio.mjs` | Writes `-social.mp4` at −14 LUFS / −1.5 dBTP without re-encoding the picture |
| `watch-video.mjs` | Uploads a video to Gemini, samples it at 8–10 fps, writes a motion-design breakdown (shots, camera, easing, transitions, light, colour, type, sound, steal list); model fallback and rate-limit retries |
| `motion-profile.mjs` | Measures frame-to-frame motion energy with ffmpeg; shows pacing, cuts and still stretches as a text graph |
| `_env.mjs` | Reads keys from the root `.env` without ever printing them |

## 6. Skills (`.claude/skills/`)

### Pipelines (written for this studio)
| Skill | Purpose |
|---|---|
| **content-reel** | Audience-growth reels: ask → script → storyboard gate → build → picture gate → sound → close-out |
| **client-video** | Client explainers/promos/launch films: brief → ingredients → storyboard gate → build → picture gate → sound → master + cutdowns |
| **watch-video** | Study motion in reference videos (Gemini breakdown + motion profile) and self-review renders |
| **dark-story-reel** | Noir 9:16 investigative story reels: research dossier first (RESEARCH.md, 4+ sources), 4-act suspense script, cut-out/evidence manifest, OBSIDIAN / CRIMSON / EVIDENCE-GRID modes, Z-depth cut-outs, silence drop-outs (`--style dark-story`) |

### Engine (HeyGen HyperFrames, Apache-2.0)
| Skill | Purpose |
|---|---|
| **hyperframes** | Render contract, composition structure, motion, look, story, film and format references |
| **hyperframes-cli** | Every CLI job: check, snapshot, preview, render, beats, recovery from failures |
| **hyperframes-registry** | ~450 ready-made blocks: transitions, overlays, kinetic type, charts, 3D, camera moves |
| **media-use** | Music, SFX, images, icons, logos, voiceover, transcripts, cut-outs, colour grades |

### Writing
| Skill | Purpose |
|---|---|
| **short-form-script** | 30–90 s scripts: package, fact sheet, end-first outline, hook, loop ending (studio copy: never "You see") |
| **long-form-script** | 6–30 min YouTube scripts with value loops and re-hooks |

### Craft and look
| Skill | Source | Purpose |
|---|---|---|
| **saas-animation** | owner's skill bundle | High-end SaaS/product animation: storyboards, one continuous camera, transform-not-dissolve, house workflow |
| **launch-motion** | owner's skill bundle | After Effects-grade timing for 30 s launch videos; brief and storyboard templates |
| **saas-motion-kit** | tugrawork-creator/saas-motion-kit (MIT) | 7-stage SaaS promo process, 24-transition atlas, 101 theme data files, tone matrix, variety audit |
| **product-launch-motion** | AbubakrChan/product-launch-motion (MIT) | One-shape morph continuity, springs, cursor-driven UI, beat-grid timing; v1 motion reference library |
| **animated-diagrams** | omkamal/animated-diagrams-skill (Apache-2.0) | Animated architecture/flow/sequence diagrams with camera moves (run `npm install` in its folder once) |

Third-party skills keep their licence files and start with a "Studio note": the house rules win where they disagree.

## 7. Shared asset library (`backend/assets/`)

| Folder | Contents |
|---|---|
| `logos/` | 16 files: GitHub, OpenAI/ChatGPT, Claude, Gemini, Meta, Google G, Codex, Antigravity, Astryx (+ originals) |
| `brands/` | 17 files: brand kits (Meta, Astryx, Elephant-Goldfish Model, the @autonomous.buddy profile mark) |
| `characters/` | Clay elephant and goldfish cut-outs |
| `sfx/` | 17 ElevenLabs effects with measured peak offsets (pop, click, hit, swipe, whooshes, riser, seal, card-open…) |
| `music/` | 5 beds, including `premium-saas-launch-110bpm-30s.mp3` |
| `fonts/` | Anton + Inter (woff2 with fonts.css) |
| `library/` | Mixkit music/SFX (local only; licence forbids redistributing the files) |

Rule: check the library before sourcing anything; add reusable assets back after each video and index them in its README.

## 8. Work produced so far

| Project | Type | Notes |
|---|---|---|
| `content/2026-11-05-nobody-called-them` | Story reel | First pipeline test |
| `content/2026-11-17-astryx-reel` | 9:16 reel, 59 s | Meta's Astryx repo; Liam VO, music, 63 SFX |
| `content/2026-11-17-egm-reel` | 9:16 reel, 60.6 s | Google's Elephant-Goldfish Model; type-only split opening, loop ending |
| Quillra launch film (client folder, invented brand) | 30 s 16:9 + 9:16 + 1:1 | Portfolio piece: 3D glass UI, colour arc per scene, zoom-through transitions, custom music arc, 40 SFX; Gemini review 8.2/10 before final fixes |

## 9. GitHub repositories

### This project
- **[narendra9664/motion-graphic](https://github.com/narendra9664/motion-graphic)** (public; renamed from `motion-graphic-1`). History was rewritten once to remove a leaked `.env`; keys were rotated afterwards.

### Built on / installed from
| Repo | Licence | Used as |
|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | The rendering engine (via npx) and four skills; a local source clone sits in `backend/engine/` |
| [tugrawork-creator/saas-motion-kit](https://github.com/tugrawork-creator/saas-motion-kit) | MIT | `saas-motion-kit` skill |
| [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) | MIT | `product-launch-motion` skill |
| [omkamal/animated-diagrams-skill](https://github.com/omkamal/animated-diagrams-skill) | Apache-2.0 | `animated-diagrams` skill |

### Reviewed and not installed (21 Nov 2026)
| Repo | Why not |
|---|---|
| agentsorg/design-engineering | Targets app UI code review, not video |
| gongnyang/reelforge | Separate Korean pipeline with its own CLI; duplicates ours |
| alchaincyf/huashu-design | General design tool written in Chinese; overlaps |
| gkurt/tegaki | Handwriting font library, not a skill (useful later for a handwriting effect) |
| openai/plugins | Codex plugins; its HyperFrames skills are older mirrors of ours (`gsap`, `website-to-hyperframes` are retired upstream) |

## 10. Security and privacy

- `.env` and every `.env.*` except `.env.example` are git-ignored; scripts read keys without printing them.
- Every push is preceded by a scan of staged files against the real key values and common key patterns.
- `client/*` is git-ignored by default; a client is only published with written permission.
- Other creators' reference reels (`reference/`), renders, caches and licensed Mixkit audio stay local.

## 11. Quick start

```bash
git clone https://github.com/narendra9664/motion-graphic.git
cd motion-graphic
cp .env.example .env        # add ELEVENLABS_API_KEY and GEMINI_API_KEY
# open the folder in Claude Code or OpenCode, then ask:
#   "make a reel about <trending GitHub repo>"                  -> content-reel
#   "make a 30 s launch video for <client>, brief attached"     -> client-video
```

Requirements: Node 22+, ffmpeg on PATH, Chrome or Edge. Full guide: `docs/Motion-Graphic-Studio-Guide.pdf` (written before the watch-video and community skills were added).
