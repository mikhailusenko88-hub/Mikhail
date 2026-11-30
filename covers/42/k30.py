# Обложка 42 по правилу 30.11 («крупно и ярко»): вечернее небо — сверху уже ночь со звёздами, у горизонта низкое красное солнце;
# в центре огромный красный будильник («ещё рано!»), Рон крупно слева удивлён, Барсик справа; крупная надпись «ПОЧЕМУ РАНО ТЕМНЕЕТ?!».
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.5, 0.45, 1.15), sky='vecher', hz=.62, sat=1.4)
stars(cv, 70, seed=42, y1=.3, big=((.70, .10, 18), (.86, .26, 13)))
sun(cv, .30, .58, .09)
glow(cv, .5, .40, .26, col=(255, 210, 140), a=170)
put(cv, el, [
    {"img": thing(el, 'clock'), "cx": .5, "bottom": .66, "h": .50, "rot": -6, "outline": 6, "glow": [255, 230, 150]},
    {"img": pick(el, 'Рон', 'smeh', 'udiv', 'rad'), "cx": .15, "bottom": 1.0, "h": .88, "outline": 8},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .86, "bottom": 1.0, "h": .92, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, 'СЕРИЯ 42', ['ПОЧЕМУ РАНО', 'ТЕМНЕЕТ?!'], out)
