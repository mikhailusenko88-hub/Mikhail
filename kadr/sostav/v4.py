# Обложки v5 «Кота Барсика» (02.12.2026): все пять 3D-героев, ярко, все смеются, раскладка без наложений. Навык oblozhki-barsik.
#   python3 v4.py <серия> <папка элементов сборки> <выход.jpg> [папка спрайтов]   (спрайты по умолчанию — ./spr/, их кладёт podgotovka.sh)
from sostav2 import *
import gaze, glaza, sostav, yarko, ulybka
N, el, out, SP = sys.argv[1], sys.argv[2], sys.argv[3], (sys.argv[4] if len(sys.argv) > 4 else os.path.join(HERE, 'spr', '')) 
def spr(name, tag):
    src = SP + f's_{name}_{tag}.png'; o = f'/tmp/v4_{name}_{tag}_{abs(hash(SP))}.png'
    if not os.path.exists(o): ulybka.smile(src, o)
    return yarko.defringe(yarko.pop(sprite(o, tk=0), bri=1.08, sat=1.22, con=1.08))
B = yarko.defringe(yarko.pop(sprite(os.path.join(HERE, 'geroi', 'barsik_v5.png'), tk=0), bri=1.06, sat=1.15, con=1.08), 2)   # Барсик смеётся, смотрит влево (brovi.py)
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
elif N == '42':
    SER, LINES, MW, BASE = 'СЕРИЯ 42', ['ПОЧЕМУ РАНО', 'ТЕМНЕЕТ?!'], .56, 96
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.34, 1.25), sky=False, sun=None, blur=2.2)
    L = A.layer(); d = ImageDraw.Draw(L); H0 = int(BH * .52)
    for y in range(0, H0, 3):   # закатное небо: сверху уже синяя ночь, у горизонта оранжевое
        k = y / H0; c = grad([(28, 36, 110), (86, 60, 160), (190, 90, 150), (255, 140, 110), (255, 190, 120)], k); a = int(235 * (1 - max(0, (k - .75) / .25) ** 1.2))
        d.rectangle([0, y, BW, y + 3], fill=c + (a,))
    L = L.filter(ImageFilter.GaussianBlur(8 * S)); from PIL import ImageChops
    lum = cv.convert('L').point(lambda q: 0 if q < 150 else min(255, (q - 150) * 4)).filter(ImageFilter.GaussianBlur(2 * S))   # небо — только там, где светло (ёлки остаются)
    L.putalpha(ImageChops.multiply(L.split()[3], lum)); cv.alpha_composite(L)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, H0, 3):   # лёгкий закатный тон и на ёлках
        k = y / H0; c = grad([(28, 36, 110), (86, 60, 160), (190, 90, 150), (255, 140, 110), (255, 190, 120)], k); d.rectangle([0, y, BW, y + 3], fill=c + (70,))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    import random; rnd = random.Random(42); L = A.layer(); d = ImageDraw.Draw(L)
    for i in range(60):
        x, y = rnd.uniform(.30, .72) * BW, rnd.uniform(.01, .22) * BH; r = S * rnd.uniform(1.5, 3.6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 230, rnd.randint(150, 255)))
    cv.alpha_composite(L)
    glow(cv, .50, .50, .36, col=(255, 170, 90), a=230); glow(cv, .50, .50, .18, col=(255, 230, 160), a=255)
    L = A.layer(); d = ImageDraw.Draw(L); r = BH * .15; d.ellipse([BW * .5 - r, BH * .52 - r, BW * .5 + r, BH * .52 + r], fill=(255, 196, 92, 255)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(3 * S)))
    clk = Image.open(os.path.join(el, 'v_clock_GLAVNOE.png')).convert('RGBA'); clk = yarko.pop(clk.crop(clk.getbbox()), bri=1.06, sat=1.15)
    CH = .40; SW = .22; ch = int(BH * CH); clk = clk.resize((int(clk.width * ch / clk.height), ch), Image.LANCZOS).rotate(-6, expand=True, resample=Image.BICUBIC); SX, SB = .50, .62
    obj = A.layer(); obj.alpha_composite(clk, (int(BW * SX - clk.width / 2), int(BH * SB - clk.height)))
    items = [dict(name='Барсик', im=B, cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
             dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2),
             dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.47, bottom=.245, h=.20, dx=.02, dy=.01, minh=.85, on_obj=True),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.29, bottom=.64, h=.42, dx=.05, dy=.05, minh=.8, rot=3),
             dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.71, bottom=.64, h=.42, dx=.05, dy=.05, minh=.8, rot=-3)]
    order = ['Филя', 'Топа', 'OBJ', 'Пик', 'Барсик', 'Рон']; SPX = (.5, .40)
