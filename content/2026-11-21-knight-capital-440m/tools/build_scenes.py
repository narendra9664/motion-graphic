# Generates compositions/scene-01..12.html + index.html for the Knight Capital reel.
# Times in JS use GLOBAL seconds from vo/words.json via at(g) -> local scene time.
import sys, os
P = sys.argv[1]

CUTS = [0.00, 1.10, 6.20, 11.20, 16.50, 22.80, 29.95, 34.30, 41.20, 47.60, 51.60, 55.30, 61.60]
MODES = ["bg-obsidian","bg-obsidian","bg-obsidian","bg-obsidian","bg-crimson","bg-evidence-grid",
         "bg-crimson","bg-crimson","bg-evidence-grid","bg-crimson","bg-obsidian","bg-obsidian"]
RAILS = ["CASE 34-70694 // 9:16", "FILE NO. 3-15570 // SMARS"]

def unit(i, st, glow_st="POWER PEG", pre=""):
    return (f'<div class="unit" id="{pre}u{i}"><span class="id">0{i}</span><span class="vents"></span>'
            f'<span class="st" id="{pre}st{i}">{st}</span>'
            f'<div class="glow" id="{pre}g{i}"><span class="id">0{i}</span><span class="vents"></span><span class="st">{glow_st}</span></div></div>')

S = {}

# ---------- 1 · 45:00 hook ----------
S[1] = dict(body='''
<div class="layer-type-back" style="display:flex;align-items:center;justify-content:center;">
  <svg width="900" height="900" viewBox="0 0 900 900" style="position:absolute;left:90px;top:470px;" data-layout-ignore>
    <circle cx="450" cy="450" r="400" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="4"/>
    <circle id="s01-ring" cx="450" cy="450" r="400" fill="none" stroke="#DC2626" stroke-width="8" stroke-linecap="round" transform="rotate(-90 450 450)"/>
  </svg>
  <div id="s01-num" class="headline-giant text-glow-crimson" style="font-size:300px;letter-spacing:-.05em;" data-layout-allow-occlusion>45:00</div>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:flex-start;align-items:center;">
  <div id="s01-tag" class="forensic-tag">KNIGHT CAPITAL // 01 AUG 2012</div>
</div></div>''', js='''
tl.fromTo("#s01-ring",{drawSVG:"0% 100%"},{drawSVG:"100% 100%",duration:1.1,ease:"none"},0);
tl.fromTo("#s01-num",{scale:1},{scale:1,duration:0.01},0);
tl.to("#s01-num",{scale:1.05,duration:0.12,yoyo:true,repeat:1,ease:"power2.out"},at(0.53));

''')

# ---------- 2 · $3.5B nobody asked for ----------
tape = "".join(f'<div class="tr" style="display:flex;justify-content:space-between;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.07);"><span style="color:#FF4A4A;font-weight:800;">BUY</span><span>{q:,} SH</span><span style="color:var(--ink-muted)">MKT</span></div>'
               for q in [1000,2500,800,4000,1200,3000,600,5000,1500,900,2200,700])
S[2] = dict(body=f'''
<div class="layer-type-back" style="display:flex;align-items:flex-start;justify-content:center;padding-top:420px;">
  <div id="s02-ghost" class="headline-giant" style="font-size:210px;color:rgba(255,255,255,.07);line-height:.9;" data-layout-allow-occlusion>BUY<br/>BUY<br/>BUY<br/>BUY<br/>BUY<br/>BUY</div>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:center;gap:34px;">
  <div id="s02-tag" class="forensic-tag">ONE COMPUTER // NET LONG POSITION</div>
  <div id="s02-num" class="headline-giant" style="font-size:230px;text-align:left;color:var(--ink-light);">$0.0B</div>
  <div id="s02-card" class="glass-evidence-card" style="height:520px;overflow:hidden;font:600 30px var(--font-mono);color:var(--ink-light);padding-top:10px;">
    <div id="s02-tape" data-layout-ignore>{tape}{tape}</div>
  </div>
  <div id="s02-ask" class="narrative-serif" style="font-style:italic;color:#FF4A4A;">…that nobody asked for.</div>
</div></div>''', js='''
tl.fromTo("#s02-tag",{opacity:0,x:-30},{opacity:1,x:0,duration:.4},0.05);
tl.fromTo("#s02-card",{opacity:0,y:60},{opacity:1,y:0,duration:.5,ease:"power3.out"},0.15);
tl.fromTo("#s02-tape",{y:0},{y:-560,duration:D,ease:"none"},0);
tl.fromTo("#s02-ghost",{y:0},{y:-160,duration:D,ease:"none"},0);
tl.fromTo("#s02-num",{opacity:0,scale:.9},{opacity:1,scale:1,duration:.4,ease:"expo.out",transformOrigin:"left center"},at(2.70));
count("#s02-num",0,3.5,at(2.76),0.9,v=>"$"+v.toFixed(1)+"B");
tl.to("#s02-num",{color:"#FF2E2E",textShadow:"0 0 30px rgba(220,38,38,.7)",duration:.2},at(3.6));
tl.fromTo("#s02-ask",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},at(4.63));
tl.to("#s02-num",{scale:7,opacity:0,duration:.35,ease:"power3.in",transformOrigin:"28% 50%"},D-0.38);
tl.to(["#s02-card","#s02-ask","#s02-tag"],{opacity:0,duration:.2},D-0.38);
''')

