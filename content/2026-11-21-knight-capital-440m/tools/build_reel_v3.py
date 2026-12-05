# Knight Capital · v3 (Christopher VO, two-sided transitions, real-media variety, order-routing spiral).
# Cue times are GLOBAL seconds from vo/words.json. Scenes overlap by OV seconds across every cut on
# alternating tracks; the incoming scene sits on top and carries the two-sided entry, the outgoing
# scene carries the matching exit in its last OV seconds.
import sys, os, re, json, math
P = sys.argv[1]
C = lambda *p: os.path.join(P, *p)
outline_d = re.search(r'd="([^"]+)"', open(C("assets", "cutouts", "trader-outline.svg"), encoding="utf-8").read()).group(1)
TW, TH = 2507, 2916
OV = 0.25
CUTS = [0.00, 2.95, 6.55, 11.95, 17.90, 26.05, 34.30, 40.10, 47.65, 54.85, 59.10, 63.35, 69.75]
# transition INTO scene n (n>=2): kind and options
TRANS = {2: "whipL", 3: "sweep", 4: "zoom", 5: "zoom8", 6: "flashW", 7: "flashR", 8: "whipU", 9: "whipR", 10: "zoomR", 11: "sweepClip", 12: "zoom"}
# exits mirror the next scene's entry
EXIT = {n - 1: k for n, k in TRANS.items()}
EXIT[12] = "zoom"  # loop: push into the thesis, scene 1 bursts out

GRAIN = '''<svg class="grain-layer" id="{id}-grain" width="1200" height="2040" data-layout-ignore>
  <filter id="{id}-noise"><feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" stitchTiles="stitch"/></filter>
  <rect width="100%" height="100%" filter="url(#{id}-noise)"/></svg>'''
FILM = '<div class="filmframe" data-layout-ignore><div class="fb-l">KCG // SEC 34-70694 // REEL 01</div><div class="fb-r">ARCHIVAL // 9:16</div></div>'

ENTRY_JS = {
  "whipL": 'tl.fromTo("#{s}-cam",{{x:900,filter:"blur(16px)",scaleX:1.12}},{{x:0,filter:"blur(0px)",scaleX:1,duration:{ov},ease:"expo.out"}},0);',
  "whipR": 'tl.fromTo("#{s}-cam",{{x:-900,filter:"blur(16px)",scaleX:1.12}},{{x:0,filter:"blur(0px)",scaleX:1,duration:{ov},ease:"expo.out"}},0);',
  "whipU": 'tl.fromTo("#{s}-cam",{{y:1500,filter:"blur(16px)",scaleY:1.12}},{{y:0,filter:"blur(0px)",scaleY:1,duration:{ov},ease:"expo.out"}},0);',
  "zoom":  'tl.fromTo("#{s}-cam",{{scale:1.9,opacity:0.2,filter:"blur(10px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:{ov},ease:"expo.out"}},0);',
  "zoomR": 'tl.fromTo("#{s}-cam",{{scale:1.9,opacity:0.2,filter:"blur(10px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:{ov},ease:"expo.out"}},0);',
  "zoom8": 'tl.fromTo("#{s}-cam",{{scale:2.6,opacity:0.25,filter:"blur(8px)",transformOrigin:"80% 84%"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:0.6,ease:"expo.out"}},0);',
  "flashW": 'tl.set("#{s}-flash",{{opacity:1,backgroundColor:"#FFFFFF"}},0); tl.set("#{s}-flash",{{backgroundColor:"#DC2626"}},0.067); tl.set("#{s}-flash",{{opacity:0}},0.1); tl.fromTo("#{s}-cam",{{scale:1.5}},{{scale:1,duration:0.45,ease:"expo.out"}},0);',
  "flashR": 'tl.set("#{s}-flash",{{opacity:1,backgroundColor:"#DC2626"}},0); tl.set("#{s}-flash",{{backgroundColor:"#FFFFFF"}},0.033); tl.set("#{s}-flash",{{opacity:0}},0.1); tl.fromTo("#{s}-cam",{{scale:1.4}},{{scale:1,duration:0.45,ease:"expo.out"}},0);',
  "sweep": 'tl.fromTo("#{s}-sweep",{{x:1250}},{{x:-1700,duration:0.55,ease:"power2.inOut"}},0); tl.fromTo("#{s}-cam",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:0.38,ease:"power2.inOut"}},0.06);',
  "sweepClip": 'tl.fromTo("#{s}-sweep",{{x:1250}},{{x:-1700,duration:0.55,ease:"power2.inOut"}},0); tl.fromTo("#{s}-cam",{{clipPath:"inset(0 0 0 100%)"}},{{clipPath:"inset(0 0 0 0%)",duration:0.38,ease:"power2.inOut"}},0.06);',
}
EXIT_JS = {
  "whipL": 'tl.to("#{s}-cam",{{x:-900,filter:"blur(16px)",scaleX:1.12,duration:0.22,ease:"power3.in"}},D-0.22);',
  "whipR": 'tl.to("#{s}-cam",{{x:900,filter:"blur(16px)",scaleX:1.12,duration:0.22,ease:"power3.in"}},D-0.22);',
  "whipU": 'tl.to("#{s}-cam",{{y:-1500,filter:"blur(16px)",scaleY:1.12,duration:0.22,ease:"power3.in"}},D-0.22);',
  "zoom":  'tl.to("#{s}-cam",{{scale:3.2,filter:"blur(8px)",duration:0.3,ease:"power3.in"}},D-0.3);',
  "zoomR": 'tl.to("#{s}-cam",{{scale:3.2,filter:"blur(8px)",duration:0.3,ease:"power3.in",transformOrigin:"80% 84%"}},D-0.3);',
  "zoom8": 'tl.to("#{s}-cam",{{scale:3.2,duration:0.32,ease:"power3.in",transformOrigin:"80% 84%"}},D-0.32);',
  "flashW": 'tl.to("#{s}-cam",{{scale:3.2,duration:0.3,ease:"power3.in",transformOrigin:"80% 84%"}},D-0.3);',
  "flashR": 'tl.to("#{s}-cam",{{scale:1.6,filter:"blur(6px)",duration:0.3,ease:"power3.in"}},D-0.3);',
  "sweep": 'tl.to("#{s}-cam",{{x:-120,duration:0.4,ease:"power2.in"}},D-0.4);',
  "sweepClip": 'tl.to("#{s}-cam",{{x:-120,duration:0.4,ease:"power2.in"}},D-0.4);',
}
SWEEP_HTML = {
  "sweep": '<img id="{s}-sweep" src="assets/plates/paper-sec.jpg" data-layout-ignore style="position:absolute;top:-60px;left:0;width:1500px;height:2040px;object-fit:cover;z-index:9;transform:rotate(4deg);box-shadow:-40px 0 80px rgba(0,0,0,.8),40px 0 80px rgba(0,0,0,.8);" alt=""/>',
  "sweepClip": '<img id="{s}-sweep" src="assets/cutouts/clipping-paper.png" data-layout-ignore style="position:absolute;top:-80px;left:0;width:1500px;height:2080px;object-fit:fill;z-index:9;transform:rotate(-5deg);filter:drop-shadow(0 0 60px rgba(0,0,0,.9));" alt=""/>',
}

