# Обложки 39/40, вариант 4 (02.12): ярко (день, солнце), все весёлые (улыбка на вырезках), раскладка без наложений
from sostav2 import *
import gaze, glaza, sostav, yarko, ulybka
N, el, out, SP = sys.argv[1], sys.argv[2], sys.argv[3], (sys.argv[4] if len(sys.argv) > 4 else '/home/claude/k3/spr/') 
def spr(name, tag):
    src = SP + f's_{name}_{tag}.png'; o = f'/tmp/v4_{name}_{tag}_{abs(hash(SP))}.png'
    if not os.path.exists(o): ulybka.smile(src, o)
    return yarko.defringe(yarko.pop(sprite(o, tk=0), bri=1.08, sat=1.22, con=1.08))
barsL = '/tmp/v3_barsikL.png'
if not os.path.exists(barsL):
    gaze.look('/home/claude/cov/smeh/g1_Барсик_smeh.png', barsL, gaze.EYES['Барсик'], -.55, .12); glaza.eyes(barsL, barsL, [(100, 246, 186, 331), (257, 256, 346, 340)], peak=.40)
B = yarko.defringe(yarko.pop(sprite('/tmp/barsik_brows.png', tk=0), bri=1.06, sat=1.15, con=1.08), 2)
grow = lambda b, e=.012: (max(0, b[0] - e), max(0, b[1] - e), min(1, b[2] + e), min(1, b[3] + e))
if N == '40':
    SER, LINES, MW, BASE = 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], .56, 96
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.55, 0.30, 1.30), sun=(.62, .08), blur=2.2)
    sled = Image.open(os.path.join(el, 'v_sled_GLAVNOE.png')).convert('RGBA'); sled = yarko.pop(sled.crop(sled.getbbox()), bri=1.05)
    SW = .30; sw = int(BW * SW); sled = sled.resize((sw, int(sled.height * sw / sled.width)), Image.LANCZOS); SX, SB = .50, .60
    obj = A.layer(); obj.alpha_composite(sled, (int(BW * SX - sled.width / 2), int(BH * SB - sled.height)))
    items = [dict(name='Барсик', im=B, cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
             dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2),
             dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.50, bottom=.455, h=.27, dx=.02, dy=.01, minh=.85, on_obj=True),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.31, bottom=.62, h=.42, dx=.05, dy=.05, minh=.8, rot=3),
             dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.70, bottom=.62, h=.42, dx=.05, dy=.05, minh=.8, rot=-3)]
    order = ['Филя', 'Топа', 'OBJ', 'Пик', 'Барсик', 'Рон']; SPX = (.5, .38)
else:
    SER, LINES, MW, BASE = 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], .62, 90
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.30, 1.30), sun=(.20, .06), blur=2.2)
    FX, FY, FR = .50, .30, .175; glow(cv, FX, FY, .24, col=(255, 250, 225), a=200)
    obj = A.layer(); flake(obj, FX, FY, FR)
    items = [dict(name='Барсик', im=B, cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
             dict(name='Рон', im=spr('Рон', 'right_cheer_0_9'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.30, bottom=.68, h=.42, dx=.05, dy=.04, minh=.8, rot=3),
             dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.70, bottom=.68, h=.42, dx=.05, dy=.04, minh=.8, rot=-3),
             dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.50, bottom=.69, h=.22, dx=.03, dy=.02, minh=.85)]
    order = ['Филя', 'Топа', 'Пик', 'OBJ', 'Барсик', 'Рон']; SPX = (FX, FY)
lg, pl, bn = chrome_zones(SER, LINES, MW, BASE)
forbid_face = zone_mask([grow(lg), grow(pl), grow(bn)]); forbid_body = zone_mask([grow(lg, 0), grow(pl, 0)])
om = np.asarray(obj.split()[3].resize((GW, GH))) > 40
res = solve(items, forbid_face, forbid_body, om); R = {r['name']: r for r in res}
for r in res: print(r['name'], 'cx %.3f bottom %.3f h %.3f наложение %.3f лицо закрыто %.3f' % (r['cx'], r['bottom'], r['h'], r['overlap'], r['face_hidden']))
yarko.flurries(cv, n=26)
for k in order:
    if k == 'OBJ':
        if N == '40':
            L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([BW * (SX - SW * .45), BH * (SB - .03), BW * (SX + SW * .45), BH * (SB + .04)], fill=(60, 80, 140, 90)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * S)))
        cv.alpha_composite(obj); sostav.sparkle(cv, SPX[0], SPX[1], .2, n=9, seed=5)
    else: draw_hero(cv, R[k], rim=(255, 214, 150), rk=.45, shadow=.30)
vignette(cv, .10)
from PIL import ImageEnhance as IE
_r = IE.Color(IE.Contrast(cv.convert('RGB')).enhance(1.10)).enhance(1.12); cv.paste(_r.convert('RGBA'))
finish(cv, el, SER, LINES, out, maxw=MW, base=BASE)