# ---------- 3 · 1 in 10 ----------
dots = "".join(f'<div class="dot{" lit" if c==6 else ""}" style="width:56px;height:56px;border-radius:50%;background:#3a3b44;"></div>' for r in range(10) for c in range(10))
S[3] = dict(body=f'''
<div class="layer-ui"><div class="safe-frame" style="justify-content:center;align-items:center;gap:44px;">
  <div id="s03-tag" class="forensic-tag" style="text-align:center;">AUG 01 2012 // KNIGHT CAPITAL AMERICAS</div>
  <div id="s03-grid" style="display:grid;grid-template-columns:repeat(10,56px);gap:20px;">{dots}</div>
  <div id="s03-line" class="narrative-serif" style="text-align:center;">1 in every 10<br/><span style="color:var(--ink-muted);font-size:40px;font-weight:400;">U.S. stock trades ran through Knight</span></div>
</div></div>''', js='''
tl.fromTo("#s03-tag",{opacity:0,y:-20},{opacity:1,y:0,duration:.4},at(6.34));
tl.fromTo("#s03-grid .dot",{scale:0,opacity:0},{scale:1,opacity:1,duration:.35,ease:"back.out(2)",stagger:{each:.008,from:"center",grid:[10,10]}},0.1);
tl.to("#s03-grid .dot:not(.lit)",{opacity:.5,duration:.3},at(8.98));
tl.to("#s03-grid .lit",{backgroundColor:"#F3F2EE",scale:1.15,boxShadow:"0 0 24px rgba(243,242,238,.6)",duration:.3,stagger:.04},at(8.98));
tl.fromTo("#s03-line",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},at(9.1));
tl.to("#s03-grid .lit",{backgroundColor:"#DC2626",boxShadow:"0 0 30px rgba(220,38,38,.8)",duration:.25},at(10.5));
tl.to("#s03-grid",{scale:4,opacity:0,duration:.4,ease:"power3.in",transformOrigin:"67% 92%"},D-0.42);
tl.to(["#s03-line","#s03-tag"],{opacity:0,duration:.2},D-0.42);
''')

# ---------- 4 · technician + rack, one skipped ----------
rack4 = "".join(unit(i, "—", "SKIPPED", "s04-") for i in range(1,9))
S[4] = dict(body=f'''
<div class="layer-bg"><img id="s04-photo" src="assets/cutouts/technician-dither.png" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;" alt=""/>
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,7,9,.75) 0%,rgba(7,7,9,.1) 30%,rgba(7,7,9,.55) 60%,rgba(7,7,9,.95) 100%);"></div></div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:space-between;align-items:flex-start;">
  <div id="s04-tag" class="forensic-tag" style="color:var(--ink-light);">27 JUL 2012 → DEPLOYMENT, SERVER BY SERVER</div>
  <div id="s04-rack" class="rack" style="transform-origin:right bottom;">
    <div class="title"><span>SMARS · 8 SERVERS</span><span>RLP CODE</span></div>{rack4}
  </div>
</div></div>''', js='''
tl.fromTo("#s04-photo",{scale:1},{scale:1.09,duration:D,ease:"none"},0);
tl.fromTo("#s04-tag",{opacity:0,y:-20},{opacity:1,y:0,duration:.4},0.1);
tl.fromTo("#s04-rack",{x:700,opacity:0},{x:0,opacity:1,duration:.6,ease:"power4.out"},at(12.95));
tl.fromTo("#s04-rack",{rotationY:-14,transformPerspective:1400},{rotationY:4,duration:D-at(12.95),ease:"none"},at(12.95));
for(let i=1;i<=7;i++){ const t=at(13.45)+ (i-1)*0.16;
  tl.set("#s04-st"+i,{textContent:"✓ NEW CODE",color:"#F3F2EE"},t);
  tl.fromTo("#s04-u"+i,{backgroundColor:"#4a4b55",boxShadow:"0 0 30px rgba(243,242,238,.45)"},{backgroundColor:"#1d1e24",boxShadow:"0 0 0px rgba(243,242,238,0)",duration:.4},t); }
tl.fromTo("#s04-u8",{x:0},{x:-10,duration:.05,repeat:5,yoyo:true},at(15.9));
tl.to("#s04-g8",{opacity:1,duration:.15},at(15.94));
tl.to("#s04-stage-cam",{x:-420,opacity:0,duration:.25,ease:"power3.in"},D-0.26);
''')

