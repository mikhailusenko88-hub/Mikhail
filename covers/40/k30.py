# Обложка 40 по правилу 30.11 («крупно и ярко»): закат над горкой, в центре пустые санки крупно мчатся сами (полосы скорости, снежный шлейф),
# Топа крупно слева удивлён, Рон справа ликует; крупная надпись «САНКИ ЕДУТ САМИ?!».
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.5, 0.45, 1.15), sky='zakat', hz=.6)
glow(cv, .48, .42, .26, col=(255, 200, 120), a=150)
# полосы скорости и снежный шлейф за санками (санки мчатся вправо-вниз)
L = A.layer(); d = ImageDraw.Draw(L); rnd = random.Random(40)
for i in range(9):
    y = BH * (.30 + i * .04); x1 = BW * (.42 - rnd.uniform(0, .05)); d.line([(BW * .18, y - BH * .06), (x1, y)], fill=(255, 255, 255, 170), width=int((4 + rnd.random() * 4) * S))
for i in range(40):
    x = BW * rnd.uniform(.25, .45); y = BH * rnd.uniform(.38, .55); r = rnd.uniform(4, 11) * S; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 200))
cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(2 * S)))
put(cv, el, [
    {"img": thing(el, 'sled'), "cx": .52, "bottom": .66, "h": .40, "rot": -10, "outline": 7, "glow": [255, 230, 160]},
    {"img": pick(el, 'Топа', 'smeh', 'udiv', 'ulyb'), "cx": .15, "bottom": 1.0, "h": .80, "outline": 8},
    {"img": pick(el, 'Рон', 'smeh', 'likuet1', 'ulyb'), "cx": .86, "bottom": 1.0, "h": .88, "outline": 8, "flip": True},
])
vignette(cv, .3)
finish(cv, el, 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], out)
