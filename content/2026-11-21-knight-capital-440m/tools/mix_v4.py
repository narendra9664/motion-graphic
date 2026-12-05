# Knight v4 sound: Jonathan VO + one minimalist 95 BPM groove (ducked) + quiet tactile micro-SFX + exactly 2 impact-bass turns.
# Writes renders/knight-v4-mix.wav (unmastered; finish-audio.mjs masters to -14 LUFS). Optional 3rd arg "stem" = music+SFX only.
# Usage: python tools/mix_v4.py <project-dir> <ffmpeg> [stem]
import sys, os, json, subprocess
import numpy as np
P, FF = sys.argv[1], sys.argv[2]
STEM = len(sys.argv) > 3 and sys.argv[3] == "stem"
B = os.path.abspath(os.path.join(P, "..", ".."))
M = os.path.join(B, ".claude", "skills", "media-use", "audio", "assets", "sfx")
A = os.path.join(B, "backend", "assets", "sfx")
cuts = json.load(open(os.path.join(P, "storyboard", "v4-cuts.json")))
TOTAL = cuts["total"]; C = cuts["cuts"]
WORDS = json.load(open(os.path.join(P, "vo", "words.json"), encoding="utf8"))
def T(word, after=0.0):
    import re
    for w in WORDS:
        if w["s"] >= after - 1e-6 and re.sub(r"[^a-z0-9'-]", "", w["w"].lower()).startswith(word): return w["s"]
    raise KeyError(word)

def peak(f):  # time of the loudest sample (so hits land on the frame)
    raw = subprocess.run([FF, "-v", "error", "-i", f, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.abs(np.frombuffer(raw, np.int16)); return float(np.argmax(a)) / 8000 if len(a) else 0.0

def m(n): return os.path.join(M, n)
def a(n): return os.path.join(A, n)
SIL_A, SIL_B = T("no", 44) - 0.46, T("no", 44) - 0.04   # music drop-out before the thesis
SFX = [  # (file, hit time, gain dB, align: "peak" | "onset")
    (a("ui-pop-soft.mp3"), T("wall") - 0.1, -26, "onset"),               # e01 chip
    (a("whoosh-airy-a.mp3"), C["C1"], -26, "peak"),                      # zoom-through 1 (of 2)
    (m("click-soft.mp3"), T("one", 7), -24, "onset"), (a("ui-pop-soft.mp3"), T("ten", 8), -26, "onset"),
    (a("ui-swipe-slide.mp3"), C["C2"] - 0.3, -28, "onset"),              # crimson bar wipe
    (a("ui-pop-soft.mp3"), T("eight", 11) - 0.05, -26, "onset"),
    (m("click-soft.mp3"), T("skipped"), -23, "onset"),
    (a("whoosh-airy-b.mp3"), C["C3"], -27, "peak"),                      # zoom-through 2 (of 2)
    (m("click-soft.mp3"), T("power"), -24, "onset"), (a("ui-pop-soft.mp3"), T("abandoned"), -26, "onset"),
    (a("ui-pop-soft.mp3"), T("new", 21), -26, "onset"), (m("ping.mp3"), T("reused"), -27, "onset"), (m("click-soft.mp3"), T("switch"), -24, "onset"),
    (a("ui-notification-ping.mp3"), T("emails"), -25, "onset"),
    (m("impact-bass-1.mp3"), C["C6"], -13, "peak"),                      # BASS #1: hard contrast flip at 9:30
    (a("ui-pop-soft.mp3"), C["C6"] + 0.05, -25, "onset"),
    (a("ui-pop-soft.mp3"), T("four", 32) - 1.2 + C["C6"] - C["C6"], -25, "onset"),
    (m("click-soft.mp3"), T("rolling") - 0.8, -25, "onset"),
    (a("ui-swipe-slide.mp3"), C["C7"] - 0.3, -28, "onset"),
    (m("impact-bass-2.mp3"), T("sixty"), -14, "peak"),                   # BASS #2: the $460M loss lands
    (m("click-soft.mp3"), T("hacker") + 0.35, -24, "onset"), (m("click-soft.mp3"), T("villain") + 0.35, -24, "onset"),
    (a("ui-swipe-slide.mp3"), C["C9"] - 0.3, -28, "onset"),
]
for k in range(8):      # eight branches go crimson on "all eight"
    SFX.append((m("key-press.mp3"), T("all", 38.4) + 0.05 + k * 0.06, -29, "onset"))
for k in range(4):      # email cards stacking
    SFX.append((m("click-soft.mp3"), T("ninety") - 0.2 + k * 0.42, -27, "onset"))
ts = T("servers", 11) + 0.45
for k in range(7):      # LEDs light as the deploy scan passes
    SFX.append((m("key-press.mp3"), ts + 0.15 + (k % 4) * 0.38 + (k // 4) * 0.05, -29, "onset"))

inputs = ["-i", os.path.join(P, "vo", "vo.mp3"), "-i", os.path.join(P, "assets", "music", "groove-95.mp3")]
fc = []
MOFF = 0.52  # skip the bed's silent lead-in
fc.append(f"[1:a]atrim={MOFF}:{MOFF + TOTAL},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={TOTAL - 0.15}:d=0.15,volume=-17dB,"
          f"volume=enable='between(t,{SIL_A:.3f},{SIL_B:.3f})':volume=0,aformat=sample_rates=44100:channel_layouts=stereo[mus]")
fc.append("[0:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[vo0][vokey]")
fc.append("[vo0]volume=" + ("0" if STEM else "1") + "[vo]")
fc.append("[mus][vokey]sidechaincompress=threshold=0.03:ratio=3:attack=20:release=400:makeup=1[duck]")
labels = ["[vo]", "[duck]"]
idx = 2
for f, t, g, al in SFX:
    inputs += ["-i", f]
    off = peak(f) if al == "peak" else 0.0
    st = max(0.0, t - off)
    fc.append(f"[{idx}:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay={int(st * 1000)}|{int(st * 1000)},volume={g}dB[x{idx}]")
    labels.append(f"[x{idx}]"); idx += 1
fc.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{TOTAL},apad=whole_dur={TOTAL}[out]")
out = os.path.join(P, "renders", "knight-v4-stem-music-sfx.wav" if STEM else "knight-v4-mix.wav")
subprocess.run([FF, "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "44100", out], check=True)
print("mix written", out, "silence", round(SIL_A, 2), round(SIL_B, 2))