# ---------- 5 · Power Peg, 2003, reused switch ----------
S[5] = dict(body='''
<div class="layer-type-back" style="display:flex;align-items:center;justify-content:center;padding-bottom:300px;">
  <div id="s05-year" class="headline-giant" style="font-size:380px;color:rgba(255,255,255,.08);" data-layout-allow-occlusion>2003</div>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:center;gap:56px;">
  <div id="s05-tag" class="forensic-tag" style="color:#F3F2EE;">SERVER 08 // DORMANT SINCE 2003</div>
  <div id="s05-unit" style="position:relative;height:200px;border:3px solid #7F1D1D;border-radius:12px;background:linear-gradient(180deg,#2a0b0b,#140505);display:flex;align-items:center;padding:0 40px;gap:36px;box-shadow:0 0 60px rgba(220,38,38,.35);">
    <span style="font:800 64px var(--font-mono);color:#FF4A4A;">08</span>
    <span style="flex:1;height:44px;background:repeating-linear-gradient(90deg,#070709 0 8px,transparent 8px 16px);opacity:.9;"></span>
    <span id="s05-led" style="width:30px;height:30px;border-radius:50%;background:#DC2626;box-shadow:0 0 30px #DC2626;"></span>
  </div>
  <div id="s05-name" class="headline-giant text-glow-crimson" style="font-size:150px;text-align:left;">POWER<br/>PEG</div>
  <div id="s05-switch" style="display:flex;align-items:center;gap:34px;transform-origin:left center;">
    <div style="position:relative;width:200px;height:96px;border-radius:48px;background:#1a1b20;border:3px solid #F3F2EE;">
      <div id="s05-knob" style="position:absolute;left:8px;top:8px;width:74px;height:74px;border-radius:50%;background:#F3F2EE;"></div></div>
    <div class="narrative-serif" style="font-size:44px;">same on-switch,<br/><span style="color:#FF4A4A;">new code</span></div>
  </div>
</div></div>''', js='''
tl.fromTo("#s05-tag",{opacity:0,y:-20},{opacity:1,y:0,duration:.4},0.05);
tl.fromTo("#s05-unit",{scale:.8,opacity:0},{scale:1,opacity:1,duration:.5,ease:"expo.out"},0.1);
tl.fromTo("#s05-led",{opacity:.25},{opacity:1,duration:.28,repeat:21,yoyo:true,ease:"sine.inOut"},0.2);
tl.fromTo("#s05-year",{x:-320},{x:320,duration:D,ease:"none"},0);
tl.fromTo("#s05-year",{opacity:0},{opacity:.5,duration:.6},0.3);
tl.to("#s05-year",{opacity:1,scale:1.06,duration:.5},at(18.83));
tl.fromTo("#s05-unit",{y:0},{y:-8,duration:.07,repeat:7,yoyo:true},at(18.36));
tl.to("#s05-year",{color:"rgba(255,74,74,.22)",duration:.3},at(19.0));
tl.fromTo("#s05-name",{opacity:0,y:40,scale:1.15},{opacity:1,y:0,scale:1,duration:.4,ease:"expo.out"},at(19.95));
tl.fromTo("#s05-switch",{opacity:0,y:40,scale:1.12},{opacity:1,y:0,scale:1.12,duration:.4},at(20.8));
tl.to("#s05-knob",{x:104,backgroundColor:"#DC2626",boxShadow:"0 0 30px #DC2626",duration:.3,ease:"back.out(2)"},at(21.93));
tl.set("#s05-stage-cam",{x:14,filter:"hue-rotate(40deg) saturate(2)"},D-0.12);
tl.set("#s05-stage-cam",{x:-18,filter:"invert(1)"},D-0.06);
''')

