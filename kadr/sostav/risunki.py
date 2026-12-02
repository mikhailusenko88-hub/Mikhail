# Рисованные предметы загадок для обложек v5 (02.12.2026, менеджер): бабочка (43), трещина и дуги скрипа (44), ёлка и голая берёза (45).
# Взяты из обложек k30 (ветка studio, covers/43|44|45/k30.py).
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'covers'))
from stil30 import *

def butterfly(cv, fx, fy, fr, tilt=-12):
    """Бабочка-наклейка: белая обводка, оранжевые крылья (к краю темнее), чёрная кайма с белыми точками, тельце и усики."""
    R = BH * fr; L = Image.new('RGBA', (int(R * 2.6), int(R * 2.3))); d = ImageDraw.Draw(L); cx, cy = L.width / 2, L.height / 2
    def wing(sx, top, k):
        # верхнее крыло крупнее, нижнее — круглее; sx = −1 левое, +1 правое
        rx, ry = (R * .62, R * .52) if top else (R * .46, R * .42)
        ox, oy = cx + sx * rx * .95, cy + (-ry * .55 if top else ry * .75)
        return [ox - rx, oy - ry, ox + rx, oy + ry], (ox, oy, rx, ry)
    def all_wings(grow, col):
        for sx in (-1, 1):
            for top in (True, False):
                (x0, y0, x1, y1), _ = wing(sx, top, 1); d.ellipse([x0 - grow, y0 - grow, x1 + grow, y1 + grow], fill=col)
    all_wings(R * .10, (255, 255, 255, 255))          # белая обводка-наклейка
    all_wings(R * .05, (40, 20, 15, 255))              # тёмная кайма
    for sx in (-1, 1):                                 # крылья: от тёмно-оранжевого у края к жёлтому у тела
        for top in (True, False):
            (x0, y0, x1, y1), (ox, oy, rx, ry) = wing(sx, top, 1)
            for i in range(14):
                t = i / 13; k = 1 - t * .78
                c = (int(235 + 20 * t), int(95 + 120 * t), int(20 + 60 * t), 255)
                d.ellipse([ox - rx * k + sx * rx * .18 * t, oy - ry * k, ox + rx * k + sx * rx * .18 * t, oy + ry * k], fill=c)
            # белые точки по кайме
            for j in range(5):
                a = (-.9 + j * .45) if top else (.35 + j * .38); a = a if sx > 0 else math.pi - a
                px, py = ox + math.cos(a) * rx * .86, oy + math.sin(a) * ry * .86 * (1 if top else 1)
                rr = R * .045; d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=(255, 255, 255, 255))
            # тёмное «глазок» на верхнем крыле
            if top:
                gx, gy = ox + sx * rx * .25, oy - ry * .15; rr = R * .11
                d.ellipse([gx - rr, gy - rr, gx + rr, gy + rr], fill=(50, 25, 15, 255)); rr *= .45
                d.ellipse([gx - rr, gy - rr, gx + rr, gy + rr], fill=(255, 240, 200, 255))
    # тельце и усики
    d.ellipse([cx - R * .09, cy - R * .62, cx + R * .09, cy + R * .78], fill=(255, 255, 255, 255))
    d.ellipse([cx - R * .065, cy - R * .58, cx + R * .065, cy + R * .74], fill=(45, 30, 25, 255))
    d.ellipse([cx - R * .1, cy - R * .78, cx + R * .1, cy - R * .56], fill=(45, 30, 25, 255))
    for sx in (-1, 1):
        pts = [(cx + sx * R * .03, cy - R * .74), (cx + sx * R * .2, cy - R * 1.02), (cx + sx * R * .32, cy - R * 1.08)]
        d.line(pts, fill=(45, 30, 25, 255), width=max(2, int(R * .035)), joint='curve')
        ex, ey = pts[-1]; rr = R * .06; d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=(45, 30, 25, 255))
    # блик
    L = L.rotate(tilt, resample=Image.BICUBIC, expand=True)
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(R * .06)); shl = Image.new('RGBA', L.size, (20, 30, 80, 0)); shl.putalpha(sh.point(lambda v: int(v * .45)))
    X, Y = int(BW * fx - L.width / 2), int(BH * fy - L.height / 2)
    cv.alpha_composite(shl, (X + int(R * .05), Y + int(R * .08))); cv.alpha_composite(L, (X, Y))

def crack(cv, fx, fy, fr):
    """Трещина через снежинку (тёмно-синий зигзаг с белой каймой) и осколки-лучики, отлетающие в стороны."""
    R = BH * fr; L = A.layer(); d = ImageDraw.Draw(L); cx, cy = BW * fx, BH * fy
    pts = [(-.62, -.48), (-.30, -.20), (-.38, .02), (-.05, .12), (.10, .40), (.34, .30), (.58, .62)]
    P = [(cx + x * R, cy + y * R) for x, y in pts]
    d.line(P, fill=(255, 255, 255, 255), width=int(R * .11), joint='curve')
    d.line(P, fill=(25, 55, 140, 255), width=int(R * .05), joint='curve')
    # осколки: маленькие ледяные клинья с белой обводкой
    for ang, dist, sz, rot in [(-150, 1.25, .26, 20), (-35, 1.30, .23, -30), (155, 1.22, .20, 60), (25, 1.32, .19, 10), (-95, 1.28, .17, 45)]:
        a = math.radians(ang); ox, oy = cx + math.cos(a) * R * dist, cy + math.sin(a) * R * dist
        s = R * sz; r0 = math.radians(rot)
        tri = [(0, -1.2), (.55, .7), (-.55, .7)]
        def tr(k): return [(ox + (x * math.cos(r0) - y * math.sin(r0)) * s * k, oy + (x * math.sin(r0) + y * math.cos(r0)) * s * k) for x, y in tri]
        d.polygon(tr(1.35), fill=(255, 255, 255, 255)); d.polygon(tr(1.0), fill=(40, 90, 200, 255)); d.polygon(tr(.62), fill=(190, 230, 255, 255))
    cv.alpha_composite(L)

def arcs(cv, fx, fy, fr):
    """Дуги звука по обе стороны от снежинки — «скрип-скрип» без букв."""
    R = BH * fr; L = A.layer(); d = ImageDraw.Draw(L); cx, cy = BW * fx, BH * fy
    for sx in (-1, 1):
        for i, k in enumerate((1.45, 1.72, 1.99)):
            rr = R * k; a0, a1 = (150, 210) if sx < 0 else (-30, 30)
            box = [cx - rr, cy - rr, cx + rr, cy + rr]
            d.arc(box, a0, a1, fill=(255, 255, 255, 255), width=int(R * .12))
            d.arc(box, a0 + 3, a1 - 3, fill=(255, 140, 60, 255) if i % 2 == 0 else (255, 210, 80, 255), width=int(R * .06))
    cv.alpha_composite(L)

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
