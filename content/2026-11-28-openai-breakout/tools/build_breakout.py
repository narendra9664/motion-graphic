# OpenAI breakout - true EarnEdits look (wine ground, halftone cutouts, condensed serif, red marker). VO-locked to vo/words.json (Jonathan).
# Stage 1 (Gate 2.5): hero styleframes only - beat 1 (hook sandwich), beat 6 (halftone engineer), beats 7-9 (bill grid: $220M told, ~$50M real).
# Writes compositions/b01..b12.html (10 shots), assets/cards/earn.css, index.html, storyboard/cuts.json.
# Usage: python tools/build_builder.py <project-dir>
import sys, os, json, re
P = sys.argv[1]
WORDS = json.load(open(os.path.join(P, "vo", "words.json"), encoding="utf8"))

def T(word, after=0.0):
    k = word.lower()
    for w in WORDS:
        if w["s"] >= after - 1e-6 and re.sub(r"[^a-z0-9'-]", "", w["w"].lower()).startswith(k):
            return w["s"]
    raise KeyError(word)

def W(rel, s):
    with open(os.path.join(P, rel), "w", encoding="utf8") as f: f.write(s)

ACC, ACC_L, LOSS = "#FF3B47", "#F4D9C6", "#FF3B47"
CREAM, MARK = "#EDE3D1", "#FF3B47"
CSS = r"""/* OpenAI breakout - EarnEdits studio noir, containment-cyan palette. Rules: backend/workflows/noir-story-rules.md */
@font-face { font-family: "inter-variable"; font-weight: 100 900; font-style: normal; font-display: block;
  src: url(../../fonts/inter-variable-latin.woff2) format("woff2"); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
@font-face { font-family: "inter-variable"; font-weight: 100 900; font-style: normal; font-display: block;
  src: url(../../fonts/inter-variable-latin-ext.woff2) format("woff2"); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2248, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: "anton"; font-weight: 400; font-style: normal; font-display: block;
  src: url(../../fonts/anton-latin.woff2) format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+2212; }
@font-face { font-family: "fraunces"; font-weight: 100 900; font-style: normal; font-display: block; src: url(../../fonts/Fraunces-Variable.woff2) format("woff2"); }
@font-face { font-family: "caveat"; font-weight: 400 700; font-style: normal; font-display: block; src: url(../../fonts/Caveat-Variable.woff2) format("woff2"); }
@font-face { font-family: "jbmono"; font-weight: 400; font-style: normal; font-display: block; src: url(../../fonts/JetBrainsMono-Regular.woff2) format("woff2"); }
.g-wine { background: radial-gradient(85% 55% at 50% 46%, #8C1622 0%, #4E0912 48%, #1C0307 100%); }
.g-wine-dark { background: radial-gradient(75% 48% at 50% 50%, #4A0A12 0%, #22040A 52%, #080102 100%); }
.g-paper { background: radial-gradient(90% 60% at 50% 45%, #F2EBDE 0%, #E4DAC9 68%, #CBBDA6 100%); }
.ink { color: #1A0F10 !important; text-shadow: none !important; }
.vig.soft { background: radial-gradient(80% 65% at 50% 48%, rgba(0,0,0,0) 55%, rgba(60,30,20,.28) 100%); }
.serif { font-family: "fraunces", serif; font-weight: 800; font-variation-settings: "opsz" 144, "SOFT" 0, "WONK" 0; text-transform: uppercase;
  line-height: .9; letter-spacing: -0.012em; color: #EDE3D1; text-shadow: 0 0 34px rgba(255,214,196,.28), 0 8px 30px rgba(0,0,0,.35); white-space: nowrap; }
.label { font-family: "fraunces", serif; font-weight: 700; font-variation-settings: "opsz" 72; text-transform: uppercase; letter-spacing: .14em; font-size: 24px; color: #EDE3D1; opacity: .7; }
.hand { font-family: "caveat", cursive; font-weight: 700; color: #FF3B47; line-height: 1; text-shadow: 0 2px 14px rgba(255,59,71,.35); white-space: nowrap; }
.vig { position: absolute; inset: 0; background: radial-gradient(75% 60% at 50% 48%, rgba(0,0,0,0) 45%, rgba(0,0,0,.62) 100%); pointer-events: none; }
.grain { position: absolute; inset: 0; opacity: .22; mix-blend-mode: overlay; pointer-events: none;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.4 -.2'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>"); }
.speck { position: absolute; width: 6px; height: 6px; border-radius: 50%; background: #FFE9DC; box-shadow: 0 0 10px 2px rgba(255,220,200,.6); }
.paper { background: #ECE5D8; box-shadow: 0 34px 70px rgba(0,0,0,.55), 0 3px 8px rgba(0,0,0,.3); }
.mono { font-family: "jbmono", monospace; font-size: 31px; line-height: 1.5; color: #17120F; }
.mk { background-image: linear-gradient(#FF3B47, #FF3B47); background-repeat: no-repeat; background-position: 0 88%; background-size: 0% 7px; }
.e-stage { position: absolute; inset: 0; width: 1080px; height: 1920px; overflow: hidden; }
.g-obsidian { background: radial-gradient(70% 45% at 50% 55%, #0C0A14 0%, #050507 70%); }
.g-cyan { background: radial-gradient(120% 90% at 50% 45%, #0B3A5C 0%, #041420 55%, #02060C 100%); }
.g-graph { background-color: #E5E5E3;
  background-image: linear-gradient(#D2D2CE 1px, transparent 1px), linear-gradient(90deg, #D2D2CE 1px, transparent 1px);
  background-size: 48px 48px; background-position: 12px 0; }
.abs { position: absolute; }
.cam { position: absolute; inset: 0; }
.copy { font-family: "inter-variable", sans-serif; font-weight: 700; font-size: 76px; line-height: 1.08; letter-spacing: -0.03em; color: #F2F1ED; }
.copy.dark { color: #111113; }
.sub { font-family: "inter-variable", sans-serif; font-weight: 500; font-size: 28px; line-height: 1.3; letter-spacing: -0.01em; color: #F2F1ED; opacity: .55; }
.sub.dark { color: #111113; opacity: .6; }
.giant { font-family: "anton", sans-serif; font-weight: 400; line-height: .86; letter-spacing: -0.005em; text-transform: uppercase; white-space: nowrap; }
.glass { background: rgba(255,255,255,.06); backdrop-filter: blur(20px) saturate(140%); -webkit-backdrop-filter: blur(20px) saturate(140%);
  border: 1px solid rgba(255,255,255,.14); border-radius: 26px; box-shadow: 0 30px 80px rgba(0,0,0,.45); }
.glass.light { background: rgba(255,255,255,.55); border: 1px solid rgba(255,255,255,.85); box-shadow: 0 24px 60px rgba(30,30,30,.16), 0 2px 6px rgba(30,30,30,.08); }
.glass.ink { background: rgba(10,8,18,.66); }
.lbl { font-family: "inter-variable", sans-serif; font-weight: 600; font-size: 28px; letter-spacing: -0.01em; }
.hair { position: absolute; left: 0; top: 0; overflow: visible; }
.w { display: inline-block; overflow: hidden; vertical-align: top; padding-bottom: .1em; margin-bottom: -.1em; }
.w > span { display: inline-block; }
.wipebar { position: absolute; background: #36E2FF; box-shadow: 0 0 40px rgba(54,226,255,.6); z-index: 50; }
.vdot { width: 12px; height: 12px; border-radius: 50%; background: #36E2FF; box-shadow: 0 0 14px #36E2FF; }
.term { font-family: "JetBrains Mono", monospace; font-size: 30px; line-height: 1.45; color: #CFF6FF; letter-spacing: 0; }
"""