# ---------- 6 · 97 emails ----------
rows = "".join(f'<div class="row" id="s06-r{i}"><span class="n">#{i:03d}</span><span class="t">{"08:01" if i==1 else "--:--"}</span><span class="s">Power Peg disabled</span></div>' for i in range(1,9))
S[6] = dict(body=f'''
<div class="layer-type-back" style="display:flex;align-items:flex-start;justify-content:center;padding-top:250px;">
  <div id="s06-time" class="headline-giant" style="font-size:300px;color:rgba(14,14,17,.12);" data-layout-allow-occlusion>08:01</div>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:flex-end;gap:30px;">
  <div id="s06-tag" class="forensic-tag" style="color:var(--paper-ink);">SEC ORDER ¶19 // INTERNAL E-MAIL</div>
  <div style="perspective:1400px;"><div id="s06-inbox" class="inbox glass-evidence-card" style="transform:rotateX(14deg);transform-origin:50% 100%;">
    <div class="bar"><span>SMARS · BNET REJECT</span><span class="count" id="s06-count">0</span></div>{rows}
    <div class="foot" id="s06-foot">BEFORE THE 09:30 OPEN · <span id="s06-read" style="color:var(--ink-muted);">UNREVIEWED</span></div>
  </div></div>
</div></div>''', js='''
tl.fromTo("#s06-time",{opacity:0,scale:1.2},{opacity:1,scale:1,duration:.4,ease:"expo.out"},at(23.14));
tl.fromTo("#s06-tag",{opacity:0},{opacity:1,duration:.3},0.1);
tl.fromTo("#s06-inbox",{y:500,opacity:0},{y:0,opacity:1,duration:.6,ease:"power4.out"},at(23.5));
tl.to("#s06-inbox",{y:-70,duration:D-at(24.1),ease:"none"},at(24.1));
tl.fromTo("#s06-time",{y:0},{y:120,duration:D,ease:"none"},0);
tl.set("#s06-count",{textContent:"1"},at(25.05));
for(let i=1;i<=8;i++){ tl.fromTo("#s06-r"+i,{opacity:0,x:-40},{opacity:1,x:0,duration:.25,ease:"power3.out"},at(25.05)+(i-1)*0.48); tl.fromTo("#s06-r"+i,{backgroundColor:"rgba(220,38,38,.35)"},{backgroundColor:"rgba(220,38,38,0)",duration:.5},at(25.05)+(i-1)*0.48); }
count("#s06-count",1,97,at(27.62),0.7,v=>String(Math.round(v)));
tl.to("#s06-count",{scale:1.25,duration:.12,yoyo:true,repeat:1},at(28.32));
tl.to("#s06-inbox .row",{opacity:.18,duration:.4,stagger:.04},at(29.04));
tl.to("#s06-read",{color:"#FF4A4A",duration:.2},at(29.04));
tl.fromTo("#s06-foot",{scale:1},{scale:1.04,duration:.3,transformOrigin:"left center"},at(29.04));
tl.fromTo("#s06-stage-cam",{rotation:0},{rotation:-1.2,duration:D,ease:"none"},0);
tl.set("#s06-flash",{opacity:1,backgroundColor:"#F3F2EE"},D-0.1);
tl.set("#s06-flash",{backgroundColor:"#000"},D-0.05);
''')

# ---------- 7 · 09:30, 212 orders ----------
chips = "".join(f'<div class="chip" style="position:absolute;left:{80+ (i*137)%820}px;top:{-60-(i*53)%300}px;width:22px;height:22px;border-radius:4px;background:#F3F2EE;"></div>' for i in range(48))
S[7] = dict(body=f'''
<div class="layer-bg"><img id="s07-photo" src="assets/cutouts/floor-dither.png" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;" alt=""/>
  <div style="position:absolute;inset:0;background:rgba(127,29,29,.55);mix-blend-mode:multiply;"></div>
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,7,9,.85),rgba(7,7,9,.25) 40%,rgba(7,7,9,.9));"></div></div>
<div class="layer-cutout" data-layout-ignore>{chips}</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:space-between;align-items:center;">
  <div style="text-align:center;"><div id="s07-tag" class="forensic-tag" style="color:#F3F2EE;">MARKET OPEN</div>
    <div id="s07-time" class="headline-giant" style="font-size:280px;color:#F3F2EE;text-shadow:0 10px 60px rgba(0,0,0,.8);">09:30</div></div>
  <div id="s07-212" class="headline-giant text-glow-crimson" style="font-size:120px;">212 ORDERS</div>
  <div id="s07-slot" style="width:620px;height:110px;border:3px solid #DC2626;border-radius:10px;background:#140505;display:flex;align-items:center;justify-content:space-between;padding:0 34px;font:800 40px var(--font-mono);color:#FF4A4A;">
    <span>08</span><span id="s07-slotst" style="font-size:26px;letter-spacing:.12em;">DORMANT</span></div>
</div></div>''', js='''
tl.fromTo("#s07-photo",{scale:1.0},{scale:1.12,duration:D,ease:"none"},0);
tl.fromTo("#s07-tag",{opacity:0},{opacity:1,duration:.3},0.05);
tl.fromTo("#s07-time",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:.3,ease:"expo.out"},at(30.24));
tl.fromTo("#s07-slot",{opacity:0,y:40},{opacity:1,y:0,duration:.4},at(31.0));
tl.fromTo("#s07-212",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.3,ease:"expo.out"},at(31.85));
tl.fromTo(".chip",{y:0,opacity:0},{y:()=>1500,opacity:1,duration:1.1,ease:"power2.in",stagger:.025},at(31.9));
tl.set("#s07-slotst",{textContent:"AWAKE"},at(33.23));
tl.to("#s07-slot",{backgroundColor:"#DC2626",color:"#FFFFFF",boxShadow:"0 0 80px rgba(220,38,38,.9)",duration:.2},at(33.23));
tl.to("#s07-slotst",{color:"#FFFFFF",duration:.2},at(33.23));
tl.to("#s07-stage-cam",{scale:5,duration:.4,ease:"power3.in",transformOrigin:"50% 82%"},D-0.42);
''')

