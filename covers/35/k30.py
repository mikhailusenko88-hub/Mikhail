# Обложка 35 по правилу 30.11 («крупно и ярко»): закатное небо, снег идёт, в центре зелёный росток крупно в тёплой «пещерке» под снегом;
# Рон крупно слева удивлён, Барсик справа радуется; крупная надпись «РОСТОК ПОД СНЕГОМ?!».
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_day', zoom=(0.6, 0.4, 1.3), sky='zakat', hz=.58)
# снежное одеяло-холм с тёплой пещеркой в центре
L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([BW * .22, BH * .30, BW * .78, BH * 1.10], fill=(214, 228, 255, 255)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(3 * S)))
glow(cv, .5, .45, .22, col=(255, 190, 90), a=230, soft=30)
put(cv, el, [{"img": thing(el, 'sprout'), "cx": .5, "bottom": .63, "h": .44, "outline": 6, "glow": [255, 240, 150]}])
snow(cv, 170, seed=35, keep=(.5, .45, .14))
put(cv, el, [
    {"img": pick(el, 'Рон', 'smeh', 'udiv', 'rad'), "cx": .16, "bottom": 1.0, "h": .88, "outline": 8},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .85, "bottom": 1.0, "h": .92, "outline": 8, "flip": True},
])
vignette(cv, .3)
finish(cv, el, 'СЕРИЯ 35', ['РОСТОК', 'ПОД СНЕГОМ?!'], out)