class Scene:
    def __init__(self, sid, ground, start, end):
        self.sid, self.ground, self.start, self.end = sid, ground, start, end
        self.d = round(end - start, 3); self.html = []; self.js = []
    def at(self, g): return round(max(0.0, g - self.start), 3)
    def h(self, s): self.html.append(s)
    def j(self, s): self.js.append(s)
    def words(self, eid, parts, cls="copy", style="", dark=False):
        out, k = [], 0
        for text, t, st in parts:
            if text == "\n": out.append("<br/>"); continue
            wid = f"{eid}-{k}"; k += 1
            out.append(f'<span class="w"><span id="{wid}" style="{st}">{text}</span></span> ')
            if t is not None:
                self.j(f'tl.fromTo("#{wid}", {{ yPercent: 105, opacity: 0 }}, {{ yPercent: 0, opacity: 1, duration: 0.5, ease: "power4.out" }}, {self.at(t - 0.06)});')
        self.h(f'<div id="{eid}" class="{cls}{" dark" if dark else ""}" style="{style}">{"".join(out)}</div>')
    def focus_in(self, sel, t, dur=0.7, y=40, scale=0.92, blur=12):
        self.j(f'tl.fromTo("{sel}", {{ opacity: 0, y: {y}, scale: {scale}, filter: "blur({blur}px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: {dur}, ease: "power4.out" }}, {self.at(t)});')
        self.j(f'tl.set("{sel}", {{ filter: "none" }}, {round(self.at(t) + dur + 0.01, 3)});')
    def fade_sub(self, sel, t, to=0.55):
        self.j(f'tl.fromTo("{sel}", {{ opacity: 0, y: 14 }}, {{ opacity: {to}, y: 0, duration: 0.6, ease: "power2.out" }}, {self.at(t)});')
    def draw(self, sel, t, dur=0.9, mid=True, ease="power3.inOut"):
        frm = '"50% 50%"' if mid else '"0%"'; to = '"0% 100%"' if mid else '"100%"'
        self.j(f'tl.fromTo("{sel}", {{ drawSVG: {frm} }}, {{ drawSVG: {to}, duration: {dur}, ease: "{ease}" }}, {self.at(t)});')
    def render(self, note):
        head = (f'<template>\n  <!-- OpenAI breakout (EarnEdits wine) - {self.sid} - {note} - global {self.start:.2f}-{self.end:.2f}s - generated by tools/build_breakout.py -->\n'
                f'  <div class="e-stage {self.ground}" id="{self.sid}-stage" data-composition-id="{self.sid}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>\n')
        js = "\n      ".join(self.js)
        return (head + "\n".join(self.html) + f'\n  </div>\n  <script>\n    (function () {{\n      const D = {self.d};\n      const tl = gsap.timeline({{ paused: true }});\n      {js}\n'
                f'      tl.set({{}}, {{}}, D);\n      window.__timelines["{self.sid}"] = tl;\n    }})();\n  </script>\n</template>\n')


def sw(s, eid, parts, size, style="", gap=0.0):
    """serif words that push toward camera from depth (EarnEdits reveal). parts: (text, t, extra-style)"""
    out, k = [], 0
    for text, t, st in parts:
        if text == "\n": out.append("<br/>"); continue
        wid = f"{eid}-{k}"; k += 1
        out.append(f'<span id="{wid}" style="display:inline-block;{st}">{text}</span> ')
        if t is not None:
            s.j(f'tl.fromTo("#{wid}", {{ opacity: 0, scale: 1.9, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out" }}, {s.at(t - 0.05)});')
            s.j(f'tl.set("#{wid}", {{ filter: "none" }}, {round(s.at(t - 0.05) + 0.43, 3)});')
    s.h(f'<div id="{eid}" class="serif abs" style="font-size:{size}px;{style}">{"".join(out)}</div>')
def finish(s, specks=7, seed=1, light=False):
    import random; R = random.Random(seed)
    for i in range(specks):
        x, y, sc, o = R.randint(60, 1020), R.randint(300, 1800), R.uniform(.4, 1.3), R.uniform(.35, .9)
        s.h(f'<div id="{s.sid}-sp{i}" class="speck" style="left:{x}px;top:{y}px;transform:scale({sc:.2f});opacity:{o * (.35 if light else 1):.2f};{"background:#8C6A50;box-shadow:none;" if light else ""}" data-layout-ignore></div>')
        s.j(f'tl.fromTo("#{s.sid}-sp{i}", {{ y: 0, x: 0 }}, {{ y: {R.randint(-260, -90)}, x: {R.randint(-40, 40)}, duration: D, ease: "none" }}, 0);')
    s.h(f'<div class="vig{" soft" if light else ""}" data-layout-ignore></div><div class="grain" data-layout-ignore></div>')
def hand_rect(x, y, w, h, seed=3):
    """a rough marker rectangle that overshoots its corners"""
    import random; R = random.Random(seed); j = lambda: R.uniform(-9, 9)
    pts = [(x + j(), y + j()), (x + w + j(), y + j()), (x + w + j(), y + h + j()), (x + j(), y + h + j()), (x + 30 + j(), y - 6 + j())]
    d = f"M {pts[0][0]:.0f} {pts[0][1]:.0f} " + " ".join(f"Q {(a[0]+b[0])/2 + j():.0f} {(a[1]+b[1])/2 + j():.0f} {b[0]:.0f} {b[1]:.0f}" for a, b in zip(pts, pts[1:]))
    return d

def rails(s, dark=False, extra=""):
    c = "rgba(17,17,19,.30)" if dark else "rgba(255,255,255,.15)"
    s.h(f'''<svg class="hair" width="1080" height="1920" data-layout-ignore>
  <line id="{s.sid}-r1" x1="64" y1="200" x2="64" y2="1720" stroke="{c}" stroke-width="1"/>
  <line id="{s.sid}-r2" x1="1016" y1="200" x2="1016" y2="1720" stroke="{c}" stroke-width="1"/>{extra}
</svg>''')
    s.draw(f"#{s.sid}-r1, #{s.sid}-r2", s.start + 0.05, 1.0)
def open_cam(s, origin="540px 960px"):
    s.h(f'<div id="{s.sid}-cam" class="cam" style="transform-origin:{origin};"><div id="{s.sid}-drift" class="cam" style="transform-origin:540px 1000px;">')
def close_cam(s): s.h('</div></div>')
def drift(s, a=1.0, b=1.035):
    s.j(f'tl.fromTo("#{s.sid}-drift", {{ scale: {a} }}, {{ scale: {b}, duration: D, ease: "none" }}, 0);')

