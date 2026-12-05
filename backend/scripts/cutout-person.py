#!/usr/bin/env python3
"""Real-person / object cutout for the dark-story pipeline.

Usage:
  python backend/scripts/cutout-person.py IN.jpg OUT.png [--noir] [--outline OUT.svg]
         [--rim 0.9] [--pad 12] [--contrast 1.35] [--keep 1] [--mask MASK.png]

Steps:
  1. Background removal with `npx hyperframes remove-background` (skipped if --mask is given,
     or if IN already has an alpha channel).
  2. Matte clean-up: keep the N largest connected parts (--keep), fill holes, 1 px feather.
  3. Trim to the subject's bounding box (+ --pad px).
  4. --noir: grayscale, local contrast (CLAHE), gentle S-curve, crimson rim light on the matte edge.
  5. --outline: exact silhouette as an SVG <path> (same pixel space as OUT.png) for GSAP DrawSVG.
Always open OUT.png with the image tool afterwards: automatic mattes can drop limbs or keep junk.
"""
import argparse, os, subprocess, sys, tempfile, shutil
import cv2
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--noir", action="store_true")
ap.add_argument("--outline")
ap.add_argument("--rim", type=float, default=0.9)
ap.add_argument("--pad", type=int, default=12)
ap.add_argument("--contrast", type=float, default=1.35)
ap.add_argument("--keep", type=int, default=1, help="keep the N largest matte parts")
ap.add_argument("--mask", help="use this mask/alpha PNG instead of automatic removal")
a = ap.parse_args()

inp, out = os.path.abspath(a.inp), os.path.abspath(a.out)
src = cv2.imread(inp, cv2.IMREAD_UNCHANGED)
if src is None: sys.exit(f"cannot read {inp}")

if a.mask:
    m = cv2.imread(os.path.abspath(a.mask), cv2.IMREAD_UNCHANGED)
    alpha = m[:, :, 3] if m.ndim == 3 and m.shape[2] == 4 else (m if m.ndim == 2 else cv2.cvtColor(m, cv2.COLOR_BGR2GRAY))
    rgb = src[:, :, :3] if src.ndim == 3 else cv2.cvtColor(src, cv2.COLOR_GRAY2BGR)
elif src.ndim == 3 and src.shape[2] == 4 and src[:, :, 3].min() < 250:
    rgb, alpha = src[:, :, :3], src[:, :, 3]
else:
    tmpd = tempfile.mkdtemp()
    tmp = os.path.join(tmpd, "rb.png")
    npx = shutil.which("npx") or shutil.which("npx.cmd") or "npx"
    r = subprocess.run([npx, "-y", "hyperframes@0.9.53", "remove-background", inp, "-o", tmp], capture_output=True, text=True, shell=(os.name == "nt"))
    if not os.path.exists(tmp): sys.exit("remove-background failed:\n" + r.stdout[-800:] + r.stderr[-800:])
    rb = cv2.imread(tmp, cv2.IMREAD_UNCHANGED)
    rgb, alpha = rb[:, :, :3], rb[:, :, 3]

# --- matte clean-up ---
bin_ = (alpha > 96).astype(np.uint8)
n, lab, stats, _ = cv2.connectedComponentsWithStats(bin_, 8)
if n > 1:
    order = np.argsort(-stats[1:, cv2.CC_STAT_AREA]) + 1
    keep = np.isin(lab, order[: a.keep])
    alpha = np.where(keep, alpha, 0).astype(np.uint8)
# fill interior holes
filled = alpha.copy(); cnts, _ = cv2.findContours((alpha > 96).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
hole = np.zeros_like(alpha); cv2.drawContours(hole, cnts, -1, 255, -1)
alpha = np.maximum(alpha, np.where((hole > 0) & (alpha < 96), 255, 0).astype(np.uint8))
alpha = cv2.GaussianBlur(alpha, (3, 3), 0)

ys, xs = np.where(alpha > 16)
if len(xs) == 0: sys.exit("empty matte: background removal found no subject")
x0, x1 = max(0, xs.min() - a.pad), min(alpha.shape[1], xs.max() + a.pad + 1)
y0, y1 = max(0, ys.min() - a.pad), min(alpha.shape[0], ys.max() + a.pad + 1)
rgb, alpha = rgb[y0:y1, x0:x1].copy(), alpha[y0:y1, x0:x1].copy()

if a.noir:
    g = cv2.cvtColor(rgb, cv2.COLOR_BGR2GRAY)
    g = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8)).apply(g)
    f = g.astype(np.float32) / 255.0
    f = np.clip((f - 0.5) * a.contrast + 0.5, 0, 1)
    f = f * f * (3 - 2 * f)  # S-curve
    base = np.dstack([f, f, f]) * np.array([0.93, 0.94, 0.96])  # cool paper-white tone (BGR)
    # crimson rim: thin band inside the matte edge, stronger on one side
    hard = (alpha > 128).astype(np.uint8) * 255
    k = max(3, int(min(hard.shape) * 0.012)) | 1
    inner = cv2.erode(hard, np.ones((k, k), np.uint8))
    rim = cv2.GaussianBlur((hard - inner).astype(np.float32) / 255.0, (k * 2 + 1, k * 2 + 1), 0)
    ramp = np.linspace(0.35, 1.0, rim.shape[1])[None, :]
    rim = np.clip(rim * ramp * a.rim * 1.6, 0, 1)[:, :, None]
    crimson = np.array([38, 38, 220], np.float32)[None, None, :] / 255.0  # BGR of #DC2626
    out_rgb = base * (1 - rim) + crimson * rim
    rgb = np.clip(out_rgb * 255, 0, 255).astype(np.uint8)

cv2.imwrite(out, np.dstack([rgb, alpha]))

if a.outline:
    cs, _ = cv2.findContours((alpha > 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cs = sorted(cs, key=cv2.contourArea, reverse=True)[: a.keep]
    eps = 0.0015 * max(alpha.shape)
    d = ""
    for c in cs:
        p = cv2.approxPolyDP(c, eps, True).reshape(-1, 2)
        d += "M" + " L".join(f"{x} {y}" for x, y in p) + " Z "
    h, w = alpha.shape
    open(a.outline, "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<path d="{d.strip()}" fill="none" stroke="#DC2626" stroke-width="6" stroke-linejoin="round"/></svg>\n')

cover = float((alpha > 128).mean())
print(f"{out}: {alpha.shape[1]}x{alpha.shape[0]} subject cover {cover:.0%}" + (f", outline -> {a.outline}" if a.outline else ""))
