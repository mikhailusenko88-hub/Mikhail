# Обложка 39 по правилу 30.11 («крупно и ярко»): снежинка крупно в центре в тёплом сиянии, цветное закатное небо,
# Барсик слева и Филя справа крупно, с улыбкой; крупная надпись «ПОЧЕМУ У СНЕЖИНКИ ЛУЧИКИ?!».
#   OBLOZHKA=<папка с compose.py> python3 covers/39/k30.py папка_элементов выход.jpg
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stil30 import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_day', zoom=(0.5, 0.42, 1.15), sky='zakat', hz=.62)
rays(cv, .5, .34, n=18, a=60); glow(cv, .5, .34, .30, col=(255, 220, 140))
snow(cv, 170, seed=39, keep=(.5, .34, .2))
flake(cv, .5, .33, .25)
put(cv, el, [
    {"img": pick(el, 'Барсик', 'smeh', 'ulyb', 'rad'), "cx": .17, "bottom": 1.0, "h": .92, "outline": 8},
    {"img": pick(el, 'Филя', 'smeh', 'likuet1', 'ulyb'), "cx": .77, "bottom": .80, "h": .80, "outline": 8, "flip": True},
])
vignette(cv, .35)
finish(cv, el, 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], out)
