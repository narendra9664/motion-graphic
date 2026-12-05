# Gate 2.5 styleframes: 4 hero scenes built on real media (Knight Capital remake).
# Writes compositions/hero-XX.html and index.html (styleframe reel: 4 x 3 s).
import sys, os, re
P = sys.argv[1]
C = lambda *p: os.path.join(P, *p)
outline_d = re.search(r'd="([^"]+)"', open(C("assets", "cutouts", "trader-outline.svg"), encoding="utf-8").read()).group(1)
TW, TH = 2507, 2916  # trader-final.png size

GRAIN = '''<svg class="grain-layer" id="{id}-grain" width="1200" height="2040" data-layout-ignore>
  <filter id="{id}-noise"><feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" stitchTiles="stitch"/></filter>
  <rect width="100%" height="100%" filter="url(#{id}-noise)"/></svg>'''
FILMBORDER = '''<div class="filmframe" data-layout-ignore><div class="fb-l">KCG // SEC 34-70694 // REEL 01</div><div class="fb-r">ARCHIVAL // 9:16</div></div>'''

def wrap(sid, mode, body, js, dur=3.0, paper=False):
    over = "" if paper else f'<div class="layer-overlays" data-layout-ignore><div class="vignette"></div>{GRAIN.format(id=sid)}</div>'
    grain_js = "" if paper else f'for (let i = 0; i < Math.ceil(D * 12); i++) tl.set("#{sid}-grain", {{ x: ((i * 37) % 50) - 25, y: ((i * 53) % 50) - 25 }}, i / 12);'
    return f'''<template>
  <div class="stage {mode}" id="{sid}-stage" data-composition-id="{sid}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <div id="{sid}-cam" style="position:absolute;inset:0;">{body}
    </div>
    {over}
    {FILMBORDER}
  </div>
  <script>
    (function () {{
      const D = {dur};
      const tl = gsap.timeline({{ paused: true }});
      {grain_js}
      {js}
      tl.set({{}}, {{}}, D);
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
'''

H = {}

# ---------- HERO 01 · hook: real NYSE floor, giant 45:00, oversized trader cutout in front ----------
tw = 1240; th = round(tw * TH / TW)  # displayed cutout size
tx, ty = 20, 560           # bleeds off right + bottom edge
H["hero-01"] = ("bg-obsidian", f'''
<div class="layer-bg"><img id="h01-floor" src="assets/plates/floor-crimson.jpg" style="position:absolute;inset:-40px;width:1160px;height:2000px;object-fit:cover;" alt=""/>
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,7,9,.55) 0%,rgba(7,7,9,0) 28%,rgba(7,7,9,0) 55%,rgba(7,7,9,.85) 100%);"></div></div>
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:470px;">
  <div id="h01-num" class="hero-num" style="font-size:300px;" data-layout-allow-occlusion>45:00</div>
</div>
<div class="layer-cutout">
  <img id="h01-trader" class="cutout-subject" src="assets/cutouts/trader-final.png" style="left:{tx}px;top:{ty}px;width:{tw}px;height:{th}px;" alt=""/>
  <svg id="h01-sil" viewBox="0 0 {TW} {TH}" style="position:absolute;left:{tx}px;top:{ty}px;width:{tw}px;height:{th}px;overflow:visible;" data-layout-ignore>
    <path id="h01-silpath" d="{outline_d}" fill="none" stroke="#FF2E2E" stroke-width="7" vector-effect="non-scaling-stroke" stroke-linejoin="round" style="filter:drop-shadow(0 0 10px rgba(255,46,46,.9));"/>
  </svg>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:flex-start;">
  <div id="h01-tag" class="forensic-tag" style="color:#F3F2EE;">NYSE // 01 AUG 2012 // 09:30 ET</div>
</div></div>''', f'''
tl.fromTo("#h01-floor",{{scale:1.0,y:0}},{{scale:1.08,y:-30,duration:D,ease:"sine.inOut"}},0);
tl.fromTo("#h01-num",{{scale:1.18,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},0.05);
tl.fromTo("#h01-num",{{y:0}},{{y:-24,duration:D,ease:"none"}},0);
tl.fromTo("#h01-trader",{{y:140,opacity:0}},{{y:0,opacity:1,duration:.7,ease:"power4.out"}},0.25);
tl.fromTo("#h01-trader",{{x:0}},{{x:-36,duration:D,ease:"none"}},0);
tl.fromTo("#h01-sil",{{y:140,x:0}},{{y:0,x:0,duration:.7,ease:"power4.out"}},0.25);
tl.to("#h01-sil",{{x:-36,duration:D-0.25,ease:"none"}},0.25);
tl.fromTo("#h01-silpath",{{drawSVG:"0%"}},{{drawSVG:"100%",duration:1.2,ease:"power2.inOut"}},0.7);
tl.fromTo("#h01-tag",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:.4}},0.15);
''')

