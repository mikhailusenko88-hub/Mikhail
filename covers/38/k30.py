# Обложка 38 по правилу 30.11 («крупно и ярко»): тёплая комната, в центре окно, за стеклом синий вечер, а на стекле — белые морозные узоры
# (белое на синем — видно в мини); Рон крупно слева удивлён, Барсик справа улыбается; крупная надпись «КТО РИСУЕТ НА ОКНЕ?!».
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
rr = random.Random(38)
cv = scene(el, 'room_day', zoom=(0.5, 0.45, 1.15), sky=None, sat=1.45, bri=.95)
L = A.layer(); ImageDraw.Draw(L).rectangle([0, 0, BW, BH], fill=(255, 140, 60, 40)); cv.alpha_composite(L)
X0, Y0, X1, Y1 = BW * .27, BH * .08, BW * .73, BH * .70; fr = 22 * S
# стекло: синее вечернее небо
g = A.layer(); gd = ImageDraw.Draw(g)
for y in range(int(Y0), int(Y1)):
    t = (y - Y0) / (Y1 - Y0); gd.line([(X0, y), (X1, y)], fill=(int(25 + 70 * t), int(45 + 60 * t), int(130 + 60 * t), 255))
cv.alpha_composite(g)
fz = A.layer(); fd = ImageDraw.Draw(fz)
def fern(x, y, a, ln, w, dep):
    if dep <= 0 or ln < 6 * S: return
    x2, y2 = x + math.cos(a) * ln, y + math.sin(a) * ln; fd.line([(x, y), (x2, y2)], fill=(255, 255, 255, 240), width=max(2, int(w)))
    n = 4 + rr.randint(0, 2)
    for k2 in range(1, n + 1):
        t = k2 / (n + 1); px, py = x + (x2 - x) * t, y + (y2 - y) * t; l2 = ln * (.42 - t * .25)
        fern(px, py, a + .75, l2, w * .7, dep - 1); fern(px, py, a - .75, l2, w * .7, dep - 1)
for i in range(26):
    side = i % 4; t = rr.random()
    x = X0 + (X1 - X0) * t if side in (0, 2) else (X1 if side == 1 else X0); y = Y1 if side == 0 else (Y0 if side == 2 else Y0 + (Y1 - Y0) * t)
    a = math.atan2((Y0 + Y1) / 2 - y, (X0 + X1) / 2 - x) + rr.uniform(-.5, .5); fern(x, y, a, (90 + rr.random() * 110) * S, 4 * S, 3)
for i in range(8):
    x, y, s2 = X0 + rr.random() * (X1 - X0), Y0 + rr.random() * (Y1 - Y0), (9 + rr.random() * 10) * S
    for k2 in range(6): a = k2 * math.pi / 3; fd.line([(x, y), (x + math.cos(a) * s2, y + math.sin(a) * s2)], fill=(255, 255, 255, 235), width=3 * S)
m = Image.new('L', (BW, BH), 0); ImageDraw.Draw(m).rectangle([X0, Y0, X1, Y1], fill=255)
fz.putalpha(ImageChops.multiply(fz.split()[3], m)); cv.alpha_composite(fz)
FR = A.layer(); d = ImageDraw.Draw(FR); d.rectangle([X0 - fr, Y0 - fr, X1 + fr, Y1 + fr], outline=(250, 240, 222, 255), width=fr)
d.line([((X0 + X1) / 2, Y0), ((X0 + X1) / 2, Y1)], fill=(250, 240, 222, 255), width=int(fr * .6)); d.line([(X0, (Y0 + Y1) / 2), (X1, (Y0 + Y1) / 2)], fill=(250, 240, 222, 255), width=int(fr * .6))
sh = Image.new('RGBA', (BW, BH), (60, 30, 10, 0)); sh.putalpha(FR.split()[3].filter(ImageFilter.GaussianBlur(10 * S)).point(lambda v: v // 3)); cv.alpha_composite(sh, (5 * S, 7 * S)); cv.alpha_composite(FR)
put(cv, el, [
    {"img": pick(el, 'Рон', 'smeh', 'udiv', 'rad'), "cx": .15, "bottom": 1.0, "h": .88, "outline": 8},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .86, "bottom": 1.0, "h": .92, "outline": 8, "flip": True},
])
vignette(cv, .3)
finish(cv, el, 'СЕРИЯ 38', ['КТО РИСУЕТ', 'НА ОКНЕ?!'], out)