def wrap(n, mode, body, js, paper=False):
    s = f"s{n:02d}"; start = CUTS[n - 1] - (OV if n > 1 else 0); end = CUTS[n]
    D = end - start
    entry = TRANS.get(n); exit_ = EXIT.get(n)
    if n == 1:  # loop landing: frame 0 already composed, short settle from a slight offset
        entry_js = f'tl.fromTo("#{s}-cam",{{scale:1.6,filter:"blur(8px)"}},{{scale:1,filter:"blur(0px)",duration:0.35,ease:"expo.out"}},0);'
    else:
        entry_js = ENTRY_JS[entry].format(s=s, ov=OV)
    exit_js = EXIT_JS[exit_].format(s=s) if exit_ else ""
    sweep = SWEEP_HTML.get(entry, "").format(s=s)
    over = "" if paper else f'<div class="layer-overlays" data-layout-ignore><div class="vignette"></div>{GRAIN.format(id=s)}</div>'
    grain = "" if paper else f'for (let i = 0; i < Math.ceil(D * 12); i++) tl.set("#{s}-grain", {{ x: ((i * 37) % 50) - 25, y: ((i * 53) % 50) - 25 }}, i / 12);'
    sid = f"scene-{n:02d}"
    return start, end, f'''<template>
  <!-- Knight v3 · {sid} · global {start:.2f}-{end:.2f}s · in: {entry or "loop"} · out: {exit_} · generated by tools/build_reel_v3.py -->
  <div class="stage {mode}" id="{s}-stage" data-composition-id="{sid}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <div id="{s}-cam" style="position:absolute;inset:0;">{body}
    </div>
    {over}
    {FILM}
    {sweep}
    <div id="{s}-flash" data-layout-ignore style="position:absolute;inset:0;z-index:10;opacity:0;background:#000;"></div>
  </div>
  <script>
    (function () {{
      const D = {D:.3f}, S0 = {start:.3f};
      const at = (g) => Math.max(0, +(g - S0).toFixed(3));
      const tl = gsap.timeline({{ paused: true }});
      const count = (sel, from, to, t0, dur, fmt) => {{ const o = {{ v: from }}; const el = document.querySelector(sel);
        tl.fromTo(o, {{ v: from }}, {{ v: to, duration: dur, ease: "power2.out", onUpdate: () => {{ el.textContent = fmt(o.v); }} }}, t0); }};
      {grain}
      {entry_js}
      {js}
      {exit_js}
      tl.set({{}}, {{}}, D);
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
'''

def plate(pid, src, extra="", inset=40):
    return f'<div class="layer-bg"><img id="{pid}" src="{src}" style="position:absolute;inset:-{inset}px;width:{1080+2*inset}px;height:{1920+2*inset}px;object-fit:cover;" alt=""/>{extra}</div>'

def paper_card(cid, head, text, left=64, top=640, width=820, rot="rotateY(-12deg) rotateX(6deg) rotateZ(-2.5deg)", size=44):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;perspective:1600px;">'
            f'<div id="{cid}" class="paper-card" style="width:{width}px;transform:{rot};"><div class="pc-head">{head}</div>'
            f'<p style="font-size:{size}px;">{text}</p></div></div>')

