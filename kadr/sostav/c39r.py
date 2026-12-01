from p3d import *
import math
fr, out = sys.argv[1], sys.argv[2]
cv = canvas(fr)
FX, FY, FR = .50, .30, .17
glow(cv, FX, FY, .26, col=(255, 225, 170), a=200); rays(cv, FX, FY, n=18, a=38)
L = A.layer(); flake(L, FX, FY, FR); cv.alpha_composite(L)
import sostav; sostav.sparkle(cv, FX, FY, .2, n=10, seed=9)
vignette(cv, .22)
finish(cv, '.', 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], out, maxw=.62, base=90)
