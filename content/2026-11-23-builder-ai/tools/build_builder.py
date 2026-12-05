# Builder.ai - EarnEdits studio noir, violet palette. VO-locked to vo/words.json (Jonathan).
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

VIOLET, VIOLET_L, LOSS = "#8B5CF6", "#B9A0FF", "#FF4A3D"
CSS = r"""/* Builder.ai - EarnEdits studio noir, violet palette. Rules: backend/workflows/noir-story-rules.md */
@font-face { font-family: "inter-variable"; font-weight: 100 900; font-style: normal; font-display: block;
  src: url(../../fonts/inter-variable-latin.woff2) format("woff2"); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
@font-face { font-family: "inter-variable"; font-weight: 100 900; font-style: normal; font-display: block;
  src: url(../../fonts/inter-variable-latin-ext.woff2) format("woff2"); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2248, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: "anton"; font-weight: 400; font-style: normal; font-display: block;
  src: url(../../fonts/anton-latin.woff2) format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+2212; }
.e-stage { position: absolute; inset: 0; width: 1080px; height: 1920px; overflow: hidden; }
.g-obsidian { background: radial-gradient(70% 45% at 50% 55%, #0C0A14 0%, #050507 70%); }
.g-violet { background: radial-gradient(120% 90% at 50% 45%, #3A1488 0%, #160636 55%, #05020C 100%); }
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
.wipebar { position: absolute; background: #8B5CF6; box-shadow: 0 0 40px rgba(139,92,246,.6); z-index: 50; }
.vdot { width: 12px; height: 12px; border-radius: 50%; background: #8B5CF6; box-shadow: 0 0 14px #8B5CF6; }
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
        head = (f'<template>\n  <!-- Builder.ai (EarnEdits, violet) - {self.sid} - {note} - global {self.start:.2f}-{self.end:.2f}s - generated by tools/build_builder.py -->\n'
                f'  <div class="e-stage {self.ground}" id="{self.sid}-stage" data-composition-id="{self.sid}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>\n')
        js = "\n      ".join(self.js)
        return (head + "\n".join(self.html) + f'\n  </div>\n  <script>\n    (function () {{\n      const D = {self.d};\n      const tl = gsap.timeline({{ paused: true }});\n      {js}\n'
                f'      tl.set({{}}, {{}}, D);\n      window.__timelines["{self.sid}"] = tl;\n    }})();\n  </script>\n</template>\n')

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

S = {}
# ================================================================ b01 - VIOLET hook sandwich: "700" behind the hooded developer
s = S["b01"] = Scene("b01", "g-violet", 0.0, 3.05)
open_cam(s, "470px 1000px")
rails(s, extra=f'''
  <line id="b01-d1" x1="64" y1="1720" x2="1016" y2="520" stroke="rgba(255,255,255,.07)" stroke-width="1"/>
  <circle id="b01-c1" cx="470" cy="1010" r="210" fill="none" stroke="rgba(185,160,255,.32)" stroke-width="1"/>
  <circle id="b01-c2" cx="470" cy="1010" r="320" fill="none" stroke="rgba(185,160,255,.18)" stroke-width="1"/>
  <circle id="b01-c3" cx="470" cy="1010" r="440" fill="none" stroke="rgba(185,160,255,.09)" stroke-width="1"/>
  <line id="b01-t1" x1="470" y1="560" x2="470" y2="600" stroke="rgba(255,255,255,.45)" stroke-width="1"/>
  <line id="b01-t2" x1="890" y1="1010" x2="930" y2="1010" stroke="rgba(255,255,255,.45)" stroke-width="1"/>''')
s.h('<div id="b01-num" class="giant abs" style="left:0;width:1080px;top:480px;text-align:center;font-size:450px;color:#F4F1EC;" data-layout-allow-occlusion>700</div>')
s.h('<div class="abs" style="left:60px;top:1700px;width:960px;height:180px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.6),rgba(0,0,0,0));filter:blur(18px);" data-layout-ignore></div>')
s.h('<img id="b01-dev" class="abs" src="assets/cutouts/dev-hooded.png" style="left:-40px;top:560px;width:1250px;height:1549px;-webkit-mask-image:linear-gradient(to bottom,#000 0%,#000 60%,rgba(0,0,0,0) 80%);mask-image:linear-gradient(to bottom,#000 0%,#000 60%,rgba(0,0,0,0) 80%);filter:drop-shadow(-20px 40px 50px rgba(0,0,0,.7));" alt=""/>')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("b01-copy", [("Seven", T("seven"), ""), ("hundred", T("hundred"), ""), ("engineers", T("engineers"), ""), ("\n", None, ""),
                     ("pretending", T("pretending"), ""), ("to", T("to"), ""), ("be", T("be"), ""), ("AI.", T("ai"), f"color:{VIOLET_L};")], style="font-size:70px;")
s.h('</div>')
s.h(f'''<div id="b01-chip" class="glass abs" style="left:80px;top:1380px;padding:20px 28px;display:flex;align-items:center;gap:16px;">
  <div class="vdot"></div><div><div class="lbl" style="color:#F2F1ED;">The viral story</div><div class="sub" style="font-size:26px;margin-top:2px;">Builder.ai&nbsp;·&nbsp;2025</div></div></div>''')
close_cam(s)
s.draw("#b01-d1", 0.3, 1.3, mid=False, ease="power2.inOut")
s.j('tl.fromTo(["#b01-c1","#b01-c2","#b01-c3"], { drawSVG: "0%", rotation: -90, transformOrigin: "50% 50%" }, { drawSVG: "100%", rotation: 0, duration: 1.4, ease: "power3.inOut", stagger: 0.12 }, 0.2);')
s.j('tl.fromTo(["#b01-t1","#b01-t2"], { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.1);')
s.j('tl.fromTo("#b01-num", { scale: 1.2, filter: "blur(10px)", y: 30 }, { scale: 1, filter: "blur(0px)", y: 0, duration: 1.1, ease: "expo.out" }, 0);')
s.j('tl.set("#b01-num", { filter: "none" }, 1.12);')
s.j('tl.fromTo("#b01-num", { x: 14 }, { x: -14, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo("#b01-dev", { x: 30, y: 40 }, { x: -20, y: 0, duration: D, ease: "power1.out" }, 0);')
s.focus_in("#b01-chip", 1.6)
drift(s)

# ================================================================ b06 - OBSIDIAN violet halftone engineer, screen-lit eyes
s = S["b06"] = Scene("b06", "g-obsidian", 20.95, round(T("so", 28) - 0.02, 2))
EY = [(438, 1051), (692, 1015)]
open_cam(s, "560px 1040px")
rails(s, extra='''
  <line id="b06-h1" x1="64" y1="1034" x2="1016" y2="1034" stroke="rgba(255,255,255,.10)" stroke-width="1"/>''')
s.h('<div class="abs" style="left:100px;top:1780px;width:880px;height:140px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.85),rgba(0,0,0,0));filter:blur(16px);" data-layout-ignore></div>')
s.h('<img id="b06-face" class="abs" src="assets/cutouts/engineer-halftone.png" style="left:-260px;top:560px;width:1500px;height:1391px;image-rendering:pixelated;" alt=""/>')
for i, (x, y) in enumerate(EY):
    s.h(f'<div id="b06-eye{i}" class="abs" style="left:{x-75}px;top:{y-55}px;width:150px;height:110px;border-radius:50%;mix-blend-mode:screen;background:radial-gradient(ellipse at center,#FFFFFF 0%,#FFFFFF 12%,rgba(232,224,255,.9) 24%,rgba(139,92,246,.45) 48%,rgba(139,92,246,0) 72%);" data-layout-ignore></div>')
s.h('''<div id="b06-c1" class="glass ink abs" style="left:560px;top:600px;padding:22px 28px;">
  <div class="sub" style="font-size:24px;opacity:.6;">AI team</div><div class="copy" style="font-size:72px;line-height:1;margin-top:4px;">≈ 30</div><div class="sub" style="font-size:24px;margin-top:4px;">engineers on Natasha</div></div>''')
s.h('''<div id="b06-c2" class="glass ink abs" style="left:64px;top:1390px;padding:22px 28px;">
  <div class="sub" style="font-size:24px;opacity:.6;">Outsourced developers</div><div class="copy" style="font-size:72px;line-height:1;margin-top:4px;">500–1,000</div><div class="sub" style="font-size:24px;margin-top:4px;">external network</div></div>''')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b06-copy", [("A", T("a", 22.5), ""), ("real", T("real"), ""), ("AI", T("ai", 23), f"color:{VIOLET_L};"), ("team.", T("team"), "")])
s.h('<div id="b06-sub" class="sub" style="margin-top:20px;">Former engineers&nbsp;·&nbsp;The Pragmatic Engineer, June 2025</div></div>')
close_cam(s)
s.j('tl.fromTo("#b06-face", { y: 24 }, { y: -12, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo(["#b06-eye0","#b06-eye1"], { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.6, ease: "expo.out" }, 0.15);')
s.j(f'tl.to(["#b06-eye0","#b06-eye1"], {{ opacity: 0.65, duration: 0.07, yoyo: true, repeat: 3 }}, {s.at(T("thirty"))});')
s.draw("#b06-h1", s.start + 0.2, 1.0)
s.fade_sub("#b06-sub", T("former") + 0.3)
s.focus_in("#b06-c1", T("thirty") - 0.15)
s.focus_in("#b06-c2", T("outsourced") - 0.15)
s.j('tl.fromTo("#b06-c1", { x: 30 }, { x: -40, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo("#b06-c2", { x: -20 }, { x: 40, duration: D, ease: "none" }, 0);')
drift(s, 1.0, 1.05)

# ================================================================ b07 - GRAPH physical data moment: 22 real $100 bills (1 = $10M) drop in, 17 fall away
s = S["b07"] = Scene("b07", "g-graph", round(T("so", 28) - 0.02, 2), round(T("fifty") + 1.0, 2))
BWD, BHT = 222, 94
COLX = [190, 420, 650, 880]; ROWY = [630, 745, 860, 975, 1090, 1205]
slots = [(COLX[i % 4], ROWY[i // 4]) for i in range(22)]
slots[20] = (420, 1205); slots[21] = (650, 1205)   # last row centred
KEEP = {0, 1, 2, 3, 5}
rot = lambda i: ((i * 37) % 9) - 4
s.h('<div id="b07-cam" class="cam" style="transform-origin:540px 920px;">')
s.h('<svg class="hair" width="1080" height="1920" data-layout-ignore><line id="b07-r1" x1="64" y1="200" x2="64" y2="1720" stroke="rgba(17,17,19,.30)" stroke-width="1"/><line id="b07-r2" x1="1016" y1="200" x2="1016" y2="1720" stroke="rgba(17,17,19,.30)" stroke-width="1"/></svg>')
for i, (x, y) in enumerate(slots):
    if i not in KEEP:
        s.h(f'<div id="b07-g{i}" class="abs" style="left:{x - BWD // 2}px;top:{y - BHT // 2}px;width:{BWD}px;height:{BHT}px;border:1.5px dashed {LOSS};border-radius:6px;background:rgba(255,74,61,.06);opacity:0;transform:rotate({rot(i)}deg);" data-layout-ignore></div>')
for i, (x, y) in enumerate(slots):
    s.h(f'<img id="b07-b{i}" class="abs" src="assets/cutouts/usd-100-bill.png" style="left:{x - BWD // 2}px;top:{y - BHT // 2}px;width:{BWD}px;height:{BHT}px;border-radius:3px;box-shadow:0 14px 22px rgba(20,20,30,.28),0 2px 4px rgba(20,20,30,.25);transform:rotate({rot(i)}deg);" alt=""/>')
s.h(f'<div id="b07-ok" class="glass light abs" style="left:150px;top:700px;width:780px;padding:40px 46px;"><div class="sub dark" style="font-size:26px;">The AI</div><div class="copy dark" style="font-size:120px;line-height:1;margin-top:6px;">Real <span style="color:{VIOLET};">✓</span></div><div class="sub dark" style="font-size:26px;margin-top:14px;">A working code generator built on large language models&nbsp;·&nbsp;former engineers</div></div>')
s.h('<div id="b07-key" class="glass light abs" style="left:64px;top:470px;padding:12px 20px;"><div class="lbl" style="color:#111113;font-size:26px;">1 bill = $10M</div></div>')
s.h(f'<div id="b07-loss" class="glass light abs" style="left:700px;top:1300px;padding:14px 20px;"><div class="lbl" style="color:{LOSS};font-size:34px;">−$170M</div><div class="sub dark" style="font-size:24px;">that wasn’t there</div></div>')
s.h('</div>')
s.h('<div id="b07-hud" class="glass light abs" style="left:64px;top:1300px;width:600px;padding:24px 30px;"><div class="copy dark" style="font-size:84px;line-height:1;font-variant-numeric:tabular-nums;"><span id="b07-cnt">$0</span></div><div class="sub dark" style="margin-top:10px;font-size:26px;">2024 sales&nbsp;·&nbsp;Bloomberg, 22 May 2025</div></div>')
s.h('<div id="b07-top" class="glass light abs" style="left:64px;top:230px;width:952px;height:200px;" data-layout-allow-overflow>')
s.h('<div class="abs" style="left:34px;top:30px;">')
s.words("b07-q1", [("So", T("so", 28), ""), ("the", T("the", 29), ""), ("AI", T("ai", 29), ""), ("\n", None, ""), ("wasn’t", T("wasn"), ""), ("the", T("the", 30), ""), ("lie.", T("lie"), f"color:{VIOLET};")], dark=True, style="font-size:64px;")
s.h('</div><div class="abs" style="left:34px;top:30px;">')
s.words("b07-q2", [("Lenders", T("lenders"), ""), ("were", T("were"), ""), ("told", T("told"), ""), ("\n", None, ""), ("$220M", T("two", 33.5), ""), ("in", T("in", 35.5), ""), ("sales…", T("sales"), "")], dark=True, style="font-size:64px;")
s.h('</div><div class="abs" style="left:34px;top:30px;">')
s.words("b07-q3", [("…the", T("the", 37), ""), ("real", T("real", 37), ""), ("number", T("number"), ""), ("\n", None, ""), ("was", T("was", 37.9), ""), ("closer", T("closer"), ""), ("to", T("to", 38.5), ""), ("fifty.", T("fifty"), f"color:{LOSS};")], dark=True, style="font-size:64px;")
s.h('</div></div>')
L = lambda g: s.at(g)
for sel, tout in [("#b07-q1", L(T("lenders")) - 0.35), ("#b07-q2", L(T("and", 36.9)) - 0.1)]:
    s.j(f'tl.to("{sel}", {{ opacity: 0, y: -18, filter: "blur(6px)", duration: 0.3, ease: "power2.in" }}, {round(tout, 3)});')
pB, pS, pC, pD = L(T("lenders")) - 0.15, L(T("sales")) + 0.15, L(T("closer")) - 0.35, L(T("fifty"))
step = (pS - pB) / 22
for i in range(22):
    t0 = round(pB + i * step, 3)
    s.j(f'tl.fromTo("#b07-b{i}", {{ y: {-(slots[i][1] + 300)}, rotation: {rot(i) + (18 if i % 2 else -18)}, opacity: 0 }}, {{ y: 0, rotation: {rot(i)}, opacity: 1, duration: 0.55, ease: "back.out(1.3)" }}, {t0});')
fallers = [i for i in range(22) if i not in KEEP]
for k, i in enumerate(sorted(fallers, key=lambda i: -slots[i][1])):
    t0 = round(pC + 0.1 + k * 0.035, 3)
    s.j(f'tl.to("#b07-b{i}", {{ y: 1300, x: {((i * 53) % 160) - 80}, rotation: {((i * 71) % 90) - 45}, duration: 0.95, ease: "power2.in" }}, {t0});')
    s.j(f'tl.fromTo("#b07-g{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {round(t0 + 0.25, 3)});')
s.j(f'const cnt = document.querySelector("#b07-cnt"), o = {{ v: 0 }}; tl.fromTo(o, {{ v: 0 }}, {{ v: 220000000, duration: {round(pS - pB, 3)}, ease: "none", onUpdate: () => {{ cnt.textContent = "$" + Math.round(o.v).toLocaleString("en-US"); }} }}, {pB});')
s.j(f'tl.to(o, {{ v: 50000000, duration: {round(pD - pC + 0.3, 3)}, ease: "power2.in", onUpdate: () => {{ cnt.textContent = "$" + Math.round(o.v).toLocaleString("en-US"); }} }}, {round(pC + 0.25, 3)});')
s.j(f'tl.to("#b07-cnt", {{ color: "{LOSS}", duration: 0.3 }}, {round(pC + 0.25, 3)});')
s.j(f'tl.fromTo("#b07-hud", {{ opacity: 0, y: 40, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.7, ease: "power4.out" }}, {round(pB - 0.3, 3)});')
s.j(f'tl.set("#b07-hud", {{ filter: "none" }}, {round(pB + 0.42, 3)});')
s.j(f'tl.fromTo("#b07-ok", {{ opacity: 0, y: 50, scale: 0.9, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.7, ease: "power4.out" }}, {L(T("ai", 29)) - 0.1});')
s.j(f'tl.set("#b07-ok", {{ filter: "none" }}, {round(L(T("ai", 29)) + 0.62, 3)});')
s.j(f'tl.fromTo("#b07-ok", {{ rotation: -1.5, x: -20 }}, {{ rotation: 1.5, x: 20, duration: {round(pB - L(T("ai", 29)), 3)}, ease: "sine.inOut" }}, {L(T("ai", 29))});')
s.j(f'tl.to("#b07-ok", {{ opacity: 0, y: -60, scale: 1.15, filter: "blur(12px)", duration: 0.5, ease: "power2.in" }}, {round(pB - 0.45, 3)});')
s.j(f'tl.fromTo("#b07-key", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power4.out" }}, {round(pB, 3)});')
s.j(f'tl.fromTo("#b07-loss", {{ opacity: 0, y: 30, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(1.6)" }}, {round(pD + 0.1, 3)});')
s.j('tl.fromTo("#b07-top", { opacity: 0, y: -20, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "power4.out" }, 0);')
s.j('tl.set("#b07-top", { filter: "none" }, 0.52);')
s.draw("#b07-r1, #b07-r2", s.start + 0.05, 1.0)
# one continuous camera move: slow push while the money arrives, ease back as it falls away
s.j(f'tl.fromTo("#b07-cam", {{ scale: 0.94 }}, {{ scale: 1.06, duration: {round(pC, 3)}, ease: "sine.inOut" }}, 0);')
s.j(f'tl.to("#b07-cam", {{ scale: 0.98, duration: {round(s.d - pC, 3)}, ease: "power2.inOut" }}, {round(pC, 3)});')
s.j('tl.fromTo("#b07-stage", { scale: 1.035 }, { scale: 1, duration: 0.35, ease: "power3.out" }, 0);')

# ================================================================ full reel: remaining shots, transitions, mounts
TOTAL = round(WORDS[-1]["e"] + 0.45, 2)
C1 = 3.05; C2 = round(T("microsoft") - 0.25, 2); C3 = round(T("and", 13.5) - 0.05, 2); C4 = round(T("its", 17) - 0.25, 2)
C5 = 21.07; C6 = S["b07"].start; C7 = S["b07"].end; C8 = round(T("and", 46) - 0.2, 2); C9 = round(T("and", 49) - 0.2, 2)
SHOTS = [  # id, ground, start, end, entry, exit
    ("b01", "g-violet", 0.0, C1, "loop-in", "zoom"),
    ("b02", "g-obsidian", C1 - 0.12, C2 + 0.3, "zoom-in", "drift"),
    ("b03", "g-graph", C2 - 0.3, C3, "wipeV", "zoom"),
    ("b04", "g-violet", C3 - 0.12, C4 + 0.4, "zoom-in", "dof"),
    ("b05", "g-obsidian", C4 - 0.4, C5, "dof-in", "zoom"),
    ("b06", "g-obsidian", C5 - 0.12, C6, "zoom-in", "none"),
    ("b07", "g-graph", C6, C7, "flip", "none"),
    ("b10", "g-obsidian", C7 - 0.3, C8 + 0.4, "wipeH", "dof"),
    ("b11", "g-obsidian", C8 - 0.4, C9 + 0.3, "dof-in", "drift"),
    ("b12", "g-violet", C9 - 0.3, TOTAL, "wipeV2", "loop-out"),
]
# re-time the three hero shots to their final mounts (their content was authored against absolute word times)
for sid, g, a, b, ein, eout in SHOTS:
    if sid in S:
        sc = S[sid]
        if abs(sc.start - a) > 1e-6:
            raise SystemExit(f"{sid} start mismatch {sc.start} vs {a}")
        sc.end = b; sc.d = round(b - a, 3)

def entry(s, kind):
    cam = f"#{s.sid}-cam"
    if kind == "loop-in":
        s.j('tl.fromTo("#b01-cam", { scale: 1.22 }, { scale: 1, duration: 1.3, ease: "expo.out" }, 0);')
        s.j('tl.fromTo("#b01-dev", { filter: "blur(10px) drop-shadow(-20px 40px 50px rgba(0,0,0,.7))" }, { filter: "blur(0px) drop-shadow(-20px 40px 50px rgba(0,0,0,.7))", duration: 0.9, ease: "power2.out" }, 0);')
    elif kind == "zoom-in":
        s.j(f'tl.fromTo("#{s.sid}-stage", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, ease: "power1.in" }}, 0);')
        s.j(f'tl.fromTo("{cam}", {{ scale: 2.2, filter: "blur(14px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.75, ease: "expo.out" }}, 0);')
        s.j(f'tl.set("{cam}", {{ filter: "none" }}, 0.77);')
    elif kind in ("wipeV", "wipeV2", "wipeH"):
        horiz = kind == "wipeH"; rev = kind == "wipeV2"
        if horiz:
            s.h(f'<div id="{s.sid}-bar" class="wipebar" style="left:0;top:0;width:1080px;height:150px;"></div>')
            s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "inset(0% 0% 100% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "power3.inOut" }}, 0);')
            s.j(f'tl.fromTo("#{s.sid}-bar", {{ y: -150 }}, {{ y: 1920, duration: 0.6, ease: "power3.inOut" }}, 0);')
        else:
            s.h(f'<div id="{s.sid}-bar" class="wipebar" style="left:0;top:0;width:150px;height:1920px;"></div>')
            if rev:
                s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "inset(0% 0% 0% 100%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "power3.inOut" }}, 0);')
                s.j(f'tl.fromTo("#{s.sid}-bar", {{ x: 1080 }}, {{ x: -150, duration: 0.6, ease: "power3.inOut" }}, 0);')
            else:
                s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "power3.inOut" }}, 0);')
                s.j(f'tl.fromTo("#{s.sid}-bar", {{ x: -150 }}, {{ x: 1080, duration: 0.6, ease: "power3.inOut" }}, 0);')
        s.j(f'tl.fromTo("{cam}", {{ x: {0 if horiz else (-120 if rev else 120)}, y: {90 if horiz else 0} }}, {{ x: 0, y: 0, duration: 0.9, ease: "power3.out" }}, 0);')
    elif kind == "dof-in":
        s.j(f'tl.fromTo("#{s.sid}-stage", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.in" }}, 0.32);')
        s.j(f'tl.fromTo("{cam}", {{ scale: 0.72, y: -60, filter: "blur(12px)" }}, {{ scale: 1, y: 0, filter: "blur(0px)", duration: 0.85, ease: "power4.out" }}, 0.32);')
        s.j(f'tl.set("{cam}", {{ filter: "none" }}, 1.18);')

def exit_(s, kind, focal=None):
    cam = f"#{s.sid}-cam"
    if kind == "zoom":
        fx, fy, sc = focal
        s.j(f'gsap.set("{cam}", {{ transformOrigin: "{fx}px {fy}px" }});')
        s.j(f'tl.to("{cam}", {{ scale: {sc}, filter: "blur(6px)", duration: 0.55, ease: "expo.in" }}, {round(s.d - 0.55, 3)});')
    elif kind == "dof":
        s.j(f'tl.to("{cam}", {{ scale: 1.9, y: 160, filter: "blur(16px)", opacity: 0, duration: 0.5, ease: "power2.in" }}, {round(s.d - 0.8, 3)});')
    elif kind == "drift":
        s.j(f'tl.to("{cam}", {{ x: -30, duration: 0.5, ease: "power2.in" }}, {round(s.d - 0.5, 3)});')

for sid, g, a, b, ein, eout in SHOTS:
    if sid not in S: S[sid] = Scene(sid, g, a, b)

# ---------------------------------------------------------------- b02 - OBSIDIAN: the viral headlines stack up, then "doesn't hold up"
s = S["b02"]; open_cam(s)
rails(s)
HEAD = [("Business Standard", "“Builder.ai faked AI with 700 engineers, now faces bankruptcy and probe”"),
        ("Mashable", "“Microsoft-backed AI startup chatbots revealed to be human employees”"),
        ("MSN", "“Builder.ai used 700 engineers in India for coding work it marketed as AI-powered”")]
for i, (src, hl) in enumerate(HEAD):
    s.h(f'''<div id="b02-c{i}" class="glass ink abs" style="left:{90 + i * 26}px;top:{690 + i * 250}px;width:860px;padding:28px 34px;">
  <div style="display:flex;align-items:center;gap:12px;"><div class="vdot"></div><div class="lbl" style="color:#F2F1ED;opacity:.8;">{src}</div><div class="sub" style="font-size:24px;margin-left:auto;">2025</div></div>
  <div class="lbl" style="color:#F2F1ED;font-size:36px;line-height:1.22;margin-top:12px;font-weight:600;">{hl}</div></div>''')
s.h(f'<svg class="hair" width="1080" height="1920" data-layout-ignore><line id="b02-x" x1="70" y1="1040" x2="1010" y2="900" stroke="{VIOLET}" stroke-width="5" stroke-linecap="round"/></svg>')
s.h(f'<div id="b02-stamp" class="glass abs" style="left:560px;top:1520px;padding:18px 26px;border-color:rgba(139,92,246,.6);"><div class="lbl" style="color:{VIOLET_L};font-size:34px;">Doesn’t hold up</div><div class="sub" style="font-size:24px;">former engineers · The Pragmatic Engineer</div></div>')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b02-copy", [("The", T("the", 3.3), ""), ("story", T("story"), ""), ("everyone", T("everyone"), ""), ("tells.", T("tells"), "")])
s.h('</div>')
close_cam(s)
for i in range(3):   # first card is already there when the zoom-through lands (no void frames)
    if i == 0:   # arrives with the zoom-through's momentum: already readable by the time the push lands
        s.j('tl.fromTo("#b02-c0", { opacity: 0.55, scale: 1.5, filter: "blur(6px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out" }, 0);')
        s.j('tl.set("#b02-c0", { filter: "none" }, 0.37);')
    else:
        s.focus_in(f"#b02-c{i}", T("story") - 0.1 + i * 0.55, dur=0.7, y=120, scale=0.9)
s.draw("#b02-x", T("doesn") - 0.05, 0.45, mid=False, ease="power2.out")
s.j(f'tl.to(["#b02-c0","#b02-c1","#b02-c2"], {{ opacity: 0.45, duration: 0.4 }}, {s.at(T("hold"))});')
s.focus_in("#b02-stamp", T("hold") - 0.05, dur=0.5, y=30, scale=1.2, blur=6)
drift(s)

# ---------------------------------------------------------------- b03 - GRAPH: Microsoft + QIA + $250M (named in type, no logos)
s = S["b03"]; open_cam(s, "140px 1300px")
rails(s, dark=True)
s.h('<div id="b03-big" class="copy dark abs" style="left:76px;top:1190px;font-size:230px;line-height:1;letter-spacing:-0.045em;"><span id="b03-dollar">$</span>250M</div>')
s.h('<div id="b03-bsub" class="sub dark abs" style="left:84px;top:1430px;">Series D · May 2023 · TechCrunch</div>')
s.h('''<div id="b03-ms" class="glass light abs" style="left:80px;top:560px;width:600px;padding:26px 30px;"><div class="sub dark" style="font-size:24px;">Strategic investor</div><div class="copy dark" style="font-size:58px;line-height:1.05;margin-top:4px;">Microsoft</div><div class="sub dark" style="font-size:24px;margin-top:6px;">Natasha planned inside Teams · May 2023</div></div>''')
s.h('''<div id="b03-qia" class="glass light abs" style="left:340px;top:820px;width:660px;padding:26px 30px;"><div class="sub dark" style="font-size:24px;">Round led by</div><div class="copy dark" style="font-size:52px;line-height:1.05;margin-top:4px;">Qatar Investment Authority</div><div class="sub dark" style="font-size:24px;margin-top:6px;">$450M+ raised in total</div></div>''')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b03-copy", [("Microsoft", T("microsoft"), ""), ("invested.", T("invested"), ""), ("\n", None, ""), ("A", T("a", 10), ""), ("Qatari", T("qatari"), ""), ("fund", T("fund"), ""), ("led.", T("led"), "")], dark=True, style="font-size:68px;")
s.h('</div>')
close_cam(s)
s.focus_in("#b03-ms", T("microsoft") - 0.1)
s.focus_in("#b03-qia", T("qatari") - 0.1)
s.focus_in("#b03-big", T("two", 11) - 0.15, dur=0.8, y=60, scale=0.85)
s.fade_sub("#b03-bsub", T("round") - 0.1, 0.6)
s.j(f'tl.fromTo("#b03-big", {{ x: 0 }}, {{ x: -40, duration: {round(s.d - s.at(T("two", 11)), 3)}, ease: "none" }}, {s.at(T("two", 11))});')
s.j('tl.fromTo("#b03-ms", { x: 0, rotation: 0 }, { x: 30, rotation: -1.5, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo("#b03-qia", { x: 0, rotation: 0 }, { x: -30, rotation: 1.5, duration: D, ease: "none" }, 0);')
drift(s)

# ---------------------------------------------------------------- b04 - VIOLET: "$1.5B" behind the golden unicorn
s = S["b04"]; open_cam(s)
rails(s, extra='''
  <circle id="b04-c1" cx="560" cy="1150" r="330" fill="none" stroke="rgba(185,160,255,.22)" stroke-width="1"/>
  <circle id="b04-c2" cx="560" cy="1150" r="470" fill="none" stroke="rgba(185,160,255,.10)" stroke-width="1"/>''')
s.h('<div id="b04-num" class="giant abs" style="left:0;width:1080px;top:520px;text-align:center;font-size:400px;color:#F4F1EC;" data-layout-allow-occlusion>$1.5B</div>')
s.h('<div class="abs" style="left:250px;top:1590px;width:620px;height:120px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.7),rgba(0,0,0,0));filter:blur(14px);" data-layout-ignore></div>')
s.h('<img id="b04-uni" class="abs" src="assets/cutouts/unicorn-gold.png" style="left:150px;top:770px;width:820px;height:978px;filter:drop-shadow(-18px 40px 40px rgba(0,0,0,.7));" alt=""/>')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b04-copy", [("Valued", T("valued"), ""), ("at", T("at", 15), ""), ("\n", None, ""), ("$1.5", T("one", 15.5), f"color:{VIOLET_L};"), ("billion.", T("billion"), f"color:{VIOLET_L};")], style="font-size:70px;")
s.h('<div id="b04-sub" class="sub" style="margin-top:18px;">Unicorn valuation · Bloomberg</div></div>')
close_cam(s)
s.j(f'tl.fromTo("#b04-num", {{ scale: 1.15, opacity: 0, y: 30 }}, {{ scale: 1, opacity: 1, y: 0, duration: 1.0, ease: "expo.out" }}, {s.at(T("one", 15.5) - 0.1)});')
s.j('tl.fromTo("#b04-uni", { y: 60, rotation: -3 }, { y: -10, rotation: 1, duration: D, ease: "power1.out" }, 0);')
s.j('tl.fromTo(["#b04-c1","#b04-c2"], { drawSVG: "0%", rotation: -90, transformOrigin: "50% 50%" }, { drawSVG: "100%", rotation: 0, duration: 1.4, ease: "power3.inOut", stagger: 0.12 }, 0.2);')
s.fade_sub("#b04-sub", T("billion"))
drift(s)

# ---------------------------------------------------------------- b05 - OBSIDIAN: Natasha chat, 2.5D glass stack
s = S["b05"]; open_cam(s, "190px 1525px")
rails(s)
BUB = [("in", 160, 880, 740, "Hi, I’m Natasha. What would you like to build?"),
       ("out", 330, 1120, 620, "An app like Uber, for dog walkers."),
       ("in", 160, 1310, 700, "On it. Picking features and a price…")]
for i, (side, x, y, w, txt) in enumerate(BUB):
    bg = "rgba(139,92,246,.30)" if side == "out" else "rgba(14,12,22,.86)"
    s.h(f'''<div id="b05-m{i}" class="glass abs" style="left:{x}px;top:{y}px;width:{w}px;padding:26px 30px;background:{bg};backdrop-filter:none;-webkit-backdrop-filter:none;">
  {'<div style="display:flex;align-items:center;gap:12px;margin-bottom:10px;"><div style="width:44px;height:44px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#C9B6FF,#8B5CF6 55%,#3A1488);display:flex;align-items:center;justify-content:center;" class="lbl"><span style="color:#fff;font-size:24px;">N</span></div><div class="lbl" style="color:#F2F1ED;">Natasha</div></div>' if side == "in" else ''}
  <div class="lbl" style="color:#F2F1ED;font-size:38px;line-height:1.25;font-weight:600;">{txt}</div></div>''')
s.h('<div id="b05-typing" class="glass abs" style="left:160px;top:1500px;padding:22px 28px;background:rgba(14,12,22,.86);backdrop-filter:none;-webkit-backdrop-filter:none;display:flex;gap:12px;">' +
    "".join(f'<div id="b05-d{k}" style="width:16px;height:16px;border-radius:50%;background:{VIOLET_L};"></div>' for k in range(3)) + '</div>')
s.h('<div id="b05-tag" class="sub abs" style="left:80px;top:1620px;font-size:24px;">Illustration of the Natasha assistant</div>')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b05-copy", [("Its", T("its", 17), ""), ("assistant,", T("assistant"), ""), ("\n", None, ""), ("Natasha.", T("natasha"), f"color:{VIOLET_L};")])
s.h('</div>')
close_cam(s)
for i, t in enumerate([T("natasha") - 0.1, T("promised") - 0.1, T("app") - 0.1]):
    s.focus_in(f"#b05-m{i}", t, dur=0.6, y=70, scale=0.94, blur=10)
s.focus_in("#b05-typing", T("you", 20) - 0.05, dur=0.4, y=30, scale=0.9, blur=6)
for k in range(3):
    s.j(f'tl.fromTo("#b05-d{k}", {{ y: 0, opacity: 0.5 }}, {{ y: -8, opacity: 1, duration: 0.22, ease: "sine.inOut", yoyo: true, repeat: 1 }}, {round(s.at(T("you", 20)) + 0.25 + k * 0.1, 3)});')
s.fade_sub("#b05-tag", T("natasha"), 0.45)
drift(s)

# ---------------------------------------------------------------- b10 - OBSIDIAN: vault wheel + "$37M seized"
s = S["b10"]; open_cam(s)
rails(s, extra='''
  <circle id="b10-c1" cx="540" cy="1080" r="420" fill="none" stroke="rgba(255,255,255,.10)" stroke-width="1"/>''')
s.h('<div id="b10-fg" class="cam">')
s.h('<div class="abs" style="left:230px;top:1440px;width:620px;height:120px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.85),rgba(0,0,0,0));filter:blur(14px);" data-layout-ignore></div>')
s.h('<img id="b10-wheel" class="abs" src="assets/cutouts/vault-wheel.png" style="left:200px;top:740px;width:680px;height:680px;filter:drop-shadow(0 40px 50px rgba(0,0,0,.8));" alt=""/>')
s.h(f'''<div id="b10-alert" class="glass ink abs" style="left:110px;top:1300px;width:860px;padding:26px 32px;border-color:rgba(255,74,61,.45);">
  <div style="display:flex;align-items:center;gap:12px;"><div style="width:12px;height:12px;border-radius:50%;background:{LOSS};box-shadow:0 0 12px {LOSS};"></div><div class="lbl" style="color:#F2F1ED;">Accounts frozen</div><div class="sub" style="font-size:24px;margin-left:auto;">May 2025</div></div>
  <div class="copy" style="font-size:84px;line-height:1;margin-top:10px;color:{LOSS};">$37,000,000</div>
  <div class="sub" style="font-size:26px;margin-top:8px;">seized by lender Viola Credit · Bloomberg</div></div>''')
s.h('</div>')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b10-copy", [("May", T("may"), ""), ("2025.", T("twenty", 40), ""), ("\n", None, ""), ("The", T("a", 41.5), ""), ("lender", T("lender"), ""), ("moved", T("seized"), f"color:{LOSS};"), ("first.", T("thirty"), "")])
s.h('</div>')
close_cam(s)
s.focus_in("#b10-wheel", C7 + 0.1, dur=0.9, y=60, scale=0.86)
s.j(f'tl.fromTo("#b10-wheel", {{ rotation: 0 }}, {{ rotation: 160, duration: {round(s.at(T("seized")) + 0.3, 3)}, ease: "power2.inOut" }}, 0);')
s.j(f'tl.to("#b10-wheel", {{ scale: 0.96, duration: 0.12, yoyo: true, repeat: 1 }}, {s.at(T("seized"))});')
s.j(f'tl.to("#b10-wheel", {{ rotation: 215, duration: {round(s.d - s.at(T("seized")) - 0.3, 3)}, ease: "sine.inOut" }}, {round(s.at(T("seized")) + 0.3, 3)});')
s.j(f'tl.fromTo("#b10-alert", {{ x: 0 }}, {{ x: -36, duration: {round(s.d - s.at(T("seized")), 3)}, ease: "none" }}, {s.at(T("seized"))});')
s.focus_in("#b10-alert", T("seized") - 0.08, dur=0.6, y=50, scale=0.92)
s.draw("#b10-c1", C7 + 0.2, 1.3, mid=False)
drift(s)

# ---------------------------------------------------------------- b11 - OBSIDIAN: "Bankrupt." + verbatim statement on a clean paper card
s = S["b11"]; open_cam(s)
rails(s, extra=f'<line id="b11-u" x1="200" y1="1268" x2="880" y2="1268" stroke="{LOSS}" stroke-width="2"/>')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b11-copy", [("Within", T("within"), ""), ("weeks,", T("weeks"), ""), ("\n", None, ""), ("bankrupt.", T("bankrupt"), f"color:{LOSS};")], style="font-size:84px;")
s.h('</div>')
s.h('''<div id="b11-card" class="abs" style="left:150px;top:820px;width:780px;padding:46px 52px 50px;background:#F3F1EB;color:#1A1A1A;border-radius:6px;box-shadow:0 50px 90px rgba(0,0,0,.6),0 8px 18px rgba(0,0,0,.4);transform:perspective(1600px) rotateY(-9deg) rotateX(5deg) rotateZ(1.2deg);">
  <div class="sub dark" style="font-size:24px;opacity:.7;">Builder.ai statement · 20 May 2025 · via Financial Times</div>
  <div class="copy dark" style="font-size:46px;line-height:1.25;font-weight:600;margin-top:18px;letter-spacing:-0.02em;">“…unable to recover from historic challenges and past decisions that placed significant strain on its financial position.”</div></div>''')
s.h('<div id="b11-ch" class="glass abs" style="left:150px;top:1440px;padding:16px 22px;"><div class="lbl" style="color:#F2F1ED;">US bankruptcy filing</div><div class="sub" style="font-size:24px;">June 2025 · Bloomberg</div></div>')
close_cam(s)
s.focus_in("#b11-card", C8 - 0.1, dur=1.0, y=90, scale=0.88)
s.j('tl.fromTo("#b11-card", { rotationY: -15, rotationX: 5, rotationZ: 1.2, transformPerspective: 1600 }, { rotationY: -6, rotationX: 5, rotationZ: 1.2, transformPerspective: 1600, duration: D, ease: "power1.out" }, 0);')
s.focus_in("#b11-ch", T("bankrupt") - 0.05, dur=0.5)
drift(s)

# ---------------------------------------------------------------- b12 - VIOLET: the hunt - target hairlines search, lock onto the developer, loop into b01
s = S["b12"]
open_cam(s, "470px 1010px")
rails(s, extra=''.join(f'<circle id="b12-c{i}" cx="470" cy="1010" r="{r}" fill="none" stroke="rgba(185,160,255,{a})" stroke-width="1"/>' for i, (r, a) in enumerate([(120, .45), (220, .3), (340, .18), (480, .1)])) +
        '<line id="b12-h" x1="64" y1="1010" x2="1016" y2="1010" stroke="rgba(255,255,255,.10)" stroke-width="1"/><line id="b12-v" x1="470" y1="200" x2="470" y2="1720" stroke="rgba(255,255,255,.10)" stroke-width="1"/>')
s.h('<div class="abs" style="left:60px;top:1700px;width:960px;height:180px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.6),rgba(0,0,0,0));filter:blur(18px);" data-layout-ignore></div>')
s.h('<div id="b12-700" class="giant abs" style="left:0;width:1080px;top:480px;text-align:center;font-size:450px;color:#F4F1EC;opacity:0;filter:blur(10px);" data-layout-allow-occlusion>700</div>')
s.h('<img id="b12-dev" class="abs" src="assets/cutouts/dev-hooded.png" style="left:-40px;top:560px;width:1250px;height:1549px;-webkit-mask-image:linear-gradient(to bottom,#000 0%,#000 60%,rgba(0,0,0,0) 80%);mask-image:linear-gradient(to bottom,#000 0%,#000 60%,rgba(0,0,0,0) 80%);filter:drop-shadow(-20px 40px 50px rgba(0,0,0,.7));" alt=""/>')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("b12-copy", [("And", T("and", 49), ""), ("everyone", T("everyone"), ""), ("was", T("was", 49.9), ""), ("\n", None, ""), ("so", T("so", 50), ""), ("busy", T("busy"), ""), ("hunting", T("hunting"), f"color:{VIOLET_L};"), ("for…", T("for", 51), "")], style="font-size:70px;")
s.h('</div>')
close_cam(s)

s.j('tl.fromTo("#b12-dev", { scale: 0.55, x: -100, y: 30, transformOrigin: "50% 30%" }, { scale: 0.55, x: -52, y: 0, duration: D, ease: "none" }, 0);')
s.j(f'tl.fromTo(["#b12-c0","#b12-c1","#b12-c2","#b12-c3"], {{ x: -260, y: -420, drawSVG: "0%" }}, {{ x: 0, y: 0, drawSVG: "100%", duration: {round(s.d - 0.9, 3)}, ease: "power2.inOut", stagger: 0.08 }}, 0.1);')
s.j(f'tl.fromTo(["#b12-h","#b12-v"], {{ drawSVG: "50% 50%" }}, {{ drawSVG: "0% 100%", duration: 0.9, ease: "power3.inOut" }}, {round(s.d - 1.5, 3)});')
# loop return: the developer grows back into beat 1's exact framing and the violet ground takes over
s.j(f'tl.to("#b12-dev", {{ scale: 1, x: 30, y: 40, filter: "blur(10px) drop-shadow(-20px 40px 50px rgba(0,0,0,.7))", duration: 0.55, ease: "expo.in" }}, {round(s.d - 0.55, 3)});')
s.j(f'tl.fromTo("#b12-700", {{ opacity: 0, scale: 1.6, y: 30 }}, {{ opacity: 1, scale: 1.2, y: 30, duration: 0.4, ease: "power2.in" }}, {round(s.d - 0.4, 3)});')
s.j(f'tl.to(["#b12-copy", "#b12-c0", "#b12-c1", "#b12-c2", "#b12-c3", "#b12-h", "#b12-v"], {{ opacity: 0, duration: 0.3 }}, {round(s.d - 0.3, 3)});')


FOCAL = {"b01": (765, 670, 10), "b03": (140, 1300, 9), "b05": (190, 1525, 14)}
for sid, g, a, b, ein, eout in SHOTS:
    sc = S[sid]
    if ein != "flip":
        entry(sc, ein)
    if eout in ("zoom", "dof", "drift"):
        exit_(sc, eout, FOCAL.get(sid))

os.makedirs(os.path.join(P, "assets", "cards"), exist_ok=True)
W("assets/cards/earn.css", CSS)
mounts = []
for i, (sid, g, a, b, ein, eout) in enumerate(SHOTS):
    W(f"compositions/{sid}.html", S[sid].render(f"{ein} -> {eout}"))
    mounts.append(f'      <div id="m-{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{1 + i % 2}" data-width="1080" data-height="1920" style="z-index:{i + 2}"></div>')
W("index.html", f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- Builder.ai - EarnEdits studio noir (violet) - 1080x1920 - {TOTAL}s. Generated by tools/build_builder.py -->
    <link rel="stylesheet" href="theme.css" />
    <link rel="stylesheet" href="assets/cards/earn.css" />
    <script src="vendor/gsap/gsap.min.js"></script>
    <script src="vendor/gsap/DrawSVGPlugin.min.js"></script>
    <script>gsap.registerPlugin(DrawSVGPlugin);</script>
    <style>#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #050507; }}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(mounts)}
      <div class="safe-guide" data-layout-ignore></div>
      <audio id="a-vo" src="vo/vo.mp3" data-start="0" data-track-index="20" data-volume="1"></audio>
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
json.dump({"total": TOTAL, "cuts": {"C1": C1, "C2": C2, "C3": C3, "C4": C4, "C5": C5, "C6": C6, "C7": C7, "C8": C8, "C9": C9},
           "shots": [{"id": a, "start": c, "end": d, "in": e, "out": f} for a, g, c, d, e, f in SHOTS]},
          open(os.path.join(P, "storyboard", "cuts.json"), "w"), indent=1)
print("full reel written", TOTAL, [(x[0], x[2], x[3]) for x in SHOTS])
