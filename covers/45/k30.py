# Обложка 45 по правилу 30.11 («крупно и ярко», лица смеются): зимний закат, в центре крупная зелёная ёлка-наклейка
# со снегом на лапах, рядом — голая берёза (белый ствол с чёрными полосками, ветки без листьев, снег на ветках) —
# загадка видна без букв; Барсик слева и Рон справа смеются; крупная надпись «ПОЧЕМУ ЁЛКА ЗИМОЙ ЗЕЛЁНАЯ?!».
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *

def fir(cv, fx, fy, h):
    """Ёлка-наклейка: 4 яруса с зубчатыми «лапами», свет слева, снег на каждой лапе, белая обводка. fx — центр, fy — низ нижнего яруса, h — высота (доли)."""
    cx, by, H = BW * fx, BH * fy, BH * h
    tiers = [(1.00, .00, .42, 7), (.80, .23, .38, 6), (.60, .44, .34, 5), (.40, .63, .37, 4)]   # ширина, низ, высота яруса (доли H), зубцов
    def poly(w, y0, th, n, dl=0, k=1.0):
        W = H * .64 * w / 2 * k + dl; yb = by - H * y0 + dl * .5; yt = by - H * (y0 + th) - dl; tooth = H * .055
        pts = [(cx, yt), (cx + W, yb)]
        for i in range(2 * n, -1, -1):
            x = cx - W + 2 * W * i / (2 * n); y = yb - (tooth if i % 2 else 0) * (1 if dl == 0 else .6)
            pts.append((x, y))
        return pts, W, yb, yt
    L = A.layer(); d = ImageDraw.Draw(L)
    tw = H * .075
    d.rectangle([cx - tw - 9 * S, by - H * .05, cx + tw + 9 * S, by + H * .1 + 9 * S], fill=(255, 255, 255, 255))
    for t in tiers: d.polygon(poly(*t, dl=11 * S)[0], fill=(255, 255, 255, 255))
    d.rectangle([cx - tw, by - H * .05, cx + tw, by + H * .1], fill=(118, 70, 36, 255))
    for t in tiers:
        pts, W, yb, yt = poly(*t)
        d.polygon([(x, y + 5 * S) for x, y in pts], fill=(12, 70, 38, 255))   # тень под ярусом
        d.polygon(pts, fill=(30, 140, 66, 255))
        # светлая левая половина
        left = [(cx, yt)] + [(x, y) for x, y in pts[2:] if x <= cx + 1] + [(cx, yb - H * .02)]
        d.polygon(left, fill=(60, 178, 84, 255))
        # прожилки-лапы
        n = t[3]
        for i in range(1, 2 * n, 2):
            x = cx - W + 2 * W * i / (2 * n)
            d.line([(cx, yt + (yb - yt) * .25), (x, yb - H * .05)], fill=(22, 110, 54, 255), width=int(3 * S))
        # снег на лапах: подушки над зубцами
        for i in range(1, 2 * n, 2):
            x = cx - W + 2 * W * i / (2 * n); r = W / n * .62
            d.ellipse([x - r, yb - H * .085, x + r, yb - H * .045], fill=(250, 252, 255, 255))
            d.ellipse([x - r * .55, yb - H * .092, x + r * .35, yb - H * .07], fill=(255, 255, 255, 255))
    d.ellipse([cx - H * .045, by - H * 1.0 - H * .03, cx + H * .045, by - H * .97], fill=(250, 252, 255, 255))   # снег на макушке
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(12 * S)); shl = Image.new('RGBA', (BW, BH), (10, 30, 60, 0)); shl.putalpha(sh.point(lambda v: int(v * .5)))
    cv.alpha_composite(shl, (0, 10 * S)); cv.alpha_composite(L)

def birch(cv, fx, fy, h, seed=3):
    """Голая берёза: белый ствол с чёрными чёрточками, тёмные ветки без листьев, снег на ветках; белая обводка-наклейка."""
    rnd = random.Random(seed); cx, by, H = BW * fx, BH * fy, BH * h; tw = H * .045
    br = []
    for i in range(9):
        y = by - H * (.42 + .52 * i / 8); sx = -1 if i % 2 else 1; L0 = H * (.30 - .015 * i) * rnd.uniform(.8, 1.1)
        x1, y1 = cx + sx * L0, y - L0 * rnd.uniform(.55, .9); br.append(((cx, y), (x1, y1), L0, sx))
    def draw(d, dl, col, colt):
        d.polygon([(cx - tw - dl, by + dl), (cx - tw * .45 - dl, by - H - dl), (cx + tw * .45 + dl, by - H - dl), (cx + tw + dl, by + dl)], fill=col)
        for (x0, y0), (x1, y1), L0, sx in br:
            d.line([(x0, y0), ((x0 + x1) / 2 + sx * L0 * .05, (y0 + y1) / 2 + L0 * .08), (x1, y1)], fill=colt, width=int(tw * .55 + 2 * dl), joint='curve')
            for t in (.55, .8):   # веточки
                px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                d.line([(px, py), (px + sx * L0 * .22, py - L0 * .38)], fill=colt, width=int(tw * .3 + 2 * dl))
    L = A.layer(); d = ImageDraw.Draw(L)
    draw(d, 8 * S, (255, 255, 255, 255), (255, 255, 255, 255)); draw(d, 0, (246, 244, 236, 255), (78, 62, 52, 255))
    for k in range(14):   # чёрные чёрточки на стволе
        y = by - H * (.06 + .06 * k) - rnd.uniform(0, H * .02); w = tw * rnd.uniform(.4, .9); x = cx + rnd.uniform(-tw * .5, tw * .2)
        d.rectangle([x, y, x + w, y + H * .012], fill=(40, 36, 34, 255))
    for (x0, y0), (x1, y1), L0, sx in br:   # снег на ветках
        for t in (.35, .7, .95):
            px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; r = tw * .55
            d.ellipse([px - r * 1.4, py - r * 1.1, px + r * 1.4, py + r * .2], fill=(252, 253, 255, 255))
    cv.alpha_composite(L)

el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_day', zoom=(0.5, 0.45, 1.15), sky='zakat', hz=.62, warm=True, sat=1.35, bri=1.0)
rays(cv, .55, .34, n=18, a=55)
glow(cv, .56, .40, .34, col=(255, 210, 140), a=190)
snow(cv, 60, seed=45)
birch(cv, .38, .80, .62)
fir(cv, .57, .74, .66)
put(cv, el, [
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .15, "bottom": 1.0, "h": .9, "outline": 8},
    {"img": pick(el, 'Рон', 'smeh', 'ulyb', 'rad'), "cx": .86, "bottom": 1.0, "h": .88, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, 'СЕРИЯ 45', ['ПОЧЕМУ ЁЛКА', 'ЗИМОЙ ЗЕЛЁНАЯ?!'], out)