# ---------- HERO 05 · the code: real server rack, bay 08 lit, giant 08 + tilted SEC ¶15 card in front ----------
H["hero-05"] = ("bg-obsidian", '''
<div class="layer-bg"><img id="h05-rack" src="assets/plates/server-rack.jpg" style="position:absolute;inset:-30px;width:1140px;height:1980px;object-fit:cover;" alt=""/>
  <div id="h05-bay" style="position:absolute;left:688px;top:1462px;width:345px;height:320px;background:radial-gradient(ellipse at 50% 50%,rgba(255,60,60,.95),rgba(220,38,38,.55) 50%,rgba(127,29,29,0) 85%);mix-blend-mode:screen;box-shadow:0 0 120px 40px rgba(220,38,38,.45);"></div>
  <svg style="position:absolute;inset:0;width:1080px;height:1920px;" data-layout-ignore><rect id="h05-box" x="684" y="1458" width="353" height="328" rx="6" fill="none" stroke="#FF2E2E" stroke-width="6" stroke-dasharray="18 10" style="filter:drop-shadow(0 0 12px #FF2E2E)"/></svg>
</div>
<div class="layer-type-back" style="display:flex;justify-content:flex-start;align-items:flex-start;padding:250px 0 0 40px;">
  <div id="h05-08" class="hero-num" style="font-size:560px;color:rgba(255,46,46,.92);" data-layout-allow-occlusion>08</div>
</div>
<div class="layer-ui">
  <div style="position:absolute;left:64px;top:640px;perspective:1600px;">
    <div id="h05-card" class="paper-card" style="width:820px;transform:rotateY(-12deg) rotateX(6deg) rotateZ(-2.5deg);">
      <div class="pc-head">SEC RELEASE No. 34-70694 &nbsp;·&nbsp; ¶15</div>
      <p>“…one of Knight’s technicians <span class="hl">did not copy the new code to one of the eight SMARS computer servers.</span>”</p>
    </div>
  </div>
  <div id="h05-label" class="forensic-tag" style="position:absolute;left:470px;top:1360px;color:#F3F2EE;background:#B91C1C;padding:10px 16px;box-shadow:0 10px 30px rgba(0,0,0,.7);">SERVER 08 · OLD CODE LIVE ↓</div>
</div>''', '''
tl.fromTo("#h05-rack",{scale:1.06},{scale:1.0,duration:D,ease:"sine.out"},0);
tl.fromTo("#h05-08",{opacity:0,x:-60},{opacity:1,x:0,duration:.5,ease:"expo.out"},0.05);
tl.fromTo("#h05-bay",{opacity:0},{opacity:1,duration:.3,repeat:3,yoyo:true,ease:"sine.inOut"},0.3);
tl.set("#h05-bay",{opacity:1},1.6);
tl.fromTo("#h05-box",{drawSVG:"0%"},{drawSVG:"100%",duration:.9,ease:"power2.inOut"},0.5);
tl.fromTo("#h05-card",{y:260,opacity:0},{y:0,opacity:1,duration:.7,ease:"power4.out"},0.6);
tl.fromTo("#h05-card",{rotationY:-12},{rotationY:-7,duration:D-0.6,ease:"none"},0.6);
tl.fromTo("#h05-label",{opacity:0},{opacity:1,duration:.3},1.2);
''')