BAYS = {1: (290, 356), 2: (688, 356), 3: (290, 680), 4: (688, 680), 5: (290, 1137), 6: (688, 1137), 7: (290, 1462), 8: (688, 1462)}
BW, BH = 345, 318
def rack(prefix, labels=True):
    glows = "".join(f'<div class="bay-glow" id="{prefix}-g{i}" style="left:{x}px;top:{y}px;width:{BW}px;height:{BH}px;"></div>'
                    f'<div class="bay-red" id="{prefix}-r{i}" style="left:{x}px;top:{y}px;width:{BW}px;height:{BH}px;"></div>' for i, (x, y) in BAYS.items())
    chips = "".join(f'<div class="bay-chip" id="{prefix}-c{i}" style="left:{x+18}px;top:{y+BH-64}px;">0{i}</div>' for i, (x, y) in BAYS.items()) if labels else ""
    return (f'<div class="layer-bg"><div id="{prefix}-rack" style="position:absolute;inset:0;">'
            f'<img src="assets/plates/server-rack.jpg" style="position:absolute;inset:-40px;width:1160px;height:2000px;object-fit:cover;" alt=""/>{glows}{chips}'
            f'<svg style="position:absolute;inset:0;width:1080px;height:1920px;" data-layout-ignore><rect id="{prefix}-box8" x="{BAYS[8][0]-4}" y="{BAYS[8][1]-4}" width="{BW+8}" height="{BH+8}" rx="6" fill="none" stroke="#FF2E2E" stroke-width="6" stroke-dasharray="18 10" style="filter:drop-shadow(0 0 12px #FF2E2E)"/></svg>'
            f'</div></div>')

S = {}
# 01 · HOOK (approved hero-01)
tw = 1240; th = round(tw * TH / TW); tx, ty = 20, 560
S[1] = ("bg-obsidian", f'''
{plate("s01-floor", "assets/plates/floor-crimson.jpg", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,7,9,.55) 0%,rgba(7,7,9,0) 28%,rgba(7,7,9,0) 55%,rgba(7,7,9,.85) 100%);"></div>')}
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:470px;">
  <div id="s01-num" class="hero-num" style="font-size:300px;" data-layout-allow-occlusion>45:00</div>
</div>
<div class="layer-cutout">
  <img id="s01-trader" class="cutout-subject" src="assets/cutouts/trader-final.png" style="left:{tx}px;top:{ty}px;width:{tw}px;height:{th}px;" alt=""/>
  <svg id="s01-sil" viewBox="0 0 {TW} {TH}" style="position:absolute;left:{tx}px;top:{ty}px;width:{tw}px;height:{th}px;overflow:visible;" data-layout-ignore>
    <path id="s01-silpath" d="{outline_d}" fill="none" stroke="#FF2E2E" stroke-width="7" vector-effect="non-scaling-stroke" stroke-linejoin="round" style="filter:drop-shadow(0 0 10px rgba(255,46,46,.9));"/>
  </svg>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:flex-start;">
  <div id="s01-tag" class="forensic-tag" style="color:#F3F2EE;">NYSE // 01 AUG 2012 // 09:30 ET</div>
</div></div>''', '''
tl.fromTo("#s01-floor",{scale:1.0,y:0},{scale:1.06,y:-24,duration:D,ease:"none"},0);
tl.to("#s01-num",{scale:1.05,duration:.12,yoyo:true,repeat:1},at(0.53));
tl.fromTo(["#s01-trader","#s01-sil"],{x:0},{x:-34,duration:D,ease:"none"},0);
tl.fromTo("#s01-silpath",{drawSVG:"0%"},{drawSVG:"100%",duration:1.5,ease:"power2.inOut"},0.1);
''')

# 02 · $3.5B
bills2 = "".join(f'<img class="s02-bill" src="assets/cutouts/bill-100.png" style="position:absolute;left:{x}px;top:{y}px;width:720px;transform-origin:50% 170%;filter:drop-shadow(0 30px 40px rgba(0,0,0,.85));" alt=""/>'
                 for x, y in [(-150, 1420), (10, 1360), (180, 1330), (350, 1360), (520, 1420)])
S[2] = ("bg-obsidian", f'''
{plate("s02-cash", "assets/plates/cash-dark.jpg")}
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:420px;">
  <div id="s02-num" class="hero-num" style="font-size:330px;color:#F3F2EE;" data-layout-allow-occlusion>$0.0B</div>
</div>
<div class="layer-cutout">{bills2}</div>
<div class="layer-ui">
  <div class="safe-frame" style="justify-content:flex-start;"><div id="s02-tag" class="forensic-tag" style="color:#F3F2EE;">ONE COMPUTER // NET LONG // SEC ¶17</div></div>
  <div style="position:absolute;left:150px;top:900px;perspective:1400px;"><div id="s02-strip" class="paper-strip" style="transform:rotateZ(-4deg) rotateY(-10deg);">…that nobody asked for.</div></div>
</div>''', '''
tl.fromTo("#s02-cash",{scale:1.1,y:0},{scale:1.0,y:30,duration:D,ease:"none"},0);
count("#s02-num",0,3.5,at(2.98),0.95,v=>"$"+v.toFixed(1)+"B");
tl.to("#s02-num",{color:"#FF2E2E",duration:.2},at(3.95));
tl.fromTo(".s02-bill",{y:520,rotation:0},{y:0,rotation:(i)=>[-34,-17,0,17,34][i],duration:.8,ease:"power4.out",stagger:.07},at(3.3));
tl.fromTo("#s02-strip",{x:-700,opacity:0},{x:0,opacity:1,duration:.5,ease:"power4.out"},at(4.95));
''')

