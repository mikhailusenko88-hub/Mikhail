# Обложка 39 «Почему у снежинки лучики?!» — проба Claude 01.12: огромная снежинка, Барсик рассматривает её в лупу
# (в стекле лучики видны крупнее — сама загадка), Барсик и Филя смеются. Тёплый закат, свиток крупно.
import os, sys, math, random
os.environ.setdefault('OBLOZHKA', '/home/claude/cov/ok'); sys.path.insert(0, '/home/claude/cov/covers'); sys.path.insert(0, '/home/claude/cov')
from stil30 import *
from PIL import Image, ImageDraw, ImageFilter, ImageChops
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.55, 0.52, 1.10), sky='zakat', hz=.34, sat=1.5, blur=1.2)
FX, FY, FR = .45, .40, .27
rays(cv, FX, FY, n=18, a=55); glow(cv, FX, FY, .30, col=(255, 215, 140), a=190)
snow(cv, 150, seed=39, keep=(FX, FY, .25))
L = A.layer(); flake(L, FX, FY, FR); cv.alpha_composite(L)
# лупа: круглое стекло на правом нижнем луче, в нём тот же лучик ×1.9
ang = math.radians(30); LX = FX + .52 * FR * BH / BW * math.cos(ang); LY = FY + .52 * FR * math.sin(ang); LR = .16
cx, cy, R = BW * LX, BH * LY, BH * LR; K = 1.9
big = A.layer(); g = Image.new('RGBA', (BW, BH), (200, 235, 255, 0)); M = Image.new('L', (BW, BH), 0); ImageDraw.Draw(M).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
glass = Image.new('RGBA', (BW, BH), (190, 228, 255, 255)); glass.putalpha(M.point(lambda v: int(v * .30)))
fx2, fy2 = LX + K * (FX - LX) * BH / BW * BW / BH, LY + K * (FY - LY)
flake(big, LX + K * (FX - LX), LY + K * (FY - LY), FR * K)
big.putalpha(ImageChops.multiply(big.split()[3], M))
# ручка (за стеклом, вниз-вправо к Барсику)
H_ = A.layer(); d = ImageDraw.Draw(H_); a = math.radians(48); x0, y0 = cx + math.cos(a) * R * 1.05, cy + math.sin(a) * R * 1.05
x1, y1 = x0 + math.cos(a) * BH * .20, y0 + math.sin(a) * BH * .20
d.line([(x0, y0), (x1, y1)], fill=(150, 70, 30, 255), width=int(BH * .055)); d.ellipse([x1 - BH * .0275, y1 - BH * .0275, x1 + BH * .0275, y1 + BH * .0275], fill=(150, 70, 30, 255))
d.line([(x0 + 4 * S, y0 - 6 * S), (x1 + 4 * S, y1 - 6 * S)], fill=(205, 120, 70, 255), width=int(BH * .014))
sh = Image.new('RGBA', (BW, BH), (20, 10, 40, 0)); sh.putalpha(H_.split()[3].filter(ImageFilter.GaussianBlur(10 * S)).point(lambda v: int(v * .45)))
cv.alpha_composite(sh, (8 * S, 14 * S)); cv.alpha_composite(H_)
cv.alpha_composite(glass); cv.alpha_composite(big)
R_ = A.layer(); d = ImageDraw.Draw(R_); w = int(BH * .035)
d.ellipse([cx - R - w, cy - R - w, cx + R + w, cy + R + w], fill=(255, 255, 255, 255)); d.ellipse([cx - R - w * .75, cy - R - w * .75, cx + R + w * .75, cy + R + w * .75], fill=(150, 95, 10, 255))
d.ellipse([cx - R - w * .55, cy - R - w * .55, cx + R + w * .55, cy + R + w * .55], fill=(235, 175, 40, 255)); d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(0, 0, 0, 0))
d.arc([cx - R + w * .2, cy - R + w * .2, cx + R - w * .2, cy + R - w * .2], 200, 260, fill=(255, 255, 255, 200), width=int(w * .5))  # блик
cv.alpha_composite(R_)
put(cv, el, [
    {"img": "g3_Филя_smeh.png", "cx": .12, "bottom": .84, "h": .66, "outline": 8, "rot": 5},
    {"img": 'g1_Барсик_happy.png', "cx": .80, "bottom": 1.05, "h": .86, "outline": 8, "rot": -3},
])
vignette(cv, .28)
finish(cv, el, 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], out, maxw=.62, base=92)