# ---------- 8 · never stops: counters ----------
S[8] = dict(body='''
<div class="layer-type-back" data-layout-ignore>
  <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
    <path id="s08-path" d="M540 1960 C 120 1820 120 1640 540 1540 C 960 1440 960 1260 540 1160 C 120 1060 120 880 540 780 C 960 680 960 500 540 400 C 120 300 160 120 540 -40" fill="none" stroke="rgba(255,74,74,.45)" stroke-width="6" stroke-dasharray="2 14" stroke-linecap="round"/>
  </svg>
  <div id="s08-packets"></div>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:space-between;">
  <div id="s08-card" class="glass-evidence-card" style="font:600 28px var(--font-mono);line-height:1.7;">
    <div class="forensic-tag" style="color:#FF4A4A;">POWER PEG // FILL COUNTER MOVED 2005, NEVER RETESTED</div>
    <div>PARENT ORDER ······ <span style="color:#F3F2EE;">FILLED</span></div>
    <div>CHILD ORDERS SENT · <span id="s08-child" style="color:#FF4A4A;">0</span></div>
  </div>
  <div id="s08-stats" style="display:flex;flex-direction:column;gap:14px;">
    <div><div id="s08-ex" class="headline-giant" style="font-size:130px;text-align:left;color:#F3F2EE;">0</div><div class="forensic-tag" style="color:#F3F2EE;">EXECUTIONS</div></div>
    <div><div id="s08-sh" class="headline-giant text-glow-crimson" style="font-size:130px;text-align:left;">0</div><div class="forensic-tag" style="color:#F3F2EE;">SHARES · 154 STOCKS</div></div>
  </div>
</div></div>''', js='''
const pk=document.getElementById("s08-packets");
for(let i=0;i<14;i++){const d=document.createElement("div");d.className="s08-pk";d.style.cssText="position:absolute;left:0;top:0;width:34px;height:16px;border-radius:4px;background:#F3F2EE;box-shadow:0 0 14px rgba(255,255,255,.6);";pk.appendChild(d);}
tl.fromTo("#s08-path",{drawSVG:"0%"},{drawSVG:"100%",duration:1.0,ease:"power2.out"},0);
document.querySelectorAll(".s08-pk").forEach((el,i)=>{ tl.fromTo(el,{opacity:0},{opacity:1,duration:.1},0.3+i*0.12);
  tl.to(el,{motionPath:{path:"#s08-path",align:"#s08-path",alignOrigin:[.5,.5],autoRotate:true},duration:2.2,ease:"none",repeat:3},0.3+i*0.12); });
tl.fromTo("#s08-card",{opacity:0,y:-40},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.1);
count("#s08-child",0,1840000,at(36.16),4.6,v=>Math.round(v).toLocaleString("en-US"));
tl.fromTo("#s08-child",{opacity:1},{opacity:.35,duration:.12,repeat:9,yoyo:true},at(37.0));
count("#s08-ex",0,4000000,at(37.99),0.9,v=>Math.round(v).toLocaleString("en-US"));
count("#s08-sh",0,397000000,at(39.19),1.4,v=>Math.round(v).toLocaleString("en-US"));
for(let i=0;i<24;i++){ const t=at(38.9)+i*0.09; const a=2+i*0.6; tl.set("#s08-stage-cam",{x:((i*37)%3-1)*a,y:((i*53)%3-1)*a},t); }
tl.set("#s08-flash",{opacity:1,backgroundColor:"#F3F2EE"},D-0.08);
''')

# ---------- 9 · contrast flip: the fix ----------
rack9 = "".join(unit(i, "✓ NEW CODE" if i<8 else "POWER PEG", "POWER PEG", "s09-") for i in range(1,9))
S[9] = dict(body=f'''
<div class="layer-ui"><div class="safe-frame" style="justify-content:flex-start;align-items:center;gap:40px;">
  <div id="s09-tag" class="forensic-tag" style="color:var(--paper-ink);">SEC ORDER ¶27 // THE FIX</div>
  <div id="s09-rack" class="rack paper"><div class="title"><span>SMARS · 8 SERVERS</span><span>ROLLBACK</span></div>{rack9}</div>
</div>
<div id="s09-stamp" class="stamp" style="position:absolute;left:120px;top:1180px;width:740px;transform:rotate(-7deg);opacity:0;">This action worsened the problem<small>SEC REL. 34-70694 ¶27</small></div>
</div>''', js='''
tl.set("#s09-g8",{opacity:1},0);
tl.fromTo("#s09-rack",{scale:1.08,opacity:0},{scale:1,opacity:1,duration:.35,ease:"expo.out"},0);
tl.fromTo("#s09-tag",{opacity:0},{opacity:1,duration:.3},0.1);
for(let i=1;i<=7;i++){ const t=at(43.04)+(i-1)*0.2;
  tl.set("#s09-st"+i,{textContent:"✕ REMOVED",color:"#7F1D1D"},t);
  tl.fromTo("#s09-u"+i,{x:0},{x:12,duration:.06,yoyo:true,repeat:1},t); }
for(let i=1;i<=7;i++){ tl.to("#s09-g"+i,{opacity:1,duration:.12},at(46.08)+(i-1)*0.035); }
tl.fromTo("#s09-rack",{scale:1},{scale:1.03,duration:.15,yoyo:true,repeat:1},at(46.39));
tl.fromTo("#s09-stamp",{scale:1.6,opacity:0,rotation:-14},{scale:1,opacity:1,rotation:-7,duration:.28,ease:"expo.out"},at(46.6));
tl.fromTo("#s09-stage-cam",{scale:1},{scale:1.04,duration:D,ease:"none"},0);
tl.fromTo("#s09-rack",{rotationY:-10,transformPerspective:1400},{rotationY:8,duration:D,ease:"none"},0);
tl.to("#s09-stage-cam",{y:1400,duration:.28,ease:"power3.in"},D-0.3);
''')