# ---------- HERO 06 · evidence flip: crisp graph paper, giant 97 behind, tilted SEC ¶19 page with red marker ----------
MK = lambda i, txt, kind: (f'<span class="mk" style="white-space:nowrap;">{txt}<svg viewBox="0 0 100 30" preserveAspectRatio="none" class="mk-svg" data-layout-ignore>'
    + (f'<path id="h06-m{i}" d="M2 24 C 20 27, 45 21, 70 25 S 95 23, 99 22" />' if kind == "u" else
       f'<path id="h06-m{i}" d="M50 2 C 85 0, 101 8, 99 16 C 97 27, 60 30, 30 28 C 6 26, -1 18, 3 10 C 8 3, 30 1, 58 4" />')
    + '</svg></span>')
H["hero-06"] = ("bg-graph", f'''
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:230px;">
  <div id="h06-97" class="hero-num" style="font-size:620px;color:#B91C1C;text-shadow:none;" data-layout-allow-occlusion>97</div>
</div>
<div class="layer-ui">
  <div style="position:absolute;left:70px;top:560px;perspective:1800px;">
    <div id="h06-page" class="sec-page" style="transform:rotateX(9deg) rotateY(9deg) rotateZ(2.2deg);">
      <div class="sp-h">BNET Reject E-mail Messages</div>
      <p><b>19.</b>&nbsp;&nbsp;On August 1, Knight also received orders eligible for the RLP but that were designated for pre-market trading. SMARS processed these orders and, beginning at approximately 8:01 a.m. ET, an internal system at Knight generated automated e-mail messages (called “BNET rejects”) that referenced SMARS and identified an error described as {MK(1, "“Power Peg disabled.”", "c")} Knight’s system sent {MK(2, "97 of these e-mail messages", "u")} to a group of Knight personnel before the 9:30 a.m. market open. Knight did not design these types of messages to be system alerts, and Knight personnel generally did not review them when they were received.</p>
      <div class="sp-foot">Release No. 70694 &nbsp;/&nbsp; File No. 3-15570 &nbsp;·&nbsp; 6</div>
    </div>
  </div>
  <div id="h06-tag" class="forensic-tag" style="position:absolute;left:64px;top:240px;color:var(--paper-ink);">SEC ORDER ¶19 // 08:01 → 09:30 ET</div>
</div>''', '''
tl.fromTo("#h06-97",{opacity:0,scale:1.15},{opacity:1,scale:1,duration:.5,ease:"expo.out"},0.05);
tl.fromTo("#h06-page",{y:300,opacity:0,rotationX:22},{y:0,opacity:1,rotationX:9,duration:.75,ease:"power4.out"},0.2);
tl.fromTo("#h06-page",{rotationY:9},{rotationY:5,duration:D-0.2,ease:"none"},0.2);
tl.fromTo("#h06-m1",{drawSVG:"0%"},{drawSVG:"100%",duration:.6,ease:"power2.inOut"},1.0);
tl.fromTo("#h06-m2",{drawSVG:"0%"},{drawSVG:"100%",duration:.45,ease:"power2.out"},1.5);
tl.fromTo("#h06-tag",{opacity:0},{opacity:1,duration:.3},0.1);
''', 3.0)

# ---------- HERO 10 · collapse: dark cash texture, giant -$460M, fanned real $100 cutouts, torn clipping -75% ----------
bills = "".join(f'<img class="h10-bill" src="assets/cutouts/bill-100.png" style="position:absolute;left:{x}px;top:{y}px;width:760px;transform-origin:50% 160%;transform:rotate({r}deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.85));" alt=""/>'
                for x, y, r in [(-120, 1380, -34), (40, 1330, -17), (170, 1300, 0), (300, 1330, 17), (430, 1380, 34)])