# 03 · 1 in 10: NYSE pediment (new plate)
S[3] = ("bg-obsidian", f'''
{plate("s03-ped", "assets/plates/nyse-pediment.jpg", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,7,9,.15),rgba(7,7,9,.0) 40%,rgba(7,7,9,.85));"></div>')}
<div class="layer-type-back" style="display:flex;flex-direction:column;justify-content:flex-start;align-items:center;padding-top:880px;">
  <div id="s03-a" class="hero-num" style="font-size:250px;color:#F3F2EE;" data-layout-allow-occlusion>1 IN 10</div>
  <div id="s03-b" class="hero-num" style="font-size:82px;color:#FF2E2E;letter-spacing:-.01em;margin-top:24px;" data-layout-allow-occlusion>U.S. STOCK TRADES</div>
</div>
<div class="layer-ui">
  <div class="safe-frame" style="justify-content:flex-start;"><div id="s03-tag" class="forensic-tag" style="color:#F3F2EE;">AUG 01 2012 // KNIGHT CAPITAL AMERICAS</div></div>
  {paper_card("s03-card", "SEC RELEASE No. 34-70694 &nbsp;·&nbsp; ¶11", "Knight’s trading “generally represented <span class='hl'>approximately ten percent</span> of all trading in listed U.S. equity securities.”", left=120, top=1270, width=780, rot="rotateY(10deg) rotateX(5deg) rotateZ(2deg)", size=34)}
</div>''', '''
tl.fromTo("#s03-ped",{scale:1.12,y:40},{scale:1.0,y:0,duration:D,ease:"none"},0);
tl.fromTo("#s03-tag",{opacity:0,y:-16},{opacity:1,y:0,duration:.35},at(6.63));
tl.fromTo("#s03-a",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.45,ease:"expo.out"},at(9.52));
tl.fromTo("#s03-b",{opacity:0,y:30},{opacity:1,y:0,duration:.4},at(10.66));
tl.fromTo("#s03-card",{y:400,opacity:0},{y:0,opacity:1,duration:.7,ease:"power4.out"},at(8.5));
tl.fromTo("#s03-card",{rotationY:10},{rotationY:5,duration:3,ease:"none"},at(8.5));
''')

# 04 · deployment, one skipped (rack wide)
S[4] = ("bg-obsidian", f'''
{rack("s04")}
<div class="layer-ui">
  <div class="safe-frame" style="justify-content:flex-start;"><div id="s04-tag" class="forensic-tag" style="color:#F3F2EE;">27 JUL 2012 → NEW CODE, SERVER BY SERVER</div></div>
  {paper_card("s04-card", "SEC RELEASE No. 34-70694 &nbsp;·&nbsp; ¶15", "“…one of Knight’s technicians <span class='hl'>did not copy the new code to one of the eight SMARS computer servers.</span>”", left=64, top=300, width=820, size=40)}
  <div id="s04-skip" class="red-chip" style="position:absolute;left:600px;top:1376px;">SERVER 08 · SKIPPED</div>
</div>''', '''
tl.fromTo("#s04-rack",{scale:1.0},{scale:1.06,duration:D,ease:"none",transformOrigin:"64% 80%"},0);
tl.fromTo("#s04-tag",{opacity:0},{opacity:1,duration:.3},0.3);
tl.set("#s04-c8",{opacity:0},0);
for(let i=1;i<=7;i++){ const t=at(14.14)+(i-1)*0.18;
  tl.fromTo("#s04-g"+i,{opacity:0},{opacity:1,duration:.15},t);
  tl.fromTo("#s04-c"+i,{opacity:0,scale:1.4},{opacity:1,scale:1,duration:.2,ease:"back.out(2)"},t); }
tl.fromTo("#s04-card",{x:-900,opacity:0},{x:0,opacity:1,duration:.6,ease:"power4.out"},at(13.3));
tl.fromTo("#s04-box8",{drawSVG:"0%"},{drawSVG:"100%",duration:.6,ease:"power2.inOut"},at(16.72));
tl.fromTo("#s04-skip",{opacity:0,x:40},{opacity:1,x:0,duration:.25},at(17.16));
''')

# 05 · Power Peg (approved hero-05, bursts out of bay 08)
S[5] = ("bg-obsidian", f'''
{rack("s05", labels=False)}
<div class="layer-type-back" style="display:flex;justify-content:flex-start;align-items:flex-start;padding:250px 0 0 40px;">
  <div id="s05-08" class="hero-num" style="font-size:560px;color:rgba(255,46,46,.92);" data-layout-allow-occlusion>08</div>
</div>
<div class="layer-ui">
  {paper_card("s05-card", "SEC RELEASE No. 34-70694 &nbsp;·&nbsp; ¶13–14", "In 2003 Knight stopped using “Power Peg.” The new code <span class='hl' id='s05-hl'>“repurposed a flag that was formerly used to activate the Power Peg code.”</span>", top=640, size=40)}
  <div id="s05-label" class="red-chip" style="position:absolute;left:330px;top:1376px;">POWER PEG · DORMANT SINCE 2003</div>
</div>''', '''
tl.set("#s05-r8",{opacity:1},0); tl.set("#s05-box8",{drawSVG:"100%"},0);
tl.fromTo("#s05-r8",{opacity:.35},{opacity:1,duration:.35,repeat:15,yoyo:true,ease:"sine.inOut"},0.1);
tl.fromTo("#s05-08",{opacity:0,x:-80},{opacity:1,x:0,duration:.5,ease:"expo.out"},at(18.39));
tl.fromTo("#s05-label",{opacity:0,y:20},{opacity:1,y:0,duration:.3},at(20.46));
tl.fromTo("#s05-card",{y:300,opacity:0},{y:0,opacity:1,duration:.7,ease:"power4.out"},at(22.33));
tl.fromTo("#s05-card",{rotationY:-12},{rotationY:-6,duration:3,ease:"none"},at(22.33));
tl.fromTo("#s05-hl",{backgroundSize:"0% 100%"},{backgroundSize:"100% 100%",duration:.7,ease:"power2.out"},at(24.2));
tl.fromTo("#s05-rack",{x:0},{x:-30,duration:D,ease:"none"},0);
''')

