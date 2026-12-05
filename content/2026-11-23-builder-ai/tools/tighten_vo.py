# Tighten breaths in a VO take: every silence longer than CAP shrinks to CAP (longer cap before the thesis), words.json remapped.
# Usage: python tools/tighten_vo.py <ffmpeg> <in-dir> <out-dir>
import sys, json, re, subprocess, os
FF, IN, OUT = sys.argv[1:4]
src = os.path.join(IN, "vo.mp3"); words = json.load(open(os.path.join(IN, "words.json"), encoding="utf8"))
log = subprocess.run([FF, "-i", src, "-af", "silencedetect=noise=-38dB:d=0.3", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
dur = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).group(3)) + 60 * int(re.search(r"Duration: (\d+):(\d+)", log).group(2))
thesis = next(w["s"] for w in words if w["w"].lower().startswith("and") and w["s"] > 40)
cuts = []  # (start, end) of removed audio
for a, b in zip(st, en):
    cap = 0.95 if abs(b - thesis) < 0.6 else 0.62
    if b - a > cap:
        keep_l = cap * 0.45; keep_r = cap - keep_l
        cuts.append((a + keep_l, b - keep_r))
last_e = words[-1]["e"]; tail_end = min(dur, last_e + 0.45)
segs, t = [], 0.0
for a, b in cuts:
    if a >= tail_end: break
    segs.append((t, a)); t = b
segs.append((t, tail_end))
def remap(x):
    off = 0.0
    for a, b in cuts:
        if x >= b: off += b - a
        elif x > a: return a - off
    return x - off
for w in words: w["s"] = round(remap(w["s"]), 3); w["e"] = round(remap(w["e"]), 3)
os.makedirs(OUT, exist_ok=True)
fc = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[s{i}];" for i, (a, b) in enumerate(segs))
fc += "".join(f"[s{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1,afade=t=out:st={sum(b-a for a,b in segs)-0.12:.3f}:d=0.12[o]"
subprocess.run([FF, "-y", "-v", "error", "-i", src, "-filter_complex", fc, "-map", "[o]", "-ar", "44100", "-b:a", "192k", os.path.join(OUT, "vo.mp3")], check=True)
json.dump(words, open(os.path.join(OUT, "words.json"), "w", encoding="utf8"), indent=1)
print("cuts", len(cuts), "new length", round(sum(b - a for a, b in segs), 2))