# ---------- 10 · the loss ----------
S[10] = dict(body='''
<div class="layer-ui"><div class="safe-frame" style="justify-content:center;align-items:center;gap:34px;">
  <div id="s10-tag" class="forensic-tag" style="color:#F3F2EE;">SEC ORDER ¶17 // POSITION AT CLOSE OF ERROR</div>
  <svg id="s10-cash" width="760" height="330" viewBox="70 50 720 330" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <pattern id="s10-engr" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6 L6 0" stroke="#0E0E11" stroke-width="1.2" opacity=".35"/></pattern>
      <linearGradient id="s10-side" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#cfcdc7"/><stop offset="1" stop-color="#8d8b86"/></linearGradient>
      <g id="s10-brick">
        <path d="M0 40 L180 0 L360 40 L180 80 Z" fill="#E8E6E1"/><path d="M0 40 L180 0 L360 40 L180 80 Z" fill="url(#s10-engr)"/>
        <path d="M0 40 L180 80 L180 160 L0 120 Z" fill="url(#s10-side)"/><path d="M180 80 L360 40 L360 120 L180 160 Z" fill="#6f6d68"/>
        <path d="M0 40 L180 80 L180 160 L0 120 Z" fill="url(#s10-engr)" opacity=".6"/>
        <path d="M70 55 L250 15 L270 20 L90 60 Z M70 55 L90 60 L90 140 L70 135 Z" fill="#DC2626"/>
      </g>
    </defs>
    <use class="s10-b" href="#s10-brick" x="70" y="230"/><use class="s10-b" href="#s10-brick" x="430" y="230"/><use class="s10-b" href="#s10-brick" x="250" y="140"/>
  </svg>
  <div id="s10-ledger" class="ledger"><div>NET LONG · 80 STOCKS<b>$3.5B</b></div><div class="short">NET SHORT · 74 STOCKS<b>$3.15B</b></div></div>
  <div style="text-align:center;margin-top:-20px;"><div id="s10-loss" class="headline-giant text-glow-crimson" style="font-size:170px;white-space:nowrap;">−$0M</div>
    <div id="s10-lab" class="forensic-tag" style="color:#F3F2EE;">LOST · MORE THAN $460 MILLION</div></div>
</div></div>''', js='''
tl.fromTo("#s10-tag",{opacity:0},{opacity:1,duration:.3},0.05);
tl.fromTo(".s10-b",{y:-500,opacity:0},{y:0,opacity:1,duration:.5,ease:"bounce.out",stagger:.14},0.05);
tl.fromTo("#s10-ledger",{opacity:0,scaleX:.3},{opacity:1,scaleX:1,duration:.45,ease:"power3.out"},at(48.3));
tl.fromTo("#s10-loss",{opacity:0,scale:.9},{opacity:1,scale:1,duration:.3},at(49.6));
count("#s10-loss",0,460,at(49.82),1.15,v=>"−$"+Math.round(v)+"M"+(v>459.5?"+":""));
tl.to("#s10-loss",{scale:1.08,duration:.12,yoyo:true,repeat:1},at(50.98));
tl.fromTo("#s10-lab",{opacity:0},{opacity:1,duration:.3},at(50.2));
tl.fromTo("#s10-stage-cam",{scale:1},{scale:1.05,duration:D,ease:"none"},0);
tl.to("#s10-loss",{scale:9,opacity:0,duration:.35,ease:"power3.in"},D-0.36);
tl.to(["#s10-cash","#s10-ledger","#s10-tag","#s10-lab"],{opacity:0,duration:.2},D-0.36);
''')

# ---------- 11 · rescue, ECG ----------
S[11] = dict(body='''
<div class="layer-type-back" data-layout-ignore>
  <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0;">
    <path id="s11-ecg" d="M-20 1220 L560 1220 L600 1220 L640 1090 L690 1360 L730 1160 L770 1220 L1100 1220" fill="none" stroke="#DC2626" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" style="filter:drop-shadow(0 0 12px #DC2626)"/>
  </svg>
</div>
<div class="layer-ui"><div class="safe-frame" style="justify-content:flex-start;gap:30px;">
  <div id="s11-tag" class="forensic-tag" style="color:#F3F2EE;">06 AUG 2012 // REUTERS</div>
  <div id="s11-num" class="headline-giant" style="font-size:210px;text-align:left;color:#F3F2EE;">$400M</div>
  <div id="s11-line" class="narrative-serif">rescue, <span style="color:#FF4A4A;">just to stay alive.</span></div>
</div></div>''', js='''
tl.fromTo("#s11-tag",{opacity:0},{opacity:1,duration:.3},0.05);
tl.fromTo("#s11-ecg",{drawSVG:"0% 0%"},{drawSVG:"0% 55%",duration:2.6,ease:"none"},0.1);
tl.fromTo("#s11-num",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"expo.out"},at(52.96));
tl.fromTo("#s11-line",{opacity:0,y:30},{opacity:1,y:0,duration:.4},at(53.6));
tl.to("#s11-ecg",{drawSVG:"0% 100%",duration:.5,ease:"power2.out"},at(54.5));
tl.fromTo("#s11-stage-cam",{scale:1},{scale:1.05,duration:D,ease:"none"},0);
''')