elif N in ('43', '44', '45'):   # 02.12.2026 (менеджер, Михаил: «как у 42-й, у 43-й, 44-й и у всех последующих»): предмет загадки нарисован (risunki.py, как у k30)
    import risunki
    if N == '43':
        SER, LINES, MW, BASE = 'СЕРИЯ 43', ['БАБОЧКА', 'ЗИМОЙ?!'], .50, 100
        cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.30, 1.30), sun=(.80, .07), blur=2.2)
        FX, FY = .50, .30; glow(cv, FX, FY, .26, col=(255, 236, 190), a=210)
        obj = A.layer(); risunki.butterfly(obj, FX, FY, .17, tilt=-10)
    elif N == '44':
        SER, LINES, MW, BASE = 'СЕРИЯ 44', ['ПОЧЕМУ СНЕГ', 'СКРИПИТ?!'], .56, 96
        cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.34, 1.25), sky=False, sun=None, blur=2.2)
        COLS = [(14, 22, 84), (34, 46, 140), (80, 84, 196), (160, 140, 226), (236, 196, 220)]   # морозный вечер: синее-сиреневое небо, у горизонта розовое
        L = A.layer(); d = ImageDraw.Draw(L); H0 = int(BH * .52)
        for y in range(0, H0, 3):
            k = y / H0; a = int(235 * (1 - max(0, (k - .75) / .25) ** 1.2)); d.rectangle([0, y, BW, y + 3], fill=grad(COLS, k) + (a,))
        L = L.filter(ImageFilter.GaussianBlur(8 * S)); from PIL import ImageChops
        lum = cv.convert('L').point(lambda q: 0 if q < 150 else min(255, (q - 150) * 4)).filter(ImageFilter.GaussianBlur(2 * S))
        L.putalpha(ImageChops.multiply(L.split()[3], lum)); cv.alpha_composite(L)
        L = A.layer(); d = ImageDraw.Draw(L)
        for y in range(0, H0, 3): d.rectangle([0, y, BW, y + 3], fill=grad(COLS, y / H0) + (70,))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
        import random; rnd = random.Random(44); L = A.layer(); d = ImageDraw.Draw(L)
        for i in range(70):
            x, y = rnd.uniform(.25, .75) * BW, rnd.uniform(.01, .25) * BH; r = S * rnd.uniform(1.4, 3.4)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 240, rnd.randint(150, 255)))
        cv.alpha_composite(L)
        FX, FY = .50, .31; glow(cv, FX, FY, .30, col=(190, 220, 255), a=220)
        obj = A.layer(); risunki.arcs(obj, FX, FY, .15); flake(obj, FX, FY, .15); risunki.crack(obj, FX, FY, .15)
    else:
        SER, LINES, MW, BASE = 'СЕРИЯ 45', ['ПОЧЕМУ ЁЛКА', 'ЗИМОЙ ЗЕЛЁНАЯ?!'], .62, 90
        cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.30, 1.30), sun=(.18, .07), blur=2.2)
        FX, FY = .53, .34; glow(cv, FX, .36, .30, col=(255, 240, 200), a=190)
        obj = A.layer()   # ёлка и голая берёза — 3D из движка (MK3D.propSheet 'tree:fir', 'tree:birch+bare', камера пониже) → vesch/
        for nm, h, x, b in (('v_tree_birch_bare.png', .60, .375, .67), ('v_tree_fir.png', .60, .555, .67)):
            im = yarko.pop(Image.open(os.path.join(HERE, 'vesch', nm)).convert('RGBA'), bri=1.07, sat=1.18); hh = int(BH * h); im = im.resize((int(im.width * hh / im.height), hh), Image.LANCZOS)
            obj.alpha_composite(im, (int(BW * x - im.width / 2), int(BH * b - im.height)))
    items = [dict(name='Барсик', im=B, cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
             dict(name='Рон', im=spr('Рон', 'right_cheer_0_9' if N != '45' else 'right_point_0_9'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.27 if N == '45' else .30, bottom=.68, h=.42, dx=.05, dy=.04, minh=.8, rot=3),
             dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.73 if N == '45' else .70, bottom=.68, h=.42, dx=.05, dy=.04, minh=.8, rot=-3),
             dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.50, bottom=.69, h=.22, dx=.03, dy=.02, minh=.85)]
    order = ['Филя', 'Топа', 'OBJ', 'Пик', 'Барсик', 'Рон'] if N == '45' else ['Филя', 'Топа', 'Пик', 'OBJ', 'Барсик', 'Рон']; SPX = (FX, FY)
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
        if N in ('40', '42'):
            L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([BW * (SX - SW * .45), BH * (SB - .03), BW * (SX + SW * .45), BH * (SB + .04)], fill=(60, 80, 140, 90)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * S)))
        cv.alpha_composite(obj); sostav.sparkle(cv, SPX[0], SPX[1], .2, n=9, seed=5)
    else: draw_hero(cv, R[k], rim=((255, 178, 110) if N == '42' else (255, 214, 150)), rk=(.55 if N == '42' else .45), shadow=.30)
vignette(cv, .10)
from PIL import ImageEnhance as IE
_r = IE.Color(IE.Contrast(cv.convert('RGB')).enhance(1.10)).enhance(1.12); cv.paste(_r.convert('RGBA'))
finish(cv, el, SER, LINES, out, maxw=MW, base=BASE)
