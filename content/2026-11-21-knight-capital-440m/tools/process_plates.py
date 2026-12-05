# Grade real photos into 1080x1920 noir plates and object cutouts for the Knight reel.
import sys, os
import cv2, numpy as np
P = sys.argv[1]
I = lambda *p: os.path.join(P, "ingredients", *p)
O = lambda *p: os.path.join(P, "assets", *p)

def cover(img, W=1080, H=1920, cx=0.5, cy=0.5):
    h, w = img.shape[:2]; s = max(W / w, H / h)
    img = cv2.resize(img, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_AREA)
    h, w = img.shape[:2]; x = int((w - W) * cx); y = int((h - H) * cy)
    return img[y:y + H, x:x + W]

def noir(gray, contrast=1.5, gamma=1.0):
    g = cv2.createCLAHE(2.0, (8, 8)).apply(gray).astype(np.float32) / 255
    g = np.clip((g - .5) * contrast + .5, 0, 1) ** gamma
    return g * g * (3 - 2 * g)

def vignette(H, W, cx=.5, cy=.45, r=.75, power=1.8):
    y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x / W - cx) / r) ** 2 + ((y / H - cy) / (r * 1.2)) ** 2)
    return np.clip(1 - d ** power, 0, 1)

def crimson_grade(g, tint=(0.11, 0.15, 0.86), shadow=(0.03, 0.03, 0.035)):
    # map luminance: shadows -> near-black, mids/highs -> crimson-leaning light (BGR)
    t = np.array(tint, np.float32); s = np.array(shadow, np.float32)
    hi = np.array([0.80, 0.82, 0.90], np.float32)
    g3 = g[..., None]
    col = s * (1 - g3) + t * g3
    col = col * (1 - g3 ** 3) + hi * (g3 ** 3)   # top highlights roll to off-white
    return col

# 1 · NYSE floor plate, crimson chiaroscuro
im = cv2.imread(I("commons", "trading-floor.jpg"))
im = cover(im, cx=0.42, cy=0.5)
g = noir(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 2.1, 1.9)
v = vignette(1920, 1080, .55, .62, .62, 2.2)
g = g * (0.06 + 0.94 * v)
col = crimson_grade(g, tint=(0.05, 0.06, 0.70), shadow=(0.012, 0.012, 0.016))
cv2.imwrite(O("plates", "floor-crimson.jpg"), np.clip(col * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])

# 2 · server chassis rotated into a vertical rack, cold B&W
im = cv2.imread(I("real", "unsplash", "oZPwn40zCK4.jpg"))
im = cv2.rotate(im, cv2.ROTATE_90_CLOCKWISE)
im = cover(im, cx=0.5, cy=0.5)
g = noir(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.45, 1.35)
v = vignette(1920, 1080, .5, .5, .85)
g = g * (0.18 + 0.82 * v)
col = np.dstack([g * 1.0, g * 0.97, g * 0.93])  # slightly cold
cv2.imwrite(O("plates", "server-rack.jpg"), np.clip(col * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])