# ---------- 12 · thesis + loop ----------
def strike(i, text, color="#F3F2EE"):
    return (f'<div id="s12-l{i}" style="position:relative;display:inline-block;align-self:center;">'
            f'<div class="headline-giant" style="font-size:104px;white-space:nowrap;color:{color};">{text}</div>'
            f'<div id="s12-x{i}" style="position:absolute;left:-10px;right:-10px;top:50%;height:14px;background:#DC2626;transform-origin:left center;"></div></div>')
S[12] = dict(body=f'''
<div class="layer-type-back" style="display:flex;align-items:center;justify-content:center;">
  <svg width="900" height="900" viewBox="0 0 900 900" style="position:absolute;left:90px;top:470px;" data-layout-ignore>
    <circle id="s12-ringbg" style="opacity:0" cx="450" cy="450" r="400" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="4"/>
    <circle id="s12-ring" style="opacity:0" cx="450" cy="450" r="400" fill="none" stroke="#DC2626" stroke-width="8" stroke-linecap="round" transform="rotate(-90 450 450)"/>
  </svg>
  <div id="s12-num" class="headline-giant text-glow-crimson" style="font-size:300px;letter-spacing:-.05em;opacity:0;" data-layout-allow-occlusion>45:00</div>
</div>
<div class="layer-ui"><div class="safe-frame" id="s12-words" style="justify-content:center;align-items:center;gap:40px;">
  <div class="forensic-tag" id="s12-tag">NO …</div>
  {strike(1,"HACKER")}
  {strike(2,"ROGUE TRADER")}
  <div id="s12-l3" class="narrative-serif" style="text-align:center;font-size:76px;color:#FF4A4A;text-shadow:0 0 30px rgba(220,38,38,.6);">just code<br/>nobody deleted</div>
</div>
<div class="safe-frame" style="justify-content:flex-start;align-items:center;"><div id="s12-tag2" class="forensic-tag" style="opacity:0;">KNIGHT CAPITAL // 01 AUG 2012</div></div></div>''', js='''
tl.fromTo("#s12-tag",{opacity:0},{opacity:1,duration:.3},0.05);
tl.fromTo("#s12-l1",{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:"power3.out"},at(55.43));
tl.fromTo("#s12-x1",{scaleX:0},{scaleX:1,duration:.25,ease:"power2.out"},at(55.75));
tl.fromTo("#s12-l2",{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:"power3.out"},at(56.3));
tl.fromTo("#s12-x2",{scaleX:0},{scaleX:1,duration:.25,ease:"power2.out"},at(56.85));
tl.fromTo("#s12-l3",{opacity:0,scale:.9},{opacity:1,scale:1,duration:.4,ease:"expo.out"},at(57.41));
tl.to("#s12-words",{opacity:0,duration:.12},at(58.6));
tl.set(["#s12-ringbg","#s12-num","#s12-ring"],{opacity:1},at(59.58));
tl.fromTo("#s12-ring",{drawSVG:"0%"},{drawSVG:"100%",duration:1.0,ease:"power2.inOut",immediateRender:false},at(59.58));
tl.fromTo("#s12-num",{scale:1.25},{scale:1,duration:.35,ease:"expo.out",immediateRender:false},at(59.58));
tl.fromTo("#s12-tag2",{opacity:0,y:-20},{opacity:1,y:0,duration:.4,immediateRender:false},at(59.7));
tl.to("#s12-ring",{strokeWidth:16,duration:.25,repeat:3,yoyo:true,ease:"sine.inOut"},at(60.6));
tl.to("#s12-num",{scale:1.04,duration:.25,repeat:3,yoyo:true,ease:"sine.inOut"},at(60.6));
''')

def dust(n, paper):
    col = 'rgba(14,14,17,.10)' if paper else 'rgba(243,242,238,.10)'
    out = ''
    for i in range(12):
        sz = 18 + ((i*7+n*3) % 5) * 16
        x = (i*173 + n*61) % 1060; y = 200 + (i*311 + n*97) % 1700
        out += f'<div class="d" style="position:absolute;left:{x}px;top:{y}px;width:{sz}px;height:{sz}px;border-radius:50%;background:{col};filter:blur({4+sz//12}px);"></div>'
    return out