# 06 · 97 warnings (approved hero-06): bursts out of 08 into 08:01 after a white/crimson flash
MK = lambda i, txt, kind: (f'<span class="mk" style="white-space:nowrap;">{txt}<svg viewBox="0 0 100 30" preserveAspectRatio="none" class="mk-svg" data-layout-ignore>'
    + (f'<path id="s06-m{i}" d="M2 24 C 20 27, 45 21, 70 25 S 95 23, 99 22" />' if kind == "u" else
       f'<path id="s06-m{i}" d="M50 2 C 85 0, 101 8, 99 16 C 97 27, 60 30, 30 28 C 6 26, -1 18, 3 10 C 8 3, 30 1, 58 4" />')
    + '</svg></span>')
S[6] = ("bg-graph", f'''
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:300px;">
  <div id="s06-801" class="hero-num" style="position:absolute;top:330px;font-size:400px;color:#141417;text-shadow:none;" data-layout-allow-occlusion>08:01</div>
  <div id="s06-97" class="hero-num" style="font-size:620px;color:#B91C1C;text-shadow:none;" data-layout-allow-occlusion>97</div>
</div>
<div class="layer-ui">
  <div style="position:absolute;left:70px;top:620px;perspective:1800px;">
    <div id="s06-page" class="sec-page" style="transform:rotateX(9deg) rotateY(9deg) rotateZ(2.2deg);">
      <div class="sp-h">BNET Reject E-mail Messages</div>
      <p><b>19.</b>&nbsp;&nbsp;On August 1, Knight also received orders eligible for the RLP but that were designated for pre-market trading. SMARS processed these orders and, beginning at approximately 8:01 a.m. ET, an internal system at Knight generated automated e-mail messages (called “BNET rejects”) that referenced SMARS and identified an error described as {MK(1, "“Power Peg disabled.”", "c")} Knight’s system sent {MK(2, "97 of these e-mail messages", "u")} to a group of Knight personnel before the 9:30 a.m. market open. Knight did not design these types of messages to be system alerts, and Knight personnel generally did not review them when they were received.</p>
      <div class="sp-foot">Release No. 70694 &nbsp;/&nbsp; File No. 3-15570 &nbsp;·&nbsp; 6</div>
      <div id="s06-stamp" class="rubber-stamp">UNREVIEWED</div>
    </div>
  </div>
  <div id="s06-tag" class="forensic-tag" style="position:absolute;left:64px;top:224px;color:var(--paper-ink);">SEC ORDER ¶19 // 08:01 → 09:30 ET</div>
</div>''', '''
tl.set("#s06-97",{opacity:0},0);
tl.fromTo("#s06-801",{scale:2.4},{scale:1,duration:.6,ease:"expo.out"},0);
tl.fromTo("#s06-page",{y:420,opacity:0,rotationX:22},{y:0,opacity:1,rotationX:9,duration:.75,ease:"power4.out"},at(27.6));
tl.fromTo("#s06-page",{rotationY:12,y:0},{rotationY:3,y:-50,duration:D-at(27.6),ease:"none",immediateRender:false},at(28.35));
tl.fromTo("#s06-801",{y:0},{y:40,duration:3,ease:"none",immediateRender:false},at(26.6));
tl.fromTo("#s06-m1",{drawSVG:"0%"},{drawSVG:"100%",duration:.6,ease:"power2.inOut"},at(29.66));
tl.to("#s06-801",{opacity:0,y:-60,duration:.2},at(31.36));
tl.fromTo("#s06-97",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.35,ease:"expo.out"},at(31.44));
tl.fromTo("#s06-m2",{drawSVG:"0%"},{drawSVG:"100%",duration:.45,ease:"power2.out"},at(31.6));
tl.fromTo("#s06-stamp",{opacity:0,scale:1.8,rotation:-20},{opacity:.92,scale:1,rotation:-12,duration:.22,ease:"expo.out"},at(33.06));
tl.fromTo("#s06-tag",{opacity:0},{opacity:1,duration:.3},0.15);
''', True)

# 07 · 9:30 open, 212 orders: NYSE columns (new plate)
S[7] = ("bg-obsidian", f'''
{plate("s07-cols", "assets/plates/nyse-columns.jpg", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,7,9,.65),rgba(7,7,9,0) 30%,rgba(7,7,9,.75));"></div>')}
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:330px;">
  <div id="s07-time" class="hero-num" style="font-size:330px;" data-layout-allow-occlusion>09:30</div>
</div>
<div class="layer-ui">
  <div class="safe-frame" style="justify-content:flex-start;"><div id="s07-tag" class="forensic-tag" style="color:#F3F2EE;">MARKET OPEN // NYSE</div></div>
  {paper_card("s07-card", "SEC RELEASE No. 34-70694 &nbsp;·&nbsp; ¶17", "“For the <span class='hl'>212 incoming parent orders</span> that were processed by the defective Power Peg code…”", left=120, top=800, width=800, rot="rotateY(11deg) rotateX(5deg) rotateZ(3deg)", size=42)}
  <div id="s07-wake" class="red-chip" style="position:absolute;left:120px;top:1330px;">SERVER 08 · AWAKE</div>
</div>''', '''
tl.fromTo("#s07-cols",{scale:1.0},{scale:1.2,duration:D,ease:"power1.in"},0);
tl.fromTo("#s07-time",{scale:1.7},{scale:1,duration:.35,ease:"expo.out"},at(34.6));
tl.fromTo("#s07-card",{y:420,opacity:0},{y:0,opacity:1,duration:.6,ease:"power4.out"},at(36.66));
tl.fromTo("#s07-wake",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:.22,ease:"back.out(2)"},at(38.9));
tl.to("#s07-cols",{filter:"brightness(1.7) saturate(1.4)",duration:.08,yoyo:true,repeat:1},at(38.9));
''')

