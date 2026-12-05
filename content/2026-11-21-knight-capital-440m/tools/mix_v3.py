# Knight v3 sound mix: Christopher VO + two-stage score (ducked) + hard 0.45 s silence + SFX on transitions/flips.
# Writes renders/knight-v3-mix.wav (unmastered; finish-audio.mjs masters to -14 LUFS).
import sys, os, subprocess
P, FF = sys.argv[1], sys.argv[2]
B = os.path.abspath(os.path.join(P, "..", ".."))
M = os.path.join(B, ".claude", "skills", "media-use", "audio", "assets", "sfx")
A = os.path.join(B, "backend", "assets", "sfx")
TOTAL = 69.75
SIL_A, SIL_B = 63.00, 63.45          # hard music silence before "No hacker" (63.49)
STAGE2_AT = 34.30                     # escalation: 9:30 market open
# (file, hit time, peak offset in file, trim start, trim dur, gain dB)
W = (os.path.join(M, "whoosh-cinematic.mp3"), 2.502)
SFX = [
  (W, 2.95, -17), (W, 11.95, -17), (W, 17.90, -16), (W, 40.10, -17), (W, 47.65, -17), (W, 54.85, -16), (W, 69.72, -17),  # whips / zoom-throughs
  ((os.path.join(A, "chaos-papers-swirl.mp3"), 0.881), 6.70, -19), ((os.path.join(A, "chaos-papers-swirl.mp3"), 0.881), 59.25, -19),  # paper sweeps
  ((os.path.join(M, "impact-bass-1.mp3"), 0.073), 26.05, -12),   # flash: 08 -> 08:01 (contrast flip)
  ((os.path.join(M, "glitch-1.mp3"), 0.817), 26.02, -24),
  ((os.path.join(M, "impact-bass-2.mp3"), 0.361), 34.30, -16),   # flash: 9:30 market open
  ((os.path.join(M, "impact-bass-1.mp3"), 0.073), 53.13, -14),   # all eight servers turn red
  ((os.path.join(M, "impact-bass-2.mp3"), 0.361), 58.45, -16),   # -$460M lands
  ((os.path.join(M, "click-soft.mp3"), 0.051), 31.44, -18),     # 97 counter
  ((os.path.join(M, "click-soft.mp3"), 0.051), 33.06, -18),     # UNREVIEWED stamp
]
inputs = ["-i", os.path.join(P, "vo", "vo.mp3"),
          "-i", os.path.join(P, "assets", "music", "stage1-drone.mp3"),
          "-i", os.path.join(P, "assets", "music", "stage2-pulse.mp3"),
          "-i", os.path.join(M, "riser.mp3")]
fc = []
# music: stage 1 drone, crossfade into stage 2 pulse, hard silence, drone tail for the loop
fc.append(f"[1:a]atrim=0:{STAGE2_AT+0.4},asetpts=PTS-STARTPTS,afade=t=in:d=1.5,afade=t=out:st={STAGE2_AT-0.3}:d=0.6,volume=-17dB[m1]")
fc.append(f"[2:a]atrim=0:{SIL_A-STAGE2_AT+0.3},asetpts=PTS-STARTPTS,afade=t=in:d=0.35,afade=t=out:st={SIL_A-STAGE2_AT+0.25-0.06}:d=0.06,adelay={int((STAGE2_AT-0.25)*1000)}|{int((STAGE2_AT-0.25)*1000)},volume=-16dB[m2]")
fc.append(f"[1:a]atrim=4:{4+TOTAL-SIL_B},asetpts=PTS-STARTPTS,afade=t=in:d=0.25,adelay={int(SIL_B*1000)}|{int(SIL_B*1000)},volume=-14dB[m3]")
fc.append("[m1][m2][m3]amix=inputs=3:normalize=0:duration=longest,aformat=sample_rates=44100:channel_layouts=stereo[mus]")
# hard gate the silence window (belt and braces)
fc.append(f"[mus]volume=enable='between(t,{SIL_A},{SIL_B})':volume=0[musg]")
# duck music under the VO
STEM = len(sys.argv) > 3 and sys.argv[3] == "stem"
fc.append("[0:a]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[vo0][vokey]")
fc.append("[vo0]volume=" + ("0" if STEM else "1") + "[vo]")
fc.append("[musg][vokey]sidechaincompress=threshold=0.02:ratio=4:attack=15:release=350:makeup=1[duck]")
# riser into the 9:30 flash (riser peak lands on the cut)
rpk = 3.982
fc.append(f"[3:a]atrim=0:{rpk},asetpts=PTS-STARTPTS,afade=t=in:d=1.5,adelay={int((STAGE2_AT-rpk)*1000)}|{int((STAGE2_AT-rpk)*1000)},volume=-17dB[riser]")
labels = ["[vo]", "[duck]", "[riser]"]
idx = 4
for (f, peak), t, g in SFX:
    inputs += ["-i", f]
    start = max(0, t - peak)
    if "whoosh" in f:   # use a 1.1 s slice around the whoosh peak so it hugs the transition
        fc.append(f"[{idx}:a]atrim={peak-0.75}:{peak+0.35},asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=0.9:d=0.2,adelay={int(max(0,t-0.75)*1000)}|{int(max(0,t-0.75)*1000)},volume={g}dB[x{idx}]")
    else:
        fc.append(f"[{idx}:a]adelay={int(start*1000)}|{int(start*1000)},volume={g}dB[x{idx}]")
    labels.append(f"[x{idx}]"); idx += 1
fc.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{TOTAL},apad=whole_dur={TOTAL}[out]")
out = os.path.join(P, "renders", "knight-v3-stem-music-sfx.wav" if STEM else "knight-v3-mix.wav")
subprocess.run([FF, "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[out]", "-ar", "44100", out], check=True)
print("mix written", out)
