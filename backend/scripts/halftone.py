# EarnEdits-style halftone: grayscale photo tinted cream, a 45-degree ink dot screen over the midtones and shadows, alpha kept.
# Usage: python tools/halftone.py in.png out.png [cell=8] [mix=.6] [contrast=1.35] [maxw=1400]
import sys, numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageDraw
src, dst = sys.argv[1], sys.argv[2]
cell = int(sys.argv[3]) if len(sys.argv) > 3 else 8
mix = float(sys.argv[4]) if len(sys.argv) > 4 else .6
con = float(sys.argv[5]) if len(sys.argv) > 5 else 1.35
maxw = int(sys.argv[6]) if len(sys.argv) > 6 else 1400
im = Image.open(src).convert("RGBA")
if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
a = im.split()[3]
g = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(con)
W, H = g.size; S = 4                                # supersample for smooth dots
big = g.resize((W * S, H * S), Image.BICUBIC)
L = np.asarray(big, dtype=np.float32) / 255.0
# rotated dot screen
yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32)
c = cell * S; th = np.pi / 4
u = (xx * np.cos(th) + yy * np.sin(th)) / c; v = (-xx * np.sin(th) + yy * np.cos(th)) / c
du, dv = u - np.round(u), v - np.round(v)
d = np.sqrt(du * du + dv * dv)                      # 0 at dot centre, up to .707
r = np.sqrt(np.clip(1 - L, 0, 1)) * 0.62            # darker = bigger dot
ink = (d < r).astype(np.float32)
dots = Image.fromarray(((1 - ink) * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
D = np.asarray(dots, dtype=np.float32) / 255.0
G = np.asarray(g, dtype=np.float32) / 255.0
v = G * (1 - mix) + D * mix                         # photo + screen
paper, inkc = np.array([237, 230, 218], np.float32), np.array([20, 16, 18], np.float32)
rgb = inkc + (paper - inkc) * v[..., None]
out = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert("RGBA"); out.putalpha(a)
out.save(dst, optimize=True); print(dst, out.size)