# 08 · never stops: crashing candles plate, order-routing SPIRAL (MotionPath), counters, halftone figure in front
cx, cy = 560, 860
pts = []
for k in range(0, 721):
    a = k / 720 * 6.2 * math.pi
    r = 30 + a * 22
    pts.append(f"{cx + r*math.cos(a):.1f} {cy + r*math.sin(a)*1.15:.1f}")
spiral = "M" + " L".join(pts)
tw8 = 1000; th8 = round(tw8 * TH / TW)
S[8] = ("bg-obsidian", f'''
{plate("s08-candles", "assets/plates/candles-red.jpg")}
<div class="layer-type-back" data-layout-ignore>
  <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
    <path id="s08-spiral" d="{spiral}" fill="none" stroke="rgba(255,74,74,.55)" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>
    <circle cx="{cx}" cy="{cy}" r="22" fill="#FF2E2E" style="filter:drop-shadow(0 0 18px #FF2E2E)"/>
  </svg>
  <div id="s08-packets"></div>
</div>
<div class="layer-type-back" style="display:flex;flex-direction:column;justify-content:flex-start;align-items:flex-start;padding:1250px 0 0 60px;">
  <div id="s08-ex" class="hero-num" style="font-size:124px;color:#F3F2EE;" data-layout-allow-occlusion>0</div>
  <div id="s08-exl" class="forensic-tag" style="color:#F3F2EE;margin:6px 0 20px 8px;">EXECUTIONS</div>
  <div id="s08-sh" class="hero-num" style="font-size:96px;color:#FF2E2E;" data-layout-allow-occlusion>0</div>
  <div id="s08-shl" class="forensic-tag" style="color:#F3F2EE;margin:6px 0 0 8px;">SHARES · 154 STOCKS</div>
</div>
<div class="layer-cutout">
  <img id="s08-fig" class="cutout-subject" src="assets/cutouts/trader-halftone.png" style="left:600px;top:860px;filter:drop-shadow(0 0 3px #FF2E2E) drop-shadow(0 0 22px rgba(255,46,46,.55)) brightness(1.35);width:{tw8}px;height:{th8}px;" alt=""/>
</div>
<div class="layer-ui">
  <div class="safe-frame" style="justify-content:flex-start;"><div id="s08-tag" class="forensic-tag" style="color:#F3F2EE;">SMARS // ORDER ROUTER // 212 PARENT ORDERS → ∞</div></div>
  <div style="position:absolute;left:90px;top:300px;perspective:1400px;"><div id="s08-strip" class="paper-strip" style="font-size:34px;transform:rotateZ(-3deg) rotateY(-12deg);">Fill counter moved in 2005.<br/>Never retested. <b>So it never stops.</b></div></div>
</div>''', '''
const pk=document.getElementById("s08-packets");
for(let i=0;i<22;i++){const d=document.createElement("div");d.className="s08-pk";d.style.cssText="position:absolute;left:0;top:0;width:30px;height:14px;border-radius:3px;background:#F3F2EE;box-shadow:0 0 14px rgba(255,255,255,.7);";pk.appendChild(d);}
tl.fromTo("#s08-candles",{scale:1.15,x:0},{scale:1.0,x:-60,duration:D,ease:"none"},0);
tl.fromTo("#s08-spiral",{drawSVG:"100% 100%"},{drawSVG:"0% 100%",duration:1.2,ease:"power2.out"},0.1);
document.querySelectorAll(".s08-pk").forEach((el,i)=>{ const t0=0.3+i*0.09;
  tl.fromTo(el,{opacity:0},{opacity:1,duration:.08},t0);
  tl.fromTo(el,{motionPath:{path:"#s08-spiral",align:"#s08-spiral",alignOrigin:[.5,.5],autoRotate:true,start:1,end:0}},{motionPath:{path:"#s08-spiral",align:"#s08-spiral",alignOrigin:[.5,.5],autoRotate:true,start:1,end:0},duration:1.6-i*0.02,ease:"power1.in",repeat:Math.floor((D-t0)/1.5)},t0); });
tl.fromTo("#s08-fig",{x:300,opacity:0},{x:0,opacity:1,duration:.8,ease:"power4.out"},0.2);
tl.to("#s08-fig",{x:-40,y:-20,duration:D-1,ease:"none"},1);
tl.fromTo("#s08-strip",{x:-600,opacity:0},{x:0,opacity:1,duration:.5,ease:"power4.out"},at(40.49));
tl.set(["#s08-ex","#s08-exl","#s08-sh","#s08-shl"],{opacity:0},0);
tl.set(["#s08-ex","#s08-exl"],{opacity:1},at(44.05));
count("#s08-ex",0,4000000,at(44.12),1.0,v=>Math.round(v).toLocaleString("en-US"));
tl.set(["#s08-sh","#s08-shl"],{opacity:1},at(45.4));
count("#s08-sh",0,397000000,at(45.46),1.5,v=>Math.round(v).toLocaleString("en-US"));
for(let i=0;i<20;i++){ const t=at(45.6)+i*0.08; const a=3+i*0.7; tl.set("#s08-candles",{x:-60+((i*37)%3-1)*a,y:((i*53)%3-1)*a},t); }
''')

