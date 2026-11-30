# Обложка 41 по правилу 30.11 («крупно и ярко»): синее ночное небо в ярких звёздах, в центре светящийся фонарик Пика,
# Рон крупно слева удивлён, Барсик справа улыбается; крупная надпись «КУДА ПРЯЧУТСЯ ЗВЁЗДЫ?!».
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_night', zoom=(0.5, 0.45, 1.15), sky='noch', hz=.62, warm=False, sat=1.3, bri=1.0)
stars(cv, 110, seed=41)
glow(cv, .5, .42, .26, col=(255, 220, 130), a=200)
put(cv, el, [
    {"img": thing(el, 'lantern'), "cx": .5, "bottom": .64, "h": .44, "outline": 6, "glow": [255, 230, 150]},
    {"img": pick(el, 'Рон', 'smeh', 'udiv', 'rad'), "cx": .15, "bottom": 1.0, "h": .88, "outline": 8},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .86, "bottom": 1.0, "h": .92, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, 'СЕРИЯ 41', ['КУДА ПРЯЧУТСЯ', 'ЗВЁЗДЫ?!'], out)