# 3 · $100 bill cutout (bright note on dark cloth), straightened, high-contrast grayscale
im = cv2.imread(I("real", "unsplash", "oCKWot5jzIw.jpg"))
gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
_, th = cv2.threshold(cv2.GaussianBlur(gray, (9, 9), 0), 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
th = cv2.morphologyEx(th, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
cs, _ = cv2.findContours(th, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
c = max(cs, key=cv2.contourArea)
rect = cv2.minAreaRect(c); box = cv2.boxPoints(rect)
# order corners tl,tr,br,bl
s = box.sum(1); d = np.diff(box, axis=1).ravel()
tl, br = box[np.argmin(s)], box[np.argmax(s)]; tr, bl = box[np.argmin(d)], box[np.argmax(d)]
W = int(max(np.linalg.norm(tr - tl), np.linalg.norm(br - bl))); H = int(max(np.linalg.norm(bl - tl), np.linalg.norm(br - tr)))
M = cv2.getPerspectiveTransform(np.float32([tl, tr, br, bl]), np.float32([[0, 0], [W, 0], [W, H], [0, H]]))
note = cv2.warpPerspective(im, M, (W, H))
inset = 6; note = note[inset:-inset, inset:-inset]
g = noir(cv2.cvtColor(note, cv2.COLOR_BGR2GRAY), 1.35, 1.05)
bgr = np.dstack([g * .93, g * .95, g * .97])
a = np.full(g.shape, 255, np.uint8)
cv2.imwrite(O("cutouts", "bill-100.png"), np.dstack([np.clip(bgr * 255, 0, 255).astype(np.uint8), a]))

# 4 · SEC document paper base (clean, crisp)
im = cv2.imread(I("real", "unsplash", "p-NxbuURLQqp8.jpg"))
h, w = im.shape[:2]; crop = im[:, int(w * .2):int(w * .2) + int(h * 0.773)]  # ~ letter ratio 8.5x11
crop = cv2.resize(crop, (1700, 2200), interpolation=cv2.INTER_AREA)
crop = cv2.convertScaleAbs(crop, alpha=1.08, beta=6)
cv2.imwrite(O("plates", "paper-sec.jpg"), crop, [cv2.IMWRITE_JPEG_QUALITY, 92])

# 5 · torn newspaper clipping base: crumpled paper with ragged torn alpha edge
im = cv2.imread(I("real", "unsplash", "p-pQF9NtdFXhg.jpg"))
im = cv2.resize(im[1000:1000 + 3600, 400:400 + 5400], (1500, 1000), interpolation=cv2.INTER_AREA)
im = cv2.convertScaleAbs(cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), alpha=1.0, beta=-8)
im = (im.astype(np.float32) * np.array([0.86, 0.92, 0.97])).astype(np.uint8)  # warm newsprint
h, w = im.shape[:2]; rng = np.random.default_rng(7)
def ragged(n, amp, base):
    pts = np.cumsum(rng.normal(0, amp, n)); pts -= np.linspace(pts[0], pts[-1], n); return base + pts
mask = np.zeros((h, w), np.uint8)
top = ragged(w, 2.2, 26); bot = ragged(w, 2.2, h - 30); lef = ragged(h, 1.8, 22); rig = ragged(h, 2.6, w - 28)
poly = [(x, top[x]) for x in range(0, w, 3)] + [(rig[y], y) for y in range(0, h, 3)] + [(x, bot[x]) for x in range(w - 1, 0, -3)] + [(lef[y], y) for y in range(h - 1, 0, -3)]
cv2.fillPoly(mask, [np.array(poly, np.int32)], 255)
mask = cv2.GaussianBlur(mask, (3, 3), 0)
# fibrous lighter rim along the tear
edge = cv2.morphologyEx(mask, cv2.MORPH_GRADIENT, np.ones((9, 9), np.uint8)).astype(np.float32)[..., None] / 255
im = np.clip(im.astype(np.float32) * (1 - edge * .25) + 255 * edge * .25, 0, 255).astype(np.uint8)
cv2.imwrite(O("cutouts", "clipping-paper.png"), np.dstack([im, mask]))
print("plates done")

# 6 · dark cash-pile texture for the collapse background
im = cv2.imread(I("real", "unsplash", "WFvvQj48KeA.jpg"))
im = cover(im, cx=0.5, cy=0.5)
g = noir(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.5, 1.6)
v = vignette(1920, 1080, .5, .45, .7, 2.0)
g = g * (0.05 + 0.55 * v)
col = crimson_grade(g, tint=(0.10, 0.11, 0.55), shadow=(0.01, 0.01, 0.014))
cv2.imwrite(O("plates", "cash-dark.jpg"), np.clip(col * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
print("cash plate done")

# 7 · NYSE floor, cold steel B&W (context beat) and near-black (thesis beat)
im = cv2.imread(I("commons", "trading-floor.jpg"))
im = cover(im, cx=0.42, cy=0.5)
g0 = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
g = noir(g0, 1.7, 1.5) * (0.10 + 0.90 * vignette(1920, 1080, .5, .5, .8, 2.0))
cv2.imwrite(O("plates", "floor-cold.jpg"), np.clip(np.dstack([g * 1.0, g * .96, g * .9]) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
g = noir(g0, 2.0, 2.2) * (0.03 + 0.45 * vignette(1920, 1080, .5, .5, .7, 2.2))
cv2.imwrite(O("plates", "floor-dark.jpg"), np.clip(crimson_grade(g, tint=(0.08, 0.09, 0.5), shadow=(0.01, 0.01, 0.012)) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
print("floor variants done")

# 8 · v3 variety plates
U = lambda f: I("real", "unsplash", f)
im = cover(cv2.imread(U("n-1QSXCd0LHVs.jpg")), cx=0.5, cy=0.35)          # NYSE pediment, cold steel
g = noir(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.7, 1.45) * (0.10 + 0.90 * vignette(1920, 1080, .5, .4, .8, 2.0))
cv2.imwrite(O("plates", "nyse-pediment.jpg"), np.clip(np.dstack([g, g * .965, g * .91]) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
im = cover(cv2.imread(U("n-KMAED5u3-Xk.jpg")), cx=0.5, cy=0.5)           # NYSE columns + flags, crimson
g = noir(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.9, 1.7) * (0.06 + 0.94 * vignette(1920, 1080, .5, .5, .7, 2.0))
cv2.imwrite(O("plates", "nyse-columns.jpg"), np.clip(crimson_grade(g, tint=(0.06, 0.07, 0.72), shadow=(0.012, 0.012, 0.016)) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
im = cover(cv2.imread(U("n-fiXLQXAhCfk.jpg")), cx=0.35, cy=0.5)          # crashing candles: keep reds, kill greens/blues
b, gch, r = [c.astype(np.float32) for c in cv2.split(im)]
lum = (0.3 * r + 0.59 * gch + 0.11 * b) / 255
redness = np.clip((r - np.maximum(gch, b)) / 255 * 2.2, 0, 1)
base = lum * 0.35
out = np.dstack([base * .9 + redness * 0.10, base * .9 + redness * 0.10, base + redness * 0.95])
out *= (0.25 + 0.75 * vignette(1920, 1080, .45, .5, .8, 2.0))[..., None]
cv2.imwrite(O("plates", "candles-red.jpg"), np.clip(out * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
im = cover(cv2.imread(U("n-1Kt16A6C4R4.jpg")), cx=0.5, cy=0.5)           # Wall St canyon, dark B&W
g = noir(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 1.8, 1.9) * (0.08 + 0.80 * vignette(1920, 1080, .5, .3, .8, 2.0))
cv2.imwrite(O("plates", "wallst-canyon.jpg"), np.clip(np.dstack([g, g * .97, g * .94]) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
print("v3 plates done")
