# Обложка 40, раскладка без наложений, герои из 3D-вырезок с поворотом к санкам (Claude, 02.12.2026)
from sostav2 import *
import gaze, glaza
el, out = sys.argv[1], sys.argv[2]; SP = '/home/claude/k3/spr/'
SER, LINES, MW, BASE = 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], .56, 96
lg, pl, bn = chrome_zones(SER, LINES, MW, BASE)
grow = lambda b, e=.012: (max(0, b[0] - e), max(0, b[1] - e), min(1, b[2] + e), min(1, b[3] + e))
forbid_face = zone_mask([grow(lg), grow(pl), grow(bn)]); forbid_body = zone_mask([grow(lg, 0), grow(pl, 0)])
cv = scene(el, 'winter_evening', zoom=(0.40, 0.40, 1.0), sky='zakat', hz=.20, sat=1.4, blur=.3)
glow(cv, .50, .40, .28, col=(255, 205, 130), a=150); snow(cv, 80, seed=40, keep=(.5, .42, .2))
sled = Image.open(os.path.join(el, 'v_sled_GLAVNOE.png')).convert('RGBA'); sled = sled.crop(sled.getbbox())
SW = .30; sw = int(BW * SW); sled = sled.resize((sw, int(sled.height * sw / sled.width)), Image.LANCZOS)
SX, SB = .50, .60
om = np.zeros((GH, GW), bool); s_small = sled.resize((sled.width // (S * G), sled.height // (S * G))); a = np.asarray(s_small.split()[3]) > 60
y0 = int(SB * GH - s_small.height); x0 = int(SX * GW - s_small.width / 2); ys, xs = np.nonzero(a); om[ys + y0, xs + x0] = True
bars = '/tmp/v3_barsik.png'
if not os.path.exists(bars):
    gaze.look('/home/claude/cov/smeh/g1_Барсик_smeh.png', bars, gaze.EYES['Барсик'], .55, .12); glaza.eyes(bars, bars, [(100, 246, 186, 331), (257, 256, 346, 340)], peak=.40)
barsL = '/tmp/v3_barsikL.png'
if not os.path.exists(barsL):
    gaze.look('/home/claude/cov/smeh/g1_Барсик_smeh.png', barsL, gaze.EYES['Барсик'], -.55, .12); glaza.eyes(barsL, barsL, [(100, 246, 186, 331), (257, 256, 346, 340)], peak=.40)
items = [
 dict(name='Барсик', im=sprite(barsL), cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
 dict(name='Рон', im=sprite(SP + 's_Рон_right_point_0_9.png'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2, ff=.5),
 dict(name='Пик', im=sprite(SP + 's_Пик_right_cheer_0_9.png'), cx=.50, bottom=.455, h=.27, dx=.02, dy=.01, minh=.85, on_obj=True),
 dict(name='Филя', im=sprite(SP + 's_Филя_right_cheer_0_9.png'), cx=.31, bottom=.62, h=.42, dx=.05, dy=.05, minh=.8, rot=3),
 dict(name='Топа', im=sprite(SP + 's_Топа_left_cheer_0_9.png'), cx=.70, bottom=.62, h=.42, dx=.05, dy=.05, minh=.8, rot=-3),
]
res = solve(items, forbid_face, forbid_body, om)
for r in res: print(r['name'], 'cx %.3f bottom %.3f h %.3f наложение %.3f лицо закрыто %.3f' % (r['cx'], r['bottom'], r['h'], r['overlap'], r['face_hidden']))
debug(res, forbid_face, forbid_body, om, out.replace('.jpg', '_map.png'))
R = {r['name']: r for r in res}
draw_hero(cv, R['Филя']); draw_hero(cv, R['Топа'])
L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([BW * (SX - SW * .45), BH * (SB - .03), BW * (SX + SW * .45), BH * (SB + .04)], fill=(40, 20, 60, 110)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * S)))
cv.alpha_composite(sled, (int(BW * SX - sled.width / 2), int(BH * SB - sled.height)))
draw_hero(cv, R['Пик'], shadow=.3)
import sostav; sostav.sparkle(cv, .5, .38, .2, n=9, seed=5)
draw_hero(cv, R['Барсик']); draw_hero(cv, R['Рон'])
vignette(cv, .22)
finish(cv, el, SER, LINES, out, maxw=MW, base=BASE)
