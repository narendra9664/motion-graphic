# Knight Capital v4 - EarnEdits studio-noir cut. 12 beats in 10 shots, VO-locked to vo/words.json (Jonathan, 49.55 s).
# Writes compositions/e01..e12.html, assets/cards/earn.css, index.html, storyboard/v4-cuts.json.
# Motion vocabulary (EarnEdits): words rise from masks on the exact spoken word; objects rack into focus from blur;
# glass cards glide up out of blur; hairlines draw from the centre; every scene drifts; two-sided transitions only.
# Usage: python tools/build_reel_v4.py <project-dir>
import sys, os, json, re
P = sys.argv[1]
WORDS = json.load(open(os.path.join(P, "vo", "words.json"), encoding="utf8"))
TOTAL = 49.55

def T(word, after=0.0):
    """Start time of the first spoken word that starts with `word` at or after `after`."""
    k = word.lower()
    for w in WORDS:
        if w["s"] >= after - 1e-6 and re.sub(r"[^a-z0-9'-]", "", w["w"].lower()).startswith(k):
            return w["s"]
    raise KeyError(word)

def W(rel, s):
    with open(os.path.join(P, rel), "w", encoding="utf8") as f: f.write(s)

# ---------------------------------------------------------------- shot plan (absolute seconds)
C1 = 5.20; C2 = 10.55; C3 = 16.05; C4 = 23.30; C5 = 26.05; C6 = round(T("nine", 28) - 0.02, 2); C7 = 39.30; C8 = 43.95; C9 = 46.25
SHOTS = [  # id, ground, start, end, entry mechanic, exit mechanic
    ("e01", "g-crimson", 0.00, C1, "loop-in", "zoom"),
    ("e02", "g-obsidian", C1 - 0.12, C2 + 0.30, "zoom-in", "drift"),
    ("e03", "g-graph", C2 - 0.30, C3, "wipeV", "zoom"),
    ("e04", "g-crimson", C3 - 0.12, C4 + 0.40, "zoom-in", "dof"),
    ("e05", "g-obsidian", C4 - 0.40, C5, "dof-in", "zoom"),
    ("e06", "g-obsidian", C5 - 0.12, C6, "zoom-in", "cut"),
    ("e07", "g-graph", C6, C7 + 0.30, "flip", "none"),
    ("e10", "g-obsidian", C7 - 0.30, C8 + 0.40, "wipeH", "dof"),
    ("e11", "g-crimson", C8 - 0.40, C9 + 0.30, "dof-in", "drift"),
    ("e12", "g-obsidian", C9 - 0.30, TOTAL, "wipeV2", "loop-out"),
]

CSS = r"""/* Knight v4 - EarnEdits studio noir. Rules: backend/workflows/noir-story-rules.md */
@font-face { font-family: "inter-variable"; font-weight: 100 900; font-style: normal; font-display: block;
  src: url(../../fonts/inter-variable-latin.woff2) format("woff2"); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD; }
@font-face { font-family: "inter-variable"; font-weight: 100 900; font-style: normal; font-display: block;
  src: url(../../fonts/inter-variable-latin-ext.woff2) format("woff2"); unicode-range: U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+21BA, U+2C60-2C7F, U+A720-A7FF; }
@font-face { font-family: "anton"; font-weight: 400; font-style: normal; font-display: block;
  src: url(../../fonts/anton-latin.woff2) format("woff2"); unicode-range: U+0000-00FF, U+2000-206F, U+2212; }
@font-face { font-family: "Tinos"; src: url(../../fonts/Tinos-Regular.woff2) format("woff2"); font-weight: 400; font-style: normal; }
@font-face { font-family: "Tinos"; src: url(../../fonts/Tinos-Bold.woff2) format("woff2"); font-weight: 700; font-style: normal; }
.e-stage { position: absolute; inset: 0; width: 1080px; height: 1920px; overflow: hidden; }
.g-obsidian { background: radial-gradient(70% 45% at 50% 55%, #0B0B0F 0%, #050507 70%); }
.g-crimson { background: radial-gradient(120% 90% at 50% 45%, #5C0508 0%, #2A0204 55%, #0D0102 100%); }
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
.glass.ink { background: rgba(8,8,10,.62); }
.lbl { font-family: "inter-variable", sans-serif; font-weight: 600; font-size: 28px; letter-spacing: -0.01em; }
.hair { position: absolute; left: 0; top: 0; overflow: visible; }
.w { display: inline-block; overflow: hidden; vertical-align: top; padding-bottom: .1em; margin-bottom: -.1em; }
.w > span { display: inline-block; }
.dot { width: 12px; height: 12px; border-radius: 50%; background: #FF3B30; box-shadow: 0 0 12px #FF3B30; }
.wipebar { position: absolute; background: #9E0B12; box-shadow: 0 0 40px rgba(158,11,18,.55); z-index: 50; }
.e-stage [data-glass] { background: rgba(255,255,255,.55); border: 1px solid rgba(255,255,255,.85); box-shadow: 0 10px 24px rgba(30,30,30,.14); }
.paper { background: #F3F1EB; color: #1A1A1A; font-family: "Tinos", serif; border-radius: 6px;
  box-shadow: 0 50px 90px rgba(0,0,0,.55), 0 8px 18px rgba(0,0,0,.35); }
"""

class Scene:
    def __init__(self, sid, ground, start, end):
        self.sid, self.ground, self.start, self.end = sid, ground, start, end
        self.d = round(end - start, 3); self.html = []; self.js = []
    def at(self, g):  # absolute -> local
        return round(max(0.0, g - self.start), 3)
    def h(self, s): self.html.append(s)
    def j(self, s): self.js.append(s)
    def words(self, eid, parts, cls="copy", style="", dark=False):
        """parts: list of (text, absolute time or None, extra span style). '\\n' text = line break."""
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
        head = (f'<template>\n  <!-- Knight v4 (EarnEdits) - {self.sid} - {note} - global {self.start:.2f}-{self.end:.2f}s - generated by tools/build_reel_v4.py -->\n'
                f'  <div class="e-stage {self.ground}" id="{self.sid}-stage" data-composition-id="{self.sid}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>\n')
        body = "\n".join(self.html)
        js = "\n      ".join(self.js)
        return (head + body + f'\n  </div>\n  <script>\n    (function () {{\n      const D = {self.d};\n      const tl = gsap.timeline({{ paused: true }});\n      {js}\n'
                f'      tl.set({{}}, {{}}, D);\n      window.__timelines["{self.sid}"] = tl;\n    }})();\n  </script>\n</template>\n')

def rails(s, dark=False, extra=""):
    c = "rgba(17,17,19,.30)" if dark else "rgba(255,255,255,.15)"
    s.h(f'''<svg class="hair" width="1080" height="1920" data-layout-ignore>
  <line id="{s.sid}-r1" x1="64" y1="200" x2="64" y2="1720" stroke="{c}" stroke-width="1"/>
  <line id="{s.sid}-r2" x1="1016" y1="200" x2="1016" y2="1720" stroke="{c}" stroke-width="1"/>{extra}
</svg>''')
    s.draw(f"#{s.sid}-r1, #{s.sid}-r2", s.start + 0.05, 1.0)