# 09 · the fix spread it (rack callback)
S[9] = ("bg-obsidian", f'''
{rack("s09")}
<div class="layer-ui">
  <div class="safe-frame" style="justify-content:flex-start;"><div id="s09-tag" class="forensic-tag" style="color:#F3F2EE;">SEC ORDER ¶27 // THE FIX</div></div>
  <div style="position:absolute;left:90px;top:760px;perspective:1600px;"><div id="s09-stamp" class="stamp-card" style="transform:rotateZ(-7deg) rotateY(-10deg) rotateX(5deg);">This action worsened the problem<small>SEC REL. 34-70694 ¶27</small></div></div>
</div>''', '''
tl.fromTo("#s09-rack",{scale:1.05},{scale:1.0,duration:D,ease:"none"},0);
tl.fromTo("#s09-tag",{opacity:0},{opacity:1,duration:.3},0.1);
for(let i=1;i<=7;i++){ tl.set("#s09-g"+i,{opacity:1},0); tl.set("#s09-c"+i,{opacity:1},0); }
tl.set("#s09-r8",{opacity:1},0); tl.set("#s09-c8",{opacity:1},0); tl.set("#s09-box8",{drawSVG:"100%"},0);
for(let i=1;i<=7;i++){ const t=at(49.9)+(i-1)*0.24; tl.to("#s09-g"+i,{opacity:0,duration:.12},t); tl.to("#s09-c"+i,{opacity:.35,duration:.12},t); }
for(let i=1;i<=7;i++){ tl.fromTo("#s09-r"+i,{opacity:0},{opacity:1,duration:.1},at(53.13)+(i-1)*0.04); tl.to("#s09-c"+i,{opacity:1,duration:.1},at(53.13)+(i-1)*0.04); }
tl.fromTo("#s09-rack",{x:0},{x:14,duration:.05,repeat:7,yoyo:true},at(53.42));
tl.fromTo("#s09-stamp",{opacity:0,scale:1.7,rotationZ:-16},{opacity:1,scale:1,rotationZ:-7,duration:.25,ease:"expo.out"},at(53.7));
''')

# 10 · -$460M (approved hero-10; the clipping gimmick's only use besides scene 6 marker)
bills10 = "".join(f'<img class="s10-bill" src="assets/cutouts/bill-100.png" style="position:absolute;left:{x}px;top:{y}px;width:760px;transform-origin:50% 160%;filter:drop-shadow(0 30px 40px rgba(0,0,0,.85));" alt=""/>'
                  for x, y in [(-120, 1380), (40, 1330), (170, 1300), (300, 1330), (430, 1380)])
S[10] = ("bg-obsidian", f'''
{plate("s10-cash", "assets/plates/cash-dark.jpg")}
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:250px;">
  <div id="s10-loss" class="hero-num" style="font-size:250px;color:#FF2E2E;text-shadow:0 0 40px rgba(220,38,38,.6);" data-layout-allow-occlusion>−$0M</div>
</div>
<div class="layer-cutout">{bills10}</div>
<div class="layer-ui">
  <div style="position:absolute;left:90px;top:640px;perspective:1600px;"><div id="s10-clip" class="clipping" style="transform:rotateZ(-5deg) rotateY(10deg) rotateX(4deg);">
    <div class="cl-date">THURSDAY, AUGUST 2, 2012 &nbsp;·&nbsp; MARKETS</div><div class="cl-head">KNIGHT CAPITAL SHARES COLLAPSE AFTER TRADING GLITCH</div>
    <div class="cl-big"><span>−75%</span><svg viewBox="0 0 300 140" class="cl-loop" data-layout-ignore><path id="s10-loop" d="M150 8 C 250 2, 298 40, 290 75 C 282 118, 200 136, 120 132 C 40 128, 2 100, 10 62 C 18 24, 90 6, 175 12"/></svg></div>
    <div class="cl-sub">of its market value erased in two days</div></div></div>
</div>''', '''
tl.fromTo("#s10-cash",{scale:1.08,y:-30},{scale:1.0,y:0,duration:D,ease:"sine.out"},0);
tl.fromTo(".s10-bill",{y:520,rotation:0},{y:0,rotation:(i)=>[-34,-17,0,17,34][i],duration:.8,ease:"power4.out",stagger:.06},0.2);
count("#s10-loss",0,460,at(57.27),1.2,v=>"−$"+Math.round(v)+"M");
tl.fromTo("#s10-clip",{y:-500,opacity:0,rotationZ:-14},{y:0,opacity:1,rotationZ:-5,duration:.55,ease:"back.out(1.4)"},at(55.6));
tl.fromTo("#s10-loop",{drawSVG:"0%"},{drawSVG:"100%",duration:.6,ease:"power2.inOut"},at(56.3));
tl.to("#s10-loss",{scale:1.08,duration:.12,yoyo:true,repeat:1},at(58.45));
''')

