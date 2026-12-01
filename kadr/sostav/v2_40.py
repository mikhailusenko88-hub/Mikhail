from sostav2 import *
import gaze, glaza
el, out = sys.argv[1], sys.argv[2]
SER, LINES, MW, BASE = 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], .56, 96
lg, pl, bn = chrome_zones(SER, LINES, MW, BASE)
grow = lambda b, e=.012: (max(0, b[0] - e), max(0, b[1] - e), min(1, b[2] + e), min(1, b[3] + e))
forbid_face = zone_mask([grow(lg), grow(pl), grow(bn)]); forbid_body = zone_mask([grow(lg, 0), grow(pl, 0)])
# вещь: санки в центре, над свитком
cv = scene(el, 'winter_evening', zoom=(0.40, 0.42, 1.0), sky='zakat', hz=.26, sat=1.45, blur=.4)
glow(cv, .50, .40, .30, col=(255, 205, 130), a=170); snow(cv, 90, seed=40, keep=(.5, .42, .2))
sled = Image.open(os.path.join(el, 'v_sled_GLAVNOE.png')).convert('RGBA'); sled = sled.crop(sled.getbbox())
SW = .30; sw = int(BW * SW); sled = sled.resize((sw, int(sled.height * sw / sled.width)), Image.LANCZOS)
SX, SB = .50, .60   # центр и низ санок
om = np.zeros((GH, GW), bool); s_small = sled.resize((sled.width // (S * G), sled.height // (S * G))); a = np.asarray(s_small.split()[3]) > 60
y0 = int(SB * GH - s_small.height); x0 = int(SX * GW - s_small.width / 2); ys, xs = np.nonzero(a); om[ys + y0, xs + x0] = True
# герои: Барсик и Рон крупно по краям внизу, Филя и Топа повыше (на сугробах), Пик — стоит на санках
def P(name, fn, flip=False, dx=0.0, happy=False):
    p = '/home/claude/cov/smeh/' + fn if 'smeh' in fn else os.path.join(el, fn)
    if dx:
        o = f'/tmp/v2_{name}_{dx:+.2f}_{int(happy)}.png'
        if not os.path.exists(o):
            gaze.look(p, o, gaze.EYES[name], -dx if flip else dx, .1)
            if happy: glaza.eyes(o, o, [(100, 246, 186, 331), (257, 256, 346, 340)], peak=.40)
        p = o
    return sprite(p, flip)
items = [
 dict(name='Барсик', im=P('Барсик', 'g1_Барсик_smeh.png', dx=.55, happy=True), cx=.105, bottom=1.02, h=.66, dx=.05, dy=.03, minh=.85, rot=3),
 dict(name='Рон', im=P('Рон', 'g2_Рон_pokaz1.png', flip=True), cx=.895, bottom=1.02, h=.78, dx=.05, dy=.03, minh=.85, rot=-2),
 dict(name='Пик', im=P('Пик', 'g4_Пик_likuet1.png'), cx=.50, bottom=.455, h=.27, dx=.02, dy=.01, minh=.85, on_obj=True),
 dict(name='Филя', im=P('Филя', 'g3_Филя_likuet1.png'), cx=.31, bottom=.62, h=.44, dx=.05, dy=.05, minh=.8, rot=4),
 dict(name='Топа', im=P('Топа', 'g5_Топа_mashet.png', flip=True), cx=.70, bottom=.62, h=.44, dx=.05, dy=.05, minh=.8, rot=-3),
]
res = solve(items, forbid_face, forbid_body, om)
for r in res: print(r['name'], 'cx %.3f bottom %.3f h %.3f наложение %.3f лицо закрыто %.3f' % (r['cx'], r['bottom'], r['h'], r['overlap'], r['face_hidden']))
debug(res, forbid_face, forbid_body, om, out.replace('.jpg', '_map.png'))
R = {r['name']: r for r in res}
# порядок рисования: дальние (выше) раньше; сугробы под Филей и Топой
draw_hero(cv, R['Филя']); draw_hero(cv, R['Топа'])
L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([BW * (SX - SW * .45), BH * (SB - .03), BW * (SX + SW * .45), BH * (SB + .04)], fill=(40, 20, 60, 110)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * S)))
cv.alpha_composite(sled, (int(BW * SX - sled.width / 2), int(BH * SB - sled.height)))
draw_hero(cv, R['Пик'], shadow=.3)
import sostav; sostav.sparkle(cv, .5, .38, .2, n=10, seed=5)
draw_hero(cv, R['Барсик']); draw_hero(cv, R['Рон'])
vignette(cv, .25)
finish(cv, el, SER, LINES, out, maxw=MW, base=BASE)