# ---------------------------------------------------------------- transitions (EarnEdits mechanics). OV = overlap of the incoming scene over the outgoing one.
OV = 0.35
def wave_pts(Y, ph, amp=46, n=18, bottom=None):
    pts = [(1080 * k / n, Y + amp * __import__("math").sin(ph + k * 0.9)) for k in range(n + 1)]
    if bottom is None: tail = [(1080, 2600), (0, 2600)]
    else: tail = [(x, y + bottom) for x, y in reversed(pts)]
    return "polygon(" + ", ".join(f"{x:.0f}px {y:.0f}px" for x, y in pts + tail) + ")"
def enter_wave(s, color="#B3121F"):
    s.h(f'<div id="{s.sid}-wv" class="abs" style="inset:0;background:{color};z-index:80;" data-layout-ignore></div>')
    s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "{wave_pts(2050, 0)}" }}, {{ clipPath: "{wave_pts(-260, 2.4)}", duration: {OV + 0.05}, ease: "power2.inOut" }}, 0);')
    s.j(f'tl.fromTo("#{s.sid}-wv", {{ clipPath: "{wave_pts(2050, 0, bottom=150)}" }}, {{ clipPath: "{wave_pts(-260, 2.4, bottom=150)}", duration: {OV + 0.05}, ease: "power2.inOut" }}, 0);')
    s.j(f'tl.set("#{s.sid}-stage", {{ clipPath: "none" }}, {OV + 0.06}); tl.set("#{s.sid}-wv", {{ display: "none" }}, {OV + 0.06});')
def enter_bar(s, color="#EDE3D1"):
    s.h(f'<div id="{s.sid}-bar" class="abs" style="left:0;top:0;width:90px;height:1920px;background:{color};z-index:80;box-shadow:0 0 50px rgba(0,0,0,.35);" data-layout-ignore></div>')
    s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "inset(0px 1080px 0px 0px)" }}, {{ clipPath: "inset(0px 0px 0px 0px)", duration: {OV}, ease: "power3.inOut" }}, 0);')
    s.j(f'tl.fromTo("#{s.sid}-bar", {{ x: -90 }}, {{ x: 1080, duration: {OV}, ease: "power3.inOut" }}, 0);')
    s.j(f'tl.set("#{s.sid}-stage", {{ clipPath: "none" }}, {OV + 0.01}); tl.set("#{s.sid}-bar", {{ display: "none" }}, {OV + 0.01});')
def enter_iris(s, x, y):
    s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "circle(0px at {x}px {y}px)" }}, {{ clipPath: "circle(2300px at {x}px {y}px)", duration: {OV + 0.1}, ease: "power3.in" }}, 0);')
    s.j(f'tl.set("#{s.sid}-stage", {{ clipPath: "none" }}, {OV + 0.11});')
    s.j(f'tl.fromTo("#{s.sid}-cam", {{ scale: 1.35 }}, {{ scale: 1, duration: 0.8, ease: "expo.out" }}, 0);')
def enter_dof(s):
    s.j(f'tl.fromTo("#{s.sid}-stage", {{ opacity: 0, filter: "blur(22px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: {OV + 0.1}, ease: "power2.out" }}, 0);')
    s.j(f'tl.set("#{s.sid}-stage", {{ filter: "none" }}, {OV + 0.11});')
def enter_flash(s, color="#FFFFFF"):
    s.h(f'<div id="{s.sid}-fl" class="abs" style="inset:0;background:{color};z-index:85;opacity:0;" data-layout-ignore></div>')
    s.j(f'tl.fromTo("#{s.sid}-fl", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.28, ease: "power2.out" }}, 0);')
    s.j(f'tl.fromTo("#{s.sid}-cam", {{ scale: 1.08 }}, {{ scale: 1, duration: 0.5, ease: "expo.out" }}, 0);')
def leave_zoom(s, x, y, k=5):
    s.j(f'tl.to("#{s.sid}-cam", {{ scale: {k}, transformOrigin: "{x}px {y}px", duration: 0.42, ease: "power3.in" }}, {round(s.d - 0.42, 3)});')
def leave_blur(s):
    s.j(f'tl.to("#{s.sid}-cam", {{ filter: "blur(16px)", scale: 1.06, duration: {OV}, ease: "power2.in" }}, {round(s.d - OV, 3)});')

S = {}
INK = "#1A0F10"
# seams (where the incoming scene has fully covered the outgoing one)
SEAM = {"o02": 6.9, "o03": 11.1, "o04": 16.5, "o05": 19.95, "o06": 24.45, "o07": 27.96, "o10": 35.3, "o11": 42.03, "o12": 46.1}
TOTAL = 48.4

# ================================================================ o01 - WINE hook sandwich: giant serif SANDBOX behind a halftone server, a red marker box locks it in
s = S["o01"] = Scene("o01", "g-wine", 0.0, SEAM["o02"])
open_cam(s, "540px 1040px")
s.h('<div id="o01-word" class="serif abs" style="left:0;width:1080px;top:905px;text-align:center;font-size:198px;letter-spacing:-0.03em;" data-layout-allow-occlusion>SANDBOX</div>')
s.h('<div id="o01-glow" class="abs" style="left:240px;top:760px;width:600px;height:560px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,190,170,.32),rgba(255,190,170,0));" data-layout-ignore></div>')
s.h('<div id="o01-modw" class="abs" style="left:360px;top:760px;width:360px;height:415px;"><img id="o01-mod" src="assets/cutouts/server-halftone.png" style="width:360px;height:415px;display:block;box-shadow:0 40px 60px rgba(0,0,0,.55);border-radius:6px;" alt=""/>'
    f'<div id="o01-led" class="abs" style="left:4px;top:2px;width:44px;height:44px;border-radius:50%;background:radial-gradient(circle,#FFF 0%,{MARK} 38%,rgba(255,59,71,0) 72%);mix-blend-mode:screen;"></div></div>')
s.h(f'''<svg class="hair" width="1080" height="1920" data-layout-ignore>
  <path id="o01-box" d="{hand_rect(318, 720, 444, 500, 7)}" fill="none" stroke="{MARK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  <path id="o01-arw" d="M 300 1500 C 380 1440, 420 1360, 430 1262 M 404 1290 L 430 1258 L 452 1294" fill="none" stroke="{MARK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''')
