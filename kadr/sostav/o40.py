# Обложка 40 «Санки едут сами?!» — проба Claude 01.12: живая сцена-действие как у 20/24/28.
# Санки сами несутся с горки на закате (крупно, по диагонали, снежный шлейф и линии скорости), герои рядом смеются:
# Барсик со «смеющимися глазами» слева, Рон и Топа справа вплотную друг к другу. Свиток с вопросом крупно.
import os, sys, math, random
os.environ.setdefault('OBLOZHKA', '/home/claude/cov/ok'); sys.path.insert(0, '/home/claude/cov/covers'); sys.path.insert(0, '/home/claude/cov')
from stil30 import *
from PIL import Image, ImageDraw, ImageFilter
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.30, 0.50, 1.08), sky='zakat', hz=.36, sat=1.55, blur=1.2)
glow(cv, .47, .42, .32, col=(255, 200, 120), a=170)
snow(cv, 120, seed=40, keep=(.47, .45, .22))
# склон под санками: снежная горка по диагонали (слева-сверху вниз направо)
L = A.layer(); d = ImageDraw.Draw(L)
pts = [(-BW * .05, BH * .38)] + [(BW * x, BH * (.38 + .42 * (x + .05) ** 1.25)) for x in [i / 40 for i in range(41)]] + [(BW * 1.05, BH * 1.1), (-BW * .05, BH * 1.1)]
d.polygon(pts, fill=(250, 236, 240, 255)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(3 * S)))
L = A.layer(); d = ImageDraw.Draw(L)
d.line([(BW * x, BH * (.38 + .42 * (x + .05) ** 1.25) + 6 * S) for x in [i / 40 for i in range(41)]], fill=(150, 120, 190, 150), width=int(10 * S))
cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
# санки: крупно, наклон «с горки», шлейф снега сзади-слева и линии скорости
sled = Image.open(os.path.join(el, 'v_sled_GLAVNOE.png')).convert('RGBA')
sw = int(BW * .44); sh_ = int(sled.height * sw / sled.width); sled = sled.resize((sw, sh_), Image.LANCZOS).rotate(-13, resample=Image.BICUBIC, expand=True)
sx, sy = int(BW * .52 - sled.width / 2), int(BH * .36 - sled.height / 2)
L = A.layer(); d = ImageDraw.Draw(L); rnd = random.Random(4)
for i in range(9):   # линии скорости
    y = sy + sled.height * (.10 + .08 * i); x1 = sx + sled.width * .10; x0 = x1 - BW * rnd.uniform(.09, .20)
    d.line([(x0, y - (x1 - x0) * .23), (x1, y)], fill=(255, 255, 255, 210), width=int(6 * S))
cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.2 * S)))
L = A.layer(); d = ImageDraw.Draw(L)
for i in range(220):  # снежный шлейф из-под полозьев
    t = rnd.random(); x = sx + sled.width * (.10 + .30 * rnd.random()) - BW * .18 * t; y = sy + sled.height * (.78 + .14 * rnd.random()) - BH * .07 * t - BH * .05 * rnd.random()
    r = S * rnd.uniform(3, 10) * (1 - .5 * t); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255))
cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(6 * S))); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(.8 * S)))
A_ = sled.split()[3]; o = A_.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2))
ol = Image.new('RGBA', sled.size, (255, 255, 255, 0)); ol.putalpha(o); shd = Image.new('RGBA', sled.size, (30, 10, 40, 0)); shd.putalpha(A_.filter(ImageFilter.GaussianBlur(14 * S)).point(lambda v: int(v * .5)))
cv.alpha_composite(shd, (sx + 10 * S, sy + 26 * S)); cv.alpha_composite(ol, (sx, sy)); cv.alpha_composite(sled, (sx, sy))
put(cv, el, [
    {"img": 'g4_Топа_smeh.png', "cx": .875, "bottom": 1.0, "h": .74, "outline": 8, "rot": 4},
    {"img": 'g2_Рон_smeh.png', "cx": .725, "bottom": 1.04, "h": .70, "outline": 8, "rot": -3},
    {"img": 'g1_Барсик_happy.png', "cx": .145, "bottom": 1.04, "h": .82, "outline": 8, "rot": 4},
])
vignette(cv, .30)
finish(cv, el, 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], out, maxw=.56, base=96)