# ---------------------------------------------------------------- transitions
def entry(s, kind, focal=None):
    cam = f"#{s.sid}-cam"
    if kind == "loop-in":     # frame 0 = the crimson LED glow the last shot pushed into; subjects rack into focus
        s.j(f'tl.fromTo("{cam}", {{ scale: 1.22 }}, {{ scale: 1, duration: 1.3, ease: "expo.out" }}, 0);')
        s.j('tl.fromTo("#e01-num", { filter: "blur(10px)" }, { filter: "blur(0px)", duration: 0.9, ease: "power2.out" }, 0);')
        s.j('tl.set("#e01-num", { filter: "none" }, 0.91);')
        s.j('tl.fromTo("#e01-trader", { filter: "blur(10px) drop-shadow(-24px 46px 46px rgba(0,0,0,.7))" }, { filter: "blur(0px) drop-shadow(-24px 46px 46px rgba(0,0,0,.7))", duration: 0.9, ease: "power2.out" }, 0);')
    elif kind == "zoom-in":   # emerge from the focal point of the previous shot with matching momentum
        s.j(f'tl.fromTo("#{s.sid}-stage", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, ease: "power1.in" }}, 0);')
        s.j(f'tl.fromTo("{cam}", {{ scale: 2.2, filter: "blur(14px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.75, ease: "expo.out" }}, 0);')
        s.j(f'tl.set("{cam}", {{ filter: "none" }}, 0.77);')
    elif kind in ("wipeV", "wipeV2", "wipeH"):  # razor crimson bar sweeps; the new ground is revealed right behind it
        horiz = kind == "wipeH"; rev = kind == "wipeV2"
        if horiz:
            s.h(f'<div id="{s.sid}-bar" class="wipebar" style="left:0;top:0;width:1080px;height:150px;"></div>')
            s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "inset(0% 0% 100% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "power3.inOut" }}, 0);')
            s.j(f'tl.fromTo("#{s.sid}-bar", {{ y: -150 }}, {{ y: 1920, duration: 0.6, ease: "power3.inOut" }}, 0);')
        else:
            a, b = ("inset(0% 0% 0% 100%)", "-150") if rev else ("inset(0% 100% 0% 0%)", "-150")
            s.h(f'<div id="{s.sid}-bar" class="wipebar" style="left:0;top:0;width:150px;height:1920px;"></div>')
            if rev:
                s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "inset(0% 0% 0% 100%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "power3.inOut" }}, 0);')
                s.j(f'tl.fromTo("#{s.sid}-bar", {{ x: 1080 }}, {{ x: -150, duration: 0.6, ease: "power3.inOut" }}, 0);')
            else:
                s.j(f'tl.fromTo("#{s.sid}-stage", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.6, ease: "power3.inOut" }}, 0);')
                s.j(f'tl.fromTo("#{s.sid}-bar", {{ x: -150 }}, {{ x: 1080, duration: 0.6, ease: "power3.inOut" }}, 0);')
        s.j(f'tl.fromTo("{cam}", {{ x: {120 if not horiz and not rev else (-120 if rev else 0)}, y: {90 if horiz else 0} }}, {{ x: 0, y: 0, duration: 0.9, ease: "power3.out" }}, 0);')
    elif kind == "dof-in":    # new ground settles while subjects glide into sharp focus
        s.j(f'tl.fromTo("#{s.sid}-stage", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.in" }}, 0.32);')
        s.j(f'tl.fromTo("{cam}", {{ scale: 0.72, y: -60, filter: "blur(12px)" }}, {{ scale: 1, y: 0, filter: "blur(0px)", duration: 0.85, ease: "power4.out" }}, 0.32);')
        s.j(f'tl.set("{cam}", {{ filter: "none" }}, 1.18);')
    elif kind == "flip":      # 1-frame hard contrast flip onto GRAPH, anchored by a bass thump
        s.j(f'tl.fromTo("#{s.sid}-stage", {{ scale: 1.035 }}, {{ scale: 1, duration: 0.35, ease: "power3.out" }}, 0);')

def exit_(s, kind, focal=None):
    cam = f"#{s.sid}-cam"
    if kind == "zoom":        # push straight into one focal point (expo.inOut)
        fx, fy, sc = focal
        s.j(f'gsap.set("{cam}", {{ transformOrigin: "{fx}px {fy}px" }});')
        s.j(f'tl.to("{cam}", {{ scale: {sc}, filter: "blur(6px)", duration: 0.55, ease: "expo.in" }}, {round(s.d - 0.55, 3)});')
    elif kind == "dof":       # foreground scales past camera into soft blur
        s.j(f'tl.to("{cam}", {{ scale: 1.9, y: 160, filter: "blur(16px)", opacity: 0, duration: 0.5, ease: "power2.in" }}, {round(s.d - 0.8, 3)});')
    elif kind == "drift":
        s.j(f'tl.to("{cam}", {{ x: -30, duration: 0.5, ease: "power2.in" }}, {round(s.d - 0.5, 3)});')

def drift(s, a=1.0, b=1.035):
    s.j(f'tl.fromTo("#{s.sid}-drift", {{ scale: {a} }}, {{ scale: {b}, duration: D, ease: "none" }}, 0);')

def open_cam(s, origin="540px 960px"):
    s.h(f'<div id="{s.sid}-cam" class="cam" style="transform-origin:{origin};"><div id="{s.sid}-drift" class="cam" style="transform-origin:540px 1000px;">')
def close_cam(s): s.h('</div></div>')

S = {}
for sid, g, a, b, ein, eout in SHOTS: S[sid] = Scene(sid, g, a, b)

# ================================================================ e01 - CRIMSON hook sandwich
s = S["e01"]; open_cam(s, "430px 600px")
rails(s, extra='''
  <line id="e01-d1" x1="64" y1="1720" x2="1016" y2="560" stroke="rgba(255,255,255,.07)" stroke-width="1"/>
  <circle id="e01-c1" cx="790" cy="880" r="190" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="1"/>
  <circle id="e01-c2" cx="790" cy="880" r="290" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="1"/>
  <circle id="e01-c3" cx="790" cy="880" r="400" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="1"/>''')
s.h('<div id="e01-num" class="giant abs" style="left:0;width:1080px;top:520px;text-align:center;font-size:400px;color:#F4F1EC;" data-layout-allow-occlusion>45:00</div>')
s.h('<div class="abs" style="left:300px;top:1630px;width:900px;height:160px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,0));filter:blur(18px);" data-layout-ignore></div>')
s.h('<img id="e01-trader" class="abs" src="assets/cutouts/trader-final.png" style="left:-300px;top:610px;width:1340px;height:1558px;-webkit-mask-image:linear-gradient(to bottom,#000 0%,#000 52%,rgba(0,0,0,0) 70%);mask-image:linear-gradient(to bottom,#000 0%,#000 52%,rgba(0,0,0,0) 70%);filter:drop-shadow(-24px 46px 46px rgba(0,0,0,.7)) drop-shadow(0 6px 10px rgba(0,0,0,.5));" alt=""/>')
s.h('<div class="abs" style="left:80px;top:236px;width:860px;">')
s.words("e01-copy", [("One", T("one"), ""), ("forgotten", T("forgotten"), ""), ("\n", None, ""), ("piece", T("piece"), ""), ("of", T("of"), ""), ("code.", T("code"), "")], style="font-size:80px;")
s.h('<div id="e01-sub" class="sub" style="margin-top:22px;">Knight Capital&nbsp;·&nbsp;1 August 2012&nbsp;·&nbsp;New York</div></div>')
s.h('''<div id="e01-chip" class="glass abs" style="left:80px;top:1372px;padding:22px 30px 22px 28px;display:flex;align-items:center;gap:18px;">
  <div class="dot"></div><div><div class="lbl" style="color:#F2F1ED;">Wall Street giant</div><div class="sub" style="font-size:26px;margin-top:2px;">Largest U.S. equities trader&nbsp;·&nbsp;SEC ¶11</div></div></div>''')
