# Обложка сборника 32–36 по правилу 30.11 («крупно и ярко»): яркий летний луг, над ним в сиянии вещи пяти серий — компас, шишка,
# росток, снеговик; Барсик крупно слева улыбается, Рон справа ликует; крупная надпись «5 СЕРИЙ ПОДРЯД!».
# Элементы: фон и компас — studio-32, шишка — 33g, росток — 35d, снеговик — 36g, герои — 39g (одна папка).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'meadow_day', zoom=(0.5, 0.45, 1.1), sky='den', hz=.45, sat=1.4)
rays(cv, .5, .32, n=18, a=50); glow(cv, .5, .32, .32, col=(255, 225, 140), a=170)
put(cv, el, [
    {"img": thing(el, 'compass'), "cx": .33, "bottom": .52, "h": .22, "rot": -10, "outline": 6},
    {"img": thing(el, 'pinecone'), "cx": .45, "bottom": .45, "h": .27, "rot": 6, "outline": 6},
    {"img": thing(el, 'sprout'), "cx": .57, "bottom": .46, "h": .27, "outline": 6},
    {"img": thing(el, 'snowman'), "cx": .69, "bottom": .54, "h": .34, "rot": 6, "outline": 6},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .14, "bottom": 1.0, "h": .92, "outline": 8},
    {"img": pick(el, 'Рон', 'smeh', 'likuet1', 'ulyb'), "cx": .87, "bottom": 1.0, "h": .88, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, '28 МИНУТ', ['5 СЕРИЙ', 'ПОДРЯД!'], out)
