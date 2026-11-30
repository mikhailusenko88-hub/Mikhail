# Обложка 37 по правилу 30.11 («крупно и ярко»): закатное небо, в центре замёрзшая лужа — голубой лёд с трещинками,
# Рон ликует на льду, Филя крупно справа смеётся; крупная надпись «ЛУЖА СТАЛА ЛЬДОМ?!».
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_day', zoom=(0.5, 0.42, 1.2), sky='zakat', hz=.58)
glow(cv, .5, .45, .26, col=(255, 210, 140), a=120)
ice(cv, .50, .52, .24, .11)
snow(cv, 150, seed=37, keep=(.45, .3, .15))
put(cv, el, [
    {"img": pick(el, 'Рон', 'smeh', 'likuet1', 'pryg'), "cx": .16, "bottom": 1.0, "h": .88, "outline": 8},
    {"img": pick(el, 'Филя', 'smeh', 'likuet1', 'ulyb'), "cx": .77, "bottom": .80, "h": .80, "outline": 8, "flip": True},
])
vignette(cv, .3)
finish(cv, el, 'СЕРИЯ 37', ['ЛУЖА СТАЛА', 'ЛЬДОМ?!'], out)