TEMPLATE = '''<template>
  <!-- Knight Capital reel · scene {nn} · global {start:.2f}-{end:.2f}s. Generated by build_scenes.py -->
  <div class="stage {mode}" id="s{nn}-stage" data-composition-id="scene-{nn}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <div id="s{nn}-stage-cam" style="position:absolute;inset:0;"><div id="s{nn}-drift" style="position:absolute;inset:0;">{body}
    </div></div>
    <div class="layer-overlays" data-layout-ignore>
      <div id="s{nn}-sweep" style="position:absolute;left:-600px;top:-200px;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,{sweep} 0%,transparent 62%);mix-blend-mode:screen;"></div>
      <div id="s{nn}-fg" style="position:absolute;inset:0;">{dust}</div>
      <div class="vignette" style="{vig}"></div>
      <div class="film-rail left" style="{rail}">{r0}</div>
      <div class="film-rail right" style="{rail}">{r1}</div>
      <svg class="grain-layer" id="s{nn}-grain" width="1200" height="2040">
        <filter id="s{nn}-noise"><feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" stitchTiles="stitch" /></filter>
        <rect width="100%" height="100%" filter="url(#s{nn}-noise)" />
      </svg>
    </div>
    <div id="s{nn}-flash" data-layout-ignore style="position:absolute;inset:0;z-index:6;opacity:0;background:#000;"></div>
  </div>
  <script>
    (function () {{
      const D = {dur:.2f}, S0 = {start:.2f};
      const at = (g) => Math.max(0, +(g - S0).toFixed(3));
      const tl = gsap.timeline({{ paused: true }});
      const count = (sel, from, to, t0, dur, fmt) => {{ const o = {{ v: from }}; const el = document.querySelector(sel);
        tl.fromTo(o, {{ v: from }}, {{ v: to, duration: dur, ease: "power2.out", onUpdate: () => {{ el.textContent = fmt(o.v); }} }}, t0); }};
      const steps = Math.ceil(D * 12);
      for (let i = 0; i < steps; i++) tl.set("#s{nn}-grain", {{ x: ((i * 37) % 50) - 25, y: ((i * 53) % 50) - 25 }}, i / 12);
      tl.fromTo("#s{nn}-drift", {{ scale: {ds0}, rotation: {dr0}, y: {dy0} }}, {{ scale: {ds1}, rotation: {dr1}, y: {dy1}, duration: D, ease: "sine.inOut" }}, 0);
      document.querySelectorAll("#s{nn}-fg .d").forEach((el, i) => tl.fromTo(el, {{ y: 0, x: 0 }}, {{ y: -(160 + (i % 5) * 70), x: ((i % 3) - 1) * 40, duration: D, ease: "none" }}, 0));
      tl.fromTo("#s{nn}-sweep", {{ x: {sx0}, y: 0 }}, {{ x: {sx1}, y: 900, duration: D, ease: "none" }}, 0);
      {js}
      tl.set({{}}, {{}}, D);
      window.__timelines["scene-{nn}"] = tl;
    }})();
  </script>
</template>
'''

os.makedirs(os.path.join(P, "compositions"), exist_ok=True)
mounts = []
for n in range(1, 13):
    nn = f"{n:02d}"; start, end = CUTS[n-1], CUTS[n]; mode = MODES[n-1]
    paper = mode == "bg-evidence-grid"
    html = TEMPLATE.format(dust=dust(n, paper), ds0=(1.05 if n==12 else 1.0), ds1=(1.0 if n==12 else 1.05), dy0=(-36 if n==12 else 0), dy1=(0 if n==12 else -36), dr0=(-0.6 if n%2 else 0.6), dr1=(0.6 if n%2 else -0.6), sx0=(-300 if n%2 else 600), sx1=(600 if n%2 else -300), sweep=("rgba(14,14,17,.0)" if paper else "rgba(220,38,38,.16)"), nn=nn, start=start, end=end, dur=end-start, mode=mode, body=S[n]["body"], js=S[n]["js"],
        vig="background:radial-gradient(circle at 50% 45%, transparent 50%, rgba(14,14,17,.28) 100%);" if paper else "",
        rail="color:rgba(14,14,17,.35);" if paper else "", r0=RAILS[0], r1=RAILS[1])
    open(os.path.join(P, "compositions", f"scene-{nn}.html"), "w", encoding="utf-8").write(html)
    mounts.append(f'      <div id="m{nn}" data-composition-id="scene-{nn}" data-composition-src="compositions/scene-{nn}.html" data-start="{start:.2f}" data-duration="{end-start:.2f}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:2"></div>')

TOTAL = CUTS[-1]
index = f'''<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- The Ghost on Server 8 · Knight Capital, 1 Aug 2012 · 1080x1920. Rules: backend/workflows/noir-story-rules.md -->
    <link rel="stylesheet" href="theme.css" />
    <link rel="stylesheet" href="assets/cards/cards.css" />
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
      <audio id="a-vo" src="vo/vo.mp3" data-start="0" data-track-index="20" data-volume="1"></audio>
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
open(os.path.join(P, "index.html"), "w", encoding="utf-8").write(index)
print("wrote 12 scenes, total", TOTAL)
