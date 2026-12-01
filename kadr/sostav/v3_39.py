from sostav2 import *
import gaze, glaza, sostav
el, out = sys.argv[1], sys.argv[2]; SP = '/home/claude/k3/spr/'
SER, LINES, MW, BASE = 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], .62, 90
lg, pl, bn = chrome_zones(SER, LINES, MW, BASE)
grow = lambda b, e=.012: (max(0, b[0] - e), max(0, b[1] - e), min(1, b[2] + e), min(1, b[3] + e))
forbid_face = zone_mask([grow(lg), grow(pl), grow(bn)]); forbid_body = zone_mask([grow(lg, 0), grow(pl, 0)])
cv = scene(el, 'winter_evening', zoom=(0.50, 0.40, 1.0), sky='zakat', hz=.20, sat=1.4, blur=.3)
FX, FY, FR = .50, .30, .175
glow(cv, FX, FY, .26, col=(255, 225, 170), a=190); rays(cv, FX, FY, n=18, a=36); snow(cv, 110, seed=39, keep=(FX, FY, .22))
L = A.layer(); flake(L, FX, FY, FR); om = np.asarray(L.split()[3].resize((GW, GH))) > 40
bars = '/tmp/v3_barsik.png'
barsL = '/tmp/v3_barsikL.png'
if not os.path.exists(barsL):
    gaze.look('/home/claude/cov/smeh/g1_Барсик_smeh.png', barsL, gaze.EYES['Барсик'], -.55, .12); glaza.eyes(barsL, barsL, [(100, 246, 186, 331), (257, 256, 346, 340)], peak=.40)
items = [
 dict(name='Барсик', im=sprite(barsL), cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
 dict(name='Рон', im=sprite(SP + 's_Рон_right_cheer_0_9.png'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2, ff=.5),
 dict(name='Филя', im=sprite(SP + 's_Филя_right_flake_0_9.png'), cx=.30, bottom=.68, h=.42, dx=.05, dy=.04, minh=.8, rot=3),
 dict(name='Топа', im=sprite(SP + 's_Топа_left_point_0_9.png'), cx=.71, bottom=.68, h=.44, dx=.05, dy=.04, minh=.8, rot=-3),
 dict(name='Пик', im=sprite(SP + 's_Пик_right_cheer_0_9.png'), cx=.50, bottom=.69, h=.22, dx=.03, dy=.02, minh=.85),
]
res = solve(items, forbid_face, forbid_body, om)
for r in res: print(r['name'], 'cx %.3f bottom %.3f h %.3f наложение %.3f лицо закрыто %.3f' % (r['cx'], r['bottom'], r['h'], r['overlap'], r['face_hidden']))
debug(res, forbid_face, forbid_body, om, out.replace('.jpg', '_map.png'))
R = {r['name']: r for r in res}
draw_hero(cv, R['Филя']); draw_hero(cv, R['Топа']); draw_hero(cv, R['Пик'], shadow=.3)
cv.alpha_composite(L); sostav.sparkle(cv, FX, FY, .2, n=10, seed=9)
draw_hero(cv, R['Барсик']); draw_hero(cv, R['Рон'])
vignette(cv, .22)
finish(cv, el, SER, LINES, out, maxw=MW, base=BASE)
