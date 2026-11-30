# Обложка 43 по правилу 30.11 («крупно и ярко», лица смеются): зимний день, голубое небо, в центре крупная бабочка-наклейка
# (оранжевые крылья с тёмной каймой и белыми пятнами) в тёплом свете, вокруг снежинки; Рон слева и Барсик справа смеются;
# крупная надпись «БАБОЧКА ЗИМОЙ?!». Бабочка нарисована здесь: кадр движка показывает её сбоку — в мини не читается.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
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

el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_day', zoom=(0.5, 0.45, 1.15), sky='den', hz=.62, warm=True, sat=1.35, bri=1.0)
rays(cv, .5, .36, n=18, a=55)
glow(cv, .5, .38, .30, col=(255, 225, 140), a=200)
snow(cv, 60, seed=43)
flake(cv, .335, .16, .05); flake(cv, .675, .58, .04)
butterfly(cv, .5, .37, .22)
put(cv, el, [
    {"img": pick(el, 'Рон', 'smeh', 'ulyb', 'rad'), "cx": .15, "bottom": 1.0, "h": .88, "outline": 8},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .86, "bottom": 1.0, "h": .92, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, 'СЕРИЯ 43', ['БАБОЧКА', 'ЗИМОЙ?!'], out)
