# OpenAI breakout sound: Jonathan VO + minimalist dark groove (ducked) + quiet tactile micro-SFX + exactly 2 impact-bass turns.
# Writes renders/breakout-mix.wav (unmastered; finish-audio.mjs masters to -14 LUFS). Optional 3rd arg "stem" = music+SFX only.
# Usage: python tools/mix_breakout.py <project-dir> <ffmpeg> [stem]
import sys, os, json, subprocess
import numpy as np
P, FF = sys.argv[1], sys.argv[2]
STEM = len(sys.argv) > 3 and sys.argv[3] == "stem"
B = os.path.abspath(os.path.join(P, "..", ".."))
M = os.path.join(B, ".claude", "skills", "media-use", "audio", "assets", "sfx")
A = os.path.join(B, "backend", "assets", "sfx")
cuts = json.load(open(os.path.join(P, "storyboard", "cuts.json")))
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
SIL_A, SIL_B = T("and", 46) - 0.6, T("and", 46) - 0.06   # music drop-out before the loop line
CUT_A, CUT_B = T("cut", 33.9), C["o10"] - 0.1            # silence when Hugging Face cuts the lights
SFX = [  # (file, hit time, gain dB, align)
    (a("ui-pop-soft.mp3"), 0.15, -26, "onset"),
    (m("click-soft.mp3"), T("sandbox") - 0.1, -24, "onset"),
    (a("scissors-snip.mp3"), T("told") - 0.05, -30, "onset"),
    (a("whoosh-airy-a.mp3"), C["o02"], -25, "peak"),                       # zoom-through into the light
    (a("ui-swipe-slide.mp3"), C["o03"] - 0.3, -28, "onset"),              # wave wipe
    (a("ui-pop-soft.mp3"), T("down"), -24, "onset"),
    (a("whoosh-airy-b.mp3"), C["o04"], -26, "peak"),                       # zoom-through into the folder
    (a("hit-soft-boom.mp3"), T("read") + 0.3, -26, "onset"),               # note lands
    (a("ui-swipe-slide.mp3"), C["o05"] - 0.3, -28, "onset"),              # bar wipe
    (m("click-soft.mp3"), T("flaw"), -23, "onset"),
    (m("glitch-1.mp3"), T("slipped"), -27, "onset"),
    (m("impact-bass-1.mp3"), C["o06"], -13, "peak"),                       # BASS #1: hard flip to paper
    (a("ui-pop-soft.mp3"), T("answers") + 0.1, -25, "onset"),
    (a("ui-swipe-slide.mp3"), C["o07"] - 0.3, -28, "onset"),              # wave wipe
    (a("hit-soft-boom.mp3"), T("cut", 33.9), -17, "onset"),                # the lights go out
    (a("whoosh-airy-a.mp3"), C["o10"], -27, "peak"),
    (a("keyboard-typing-short.mp3"), T("this", 37), -30, "onset"),
    (a("keyboard-typing-short.mp3"), T("but", 40), -30, "onset"),
    (a("ui-swipe-slide.mp3"), C["o11"] - 0.3, -28, "onset"),
    (a("scissors-snip.mp3"), T("free") + 0.3, -28, "onset"),
    (m("impact-bass-2.mp3"), T("pass"), -14, "peak"),                      # BASS #2: PASS
    (a("whoosh-airy-b.mp3"), C["o12"], -30, "peak"),
]
for k in range(3):
    SFX.append((m("click-soft.mp3"), T("turned") + k * 0.16, -25, "onset"))
for w in ["so", "they", "notes", "hidden", "folder"]:
    SFX.append((m("key-press.mp3"), T(w, 13) - 0.1, -28, "onset"))
pB, pS = T("moved"), T("until")
for k in range(16):     # each server lighting red
    SFX.append((m("key-press.mp3"), pB + k * (pS - pB) / 16, -30, "onset"))

inputs = ["-i", os.path.join(P, "vo", "vo.mp3"), "-i", os.path.join(P, "assets", "music", "groove.mp3")]
fc = []
MOFF = 0.52  # skip the bed's silent lead-in
fc.append(f"[1:a]atrim={MOFF}:{MOFF + TOTAL},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={TOTAL - 0.15}:d=0.15,volume=-17dB,"
          f"volume=enable='between(t,{SIL_A:.3f},{SIL_B:.3f})':volume=0,volume=enable='between(t,{CUT_A:.3f},{CUT_B:.3f})':volume=0.12,aformat=sample_rates=44100:channel_layouts=stereo[mus]")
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
out = os.path.join(P, "renders", "breakout-stem-music-sfx.wav" if STEM else "breakout-mix.wav")
subprocess.run([FF, "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "44100", out], check=True)
print("mix written", out, "silence", round(SIL_A, 2), round(SIL_B, 2))
