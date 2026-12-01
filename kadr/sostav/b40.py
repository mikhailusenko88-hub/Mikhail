from sostav import *
el, out = sys.argv[1], sys.argv[2]
cv = scene(el, 'winter_evening', zoom=(0.40, 0.48, 1.05), sky='zakat', hz=.42, sat=1.5, blur=1.6)
glow(cv, .50, .44, .30, col=(255, 205, 130), a=185); rays(cv, .50, .44, n=16, a=40)
snow(cv, 110, seed=40, keep=(.5, .44, .2))
# задний ряд — за санками, меньше
hero(cv, 'Филя', .30, .70, .48, .5, rot=3)
hero(cv, 'Топа', .675, .735, .50, -.45, rot=-3)
# санки в центре, крупно, с сиянием
sled = Image.open(os.path.join(el, 'v_sled_GLAVNOE.png')).convert('RGBA'); sw = int(BW * .32); sled = sled.resize((sw, int(sled.height * sw / sled.width)), Image.LANCZOS).rotate(-6, resample=Image.BICUBIC, expand=True)
sx, sy = int(BW * .50 - sled.width / 2), int(BH * .655 - sled.height)
L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([BW * .35, BH * .62, BW * .65, BH * .69], fill=(40, 20, 60, 120)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(16 * S)))
cv.alpha_composite(sled, (sx, sy)); sparkle(cv, .50, .42, .17, n=12, seed=7)
# передний ряд — крупно по краям, Пик маленький впереди
hero(cv, 'Пик', .385, .75, .32, .55, rot=2)
hero(cv, 'Барсик', .135, 1.05, .90, .55, rot=3)
hero(cv, 'Рон', .865, 1.05, .82, -.6, rot=-3)
vignette(cv, .30)
finish(cv, el, 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], out, maxw=.56, base=96)
