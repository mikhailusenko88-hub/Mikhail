# Обложка 44 по правилу 30.11 («крупно и ярко», лица смеются): морозный вечер, закатное небо, в центре крупная снежинка-наклейка
# с трещиной и отлетающими осколками-лучиками, по бокам от неё дуги звука «скрип»; Топа слева и Рон справа смеются;
# крупная надпись «ПОЧЕМУ СНЕГ СКРИПИТ?!». Звук без букв: дуги и осколки — чтобы картинка читалась на любом языке.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *

def crack(cv, fx, fy, fr):
    """Трещина через снежинку (тёмно-синий зигзаг с белой каймой) и осколки-лучики, отлетающие в стороны."""
    R = BH * fr; L = A.layer(); d = ImageDraw.Draw(L); cx, cy = BW * fx, BH * fy
    pts = [(-.62, -.48), (-.30, -.20), (-.38, .02), (-.05, .12), (.10, .40), (.34, .30), (.58, .62)]
    P = [(cx + x * R, cy + y * R) for x, y in pts]
    d.line(P, fill=(255, 255, 255, 255), width=int(R * .11), joint='curve')
    d.line(P, fill=(25, 55, 140, 255), width=int(R * .05), joint='curve')
    # осколки: маленькие ледяные клинья с белой обводкой
    for ang, dist, sz, rot in [(-150, 1.22, .20, 20), (-35, 1.28, .17, -30), (155, 1.18, .15, 60), (25, 1.30, .14, 10), (-95, 1.25, .12, 45)]:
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

el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.5, 0.45, 1.15), sky='zakat', hz=.62, warm=True, sat=1.35, bri=1.0)
rays(cv, .5, .36, n=18, a=55)
glow(cv, .5, .37, .30, col=(255, 210, 140), a=190)
snow(cv, 60, seed=44)
arcs(cv, .5, .37, .2)
flake(cv, .5, .37, .2)
crack(cv, .5, .37, .2)
put(cv, el, [
    {"img": pick(el, 'Топа', 'smeh', 'ulyb', 'rad'), "cx": .15, "bottom": 1.0, "h": .9, "outline": 8},
    {"img": pick(el, 'Рон', 'smeh', 'ulyb', 'rad'), "cx": .86, "bottom": 1.0, "h": .88, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, 'СЕРИЯ 44', ['ПОЧЕМУ СНЕГ', 'СКРИПИТ?!'], out)