close_cam(s)
s.draw("#e01-d1", 0.3, 1.3, mid=False, ease="power2.inOut")
s.j('tl.fromTo(["#e01-c1","#e01-c2","#e01-c3"], { drawSVG: "0%", rotation: -90, transformOrigin: "50% 50%" }, { drawSVG: "100%", rotation: 0, duration: 1.4, ease: "power3.inOut", stagger: 0.12 }, 0.25);')
s.j(f'tl.fromTo("#e01-num", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }}, {s.at(T("forty"))});')
s.j('tl.fromTo("#e01-num", { x: 14 }, { x: -14, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo("#e01-trader", { x: 40, y: 30 }, { x: -24, y: 0, duration: D, ease: "power1.out" }, 0);')
s.fade_sub("#e01-sub", 1.3)
s.j(f'tl.to("#e01-trader", {{ opacity: 0, x: -200, duration: 0.4, ease: "power2.in" }}, {round(s.d - 0.5, 3)});')
s.focus_in("#e01-chip", T("wall") - 0.1)
drift(s)

# ================================================================ e02 - OBSIDIAN NYSE card, 1 in 10
s = S["e02"]; open_cam(s)
rails(s, extra='''
  <circle id="e02-ring" cx="540" cy="1010" r="520" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="1"/>
  <line id="e02-h1" x1="64" y1="1430" x2="1016" y2="1430" stroke="rgba(255,255,255,.12)" stroke-width="1"/>''')
s.h('<div id="e02-fg" class="cam">')
s.h('''<div id="e02-card" class="abs" style="left:250px;top:620px;width:580px;height:725px;transform:perspective(1600px) rotateY(-9deg) rotateX(4deg);">
  <img src="assets/cutouts/nyse-card.jpg" style="width:580px;height:725px;border-radius:18px;display:block;box-shadow:0 60px 100px rgba(0,0,0,.65),0 10px 24px rgba(0,0,0,.5);" alt=""/>
  <img src="assets/cutouts/nyse-card.jpg" style="position:absolute;left:0;top:735px;width:580px;height:725px;border-radius:18px;transform:scaleY(-1);opacity:.14;-webkit-mask-image:linear-gradient(to top,rgba(0,0,0,.7),rgba(0,0,0,0) 35%);mask-image:linear-gradient(to top,rgba(0,0,0,.7),rgba(0,0,0,0) 35%);" alt="" data-layout-ignore/>
</div>''')
s.h('''<div id="e02-tag" class="glass abs" style="left:610px;top:660px;padding:14px 20px;"><div class="lbl" style="color:#F2F1ED;font-size:26px;">NYSE&nbsp;·&nbsp;New York</div></div>''')
s.h('''<div id="e02-stat" class="glass abs" style="left:96px;top:1180px;padding:26px 34px 24px;">
  <div class="copy" style="font-size:150px;line-height:.95;"><span id="e02-n1">1</span> <span id="e02-in" style="opacity:.5;font-weight:500;font-size:96px;">in</span> <span id="e02-n2">10</span></div>
  <div class="sub" style="margin-top:8px;">U.S. stock trades&nbsp;·&nbsp;SEC ¶11</div></div>''')
s.h('</div>')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("e02-copy", [("In", T("in", 5), ""), ("2012,", T("twenty", 5), ""), ("\n", None, ""), ("Knight", T("knight", 6), ""), ("Capital", T("capital"), "")])
s.h(f'<div id="e02-sub" class="sub" style="margin-top:22px;">Market maker&nbsp;·&nbsp;Jersey City&nbsp;·&nbsp;SEC Release 34-70694</div></div>')
close_cam(s)
s.j('tl.fromTo("#e02-card", { y: 60, scale: 0.86, filter: "blur(8px)" }, { y: 0, scale: 1, filter: "blur(0px)", duration: 1.0, ease: "power4.out" }, 0);')
s.j('tl.set("#e02-card", { filter: "none" }, 1.02);')
s.j(f'tl.fromTo("#e02-card", {{ rotationY: -16, rotationX: 4, transformPerspective: 1600 }}, {{ rotationY: -6, rotationX: 4, transformPerspective: 1600, duration: D, ease: "power1.out" }}, 0);')
s.draw("#e02-ring", C1 + 0.2, 1.4, mid=False)
s.draw("#e02-h1", T("handled") - 0.2, 0.9)
s.focus_in("#e02-tag", T("knight", 6) + 0.2)
s.fade_sub("#e02-sub", T("capital") + 0.3)
s.focus_in("#e02-stat", T("one", 7) - 0.15, dur=0.8, y=60)
s.j(f'tl.fromTo(["#e02-n1","#e02-in","#e02-n2"], {{ yPercent: 60, opacity: 0 }}, {{ yPercent: 0, opacity: 1, duration: 0.45, ease: "power4.out", stagger: {{ each: 0.2 }} }}, {s.at(T("one", 7))});')
drift(s)

