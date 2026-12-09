# Обложка сборника 45–49 (сб 12.12 06:00, 5 серий) — своя, не коллаж из обложек серий (правило Михаила 08.12): зимний закат, в сиянии вещи пяти серий —
# ёлка (45 «Почему ёлка зимой зелёная?!»), пар (46 «Почему изо рта идёт пар?!») — облачко у Топы, снежинка (47 «Почему снег белый?!»), лёд (48 «Почему лёд скользкий?!»),
# бочонок мёда (49 «Почему медведи спят всю зиму?!»); Барсик слева и Топа справа смеются; крупная надпись «5 СЕРИЙ ПОДРЯД!», в плашке — «40 МИНУТ».
# Элементы: фоны и мёд — elementy 49b (v_honey_GLAVNOE → v_honey.png), ёлка — как на обложке 45 (v_tree у 45 — лиственное дерево), смеющиеся герои — covers/smeh (g1_Барсик_smeh, g4_Топа_smeh).
# Запуск: python3 covers/sb45-49/k30.py <папка элементов> covers/sb45-49/cover_k30.jpg (OBLOZHKA=<папка compose.py>)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *

def puff(cv, fx, fy, fr):
    """Облачко пара (46): три белых круга с мягкой тенью."""
    L = A.layer(); d = ImageDraw.Draw(L); cx, cy, R = BW * fx, BH * fy, BH * fr
    for dx, dy, k in ((0, 0, 1), (-.8, .25, .72), (.85, .2, .78), (-.35, -.45, .7), (.4, -.4, .66)):
        r = R * k; d.ellipse([cx + dx * R - r, cy + dy * R - r, cx + dx * R + r, cy + dy * R + r], fill=(255, 255, 255, 235))
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(9 * S)); shl = Image.new('RGBA', (BW, BH), (40, 60, 120, 0)); shl.putalpha(sh.point(lambda v: int(v * .4)))
    cv.alpha_composite(shl, (0, 6 * S)); cv.alpha_composite(L)

# ёлка — та же, что на обложке 45 (covers/45/k30.py)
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

el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.5, 0.45, 1.1), sky='zakat', hz=.55, warm=True, sat=1.35)
rays(cv, .5, .34, n=18, a=45); glow(cv, .5, .38, .40, col=(255, 215, 140), a=170)
snow(cv, 50, seed=45)
fir(cv, .45, .62, .58)
ice(cv, .33, .655, .075, .035, seed=48)
put(cv, el, [
    {"img": thing(el, 'honey'), "cx": .60, "bottom": .69, "h": .22, "rot": 6, "outline": 6, "glow": [255, 220, 120]},
])
flake(cv, .62, .19, .085)
puff(cv, .725, .50, .032)
put(cv, el, [
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .14, "bottom": 1.0, "h": .92, "outline": 8},
    {"img": pick(el, 'Топа', 'smeh', 'ulyb', 'rad'), "cx": .87, "bottom": 1.0, "h": .86, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, '40 МИНУТ', ['5 СЕРИЙ', 'ПОДРЯД!'], out)