H["hero-10"] = ("bg-obsidian", f'''
<div class="layer-bg"><img id="h10-cash" src="assets/plates/cash-dark.jpg" style="position:absolute;inset:-30px;width:1140px;height:1980px;object-fit:cover;" alt=""/></div>
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:250px;">
  <div id="h10-loss" class="hero-num" style="font-size:250px;color:#FF2E2E;text-shadow:0 0 40px rgba(220,38,38,.6);" data-layout-allow-occlusion>−$460M</div>
</div>
<div class="layer-cutout" id="h10-fan">{bills}</div>
<div class="layer-ui">
  <div style="position:absolute;left:90px;top:640px;perspective:1600px;">
    <div id="h10-clip" class="clipping" style="transform:rotateZ(-5deg) rotateY(10deg) rotateX(4deg);">
      <div class="cl-date">THURSDAY, AUGUST 2, 2012 &nbsp;·&nbsp; MARKETS</div>
      <div class="cl-head">KNIGHT CAPITAL SHARES COLLAPSE AFTER TRADING GLITCH</div>
      <div class="cl-big"><span id="h10-75">−75%</span><svg viewBox="0 0 300 140" class="cl-loop" data-layout-ignore><path id="h10-loop" d="M150 8 C 250 2, 298 40, 290 75 C 282 118, 200 136, 120 132 C 40 128, 2 100, 10 62 C 18 24, 90 6, 175 12"/></svg></div>
      <div class="cl-sub">of its market value erased in two days</div>
    </div>
  </div>
</div>''', '''
tl.fromTo("#h10-cash",{scale:1.08},{scale:1.0,duration:D,ease:"sine.out"},0);
tl.fromTo("#h10-loss",{opacity:0,scale:1.2},{opacity:1,scale:1,duration:.4,ease:"expo.out"},0.05);
tl.fromTo(".h10-bill",{y:500,rotation:0},{y:0,rotation:(i)=>[-34,-17,0,17,34][i],duration:.8,ease:"power4.out",stagger:.06},0.15);
tl.fromTo("#h10-clip",{y:-400,opacity:0,rotationZ:-14},{y:0,opacity:1,rotationZ:-5,duration:.6,ease:"back.out(1.4)"},0.6);
tl.fromTo("#h10-loop",{drawSVG:"0%"},{drawSVG:"100%",duration:.7,ease:"power2.inOut"},1.3);
''')