# ================================================================ e03 - GRAPH eight servers, one skipped
s = S["e03"]; open_cam(s, "897px 1110px")
COLS = [183, 421, 659, 897]; ROWS = [860, 1200]; BW, BH = 214, 247
blades = []
for k in range(8):
    cx, cy = COLS[k % 4], ROWS[k // 4]; blades.append((cx, cy))
rails(s, dark=True, extra=f'''
  <path id="e03-br" d="M {897-134} {1200-160} h -16 v 320 h 16 M {897+134} {1200-160} h 16 v 320 h -16" fill="none" stroke="#C3121A" stroke-width="1.5"/>
  <line id="e03-scan" x1="0" y1="660" x2="0" y2="1300" stroke="#C3121A" stroke-width="1.5"/>''')
s.h('<div id="e03-fg" class="cam">')
for k, (cx, cy) in enumerate(blades):
    s.h(f'''<div id="e03-b{k}" class="abs" style="left:{cx-BW//2}px;top:{cy-BH//2}px;width:{BW}px;height:{BH}px;">
  <div class="abs" style="left:-10px;top:{BH-10}px;width:{BW+20}px;height:34px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.35),rgba(0,0,0,0));filter:blur(6px);"></div>
  <img src="assets/cutouts/blade.png" style="position:absolute;left:0;top:0;width:{BW}px;height:{BH}px;" alt=""/>
  <div id="e03-led{k}" class="abs" style="left:14px;top:9px;width:14px;height:14px;border-radius:50%;background:#FF3B30;box-shadow:0 0 14px 3px #FF3B30;opacity:0;"></div>
  <div class="abs lbl" style="left:0;top:{BH+18}px;width:{BW}px;text-align:center;color:#111113;">0{k+1}<span id="e03-ok{k}" style="color:#C3121A;opacity:0;">&nbsp;✓</span></div>
</div>''')
s.h(f'<div id="e03-skip" class="glass light abs" style="left:610px;top:1430px;padding:16px 22px;"><div class="lbl" style="color:#C3121A;">08&nbsp;·&nbsp;skipped</div><div class="sub dark" style="font-size:26px;">Never got the new code</div></div>')
s.h('</div>')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("e03-copy", [("New", T("new", 10), ""), ("software,", T("software"), ""), ("\n", None, ""), ("eight", T("eight", 11), ""), ("servers.", T("servers", 11), "")], dark=True)
s.words("e03-copy2", [("Nobody", T("nobody", 12), ""), ("noticed", T("noticed"), ""), ("one", T("one", 14), ""), ("got", T("got"), ""), ("skipped.", T("skipped"), "color:#C3121A;")], dark=True, style="font-size:52px;margin-top:20px;")
s.h(f'<div id="e03-sub" class="sub dark" style="margin-top:14px;">27 July 2012&nbsp;·&nbsp;deployed by hand&nbsp;·&nbsp;SEC ¶15</div></div>')
close_cam(s)
t0 = T("eight", 11) - 0.1
for k in range(8):
    s.focus_in(f"#e03-b{k}", t0 + k * 0.06, dur=0.6, y=50, scale=0.88, blur=8)
s.fade_sub("#e03-sub", T("servers", 11) + 0.3, 0.6)
ts = T("servers", 11) + 0.45
s.j('gsap.set("#e03-scan", { opacity: 0 });')
s.j(f'tl.fromTo("#e03-scan", {{ attr: {{ x1: 40, x2: 40 }}, opacity: 1 }}, {{ attr: {{ x1: 1040, x2: 1040 }}, opacity: 1, duration: 1.6, ease: "power1.inOut", immediateRender: false }}, {s.at(ts)});')
s.j(f'tl.to("#e03-scan", {{ opacity: 0, duration: 0.3 }}, {s.at(ts + 1.6)});')
for k in range(7):
    col = k % 4; tk = ts + 0.15 + col * 0.38 + (k // 4) * 0.05
    s.j(f'tl.fromTo("#e03-led{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12 }}, {s.at(tk)});')
    s.j(f'tl.fromTo("#e03-ok{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {s.at(tk)});')
s.j(f'tl.to("#e03-b7", {{ opacity: 0.45, filter: "grayscale(1) brightness(.8)", duration: 0.5 }}, {s.at(T("skipped"))});')
s.draw("#e03-br", T("skipped") - 0.05, 0.6, mid=False)
s.focus_in("#e03-skip", T("skipped") + 0.05, dur=0.6)
drift(s)

# ================================================================ e04 - CRIMSON Power Peg sandwich
s = S["e04"]; open_cam(s)
BX, BY, BWW = 240, 850, 600; BHH = round(BWW * 1095 / 950)
LEDX, LEDY = BX + round(100 * BWW / 950), BY + round(74 * BWW / 950)
rails(s, extra=f'''
  <path id="e04-arrow" d="M 470 1470 C 520 1470 560 1400 560 1330" fill="none" stroke="rgba(255,255,255,.75)" stroke-width="1.5"/>
  <circle id="e04-ring" cx="560" cy="1316" r="34" fill="none" stroke="#FF5A4E" stroke-width="1.5"/>''')
s.h('<div id="e04-fg" class="cam">')
s.h('<div id="e04-giant" class="giant abs" style="left:0;width:1080px;top:352px;text-align:center;font-size:300px;color:#F4F1EC;" data-layout-allow-occlusion><span class="w"><span id="e04-g1">Power</span></span><br/><span class="w"><span id="e04-g2">Peg</span></span></div>')
s.h(f'<div class="abs" style="left:{BX-40}px;top:{BY+BHH-40}px;width:{BWW+80}px;height:110px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.6),rgba(0,0,0,0));filter:blur(14px);" data-layout-ignore></div>')
s.h(f'''<div id="e04-blade" class="abs" style="left:{BX}px;top:{BY}px;width:{BWW}px;height:{BHH}px;">
  <img src="assets/cutouts/blade.png" style="width:{BWW}px;height:{BHH}px;display:block;filter:drop-shadow(-20px 44px 44px rgba(0,0,0,.7)) brightness(.82);" alt=""/>
  <div class="abs lbl" style="left:{round(150*BWW/950)}px;top:{round(52*BWW/950)}px;color:#1B1B1D;font-size:28px;">SMARS&nbsp;08</div>
</div>''')
s.h(f'<div id="e04-led" class="abs" style="left:{LEDX-16}px;top:{LEDY-16}px;width:32px;height:32px;border-radius:50%;background:radial-gradient(circle,#FFF 0%,#FF6A5E 35%,rgba(255,40,40,0) 70%);mix-blend-mode:screen;opacity:0;" data-layout-ignore></div>')
s.h('<div id="e04-chip" class="glass abs" style="left:690px;top:1190px;padding:18px 24px;"><div class="lbl" style="color:#F2F1ED;">Dormant since 2003</div><div class="sub" style="font-size:26px;">Unused, never deleted</div></div>')
s.h('<div id="e04-code" class="glass ink abs" style="left:64px;top:1420px;padding:20px 26px;"><div class="lbl" style="color:#F2F1ED;">New code&nbsp;·&nbsp;RLP</div><div class="sub" style="font-size:26px;">Reused its on-switch&nbsp;·&nbsp;SEC ¶13</div></div>')
s.h('</div>')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("e04-copy", [("That", T("that", 16), ""), ("server", T("server", 16), ""), ("still", T("still"), ""), ("held…", T("held"), "")], style="font-size:64px;")
s.h('</div>')
close_cam(s)
s.j(f'tl.fromTo(["#e04-g1","#e04-g2"], {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.8, ease: "power4.out", stagger: 0.14 }}, {s.at(T("power") - 0.08)});')
s.j('tl.fromTo("#e04-giant", { scale: 1.04 }, { scale: 1, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo("#e04-blade", { y: 30, rotation: -1.5 }, { y: -10, rotation: 0.5, duration: D, ease: "power1.out" }, 0);')
s.j(f'tl.fromTo("#e04-led", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {s.at(T("power"))});')
s.focus_in("#e04-chip", T("abandoned") - 0.05)
s.focus_in("#e04-code", T("new", 21) - 0.08)
s.draw("#e04-arrow", T("reused") - 0.05, 0.6, mid=False, ease="power2.out")
s.j(f'tl.fromTo("#e04-ring", {{ drawSVG: "0%", scale: 1.6, transformOrigin: "50% 50%" }}, {{ drawSVG: "100%", scale: 1, duration: 0.5, ease: "power3.out" }}, {s.at(T("switch"))});')
drift(s)

# ================================================================ e05 - OBSIDIAN 2.5D email stack
s = S["e05"]; open_cam(s, "214px 1214px")
rails(s)
s.h('<div id="e05-fg" class="cam">')
s.h('<div id="e05-stack" class="abs" style="left:90px;top:760px;width:900px;height:720px;transform:perspective(1500px) rotateX(14deg) rotateZ(-2deg);">')
N = 4
for i in range(N):  # i = 0 back ... N-1 front
    depth = N - 1 - i
    tm = "08:01" if i == 0 else "before 9:30"
    s.h(f'''<div id="e05-c{i}" class="glass ink abs" style="left:0;top:{430 - depth*176}px;width:900px;padding:32px 40px;backdrop-filter:none;-webkit-backdrop-filter:none;background:rgba(14,14,17,.92);transform:scale({1 - depth*0.045:.3f});transform-origin:50% 0%;opacity:{1 - depth*0.15:.2f};">
  <div style="display:flex;align-items:center;gap:14px;"><div class="dot" {'id="e05-dot"' if i == N-1 else ''}></div><div class="lbl" style="color:#F2F1ED;">SMARS</div><div class="sub" style="font-size:26px;margin-left:auto;">{tm}</div></div>
  <div class="lbl" style="color:#F2F1ED;font-size:48px;margin-top:14px;">Power Peg disabled</div></div>''')
s.h('</div>')
s.h('<div id="e05-badge" class="glass abs" style="left:800px;top:500px;padding:18px 26px;text-align:center;"><div id="e05-cnt" class="copy" style="font-size:64px;line-height:1;font-variant-numeric:tabular-nums;">0</div><div class="sub" style="font-size:26px;margin-top:4px;">unread</div></div>')
s.h('</div>')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("e05-copy", [("97", T("ninety"), ""), ("warning", T("warning"), ""), ("\n", None, ""), ("emails.", T("emails"), "")])
s.h('<div id="e05-sub" class="sub" style="margin-top:22px;">From 8:01 a.m.&nbsp;·&nbsp;before the 9:30 open&nbsp;·&nbsp;SEC ¶19</div></div>')
close_cam(s)
for i in range(N):
    s.focus_in(f"#e05-c{i}", T("ninety") - 0.2 + i * 0.42, dur=0.6, y=140, scale=0.94, blur=10)
s.j(f'const e5c = document.querySelector("#e05-cnt"), e5o = {{ v: 0 }}; tl.fromTo(e5o, {{ v: 0 }}, {{ v: 97, duration: 1.9, ease: "power2.out", onUpdate: () => {{ e5c.textContent = Math.round(e5o.v); }} }}, {s.at(T("ninety") - 0.1)});')
s.focus_in("#e05-badge", T("ninety") - 0.2)
s.fade_sub("#e05-sub", T("arrived"))
s.j('tl.fromTo("#e05-stack", { rotationX: 12, rotationZ: -2, transformPerspective: 1500, y: 30 }, { rotationX: 6, rotationZ: -2, transformPerspective: 1500, y: 0, duration: D, ease: "power1.out" }, 0);')
drift(s)

# ================================================================ e06 - OBSIDIAN halftone portrait, glowing eyes
s = S["e06"]; open_cam(s, "576px 1092px")
EY = [(460, 1089), (692, 1096)]
rails(s, extra='''
  <line id="e06-h1" x1="64" y1="1092" x2="1016" y2="1092" stroke="rgba(255,255,255,.12)" stroke-width="1"/>''')
s.h('<div class="abs" style="left:140px;top:1760px;width:800px;height:140px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.8),rgba(0,0,0,0));filter:blur(16px);" data-layout-ignore></div>')
s.h('<img id="e06-face" class="abs" src="assets/cutouts/worker-halftone.png" style="left:-210px;top:640px;width:1500px;height:1283px;image-rendering:pixelated;-webkit-mask-image:linear-gradient(to bottom,rgba(0,0,0,0) 0%,#000 14%);mask-image:linear-gradient(to bottom,rgba(0,0,0,0) 0%,#000 14%);" alt=""/>')
for i, (x, y) in enumerate(EY):
    s.h(f'<div id="e06-eye{i}" class="abs" style="left:{x-70}px;top:{y-70}px;width:140px;height:140px;border-radius:50%;mix-blend-mode:screen;background:radial-gradient(circle,#FFFFFF 0%,#FFFFFF 14%,rgba(255,236,230,.9) 24%,rgba(255,90,80,.38) 46%,rgba(255,40,40,0) 70%);" data-layout-ignore></div>')
for i, (top, left, tm) in enumerate([(860, 520, "08:01"), (1290, -60, "before 9:30")]):
    s.h(f'''<div id="e06-m{i}" class="glass ink abs" style="left:{left}px;top:{top}px;width:600px;padding:24px 28px;">
  <div style="display:flex;align-items:center;gap:14px;"><div class="dot"></div><div class="lbl" style="color:#F2F1ED;">SMARS</div><div class="sub" style="font-size:26px;margin-left:auto;">{tm}</div></div>
  <div class="lbl" style="color:#F2F1ED;font-size:32px;margin-top:10px;">Power Peg disabled</div><div class="sub" style="font-size:26px;margin-top:4px;">Unread</div></div>''')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("e06-copy", [("…and", T("and", 26), ""), ("nobody", T("nobody", 26), ""), ("\n", None, ""), ("acted", T("acted"), ""), ("on", T("on", 27), ""), ("them.", T("them"), "")])
s.h('</div>')
close_cam(s)
s.j('tl.fromTo("#e06-face", { y: 20 }, { y: -10, duration: D, ease: "none" }, 0);')
s.j('tl.fromTo(["#e06-eye0","#e06-eye1"], { opacity: 0.2, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.7, ease: "expo.out" }, 0);')
s.j(f'tl.to(["#e06-eye0","#e06-eye1"], {{ opacity: 0.7, duration: 0.06, yoyo: true, repeat: 3 }}, {s.at(T("acted"))});')
s.draw("#e06-h1", C5 + 0.1, 0.9)
s.j('tl.fromTo("#e06-m0", { x: 420 }, { x: -200, duration: D, ease: "power1.out" }, 0);')
s.j('tl.fromTo("#e06-m1", { x: -200 }, { x: 220, duration: D, ease: "power1.out" }, 0);')
s.j('tl.fromTo(["#e06-m0","#e06-m1"], { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.5, ease: "power2.out", stagger: 0.15 }, 0.15);')
s.j('tl.set(["#e06-m0","#e06-m1"], { filter: "none" }, 0.82);')
s.j(f'tl.to(["#e06-eye0","#e06-eye1"], {{ scale: 1.5, opacity: 1, duration: 0.3, ease: "power2.in" }}, {round(s.d - 0.3, 3)});')
drift(s, 1.0, 1.05)

# ================================================================ e07 - GRAPH continuous camera: sphere through 3 steps
s = S["e07"]
TRK = ("M 170 420 H 760 A 170 170 0 0 1 760 760 H 320 A 170 170 0 0 0 320 1100 H 760 "
       "A 90 90 0 0 1 760 1280 H 320 A 90 90 0 0 0 320 1460 H 760 A 90 90 0 0 1 760 1640 H 320 A 90 90 0 0 0 320 1820 H 760 "
       "A 170 170 0 0 1 760 2160 H 640 A 100 100 0 0 0 540 2260 V 2560")
WH = 3080
br = []
for k in range(8):
    x = 130 + k * 117
    br.append(f'<path id="e07-b{k}" d="M 540 2560 C 540 2680 {x} 2660 {x} 2820" fill="none" stroke="#C3121A" stroke-width="5" stroke-linecap="round"/>')
    br.append(f'<path d="M 540 2560 C 540 2680 {x} 2660 {x} 2820" fill="none" stroke="#0B0B0D" stroke-opacity=".25" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 10"/>')
def step(n, y):
    return (f'<svg class="abs" style="left:52px;top:{y-44}px;" width="88" height="88" data-layout-ignore><circle id="e07-s{n}c" cx="44" cy="44" r="40" fill="none" stroke="#111113" stroke-width="1.2"/></svg>'
            f'<div id="e07-s{n}" class="abs copy dark" style="left:52px;top:{y-44}px;width:88px;height:88px;font-size:40px;display:flex;align-items:center;justify-content:center;">{n}</div>')
s.h(f'''<div id="e07-cam" class="abs" style="left:0;top:0;width:1080px;height:{WH}px;transform-origin:540px 0px;">
  <div class="abs g-graph" style="left:-320px;top:-420px;width:1720px;height:3960px;"></div>
  <svg class="hair" width="1080" height="{WH}" style="height:{WH}px;" data-layout-ignore>
    <line x1="64" y1="0" x2="64" y2="{WH}" stroke="rgba(17,17,19,.35)" stroke-width="1"/>
    <line x1="1016" y1="0" x2="1016" y2="{WH}" stroke="rgba(17,17,19,.35)" stroke-width="1"/>
    <path id="e07-trk" d="{TRK}" fill="none" stroke="#0B0B0D" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
    <path id="e07-trail" d="{TRK}" fill="none" stroke="#C3121A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
    {"".join(br)}
  </svg>
  {step(1, 420)} {step(2, 1280)} {step(3, 2160)}
  <div id="e07-c1" class="glass light abs" style="left:600px;top:270px;padding:18px 24px;"><div class="lbl" style="color:#111113;font-size:32px;">09:30:00</div><div class="sub dark" style="font-size:26px;">Market opens</div></div>
  <div id="e07-c3" class="glass light abs" style="left:600px;top:2190px;padding:16px 22px;"><div class="lbl" style="color:#111113;font-size:32px;">Rollback&nbsp;↺</div><div class="sub dark" style="font-size:26px;">7 healthy servers</div></div>
  {"".join(f'<div id="e07-n{k}" class="abs lbl" style="left:{130 + k*117 - 42}px;top:2838px;width:84px;height:76px;border-radius:18px;display:flex;align-items:center;justify-content:center;color:#111113;font-size:30px;" data-glass>0{k+1}</div>' for k in range(8))}
  <div id="e07-shadow" class="abs" style="left:0;top:0;width:90px;height:26px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.42),rgba(0,0,0,0));filter:blur(4px);" data-layout-ignore></div>
  <div id="e07-ball" class="abs" style="left:0;top:0;width:66px;height:66px;border-radius:50%;background:radial-gradient(circle at 32% 28%,#FFB0A8 0%,#FF5A4E 12%,#D11A1A 34%,#7A0308 72%,#2A0002 100%);box-shadow:inset -6px -8px 14px rgba(0,0,0,.35);"></div>
</div>
<div id="e07-hud" class="glass light abs" style="left:64px;top:1290px;width:700px;padding:26px 32px;">
  <div id="e07-cnt" class="copy dark" style="font-size:96px;line-height:1;font-variant-numeric:tabular-nums;">0</div>
  <div class="sub dark" style="margin-top:10px;">executions&nbsp;·&nbsp;154 stocks&nbsp;·&nbsp;SEC ¶1</div></div>
<div id="e07-top" class="glass light abs" style="left:64px;top:230px;width:952px;height:200px;" data-layout-allow-overflow>''')
s.h('<div class="abs" style="left:34px;top:30px;">')
s.words("e07-q1", [("At", T("at", 27.9), ""), ("9:30,", T("nine", 27.9), ""), ("the", T("the", 29), ""), ("old", T("old"), ""), ("code", T("code", 29.5), ""), ("\n", None, ""), ("woke", T("woke"), ""), ("up.", T("up", 30), "")], dark=True, style="font-size:60px;")
s.h('</div><div class="abs" style="left:34px;top:30px;">')
s.words("e07-q2", [("…and", T("and", 30.5), ""), ("traded", T("traded"), ""), ("on", T("on", 31), ""), ("its", T("its", 31), ""), ("own,", T("own"), ""), ("\n", None, ""), ("four", T("four", 32), ""), ("million", T("million", 32), ""), ("times.", T("times"), "color:#C3121A;")], dark=True, style="font-size:60px;")
s.h('</div><div class="abs" style="left:34px;top:30px;">')
s.words("e07-q3", [("Engineers", T("engineers"), ""), ("rushed", T("rushed"), ""), ("a", T("a", 34.8), ""), ("fix…", T("fix"), "")], dark=True, style="font-size:60px;")
s.h('</div><div class="abs" style="left:34px;top:30px;">')
s.words("e07-q4", [("…the", T("but"), ""), ("rollback", T("rolling"), ""), ("spread", T("spread"), ""), ("it", T("it", 38), ""), ("\n", None, ""), ("to", T("to", 38.3), ""), ("all", T("all", 38.4), ""), ("eight.", T("eight", 38.5), "color:#C3121A;")], dark=True, style="font-size:60px;")
s.h('</div></div>')
L = lambda g: s.at(g)
q = [("#e07-q1", L(T("and", 30.5)) - 0.35), ("#e07-q2", L(T("engineers")) - 0.3), ("#e07-q3", L(T("but")) - 0.3)]
for sel, tout in q:
    s.j(f'tl.to("{sel}", {{ opacity: 0, y: -18, filter: "blur(6px)", duration: 0.3, ease: "power2.in" }}, {round(tout, 3)});')
pA, pB, pC = L(T("four", 32)) - 1.2, L(T("engineers")), L(T("rolling"))
s.j(f'''const raw = MotionPathPlugin.getRawPath("#e07-trk"); MotionPathPlugin.cacheRawPathMeasurements(raw);
      const ball = document.querySelector("#e07-ball"), sh = document.querySelector("#e07-shadow"), cam = document.querySelector("#e07-cam");
      const st = {{ p: 0, follow: 1 }};
      const put = () => {{
        const pt = MotionPathPlugin.getPositionOnPath(raw, st.p, false);
        gsap.set(ball, {{ x: pt.x - 33, y: pt.y - 33, rotation: st.p * 2600 }});
        gsap.set(sh, {{ x: pt.x - 45, y: pt.y + 18 }});
        gsap.set("#e07-trail", {{ drawSVG: "0% " + (st.p * 100).toFixed(3) + "%" }});
        const followY = Math.min(Math.max(pt.y - 880, 0), {WH} - 1920);
        const revealS = 0.72, revealY = 470 - 1000 * revealS;
        const s = 1 + (revealS - 1) * (1 - st.follow);
        gsap.set(cam, {{ y: -followY * st.follow + revealY * (1 - st.follow), scale: s, x: 0 }});
      }};
      put();
      tl.fromTo(st, {{ p: 0 }}, {{ p: 0.20, duration: {pA}, ease: "power1.inOut", onUpdate: put }}, 0);
      tl.to(st, {{ p: 0.62, duration: {round(pB - pA, 3)}, ease: "none", onUpdate: put }}, {pA});
      tl.to(st, {{ p: 0.86, duration: {round(pC - pB, 3)}, ease: "none", onUpdate: put }}, {pB});
      tl.to(st, {{ p: 1, duration: 1.3, ease: "power1.in", onUpdate: put }}, {pC});
      tl.to(st, {{ follow: 0, duration: 1.7, ease: "power3.inOut", onUpdate: put }}, {round(pC + 0.9, 3)});''')
s.j(f'const cnt = document.querySelector("#e07-cnt"), o = {{ v: 0 }}; tl.fromTo(o, {{ v: 0 }}, {{ v: 4000000, duration: 2.6, ease: "power2.out", onUpdate: () => {{ cnt.textContent = Math.round(o.v).toLocaleString("en-US"); }} }}, {round(pA + 0.1, 3)});')
s.j(f'tl.fromTo("#e07-hud", {{ opacity: 0, y: 40, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.8, ease: "power4.out" }}, {round(pA - 0.1, 3)});')
s.j(f'tl.to("#e07-hud", {{ opacity: 0, y: 40, filter: "blur(8px)", duration: 0.6, ease: "power2.in" }}, {round(pC + 0.6, 3)});')
s.j('tl.fromTo("#e07-c1", { opacity: 0, y: 24, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "power4.out" }, 0.15);')
s.j(f'tl.fromTo("#e07-c3", {{ opacity: 0, y: 24, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "power4.out" }}, {round(pC - 0.8, 3)});')
for n, t in [(1, 0.05), (2, pA), (3, pB + 0.4)]:
    s.j(f'tl.fromTo("#e07-s{n}c", {{ drawSVG: "0%" }}, {{ drawSVG: "100%", duration: 0.7, ease: "power2.inOut" }}, {round(t, 3)});')
tb = L(T("all", 38.4)) - 0.25
for k in range(8):
    s.j(f'tl.fromTo("#e07-b{k}", {{ drawSVG: "0%" }}, {{ drawSVG: "100%", duration: 0.45, ease: "power2.out" }}, {round(tb + k * 0.06, 3)});')
    s.j(f'tl.fromTo("#e07-n{k}", {{ backgroundColor: "rgba(255,255,255,.55)", color: "#111113" }}, {{ backgroundColor: "#C3121A", color: "#FFFFFF", duration: 0.2 }}, {round(tb + 0.3 + k * 0.06, 3)});')
s.j('tl.fromTo("#e07-top", { opacity: 0, y: -20, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "power4.out" }, 0);')
s.j('tl.set(["#e07-top", "#e07-c1"], { filter: "none" }, 0.8);')
s.j(f'tl.set("#e07-hud", {{ filter: "none" }}, {round(pA + 0.72, 3)});')
s.j(f'tl.set("#e07-c3", {{ filter: "none" }}, {round(pC - 0.18, 3)});')
entry_flip = True

# ================================================================ e10 - OBSIDIAN $460M, bills
s = S["e10"]; open_cam(s)
rails(s, extra='''
  <line id="e10-h1" x1="64" y1="700" x2="1016" y2="700" stroke="rgba(255,255,255,.12)" stroke-width="1"/>''')
s.h('<div id="e10-fg" class="cam">')
s.h('<div class="abs" style="left:170px;top:1290px;width:740px;height:130px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.85),rgba(0,0,0,0));filter:blur(14px);" data-layout-ignore></div>')
BWB = 700; BHB = round(BWB * 1452 / 3434)
for i, (dx, dy, rot) in enumerate([(-70, 40, -14), (0, 0, -2), (80, -30, 11)]):
    s.h(f'<div id="e10-bill{i}" class="abs" style="left:{190+dx}px;top:{900+dy}px;width:{BWB}px;height:{BHB}px;transform:rotate({rot}deg);"><img src="assets/cutouts/bill-100.png" style="width:{BWB}px;height:{BHB}px;display:block;filter:drop-shadow(0 30px 34px rgba(0,0,0,.75)) brightness(.86) saturate(.6);" alt=""/></div>')
s.h('</div>')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("e10-copy", [("When", T("when", 39), ""), ("it", T("it", 39.6), ""), ("stopped,", T("stopped"), ""), ("\n", None, ""), ("Knight", T("knight", 40), ""), ("had", T("had", 40.8), ""), ("lost", T("lost"), "")])
s.h('</div>')
s.h('<div id="e10-num" class="copy abs" style="left:80px;top:470px;font-size:118px;line-height:1;font-variant-numeric:tabular-nums;color:#F2F1ED;"><span style="color:#FF4A3D;">−$</span><span id="e10-cnt">0</span></div>')
s.h('<div id="e10-sub" class="sub abs" style="left:80px;top:610px;">1 August 2012&nbsp;·&nbsp;in about 45 minutes&nbsp;·&nbsp;SEC ¶1</div>')
close_cam(s)
s.j(f'const c10 = document.querySelector("#e10-cnt"), o10 = {{ v: 0 }}; tl.fromTo(o10, {{ v: 0 }}, {{ v: 460000000, duration: {round(T("dollars", 42) - T("four", 41), 3)}, ease: "power3.out", onUpdate: () => {{ c10.textContent = Math.round(o10.v).toLocaleString("en-US"); }} }}, {s.at(T("four", 41))});')
s.focus_in("#e10-num", T("four", 41) - 0.25, dur=0.6, y=30)
s.fade_sub("#e10-sub", T("dollars", 42))
s.draw("#e10-h1", T("lost") , 0.9)
for i, (r0, r1) in enumerate([(-10, -18), (-2, -3), (7, 15)]):
    s.focus_in(f"#e10-bill{i}", C7 + 0.15 + i * 0.12, dur=0.9, y=80, scale=0.9)
    s.j(f'tl.fromTo("#e10-bill{i}", {{ rotation: {r0}, xPercent: 0 }}, {{ rotation: {r1}, xPercent: {(i-1)*9}, duration: D, ease: "power1.out" }}, 0);')
s.j(f'tl.to("#e10-num", {{ scale: 1.04, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1, transformOrigin: "0% 50%" }}, {s.at(T("sixty"))});')
drift(s)

# ================================================================ e11 - CRIMSON no hacker, no villain + SEC card
s = S["e11"]; open_cam(s)
rails(s, extra='''
  <line id="e11-x1" x1="76" y1="318" x2="560" y2="318" stroke="#FF5A4E" stroke-width="3"/>
  <line id="e11-x2" x1="76" y1="420" x2="560" y2="420" stroke="#FF5A4E" stroke-width="3"/>''')
s.h('<div class="abs" style="left:80px;top:236px;width:900px;">')
s.words("e11-a", [("No", T("no", 44), ""), ("hacker.", T("hacker"), "")], style="font-size:84px;")
s.words("e11-b", [("No", T("no", 45), ""), ("villain.", T("villain"), "")], style="font-size:84px;margin-top:8px;")
s.h('</div>')
s.h('<div id="e11-fg" class="cam">')
s.h('''<div id="e11-card" class="paper abs" style="left:150px;top:640px;width:780px;padding:46px 54px 52px;transform:perspective(1600px) rotateY(-10deg) rotateX(6deg) rotateZ(1.5deg);">
  <div style="font-size:22px;letter-spacing:.08em;text-align:center;line-height:1.5;">UNITED STATES OF AMERICA<br/>Before the<br/>SECURITIES AND EXCHANGE COMMISSION</div>
  <div style="font-size:22px;text-align:center;margin-top:16px;">Release No. 70694&nbsp;/&nbsp;October 16, 2013</div>
  <div style="height:1px;background:#1A1A1A;opacity:.4;margin:26px 0;"></div>
  <div style="font-size:31px;line-height:1.55;"><b>41.</b>&nbsp;… <span style="position:relative;white-space:nowrap;">a written procedure<span id="e11-hl" style="position:absolute;left:-4px;right:-4px;top:8px;bottom:2px;background:rgba(195,18,26,.28);transform-origin:0 50%;"></span></span> requiring a <span style="position:relative;">simple double-check<span id="e11-hl2" style="position:absolute;left:-4px;right:-4px;top:8px;bottom:2px;background:rgba(195,18,26,.28);transform-origin:0 50%;"></span></span> of the deployment … could have identified that a server had been missed and averted the events of August 1.</div>
</div>''')
s.h('<div id="e11-cap" class="sub abs" style="left:150px;top:1490px;">Typeset from SEC Release 34-70694, ¶41 (verbatim)</div>')
s.h('</div>')
close_cam(s)
s.draw("#e11-x1", T("hacker") + 0.35, 0.4, mid=False, ease="power2.out")
s.draw("#e11-x2", T("villain") + 0.35, 0.4, mid=False, ease="power2.out")
s.focus_in("#e11-card", C8 - 0.2, dur=1.0, y=90, scale=0.88)
s.j(f'tl.fromTo("#e11-card", {{ rotationY: -16, rotationX: 6, rotationZ: 1.5, transformPerspective: 1600 }}, {{ rotationY: -6, rotationX: 6, rotationZ: 1.5, transformPerspective: 1600, duration: D, ease: "power1.out" }}, 0);')
s.j(f'tl.fromTo(["#e11-hl","#e11-hl2"], {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "power3.out", stagger: 0.3 }}, {s.at(T("villain") + 0.2)});')
s.fade_sub("#e11-cap", C8 + 0.6, 0.5)
drift(s)

# ================================================================ e12 - OBSIDIAN loop: tiny blade, LED, converge, push into crimson
s = S["e12"]
BW2 = 320; BH2 = round(BW2 * 1095 / 950); BX2, BY2 = 540 - BW2 // 2, 980 - BH2 // 2
LX, LY = BX2 + round(100 * BW2 / 950), BY2 + round(74 * BW2 / 950)
open_cam(s, f"{LX}px {LY}px")
circ = "".join(f'<circle id="e12-c{i}" cx="{LX}" cy="{LY}" r="{r}" fill="none" stroke="rgba(255,255,255,{a})" stroke-width="1"/>' for i, (r, a) in enumerate([(90, .3), (180, .2), (300, .14), (460, .09), (650, .06)]))
rails(s, extra=f'''
  <line id="e12-h" x1="64" y1="{LY}" x2="1016" y2="{LY}" stroke="rgba(255,255,255,.10)" stroke-width="1"/>
  <line id="e12-v" x1="{LX}" y1="200" x2="{LX}" y2="1720" stroke="rgba(255,255,255,.10)" stroke-width="1"/>{circ}''')
s.h(f'<div class="abs" style="left:{BX2-30}px;top:{BY2+BH2-26}px;width:{BW2+60}px;height:70px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.85),rgba(0,0,0,0));filter:blur(10px);" data-layout-ignore></div>')
s.h(f'<img id="e12-blade" class="abs" src="assets/cutouts/blade.png" style="left:{BX2}px;top:{BY2}px;width:{BW2}px;height:{BH2}px;filter:drop-shadow(0 26px 30px rgba(0,0,0,.8)) brightness(.7);" alt=""/>')
s.h(f'<img class="abs" src="assets/cutouts/blade.png" style="left:{BX2}px;top:{BY2+BH2+6}px;width:{BW2}px;height:{BH2}px;transform:scaleY(-1);opacity:.12;-webkit-mask-image:linear-gradient(to top,rgba(0,0,0,.8),rgba(0,0,0,0) 40%);mask-image:linear-gradient(to top,rgba(0,0,0,.8),rgba(0,0,0,0) 40%);" alt="" data-layout-ignore/>')
s.h(f'<div id="e12-led" class="abs" style="left:{LX-22}px;top:{LY-22}px;width:44px;height:44px;border-radius:50%;background:radial-gradient(circle,#FFF 0%,#FF6A5E 32%,rgba(255,40,40,0) 70%);mix-blend-mode:screen;" data-layout-ignore></div>')
s.h('<div class="abs" style="left:80px;top:236px;width:920px;">')
s.words("e12-copy", [("The", T("the", 46.9), ""), ("most", T("most"), ""), ("dangerous", T("dangerous"), "color:#FF4A3D;"), ("\n", None, ""), ("thing", T("thing"), ""), ("in", T("in", 48), ""), ("a", T("a", 48.3), ""), ("company", T("company"), ""), ("is…", T("is", 48.8), "")])
s.h('</div>')
close_cam(s)
s.h('<div id="e12-fill" class="abs g-crimson" style="inset:0;opacity:0;" data-layout-ignore></div>')
s.j(f'tl.fromTo([{",".join(f"{chr(34)}#e12-c{i}{chr(34)}" for i in range(5))}], {{ drawSVG: "0%", scale: 1.25, transformOrigin: "50% 50%" }}, {{ drawSVG: "100%", scale: 1, duration: 1.4, ease: "power3.inOut", stagger: 0.1 }}, 0.25);')
s.j(f'tl.to([{",".join(f"{chr(34)}#e12-c{i}{chr(34)}" for i in range(5))}], {{ scale: 0.55, transformOrigin: "50% 50%", duration: 1.1, ease: "power2.in", stagger: 0.05 }}, {round(s.d - 1.4, 3)});')
s.draw("#e12-h, #e12-v", C9 + 0.2, 1.0)
s.j('tl.fromTo("#e12-blade", { y: 16 }, { y: -6, duration: D, ease: "power1.out" }, 0);')
s.j('tl.fromTo("#e12-led", { scale: 0.6, opacity: 0.6 }, { scale: 1.3, opacity: 1, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: 2 }, 0.2);')
s.j(f'tl.to("#{s.sid}-cam", {{ scale: 16, duration: 0.5, ease: "expo.in" }}, {round(s.d - 0.5, 3)});')
s.j(f'tl.to("#e12-led", {{ scale: 6, duration: 0.5, ease: "expo.in" }}, {round(s.d - 0.5, 3)});')
s.j(f'tl.to("#e12-fill", {{ opacity: 1, duration: 0.22, ease: "power1.in" }}, {round(s.d - 0.24, 3)});')
s.j('tl.fromTo("#e12-drift", { scale: 1 }, { scale: 1.08, duration: D, ease: "power1.in" }, 0);')

# ---------------------------------------------------------------- transitions per shot
FOCAL = {"e01": (855, 690, 10), "e03": (897, 1200, 7), "e05": (136, 1232, 14)}
for sid, g, a, b, ein, eout in SHOTS:
    s = S[sid]
    if ein != "flip" or True:
        entry(s, ein)
    if eout in ("zoom", "dof", "drift"):
        exit_(s, eout, FOCAL.get(sid))
os.makedirs(os.path.join(P, "assets", "cards"), exist_ok=True)
W("assets/cards/earn.css", CSS)
NOTES = {"e01": "beat 1 hook", "e02": "beat 2 NYSE 1 in 10", "e03": "beat 3 eight servers", "e04": "beat 4 Power Peg", "e05": "beat 5 97 emails",
         "e06": "beat 6 halftone", "e07": "beats 7-9 continuous", "e10": "beat 10 $460M", "e11": "beat 11 no hacker + SEC", "e12": "beat 12 loop"}
mounts = []
for i, (sid, g, a, b, ein, eout) in enumerate(SHOTS):
    W(f"compositions/{sid}.html", S[sid].render(NOTES[sid]))
    mounts.append(f'      <div id="m-{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="{1 + i % 2}" data-width="1080" data-height="1920" style="z-index:{i + 2}"></div>')
audio = open(os.path.join(P, "audio-mounts-v4.html"), encoding="utf8").read() if os.path.exists(os.path.join(P, "audio-mounts-v4.html")) else \
    f'      <audio id="a-vo" src="vo/vo.mp3" data-start="0" data-track-index="20" data-volume="1"></audio>'
INDEX = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- Knight Capital v4 - EarnEdits studio noir - 1080x1920 - {TOTAL}s. Generated by tools/build_reel_v4.py. v3: storyboard/v3-archive/ -->
    <link rel="stylesheet" href="theme.css" />
    <link rel="stylesheet" href="assets/cards/earn.css" />
    <script src="vendor/gsap/gsap.min.js"></script>
    <script src="vendor/gsap/DrawSVGPlugin.min.js"></script>
    <script src="vendor/gsap/MotionPathPlugin.min.js"></script>
    <script>gsap.registerPlugin(DrawSVGPlugin, MotionPathPlugin);</script>
    <style>#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #050507; }}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(mounts)}
      <div class="safe-guide" data-layout-ignore></div>
{audio}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, {TOTAL});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
W("index.html", INDEX)
json.dump({"total": TOTAL, "cuts": {"C1": C1, "C2": C2, "C3": C3, "C4": C4, "C5": C5, "C6": C6, "C7": C7, "C8": C8, "C9": C9},
           "shots": [{"id": a, "start": c, "end": d, "in": e, "out": f} for a, g, c, d, e, f in SHOTS],
           "words": {k: T(k, t) for k, t in [("sixty", 0), ("nine", 27.9), ("eight", 38.5), ("all", 38.4), ("rolling", 0), ("skipped", 0), ("switch", 0), ("power", 0)]}},
          open(os.path.join(P, "storyboard", "v4-cuts.json"), "w"), indent=1)
print("v4 written", TOTAL, "cuts", C1, C2, C3, C4, C5, C6, C7, C8, C9)