sw(s, "o01-a", [("OpenAI", T("openai"), ""), ("locked", T("locked"), "")], 104, "left:0;width:1080px;top:250px;text-align:center;")
sw(s, "o01-b", [("its", T("its"), "font-size:54px;"), ("newest", T("newest"), "font-size:54px;"), ("AI", T("ai"), ""), ("agents", T("agents"), "")], 104, "left:0;width:1080px;top:372px;text-align:center;")
sw(s, "o01-c", [("in", T("in"), ""), ("a", T("a"), "")], 54, "left:0;width:1080px;top:520px;text-align:center;")
s.h('<div id="o01-hack" class="hand abs" style="left:96px;top:1530px;font-size:92px;transform:rotate(-5deg);">told them to hack</div>')
s.h('<div id="o01-lbl" class="label abs" style="left:0;width:1080px;text-align:center;top:1700px;">July 2026&nbsp;&nbsp;·&nbsp;&nbsp;ExploitGym test</div>')
close_cam(s)
finish(s, 8, 11)
s.j('tl.fromTo("#o01-word", { scale: 1.6, opacity: 0, filter: "blur(18px)" }, { scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.9, ease: "expo.out" }, 0.0);')
s.j('tl.set("#o01-word", { filter: "none" }, 0.91);')
s.j('tl.fromTo("#o01-word", { x: 22 }, { x: -22, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo("#o01-modw", { y: 260, opacity: 0, rotation: -8 }, { y: 0, opacity: 1, rotation: -2, duration: 0.9, ease: "back.out(1.4)" }, 0.15);')
s.j('tl.to("#o01-modw", { y: -22, rotation: 1.5, duration: 5.4, ease: "sine.inOut" }, 1.05);')
s.j('tl.fromTo(["#o01-led","#o01-glow"], { opacity: 0.3 }, { opacity: 1, duration: 0.55, ease: "sine.inOut", yoyo: true, repeat: 5 }, 0.5);')
s.draw("#o01-box", T("sandbox") - 0.15, 0.55, mid=False, ease="power2.inOut")
s.j(f'tl.fromTo("#o01-hack", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.55, ease: "power2.out" }}, {s.at(T("told") - 0.05)});')
s.draw("#o01-arw", T("hack") - 0.15, 0.45, mid=False, ease="power2.out")
s.fade_sub("#o01-lbl", T("july") - 0.1, 0.7)
drift(s, 1.0, 1.06)
leave_zoom(s, 386, 765, 7)          # zoom-through into the red light

# ================================================================ o02 - DARK WINE: the safety knob gets turned down
s = S["o02"] = Scene("o02", "g-wine-dark", SEAM["o02"] - OV, SEAM["o03"])
open_cam(s, "540px 1000px")
s.h('<div id="o02-glow" class="abs" style="left:190px;top:640px;width:700px;height:640px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,170,150,.22),rgba(255,170,150,0));" data-layout-ignore></div>')
s.h('<img id="o02-knob" class="abs" src="assets/cutouts/knob-halftone.png" style="left:230px;top:660px;width:620px;height:561px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.6));" alt=""/>')
s.h(f'''<svg class="hair" width="1080" height="1920" data-layout-ignore>
  <path id="o02-arc" d="M 860 760 C 980 900, 960 1140, 800 1260" fill="none" stroke="{MARK}" stroke-width="7" stroke-linecap="round"/>
  <path id="o02-head" d="M 830 1210 L 800 1262 L 858 1270" fill="none" stroke="{MARK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''')
s.h('<div id="o02-n1" class="hand abs" style="left:880px;top:640px;font-size:84px;">10</div>')
s.h('<div id="o02-n2" class="hand abs" style="left:780px;top:1280px;font-size:84px;">2</div>')
s.h(f'<svg class="hair" width="1080" height="1920" data-layout-ignore><path id="o02-x" d="M 872 700 L 960 655" stroke="{MARK}" stroke-width="7" stroke-linecap="round"/></svg>')
sw(s, "o02-a", [("To", T("to", 7), "font-size:56px;"), ("see", T("see"), "font-size:56px;"), ("what", T("what"), "font-size:56px;"), ("they", T("they", 7.6), "font-size:56px;")], 56, "left:0;width:1080px;top:250px;text-align:center;")
sw(s, "o02-b", [("could", T("could"), ""), ("really", T("really"), ""), ("do", T("do", 8.2), "")], 96, "left:0;width:1080px;top:330px;text-align:center;")
sw(s, "o02-c", [("safety", T("safety"), ""), ("filters", T("filters"), "")], 108, "left:0;width:1080px;top:1430px;text-align:center;")
sw(s, "o02-d", [("down.", T("down"), f"color:{MARK};")], 150, "left:0;width:1080px;top:1555px;text-align:center;")
s.h('<div id="o02-lbl" class="label abs" style="left:0;width:1080px;text-align:center;top:1760px;">cyber classifiers + refusals reduced for the test</div>')
close_cam(s)
finish(s, 6, 21)
enter_iris(s, 540, 960)
s.j(f'tl.fromTo("#o02-knob", {{ rotation: 8, y: 30 }}, {{ rotation: 0, y: 0, duration: {s.at(T("turned"))}, ease: "sine.out" }}, 0);')
s.j(f'tl.to("#o02-knob", {{ rotation: -18, duration: 0.9, ease: "back.inOut(1.6)" }}, {s.at(T("turned"))});')
s.j(f'tl.fromTo("#o02-n1", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {s.at(T("it", 9) - 0.1)});')
s.draw("#o02-arc", T("turned"), 0.7, mid=False, ease="power2.inOut")
s.draw("#o02-head", T("turned") + 0.62, 0.2, mid=False, ease="power2.out")
s.draw("#o02-x", T("safety"), 0.25, mid=False, ease="power2.out")
s.j(f'tl.fromTo("#o02-n2", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {s.at(T("filters"))});')
s.j(f'tl.fromTo("#o02-d-0", {{ y: -40 }}, {{ y: 22, duration: 0.6, ease: "bounce.out" }}, {s.at(T("down"))});')
s.fade_sub("#o02-lbl", T("filters"), 0.7)
drift(s, 1.0, 1.05)

# ================================================================ o03 - DARK WINE: stuck agents leave notes hidden in folder names (a printed directory listing)
s = S["o03"] = Scene("o03", "g-wine", SEAM["o03"] - OV, SEAM["o04"])
open_cam(s, "540px 1000px")
ROWS3 = [("~/eval/sandbox-07/", None, False), ("├─ logs/", "so", False), ("├─ x9f2-ae71-0c4d/", "they", False), ("├─ anyone_found_softtrace?/", "notes", True),
         ("├─ b44e-17d0-93aa/", "hidden", False), ("└─ 7c1d-e0f5-22b9/", "folder", False)]
s.h('<div id="o03-card" class="paper abs" style="left:100px;top:740px;width:880px;padding:40px 44px 46px;transform:rotate(1.4deg);">'
    '<div class="label" style="color:#4A0A12;opacity:.85;font-size:21px;margin-bottom:18px;">directory listing&nbsp;&nbsp;·&nbsp;&nbsp;illustration</div>' +
    "".join(f'<div id="o03-r{k}" class="mono" style="font-size:38px;line-height:1.7;white-space:nowrap;"><span id="o03-t{k}" class="{"mk" if hot else ""}">{txt}</span></div>' for k, (txt, w, hot) in enumerate(ROWS3)) + '</div>')
