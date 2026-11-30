# Обложка сборника 37–41 по правилу 30.11 («крупно и ярко», лица смеются): зимний закат, над горкой в сиянии вещи пяти серий —
# замёрзшая лужа, снежинка, красные санки, светящийся фонарик; Барсик слева и Рон справа смеются; крупная надпись «5 СЕРИЙ ПОДРЯД!».
# Элементы: фон и санки — studio-40b, фонарик — 41b (v_lantern.png), смеющиеся герои — covers/smeh (одна папка).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.5, 0.45, 1.1), sky='zakat', hz=.55, warm=True, sat=1.35)
rays(cv, .5, .34, n=18, a=45); glow(cv, .5, .34, .34, col=(255, 215, 140), a=170)
snow(cv, 50, seed=37)
ice(cv, .33, .50, .085, .05, seed=37)
flake(cv, .40, .24, .075)
put(cv, el, [
    {"img": thing(el, 'sled'), "cx": .53, "bottom": .56, "h": .24, "rot": -8, "outline": 6},
    {"img": thing(el, 'lantern'), "cx": .67, "bottom": .52, "h": .30, "outline": 6, "glow": [255, 230, 150]},
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .14, "bottom": 1.0, "h": .92, "outline": 8},
    {"img": pick(el, 'Рон', 'smeh', 'ulyb', 'rad'), "cx": .87, "bottom": 1.0, "h": .88, "outline": 8, "flip": True},
])
vignette(cv, .25)
finish(cv, el, '33 МИНУТЫ', ['5 СЕРИЙ', 'ПОДРЯД!'], out)