# 11 · $400M rescue: Wall St canyon (new plate), no clipping
S[11] = ("bg-obsidian", f'''
{plate("s11-wall", "assets/plates/wallst-canyon.jpg")}
<div class="layer-type-back" style="display:flex;justify-content:center;align-items:flex-start;padding-top:760px;">
  <div id="s11-num" class="hero-num" style="font-size:300px;color:#F3F2EE;" data-layout-allow-occlusion>$400M</div>
</div>
<div class="layer-ui">
  <div class="safe-frame" style="justify-content:flex-start;"><div id="s11-tag" class="forensic-tag" style="color:#F3F2EE;background:rgba(7,7,9,.82);padding:8px 14px;align-self:flex-start;">06 AUG 2012 // REUTERS</div></div>
  <div style="position:absolute;left:170px;top:1110px;perspective:1400px;"><div id="s11-strip" class="paper-strip" style="transform:rotateZ(3deg) rotateY(10deg);">a rescue, <b>just to stay alive.</b></div></div>
</div>''', '''
tl.fromTo("#s11-wall",{scale:1.0,y:0},{scale:1.12,y:-60,duration:D,ease:"none"},0);
tl.fromTo("#s11-tag",{opacity:0},{opacity:1,duration:.3},0.3);
tl.fromTo("#s11-num",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.4,ease:"expo.out"},at(60.57));
tl.fromTo("#s11-strip",{x:700,opacity:0},{x:0,opacity:1,duration:.5,ease:"power4.out"},at(61.56));
''')

# 12 · thesis + bridge line, dark floor (2nd floor use), whip back into scene 1
def strike(i, text):
    return (f'<div id="s12-l{i}" style="position:relative;display:inline-block;align-self:center;">'
            f'<div class="hero-num" style="font-size:78px;">{text}</div>'
            f'<div id="s12-x{i}" style="position:absolute;left:-14px;right:-14px;top:46%;height:14px;background:#DC2626;transform-origin:left center;box-shadow:0 0 18px rgba(220,38,38,.8);"></div></div>')
S[12] = ("bg-obsidian", f'''
{plate("s12-floor", "assets/plates/floor-dark.jpg")}
<div class="layer-ui"><div class="safe-frame" id="s12-words" style="justify-content:center;align-items:center;gap:42px;">
  {strike(1, "NO HACKER")}
  {strike(2, "NO ROGUE TRADER")}
  <div id="s12-l3" class="narrative-serif" style="text-align:center;font-size:80px;color:#FF4A4A;text-shadow:0 0 30px rgba(220,38,38,.6);font-style:italic;">just code<br/>nobody deleted.</div>
  <div id="s12-l4" class="forensic-tag" style="color:#F3F2EE;font-size:34px;">AND ALL IT TOOK WAS —</div>
</div></div>''', '''
tl.fromTo("#s12-floor",{scale:1.0},{scale:1.1,duration:D,ease:"none"},0);
tl.fromTo("#s12-l1",{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:"power3.out"},at(63.49));
tl.fromTo("#s12-x1",{scaleX:0},{scaleX:1,duration:.25,ease:"power2.out"},at(63.95));
tl.fromTo("#s12-l2",{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:"power3.out"},at(64.29));
tl.fromTo("#s12-x2",{scaleX:0},{scaleX:1,duration:.25,ease:"power2.out"},at(64.95));
tl.fromTo("#s12-l3",{opacity:0,scale:.9},{opacity:1,scale:1,duration:.4,ease:"expo.out"},at(65.48));
tl.fromTo("#s12-l4",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.5,ease:"expo.out"},at(67.69));
''')

mounts = []
for n in range(1, 13):
    mode, body, js, *rest = S[n]
    start, end, html = wrap(n, mode, body, js, paper=bool(rest and rest[0]))
    open(C("compositions", f"scene-{n:02d}.html"), "w", encoding="utf-8").write(html)
    track = 1 if n % 2 else 2
    mounts.append(f'      <div id="m{n:02d}" data-composition-id="scene-{n:02d}" data-composition-src="compositions/scene-{n:02d}.html" data-start="{start:.3f}" data-duration="{end-start:.3f}" data-track-index="{track}" data-width="1080" data-height="1920" style="z-index:{n+1}"></div>')

TOTAL = CUTS[-1]
AUDIO = open(C("audio-mounts.html"), encoding="utf-8").read() if os.path.exists(C("audio-mounts.html")) else '      <audio id="a-vo" src="vo/vo.mp3" data-start="0" data-track-index="20" data-volume="1"></audio>'
index = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- The Ghost on Server 8 · Knight Capital, 1 Aug 2012 · v3 · 1080x1920. Rules: backend/workflows/noir-story-rules.md -->
    <link rel="stylesheet" href="theme.css" />
    <link rel="stylesheet" href="assets/cards/hero.css" />
    <link rel="stylesheet" href="assets/cards/reel.css" />
    <script src="vendor/gsap/gsap.min.js"></script>
    <script src="vendor/gsap/DrawSVGPlugin.min.js"></script>
    <script src="vendor/gsap/MotionPathPlugin.min.js"></script>
    <script src="vendor/gsap/MorphSVGPlugin.min.js"></script>
    <script>gsap.registerPlugin(DrawSVGPlugin, MotionPathPlugin, MorphSVGPlugin);</script>
    <style>#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--obsidian); }}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920" data-motion-blur="on">
{chr(10).join(mounts)}
      <div class="safe-guide" data-layout-ignore></div>
{AUDIO}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, {TOTAL:.2f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(C("index.html"), "w", encoding="utf-8").write(index)
json.dump({"cuts": CUTS, "ov": OV, "trans": TRANS, "exit_loop": "zoom"}, open(C("storyboard", "v3-cuts.json"), "w"), indent=1)
print("v3 reel written:", TOTAL, "s")
