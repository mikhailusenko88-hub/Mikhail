from sostav import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.55, 0.50, 1.08), sky='zakat', hz=.40, sat=1.5, blur=1.6)
FX, FY, FR = .47, .34, .22
glow(cv, FX, FY, .28, col=(255, 215, 150), a=190); rays(cv, FX, FY, n=18, a=45)
snow(cv, 140, seed=39, keep=(FX, FY, .2))
hero(cv, 'Топа', .70, .74, .50, -.55, rot=-3)
hero(cv, 'Филя', .30, .74, .52, .5, rot=3)
L = A.layer(); flake(L, FX, FY, FR); cv.alpha_composite(L); sparkle(cv, FX, FY, .2, n=10, seed=9)
# лупа у Пика: стекло на нижнем луче снежинки, в нём лучик крупнее
ang = math.radians(30); LX = FX + .62 * FR * BH / BW * math.cos(ang); LY = FY + .62 * FR * math.sin(ang); LR = .085; K = 1.9
cx, cy, R = BW * LX, BH * LY, BH * LR
M = Image.new('L', (BW, BH), 0); ImageDraw.Draw(M).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
glass = Image.new('RGBA', (BW, BH), (200, 232, 255, 255)); glass.putalpha(M.point(lambda v: int(v * .35)))
big = A.layer(); flake(big, LX + K * (FX - LX), LY + K * (FY - LY), FR * K); big.putalpha(ImageChops.multiply(big.split()[3], M))
H_ = A.layer(); d = ImageDraw.Draw(H_); a = math.radians(45); x0, y0 = cx + math.cos(a) * R * 1.05, cy + math.sin(a) * R * 1.05; x1, y1 = x0 + math.cos(a) * BH * .13, y0 + math.sin(a) * BH * .13
d.line([(x0, y0), (x1, y1)], fill=(150, 70, 30, 255), width=int(BH * .04)); d.ellipse([x1 - BH * .02, y1 - BH * .02, x1 + BH * .02, y1 + BH * .02], fill=(150, 70, 30, 255))
cv.alpha_composite(H_); cv.alpha_composite(glass); cv.alpha_composite(big)
R_ = A.layer(); d = ImageDraw.Draw(R_); w = int(BH * .026)
d.ellipse([cx - R - w, cy - R - w, cx + R + w, cy + R + w], fill=(255, 255, 255, 255)); d.ellipse([cx - R - w * .75, cy - R - w * .75, cx + R + w * .75, cy + R + w * .75], fill=(150, 95, 10, 255))
d.ellipse([cx - R - w * .55, cy - R - w * .55, cx + R + w * .55, cy + R + w * .55], fill=(235, 175, 40, 255)); d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(0, 0, 0, 0)); cv.alpha_composite(R_)
hero(cv, 'Пик', .60, .80, .36, -.5, rot=-2)
hero(cv, 'Барсик', .135, 1.05, .90, .55, rot=3)
hero(cv, 'Рон', .865, 1.05, .82, -.6, rot=-3)
vignette(cv, .30)
finish(cv, el, 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], out, maxw=.62, base=90)
