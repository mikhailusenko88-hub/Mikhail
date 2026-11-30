# Обложка 36 по правилу 30.11 («крупно и ярко»): синее небо и солнце (оттепель), в центре лужа и над ней пунктирный контур снеговика —
# «был тут»; Рон крупно слева удивлён, Барсик справа; крупная надпись «КУДА УШЁЛ СНЕГОВИК?!».
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_day', zoom=(0.55, 0.45, 1.2), sky='den', hz=.6)
sun(cv, .62, .16, .08); glow(cv, .5, .5, .22, col=(255, 210, 120), a=110)
put(cv, el, [{"img": thing(el, 'puddle'), "cx": .5, "bottom": .72, "h": .22, "outline": 5, "glow": [200, 235, 255]}])
ghost(cv, el, thing(el, 'snowman'), .5, .64, .50)
put(cv, el, [
    {"img": pick(el, 'Рон', 'smeh', 'udiv', 'rad'), "cx": .16, "bottom": 1.0, "h": .88, "outline": 8},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .85, "bottom": 1.0, "h": .92, "outline": 8, "flip": True},
])
vignette(cv, .3)
finish(cv, el, 'СЕРИЯ 36', ['КУДА УШЁЛ', 'СНЕГОВИК?!'], out)