CSS = '''
/* Gate 2.5 hero styleframes */
@font-face { font-family: "Tinos"; src: url(../../fonts/Tinos-Regular.woff2) format("woff2"); font-weight: 400; font-style: normal; }
@font-face { font-family: "Tinos"; src: url(../../fonts/Tinos-Bold.woff2) format("woff2"); font-weight: 700; font-style: normal; }
.hero-num { font-family: var(--font-display); font-weight: 900; font-stretch: 62%; font-size: 430px; line-height: .82; letter-spacing: -.045em;
  color: #F3F2EE; text-shadow: 0 0 30px rgba(220,38,38,.55), 0 20px 80px rgba(0,0,0,.6); white-space: nowrap; }
.cutout-subject { position: absolute; filter: drop-shadow(-30px 50px 50px rgba(0,0,0,.95)) drop-shadow(0 0 2px rgba(0,0,0,.8)); }
.bg-graph { background-color: #EEECE6; background-image: url(../plates/paper-sec.jpg); background-size: cover; }
.bg-graph::before { content: ""; position: absolute; inset: 0; background-image:
  linear-gradient(rgba(70,110,150,.16) 1.5px, transparent 1.5px), linear-gradient(90deg, rgba(70,110,150,.16) 1.5px, transparent 1.5px),
  linear-gradient(rgba(70,110,150,.07) 1px, transparent 1px), linear-gradient(90deg, rgba(70,110,150,.07) 1px, transparent 1px);
  background-size: 108px 108px, 108px 108px, 27px 27px, 27px 27px; }
.paper-card { background: #ECE9E2 url(../plates/paper-sec.jpg) center/cover; color: #111216; padding: 34px 40px 38px;
  box-shadow: 0 50px 90px rgba(0,0,0,.85), 0 8px 18px rgba(0,0,0,.6); }
.paper-card .pc-head { font: 600 24px "JetBrains Mono", monospace; letter-spacing: .12em; color: #7F1D1D; margin-bottom: 16px; }
.paper-card p { font: 400 44px/1.32 "Tinos", "Times New Roman", serif; margin: 0; }
.hl { background: linear-gradient(180deg, transparent 52%, rgba(220,38,38,.45) 52%); -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.sec-page { width: 900px; background: #FBFAF6 url(../plates/paper-sec.jpg) center/cover; color: #141417; padding: 56px 62px 46px;
  box-shadow: 0 60px 110px rgba(14,14,17,.45), 0 10px 24px rgba(14,14,17,.3); font-family: "Tinos", "Times New Roman", serif; }
.sec-page .sp-h { font: 700 34px "Tinos", serif; text-decoration: underline; margin-bottom: 22px; }
.sec-page p { font: 400 33px/1.62 "Tinos", serif; margin: 0; text-align: left; text-indent: 60px; }
.sec-page .sp-foot { margin-top: 30px; font: 400 24px "Tinos", serif; color: #444; text-align: center; }
.mk { position: relative; display: inline-block; }
.mk-svg { position: absolute; left: -14px; right: -14px; top: -16px; bottom: -14px; width: calc(100% + 28px); height: calc(100% + 30px); overflow: visible; }
.mk-svg path { fill: none; stroke: #D7191F; stroke-width: 7; stroke-linecap: round; vector-effect: non-scaling-stroke; opacity: .9; }
.clipping { width: 860px; padding: 56px 64px 60px; background: url(../cutouts/clipping-paper.png) center/100% 100% no-repeat; color: #17171a;
  filter: drop-shadow(0 40px 50px rgba(0,0,0,.9)); text-align: center; }
.clipping .cl-date { font: 600 22px "JetBrains Mono", monospace; letter-spacing: .12em; border-bottom: 2px solid #17171a; padding-bottom: 12px; margin-bottom: 18px; }
.clipping .cl-head { font: 700 50px/1.05 "EB Garamond", serif; text-transform: uppercase; letter-spacing: -.01em; }
.clipping .cl-big { position: relative; display: inline-block; margin: 14px 0 4px; font: 900 190px/1 var(--font-display); font-stretch: 62%; color: #B91C1C; letter-spacing: -.03em; }
.clipping .cl-loop { position: absolute; left: -60px; top: -30px; width: calc(100% + 120px); height: calc(100% + 60px); overflow: visible; }
.clipping .cl-loop path { fill: none; stroke: #DC2626; stroke-width: 7; stroke-dasharray: 16 9; stroke-linecap: round; }
.clipping .cl-sub { font: italic 400 38px "EB Garamond", serif; }
.filmframe { position: absolute; inset: 0; pointer-events: none; z-index: 7; box-shadow: inset 0 0 0 14px #050506, inset 0 0 0 16px rgba(255,255,255,.08); }
.filmframe .fb-l, .filmframe .fb-r { position: absolute; top: 50%; font: 500 15px "JetBrains Mono", monospace; letter-spacing: .3em; color: rgba(255,255,255,.35); writing-mode: vertical-rl; transform: translateY(-50%); }
.filmframe .fb-l { left: 22px; } .filmframe .fb-r { right: 22px; transform: translateY(-50%) rotate(180deg); }
'''
open(C("assets", "cards", "hero.css"), "w", encoding="utf-8").write(CSS)

order = ["hero-01", "hero-05", "hero-06", "hero-10"]
mounts = []
for i, sid in enumerate(order):
    mode, body, js, *rest = H[sid]
    dur = rest[0] if rest else 3.0
    html = wrap(sid, mode, body, js, dur, paper=(mode == "bg-graph"))
    open(C("compositions", f"{sid}.html"), "w", encoding="utf-8").write(html)
    mounts.append(f'      <div id="m-{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{i*3}" data-duration="3" data-track-index="1" data-width="1080" data-height="1920" style="z-index:2"></div>')

index = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- Knight Capital remake · Gate 2.5 STYLEFRAMES ONLY (4 hero scenes x 3 s). Full reel is built after approval. -->
    <link rel="stylesheet" href="theme.css" />
    <link rel="stylesheet" href="assets/cards/hero.css" />
    <script src="vendor/gsap/gsap.min.js"></script>
    <script src="vendor/gsap/DrawSVGPlugin.min.js"></script>
    <script src="vendor/gsap/MotionPathPlugin.min.js"></script>
    <script src="vendor/gsap/MorphSVGPlugin.min.js"></script>
    <script>gsap.registerPlugin(DrawSVGPlugin, MotionPathPlugin, MorphSVGPlugin);</script>
    <style>#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--obsidian); }}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="12" data-width="1080" data-height="1920">
{chr(10).join(mounts)}
      <div class="safe-guide" data-layout-ignore></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, 12);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(C("index.html"), "w", encoding="utf-8").write(index)
print("hero styleframes written")