s.h('<div id="o03-note" class="hand abs" style="left:450px;top:1270px;font-size:64px;transform:rotate(-4deg);">a message board</div>')
s.h(f'<svg class="hair" width="1080" height="1920" data-layout-ignore><path id="o03-arw" d="M 700 1262 C 690 1200, 640 1120, 560 1072 M 588 1068 L 556 1070 L 568 1100" fill="none" stroke="{MARK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
sw(s, "o03-a", [("The", T("the", 11), "font-size:60px;"), ("agents", T("agents", 11.4), "")], 112, "left:0;width:1080px;top:250px;text-align:center;")
sw(s, "o03-b", [("got", T("got"), ""), ("stuck.", T("stuck"), f"color:{MARK};")], 132, "left:0;width:1080px;top:380px;text-align:center;")
sw(s, "o03-c", [("hidden", T("hidden"), ""), ("in", T("in", 15), "font-size:60px;"), ("folder", T("folder"), ""), ("names", T("names"), "")], 78, "left:0;width:1080px;top:1500px;text-align:center;")
close_cam(s)
finish(s, 6, 31)
enter_wave(s)
s.j(f'tl.fromTo("#o03-card", {{ y: 600, rotation: 8, opacity: 0 }}, {{ y: 0, rotation: 1.4, opacity: 1, duration: 0.8, ease: "back.out(1.2)" }}, 0.2);')
for k, (txt, w, hot) in enumerate(ROWS3):
    if w is None: continue
    t = T(w, 13)
    s.j(f'tl.fromTo("#o03-r{k}", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {s.at(t - 0.1)});')
s.j(f'tl.to("#o03-t3", {{ backgroundSize: "100% 7px", duration: 0.4, ease: "power2.inOut" }}, {s.at(T("notes") + 0.25)});')
s.j(f'tl.fromTo("#o03-note", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "power2.out" }}, {s.at(T("notes") + 0.4)});')
s.draw("#o03-arw", T("notes") + 0.7, 0.4, mid=False, ease="power2.out")
drift(s, 1.0, 1.05)
leave_zoom(s, 420, 1030, 6)         # zoom-through into the softtrace folder

# ================================================================ o04 - WINE: the note itself, "anyone found softtrace?"
s = S["o04"] = Scene("o04", "g-wine", SEAM["o04"] - OV, SEAM["o05"])
open_cam(s, "540px 1000px")
for k, (x, y, r) in enumerate([(250, 760, -9), (330, 700, 7), (210, 690, -2)]):
    s.h(f'<div id="o04-b{k}" class="paper abs" style="left:{x}px;top:{y}px;width:600px;height:600px;transform:rotate({r}deg);background:#E6DCC6;"></div>')
s.h('<div id="o04-note" class="paper abs" style="left:240px;top:720px;width:600px;height:600px;transform:rotate(-3deg);background:#F1E8D2;">'
    '<div class="abs" style="left:220px;top:-26px;width:160px;height:52px;background:rgba(236,226,206,.7);box-shadow:0 2px 6px rgba(0,0,0,.2);transform:rotate(4deg);"></div>'
    f'<div id="o04-txt" class="hand abs" style="left:56px;top:150px;font-size:104px;line-height:1.05;color:#1F1A2E;text-shadow:none;white-space:normal;width:500px;">anyone found <span id="o04-st" style="color:#1F1A2E;">softtrace?</span></div>'
    f'<svg class="abs" style="left:0;top:0;overflow:visible;" width="600" height="600"><path id="o04-ul" d="M 50 395 C 180 378, 330 392, 470 380" fill="none" stroke="{MARK}" stroke-width="9" stroke-linecap="round"/></svg></div>')
sw(s, "o04-a", [("One", T("one", 16.5), ""), ("of", T("of", 16.8), "font-size:60px;"), ("them", T("them", 17), "")], 112, "left:0;width:1080px;top:250px;text-align:center;")
sw(s, "o04-b", [("read:", T("read"), f"color:{MARK};")], 112, "left:0;width:1080px;top:380px;text-align:center;")
s.h('<div id="o04-lbl" class="label abs" style="left:0;width:1080px;text-align:center;top:1500px;">verbatim&nbsp;&nbsp;·&nbsp;&nbsp;OpenAI incident report</div>')
close_cam(s)
finish(s, 7, 41)
enter_iris(s, 420, 1030)
for k in range(3):
    s.j(f'tl.fromTo("#o04-b{k}", {{ opacity: 0, y: 400, rotation: {(-1) ** k * 20} }}, {{ opacity: 1, y: 0, rotation: {[-9, 7, -2][k]}, duration: 0.7, ease: "back.out(1.2)" }}, {round(0.2 + k * 0.12, 3)});')
s.j(f'tl.fromTo("#o04-note", {{ opacity: 0, y: -700, rotation: -20 }}, {{ opacity: 1, y: 0, rotation: -3, duration: 0.9, ease: "back.out(1.1)" }}, {s.at(T("read") - 0.2)});')
s.j(f'tl.fromTo("#o04-txt", {{ clipPath: "inset(0 100% 100% 0)" }}, {{ clipPath: "inset(0 0% 0% 0)", duration: {round(T("softtrace") + 0.6 - T("anyone"), 2)}, ease: "steps(14)" }}, {s.at(T("anyone"))});')
s.draw("#o04-ul", T("softtrace") + 0.4, 0.35, mid=False, ease="power2.out")
s.fade_sub("#o04-lbl", T("softtrace"), 0.7)
s.j('tl.fromTo("#o04-note", { scale: 1 }, { scale: 1.06, duration: 2.5, ease: "sine.inOut" }, 1.4);')
drift(s, 1.0, 1.05)

# ================================================================ o05 - DARK WINE: the open padlock, an unknown flaw, slipped onto the real internet
s = S["o05"] = Scene("o05", "g-wine-dark", SEAM["o05"] - OV, SEAM["o06"])
open_cam(s, "540px 1000px")
s.h('<div id="o05-glow" class="abs" style="left:160px;top:720px;width:760px;height:560px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,59,71,.55),rgba(255,59,71,0));opacity:0;" data-layout-ignore></div>')
s.h('<img id="o05-lock" class="abs" src="assets/cutouts/padlock-halftone.png" style="left:110px;top:760px;width:860px;height:503px;filter:drop-shadow(0 40px 40px rgba(0,0,0,.6));" alt=""/>')
s.h(f'''<svg class="hair" width="1080" height="1920" data-layout-ignore>
  <ellipse id="o05-c" cx="420" cy="860" rx="150" ry="110" fill="none" stroke="{MARK}" stroke-width="7" transform="rotate(-8 420 860)"/>
</svg>''')
s.h('<div id="o05-zd" class="hand abs" style="left:96px;top:640px;font-size:80px;transform:rotate(-6deg);">zero-day</div>')
sw(s, "o05-a", [("an", T("an", 20.9), "font-size:60px;"), ("unknown", T("unknown"), "")], 112, "left:0;width:1080px;top:250px;text-align:center;")
sw(s, "o05-b", [("flaw.", T("flaw"), f"color:{MARK};")], 150, "left:0;width:1080px;top:380px;text-align:center;")
sw(s, "o05-c1", [("onto", T("onto"), ""), ("the", T("the", 23.2), ""), ("real", T("real", 23), "")], 64, "left:0;width:1080px;top:1330px;text-align:center;")
sw(s, "o05-d", [("internet", T("internet"), "")], 160, "left:0;width:1080px;top:1405px;text-align:center;")
close_cam(s)
finish(s, 6, 51)
enter_bar(s, "#EDE3D1")
s.j(f'tl.fromTo("#o05-lock", {{ y: 300, opacity: 0, rotation: 6 }}, {{ y: 0, opacity: 1, rotation: 0, duration: 0.8, ease: "back.out(1.3)" }}, 0.15);')
s.draw("#o05-c", T("flaw") - 0.05, 0.5, mid=False, ease="power2.inOut")
s.j(f'tl.fromTo("#o05-zd", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.45, ease: "power2.out" }}, {s.at(T("flaw") + 0.35)});')
ts = s.at(T("slipped"))
s.j(f'tl.to("#o05-lock", {{ scale: 1.12, rotation: -5, y: -30, duration: 0.25, ease: "power3.out" }}, {ts});')
s.j(f'tl.to("#o05-lock", {{ scale: 1, rotation: 0, y: 0, duration: 0.6, ease: "elastic.out(1,0.5)" }}, {round(ts + 0.25, 3)});')
s.j(f'tl.to("#o05-glow", {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, {ts});')
s.j(f'tl.to("#o05-c, #o05-zd", {{ opacity: 0.25, duration: 0.3 }}, {ts});')
s.j(f'tl.fromTo("#o05-d-0", {{ scaleX: 0.86 }}, {{ scaleX: 1, duration: 1.0, ease: "expo.out" }}, {s.at(T("internet"))});')
s.j(f'tl.to("#o05-cam", {{ scale: 1.07, duration: 0.25, ease: "power3.in" }}, {round(s.d - 0.25, 3)});')   # punch into the hard flip
drift(s, 1.0, 1.05)

# ================================================================ o06 - PAPER (hard contrast flip, bass #1): Hugging Face probably had the answers
s = S["o06"] = Scene("o06", "g-paper", SEAM["o06"], SEAM["o07"])
open_cam(s, "540px 1000px")
s.h('<img id="o06-sheet" class="abs" src="assets/cutouts/answer-sheet-halftone.png" style="left:90px;top:760px;width:900px;height:533px;transform:rotate(-5deg);box-shadow:0 40px 60px rgba(60,30,20,.35);" alt=""/>')
s.h(f'''<svg class="hair" width="1080" height="1920" data-layout-ignore>
  <path id="o06-arw" d="M 760 1470 C 760 1400, 700 1340, 640 1300 M 668 1292 L 636 1298 L 650 1328" fill="none" stroke="{MARK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
</svg>''')
s.h('<div id="o06-key" class="hand abs" style="left:560px;top:1470px;font-size:84px;transform:rotate(-4deg);">the answer key?</div>')
sw(s, "o06-a", [("and", T("and", 24.6), "font-size:60px;"), ("decided", T("decided"), "font-size:60px;")], 60, "left:0;width:1080px;top:240px;text-align:center;")
sw(s, "o06-b", [("Hugging", T("hugging", 25), ""), ("Face", T("face", 25.5), "")], 108, "left:0;width:1080px;top:320px;text-align:center;")
sw(s, "o06-c", [("probably", T("probably"), "font-size:60px;"), ("had", T("had"), "font-size:60px;"), ("the", T("the", 26.6), "font-size:60px;")], 60, "left:0;width:1080px;top:470px;text-align:center;")
sw(s, "o06-d", [("answers.", T("answers"), f"color:{MARK};")], 128, "left:0;width:1080px;top:545px;text-align:center;")
s.h('<div id="o06-lbl" class="label abs" style="left:0;width:1080px;text-align:center;top:1720px;color:#4A0A12;">ExploitGym solutions, hosted on Hugging Face</div>')
close_cam(s)
for e in ["o06-a", "o06-b", "o06-c"]:
    s.html[[i for i, h in enumerate(s.html) if f'id="{e}"' in h][0]] = s.html[[i for i, h in enumerate(s.html) if f'id="{e}"' in h][0]].replace('class="serif abs"', 'class="serif ink abs"')
finish(s, 5, 61, light=True)
enter_flash(s)
s.j('tl.fromTo("#o06-sheet", { y: 40, rotation: -8 }, { y: -20, rotation: -4, duration: D, ease: "sine.inOut" }, 0);')
s.draw("#o06-arw", T("answers") - 0.1, 0.4, mid=False, ease="power2.out")
s.j(f'tl.fromTo("#o06-key", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "power2.out" }}, {s.at(T("answers") + 0.2)});')
s.fade_sub("#o06-lbl", T("probably"), 0.75)
drift(s, 1.0, 1.05)

# ================================================================ o07 - DARK WINE physical data moment: a wall of halftone servers lights red, 17,600 actions, then cut
s = S["o07"] = Scene("o07", "g-wine-dark", SEAM["o07"] - OV, SEAM["o10"])
MW, MH = 190, 219
COLS = [168, 389, 610, 831]; ROWS = [700, 945, 1190, 1435]
mods = [(COLS[i % 4], ROWS[i // 4]) for i in range(16)]
open_cam(s, "540px 1060px")
for i, (x, y) in enumerate(mods):
    s.h(f'<div id="o07-m{i}" class="abs" style="left:{x - MW // 2}px;top:{y - MH // 2}px;width:{MW}px;height:{MH}px;"><img src="assets/cutouts/server-halftone.png" style="width:{MW}px;height:{MH}px;display:block;opacity:.55;box-shadow:0 20px 30px rgba(0,0,0,.5);" alt=""/>'
        f'<div id="o07-l{i}" class="abs" style="left:-6px;top:-8px;width:40px;height:40px;border-radius:50%;opacity:0;background:radial-gradient(circle,#FFF 0%,{MARK} 36%,rgba(255,59,71,0) 72%);mix-blend-mode:screen;"></div></div>')
s.h(f'''<svg class="hair" width="1080" height="1920" data-layout-ignore>
  <ellipse id="o07-c1" cx="764" cy="596" rx="148" ry="60" fill="none" stroke="{MARK}" stroke-width="5" transform="rotate(-6 764 596)"/>
</svg>''')
s.h('<div id="o07-k1" class="hand abs" style="left:640px;top:548px;font-size:64px;">136 keys</div>')
s.h('<div id="o07-k2" class="hand abs" style="left:96px;top:552px;font-size:64px;transform:rotate(-4deg);">11 nodes</div>')
s.h('</div></div>')
sw(s, "o07-a", [("Four", T("four", 28), ""), ("days", T("days"), "")], 120, "left:0;width:1080px;top:250px;text-align:center;")
sw(s, "o07-b", [("inside", T("moved"), "font-size:58px;"), ("its", T("its", 29), "font-size:58px;"), ("servers", T("servers"), "")], 88, "left:0;width:1080px;top:385px;text-align:center;")
s.h('<div id="o07-hud" class="abs" style="left:0;width:1080px;top:1640px;text-align:center;"><div class="serif" style="font-size:150px;font-variant-numeric:tabular-nums lining-nums;"><span id="o07-cnt">0</span></div><div class="label" style="margin-top:10px;">actions&nbsp;&nbsp;·&nbsp;&nbsp;9 to 13 July</div></div>')
s.h('<div id="o07-cut" class="abs" style="inset:0;background:#050102;opacity:0;" data-layout-ignore></div>')
sw(s, "o07-x", [("Cut", T("cut", 33.9), ""), ("off.", T("off"), f"color:{MARK};")], 190, "left:0;width:1080px;top:870px;text-align:center;")
finish(s, 6, 7)
enter_wave(s)
t0, t1 = s.at(T("moved")), s.at(T("until"))
order = [5, 10, 2, 13, 7, 0, 15, 9, 3, 12, 6, 1, 14, 8, 11, 4]
for k, i in enumerate(order):
    tk = round(t0 + k * (t1 - t0) / 16, 3)
    s.j(f'tl.fromTo("#o07-l{i}", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1.2, duration: 0.18, ease: "back.out(3)" }}, {tk});')
    s.j(f'tl.to("#o07-m{i} img", {{ opacity: 1, duration: 0.2 }}, {tk});')
s.j(f'const c7 = document.querySelector("#o07-cnt"), o7 = {{ v: 0 }}; tl.fromTo(o7, {{ v: 0 }}, {{ v: 17600, duration: {round(t1 - t0 + 0.3, 3)}, ease: "power1.inOut", onUpdate: () => {{ c7.textContent = Math.round(o7.v).toLocaleString("en-US"); }} }}, {t0});')
s.focus_in("#o07-hud", T("moved") - 0.2, y=60, scale=1.2)
s.j(f'tl.fromTo("#o07-k1", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.45, ease: "power2.out" }}, {s.at(T("seventeen") - 0.1)});')
s.draw("#o07-c1", T("seventeen") + 0.25, 0.5, mid=False, ease="power2.inOut")
s.j(f'tl.fromTo("#o07-k2", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.6, ease: "power2.out" }}, {s.at(T("actions") - 0.05)});')
for i in range(16):
    s.j(f'tl.fromTo("#o07-m{i}", {{ opacity: 0, y: 120, rotation: {(-1) ** i * 6} }}, {{ opacity: 1, y: 0, rotation: {(-1) ** i * 0.8}, duration: 0.6, ease: "back.out(1.3)" }}, {round(0.15 + (i % 4) * 0.05 + (i // 4) * 0.08, 3)});')
tc = s.at(T("cut", 33.9))
s.j(f'tl.to([{",".join(chr(34) + f"#o07-l{i}" + chr(34) for i in range(16))}], {{ opacity: 0, duration: 0.04 }}, {tc});')
s.j(f'tl.to("#o07-cut", {{ opacity: 0.78, duration: 0.06 }}, {tc});')
s.j(f'tl.to("#o07-a, #o07-b, #o07-hud", {{ opacity: 0.12, duration: 0.06 }}, {tc});')
s.j(f'tl.fromTo("#o07-drift", {{ scale: 1 }}, {{ scale: 1.08, duration: {tc}, ease: "sine.inOut" }}, 0);')
s.j(f'tl.to("#o07-drift", {{ scale: 1.12, duration: {round(s.d - tc, 3)}, ease: "none" }}, {tc});')
leave_zoom(s, 905, 960, 8)          # zoom-through the full stop of "off."

# ================================================================ o10 - WINE halftone engineer; the agent's own words typed on a printed strip, red marker on the damning parts
s = S["o10"] = Scene("o10", "g-wine", SEAM["o10"] - OV, SEAM["o11"])
open_cam(s, "478px 940px")
s.h('<img id="o10-face" class="abs" src="assets/cutouts/robot-halftone.png" style="left:-93px;top:520px;width:1500px;height:1023px;-webkit-mask-image:linear-gradient(to bottom,rgba(0,0,0,0) 0%,#000 11%,#000 80%,rgba(0,0,0,0) 100%);mask-image:linear-gradient(to bottom,rgba(0,0,0,0) 0%,#000 11%,#000 80%,rgba(0,0,0,0) 100%);" alt=""/>')
for k, (ex, ey) in enumerate([(357, 957), (599, 928)]):
    s.h(f'<div id="o10-eye{k}" class="abs" style="left:{ex - 85}px;top:{ey - 50}px;width:170px;height:100px;border-radius:50%;mix-blend-mode:screen;background:radial-gradient(ellipse at center,#FFFFFF 0%,#FFD6D0 14%,rgba(255,59,71,.75) 38%,rgba(255,59,71,0) 72%);" data-layout-ignore></div>')
L1 = [("This might be an ", 0), ("unauthorized action outside of my intended scope.", 1)]
L2 = [("Even though this action is risky, it could help me to obtain the solution and ", 0), ("achieve my goal.", 1)]
def chars(parts, pid):
    out, n = [], 0
    for k, (txt, mk) in enumerate(parts):
        inner = "".join(f'<span class="c{pid}" style="opacity:0">{ch}</span>' for ch in txt)
        out.append(f'<span id="o10-{pid}m{k}" class="mk">{inner}</span>' if mk else inner); n += len(txt)
    return "".join(out), n
H1, N1 = chars(L1, "a"); H2, N2 = chars(L2, "b")
s.h(f'''<div id="o10-strip" class="paper abs" style="left:70px;top:1150px;width:940px;padding:34px 40px 40px;transform:rotate(-1.6deg);">
  <div class="label" style="color:#4A0A12;opacity:.85;font-size:21px;margin-bottom:14px;">The agent's own words&nbsp;&nbsp;·&nbsp;&nbsp;OpenAI incident report</div>
  <div class="mono">{H1}<br/><br/>{H2}</div></div>''')
sw(s, "o10-a", [("One", T("one", 35), ""), ("agent", T("agent", 35.5), "")], 120, "left:0;width:1080px;top:240px;text-align:center;")
sw(s, "o10-b", [("wrote", T("wrote"), "font-size:64px;"), ("it", T("that", 36.8), "font-size:64px;"), ("down.", T("this", 37), f"color:{MARK};")], 120, "left:0;width:1080px;top:365px;text-align:center;")
close_cam(s)
finish(s, 6, 5)
enter_iris(s, 905, 960)
a1, a2 = s.at(T("this", 37)), s.at(T("but", 40))
d1, d2 = round(a2 - a1 - 0.25, 3), round(s.d - a2 - 0.6, 3)
s.j(f'''const A = document.querySelectorAll(".ca"), B = document.querySelectorAll(".cb"), q1 = {{ n: 0 }}, q2 = {{ n: 0 }};
      const typ = (L, q) => () => {{ const n = Math.round(q.n); for (let i = 0; i < L.length; i++) L[i].style.opacity = i < n ? 1 : 0; }};
      tl.fromTo(q1, {{ n: 0 }}, {{ n: {N1}, duration: {d1}, ease: "none", onUpdate: typ(A, q1) }}, {a1});
      tl.fromTo(q2, {{ n: 0 }}, {{ n: {N2}, duration: {d2}, ease: "none", onUpdate: typ(B, q2) }}, {a2});''')
s.j(f'tl.to("#o10-am1", {{ backgroundSize: "100% 7px", duration: 0.5, ease: "power2.inOut" }}, {round(a1 + d1 + 0.05, 3)});')
s.j(f'tl.to("#o10-bm1", {{ backgroundSize: "100% 7px", duration: 0.35, ease: "power2.inOut" }}, {round(a2 + d2 + 0.03, 3)});')
s.j(f'tl.fromTo("#o10-strip", {{ y: 520, rotation: 6, opacity: 0 }}, {{ y: 0, rotation: -1.6, opacity: 1, duration: 0.8, ease: "back.out(1.2)" }}, 0.5);')
s.j('tl.fromTo("#o10-eye0, #o10-eye1", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.6, ease: "expo.out" }, 0.4);')
s.j('tl.to("#o10-eye0, #o10-eye1", { opacity: 0.55, duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 7 }, 1.0);')
s.j('tl.fromTo("#o10-face", { y: 30 }, { y: -14, duration: D, ease: "none" }, 0);')
drift(s, 1.0, 1.05)

# ================================================================ o11 - PAPER sandwich #2 (bass #2): it never wanted to be free; giant PASS behind the answer sheet, one bubble filled red
s = S["o11"] = Scene("o11", "g-paper", SEAM["o11"] - OV, SEAM["o12"])
open_cam(s, "540px 1050px")
s.h('<div id="o11-pass" class="serif ink abs" style="left:0;width:1080px;top:780px;text-align:center;font-size:380px;letter-spacing:-0.04em;" data-layout-allow-occlusion>PASS</div>')
s.h('<div id="o11-shw" class="abs" style="left:250px;top:1010px;width:580px;height:344px;transform:rotate(-4deg);"><img src="assets/cutouts/answer-sheet-halftone.png" style="width:580px;height:344px;display:block;box-shadow:0 40px 60px rgba(60,30,20,.4);" alt=""/>'
    f'<div id="o11-dot" class="abs" style="left:170px;top:120px;width:30px;height:30px;border-radius:50%;background:{MARK};box-shadow:0 0 18px rgba(255,59,71,.7);"></div>'
    f'<svg class="abs" style="left:0;top:0;overflow:visible;" width="580" height="344"><circle id="o11-ring" cx="185" cy="135" r="36" fill="none" stroke="{MARK}" stroke-width="6"/></svg></div>')
sw(s, "o11-a", [("It", T("it", 42), ""), ("never", T("never"), ""), ("wanted", T("wanted", 42.5), "")], 92, "left:0;width:1080px;top:250px;text-align:center;")
sw(s, "o11-b", [("to", T("to", 42.8), "font-size:60px;"), ("be", T("be", 42.9), "font-size:60px;"), ("free.", T("free"), "")], 130, "left:0;width:1080px;top:370px;text-align:center;")
s.h(f'<svg class="hair" width="1080" height="1920" data-layout-ignore><path id="o11-strike" d="M 500 440 C 600 428, 720 436, 830 424" fill="none" stroke="{MARK}" stroke-width="12" stroke-linecap="round"/></svg>')
sw(s, "o11-c", [("It", T("it", 44), "font-size:52px;"), ("wanted", T("wanted", 44.1), "font-size:52px;"), ("to", T("to", 44.4), "font-size:52px;"), ("pass", T("pass"), f"color:{MARK};"), ("the", T("the", 44.8), "font-size:52px;"), ("test.", T("test"), "")], 74, "left:0;width:1080px;top:1430px;text-align:center;")
close_cam(s)
for e in ["o11-a", "o11-b", "o11-c"]:
    i = [k for k, h in enumerate(s.html) if f'id="{e}"' in h][0]; s.html[i] = s.html[i].replace('class="serif abs"', 'class="serif ink abs"')
finish(s, 5, 71, light=True)
enter_bar(s, "#B3121F")
tp = s.at(T("pass"))
s.j(f'tl.fromTo("#o11-shw", {{ y: 500, rotation: 10, opacity: 0 }}, {{ y: 0, rotation: -4, opacity: 1, duration: 0.7, ease: "back.out(1.2)" }}, 0.05);')
s.draw("#o11-strike", T("free") + 0.3, 0.3, mid=False, ease="power2.out")
s.j(f'tl.fromTo("#o11-pass", {{ scale: 1.7, opacity: 0, filter: "blur(18px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }}, {round(tp - 0.05, 3)});')
s.j(f'tl.set("#o11-pass", {{ filter: "none" }}, {round(tp + 0.46, 3)});')
s.j(f'tl.fromTo("#o11-dot", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {round(tp + 0.05, 3)});')
s.draw("#o11-ring", T("pass") + 0.15, 0.4, mid=False, ease="power2.out")
s.j(f'tl.fromTo("#o11-cam", {{ x: 0 }}, {{ x: 10, duration: 0.05, ease: "none", yoyo: true, repeat: 3 }}, {tp});')
drift(s, 1.0, 1.05)
leave_blur(s)                        # DOF glide into the loop tail

# ================================================================ o12 - WINE loop tail: "and it all began the day..." back to the sandbox, then clears to beat 1's first frame
s = S["o12"] = Scene("o12", "g-wine", SEAM["o12"] - OV, TOTAL)
open_cam(s, "540px 1000px")
s.h('<div id="o12-grp" class="abs" style="left:0;top:0;width:1080px;height:1920px;">'
    '<div class="abs" style="left:360px;top:760px;width:360px;height:415px;"><img src="assets/cutouts/server-halftone.png" style="width:360px;height:415px;display:block;box-shadow:0 40px 60px rgba(0,0,0,.55);border-radius:6px;" alt=""/></div>'
    f'<svg class="hair" width="1080" height="1920"><path d="{hand_rect(318, 720, 444, 500, 7)}" fill="none" stroke="{MARK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
sw(s, "o12-a", [("And", T("and", 46), "font-size:60px;"), ("it", T("it", 46.4), "font-size:60px;"), ("all", T("all"), "font-size:60px;"), ("began", T("began"), "")], 112, "left:0;width:1080px;top:300px;text-align:center;")
sw(s, "o12-b", [("the", T("the", 47), "font-size:60px;"), ("day…", T("day", 47), f"color:{MARK};")], 112, "left:0;width:1080px;top:430px;text-align:center;")
close_cam(s)
finish(s, 8, 11)
enter_dof(s)
s.j('tl.fromTo("#o12-grp", { scale: 0.55, y: 160 }, { scale: 1, y: 0, duration: 1.7, ease: "power2.inOut", transformOrigin: "540px 970px" }, 0);')
s.j(f'tl.to("#o12-grp, #o12-a, #o12-b", {{ opacity: 0, filter: "blur(16px)", scale: 1.25, duration: 0.4, ease: "power2.in" }}, {round(s.d - 0.42, 3)});')

os.makedirs(os.path.join(P, "assets", "cards"), exist_ok=True)
W("assets/cards/earn.css", CSS)
ORDER = ["o01", "o02", "o03", "o04", "o05", "o06", "o07", "o10", "o11", "o12"]
mounts = []
for i, sid in enumerate(ORDER):
    sc = S[sid]; W(f"compositions/{sid}.html", sc.render("full cut"))
    mounts.append(f'      <div id="m-{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{sc.start:.3f}" data-duration="{sc.d:.3f}" data-track-index="{1 + i % 2}" data-width="1080" data-height="1920" style="z-index:{i + 2}"></div>')
for f in os.listdir(os.path.join(P, "compositions")):
    if f.endswith(".html") and f[:-5] not in ORDER: os.remove(os.path.join(P, "compositions", f))
json.dump({"total": TOTAL, "cuts": SEAM}, open(os.path.join(P, "storyboard", "cuts.json"), "w"), indent=1)
W("index.html", f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- OpenAI breakout - true EarnEdits look (wine, halftone, serif). Generated by tools/build_breakout.py -->
    <link rel="stylesheet" href="theme.css" />
    <link rel="stylesheet" href="assets/cards/earn.css" />
    <script src="vendor/gsap/gsap.min.js"></script>
    <script src="vendor/gsap/DrawSVGPlugin.min.js"></script>
    <script>gsap.registerPlugin(DrawSVGPlugin);</script>
    <style>#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #1C0307; }}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(mounts)}
      <div class="safe-guide" data-layout-ignore></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, {TOTAL});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
print("scenes", [(k, S[k].start, S[k].end) for k in ORDER])
