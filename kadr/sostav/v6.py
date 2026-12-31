# Обложки v6 «Кота Барсика» (03.12.2026): стиль v5 (наши 3D-герои, ярко, смеются, без наложений), но КАЖДАЯ серия — своя схема.
# Михаил 03.12: «одну обложку сделали… все теперь одинаково… посмотри, как там было, ещё разные тоже. В таком же стиле».
# У 20–28 каждая обложка — своё место серии и своя расстановка: кто крупно, где вещь, где свиток. У v5 одна схема на все.
# Схемы (сменять от серии к серии, не повторять две подряд):
#   «находка»  — место серии (комната/кухня/двор), вещь у края кадра, 2–3 героя тянутся к ней, свиток со стороны вещи;
#   «двое»     — два героя крупно (по пояс), вещь между или в руках, остальных нет, свиток с краю;
#   «у вещи»   — вещь огромная (дерево, сундук, санки) с одной стороны, группа героев с другой, свиток посередине.
#   python3 v6.py <серия> <папка элементов> <выход.jpg>
from sostav2 import *
import yarko, sostav, ulybka, risunki
from PIL import ImageEnhance
import math, random
from scipy import ndimage
N, el, out = sys.argv[1], sys.argv[2], sys.argv[3]
SP = os.path.join(HERE, 'spr', '')
def spr(name, tag, flip=False):
    src = SP + f's_{name}_{tag}.png'; o = f'/tmp/v6_{name}_{tag}.png'
    if name == 'Топа' and '_laugh' in tag: import zevok; o = o.replace('.png', f'_{os.getpid()}.png'); zevok.topa_smeh(src, o, tag.split('_')[0])   # 16.12: рот — на мордочке, а не на веке
    if not os.path.exists(o): ulybka.smile(src, o)
    im = yarko.defringe(yarko.pop(sprite(o, tk=0), bri=1.08, sat=1.22, con=1.08))
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
def barsik(flip=False):   # Барсик v5: смеётся, радостные брови, смотрит влево; flip — вправо
    im = yarko.defringe(yarko.pop(sprite(os.path.join(HERE, 'geroi', 'barsik_v5.png'), tk=0), bri=1.06, sat=1.15, con=1.08), 2)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
grow = lambda b, e=.012: (max(0, b[0] - e), max(0, b[1] - e), min(1, b[2] + e), min(1, b[3] + e))
def zones(SER, LINES, MW, BASE, where):
    cv = Image.new('RGBA', (BW, BH), (0, 0, 0, 0)); A.C.logo(cv, .8); lg = np.asarray(cv.split()[3]) > 20
    cv2 = Image.new('RGBA', (BW, BH), (0, 0, 0, 0)); A.C.pill(cv2, SER); pl = np.asarray(cv2.split()[3]) > 20
    cv3 = Image.new('RGBA', (BW, BH), (0, 0, 0, 0)); A.C.PAD = 30; A.C.banner(cv3, LINES, where, maxw=MW, base=BASE); bn = np.asarray(cv3.split()[3]) > 20
    def box(m):
        ys, xs = np.nonzero(m); return (xs.min() / BW, ys.min() / BH, (xs.max() + 1) / BW, (ys.max() + 1) / BH)
    return box(lg), box(pl), box(bn)
def sky(cv, cols, h0=.52, a0=235, stars=0, seed=1):
    L = A.layer(); d = ImageDraw.Draw(L); H0 = int(BH * h0)
    for y in range(0, H0, 3):
        k = y / H0; d.rectangle([0, y, BW, y + 3], fill=grad(cols, k) + (int(a0 * (1 - max(0, (k - .75) / .25) ** 1.2)),))
    L = L.filter(ImageFilter.GaussianBlur(8 * S))
    lum = cv.convert('L').point(lambda q: 0 if q < 150 else min(255, (q - 150) * 4)).filter(ImageFilter.GaussianBlur(2 * S))
    L.putalpha(ImageChops.multiply(L.split()[3], lum)); cv.alpha_composite(L)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, H0, 3): d.rectangle([0, y, BW, y + 3], fill=grad(cols, y / H0) + (70,))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    if stars:
        rnd = random.Random(seed); L = A.layer(); d = ImageDraw.Draw(L)
        for i in range(stars):
            x, y = rnd.uniform(.05, .95) * BW, rnd.uniform(.01, .25) * BH; r = S * rnd.uniform(1.4, 3.4)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 240, rnd.randint(150, 255)))
        cv.alpha_composite(L)
def paste_h(obj, path, h, x, b, rot=0, **pop):
    im = yarko.pop(Image.open(path).convert('RGBA'), **(pop or dict(bri=1.07, sat=1.18))); im = im.crop(im.getbbox())
    hh = int(BH * h); im = im.resize((int(im.width * hh / im.height), hh), Image.LANCZOS)
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    obj.alpha_composite(im, (int(BW * x - im.width / 2), int(BH * b - im.height)))

def wide_banner():   # свиток во всю ширину (WHERE='wide'): надпись до MW кадра, по центру (у compose «center» — не шире 74 %, длинная строка мельчает); на языках — тот же свиток
    _b0 = A.C.banner
    def _wide(img, lines, where, maxw=.52, base=None):
        if where != 'wide': return _b0(img, lines, where, maxw, base)
        L = Image.new('RGBA', img.size, (0, 0, 0, 0)); _b0(L, lines, 'left', maxw, base)
        bb = L.getbbox(); dx = (img.width - (bb[2] - bb[0])) // 2 - bb[0]
        img.alpha_composite(L.crop(bb), (bb[0] + dx, bb[1]))
    A.C.banner = _wide

snow = True; rim = (255, 214, 150); rk = .45; om_extra = None
has = lambda k: any(f.startswith('f') and k in f for f in os.listdir(el))   # есть ли в сборке такое место
def elka(obj, TX, TB, TH, seed=57, star=1.0):   # 16.12.2026: наряженная ёлка (из схемы 57) — хвоя, огоньки по ярусам, звезда; TX, TB — центр и низ, TH — высота (доли кадра)
    T_ = A.layer(); paste_h(T_, os.path.join(HERE, 'vesch', 'v_tree_fir.png'), TH, TX, TB, bri=1.06, sat=1.25)
    oa = np.asarray(T_.split()[3]) > 150; ys, xs = np.nonzero(oa); top = ys.min(); k_ = TH / .89
    rnd = random.Random(seed); G = A.layer(); dg = ImageDraw.Draw(G); B = A.layer(); db = ImageDraw.Draw(B)
    COLS = [(255, 60, 70), (255, 210, 60), (70, 150, 255), (90, 230, 120), (255, 120, 220), (255, 160, 50)]
    for row in range(9):
        y = int(top + (row + 1.3) / 10.5 * (oa.shape[0] * min(TB, 1) - top) * .92); cols = np.nonzero(oa[min(y, oa.shape[0] - 1)])[0]
        if len(cols) < 8: continue
        x0, x1 = cols.min() + (cols.max() - cols.min()) * .10, cols.max() - (cols.max() - cols.min()) * .10; n = max(2, int((x1 - x0) / (BW * .045 * k_)))
        for i in range(n):
            u = (i + .5) / n; x = x0 + (x1 - x0) * u; y2 = y + (1 - (2 * u - 1) ** 2) * BH * .018 * k_
            if not oa[min(int(y2), oa.shape[0] - 1), min(int(x), oa.shape[1] - 1)]: continue
            c = COLS[(row * 3 + i) % len(COLS)]; r = BH * rnd.uniform(.013, .017) * max(.75, k_)
            dg.ellipse([x - r * 3.2, y2 - r * 3.2, x + r * 3.2, y2 + r * 3.2], fill=c + (130,)); db.ellipse([x - r, y2 - r, x + r, y2 + r], fill=c + (255,)); db.ellipse([x - r * .45, y2 - r * .55, x + r * .15, y2 - r * .05], fill=(255, 255, 255, 230))
    T_.alpha_composite(G.filter(ImageFilter.GaussianBlur(9 * S))); T_.alpha_composite(B)
    sx_, sy_, sr = float(xs[ys < top + 30].mean()), top - BH * .020 * k_, BH * .06 * k_ * star; glow(T_, sx_ / BW, sy_ / BH, .12 * k_, col=(255, 230, 120), a=220); d5 = ImageDraw.Draw(T_)
    pts = [(sx_ + (sr if k % 2 == 0 else sr * .45) * math.sin(math.pi * k / 5), sy_ - (sr if k % 2 == 0 else sr * .45) * math.cos(math.pi * k / 5)) for k in range(10)]
    d5.polygon([(x, y + 3 * S) for x, y in pts], fill=(200, 120, 20, 255)); d5.polygon(pts, fill=(255, 214, 60, 255)); obj.alpha_composite(T_)
def chajnik(obj, HX, HB, HH):   # 17.12.2026: красный чайник со свистком (носик вправо-вверх): объём — по нормалям шара, блик, тёмный край; HX, HB — центр и низ, HH — высота с ручкой (доли кадра). Возвращает точку свистка
    H = int(BH * HH); R = H * .36; cx, cy = BW * HX, BH * HB - R * .92
    def shade(w, h, base, gl=.9):   # эллипсоид со светом слева сверху
        yy, xx = np.mgrid[0:int(h * 2), 0:int(w * 2)]; u, v = (xx - w) / w, (yy - h) / h; q = u * u + v * v; nz = np.sqrt(np.clip(1 - q, 0, 1)); L_ = np.clip(-.48 * u - .62 * v + .62 * nz, 0, 1); sp = np.clip(-.42 * u - .52 * v + .74 * nz, 0, 1) ** 26 * gl
        k = .34 + .80 * L_; rim_ = np.clip((q - .80) / .20, 0, 1) * np.clip(u * .7 + v * .7, 0, 1) * .35
        c = np.stack([np.clip(b * k + 255 * sp + o * rim_, 0, 255) for b, o in zip(base, (255, 190, 120))], -1); al = np.clip((1 - np.sqrt(q)) * min(w, h), 0, 1) * 255
        return Image.fromarray(np.dstack([c, al]).astype(np.uint8), 'RGBA')
    d = ImageDraw.Draw(obj); RED, DK = (236, 36, 48), (120, 8, 24, 255)
    def tube(pts, w0, w1, col, hl):   # трубка переменной толщины: тёмный край, цвет, светлая полоса
        n = len(pts)
        for (dw, c, off) in ((5 * S, DK, 0), (0, col + (255,), 0)):
            for i, (x, y) in enumerate(pts): w = w0 + (w1 - w0) * i / (n - 1) + dw; d.ellipse([x - w, y - w, x + w, y + w], fill=c)
        for i, (x, y) in enumerate(pts): w = (w0 + (w1 - w0) * i / (n - 1)); d.ellipse([x - w * .62, y - w * .62, x - w * .05, y - w * .05], fill=hl + (255,))
    bz = lambda p0, p1, p2, n=70: [((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]) for u in [k / n for k in range(n + 1)]]
    hp = [(cx + math.cos(t) * R * .84, cy - R * .42 + math.sin(t) * R * 1.22) for t in [math.pi * (1.04 + .92 * k / 90) for k in range(91)]]; tube(hp, R * .085, R * .085, (46, 52, 74), (150, 160, 190))   # ручка дугой
    tip = (cx + R * 1.62, cy - R * .78); tube(bz((cx + R * .72, cy + R * .12), (cx + R * 1.28, cy + R * .02), tip), R * .24, R * .115, RED, (255, 140, 140))   # носик
    im = shade(R * 1.12, R * .92, RED); e = 5 * S; d.ellipse([cx - R * 1.12 - e, cy - R * .92 - e, cx + R * 1.12 + e, cy + R * .92 + e], fill=DK); obj.alpha_composite(im, (int(cx - R * 1.12), int(cy - R * .92)))
    for (fx, fy, fr) in ((-.50, .40, .10), (-.05, .58, .12), (.42, .42, .10)):   # белые горошины
        d = ImageDraw.Draw(obj); d.ellipse([cx + fx * R - fr * R, cy + fy * R - fr * R * .9, cx + fx * R + fr * R, cy + fy * R + fr * R * .9], fill=(255, 244, 236, 235))
    d.ellipse([cx - R * .56, cy - R * 1.02, cx + R * .56, cy - R * .66], fill=DK); lid = shade(R * .52, R * .22, (250, 70, 70)); obj.alpha_composite(lid, (int(cx - R * .52), int(cy - R * 1.06)))
    kn = shade(R * .13, R * .13, (255, 206, 60)); obj.alpha_composite(kn, (int(cx - R * .13), int(cy - R * 1.28)))
    a_ = math.atan2(-.80, .34); sx, sy = tip[0] + math.cos(a_) * R * .10, tip[1] + math.sin(a_) * R * .10; d = ImageDraw.Draw(obj)   # золотой свисток на носике
    d.ellipse([sx - R * .21, sy - R * .21, sx + R * .21, sy + R * .21], fill=(130, 78, 6, 255)); w_ = shade(R * .19, R * .19, (255, 200, 40)); obj.alpha_composite(w_, (int(sx - R * .19), int(sy - R * .19))); d.ellipse([sx - R * .02, sy - R * .13, sx + R * .12, sy + R * .0], fill=(60, 20, 10, 255))
    return (sx + R * .08) / BW, (sy - R * .10) / BH
if N == '43':   # «находка»: тёплая комната днём, бабочка на окне справа, Барсик слева тянется к ней, Филя и Пик рядом
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 43', ['БАБОЧКА', 'ЗИМОЙ?!'], .40, 104, 'right'
    cv = yarko.bright_scene(el, 'room_day', zoom=(0.42, 0.30, 1.50), sky=False, sun=None, blur=1.6)
    FX, FY = .70, .30; glow(cv, FX, FY, .30, col=(255, 236, 190), a=230); glow(cv, FX, FY, .14, col=(255, 250, 225), a=220)
    obj = A.layer(); risunki.butterfly(obj, FX, FY, .19, tilt=10)
    items = [dict(name='Барсик', im=barsik(flip=True), cx=.20, bottom=1.03, h=.86, dx=.04, dy=.05, minh=.84, rot=2, ff=.55),
             dict(name='Филя', im=spr('Филя', 'right_point_0_9'), cx=.47, bottom=.98, h=.50, dx=.06, dy=.05, minh=.8, rot=-2),
             dict(name='Пик', im=spr('Пик', 'left_ura_0_9'), cx=.90, bottom=.66, h=.30, dx=.04, dy=.04, minh=.85)]
    order = ['OBJ', 'Пик', 'Филя', 'Барсик']; SPX = (FX, FY); snow = False; rim = (255, 226, 170)
elif N == '44':   # «двое»: морозный сиреневый вечер, огромная снежинка под лупой слева, Пик с лупой, Топа крупно справа
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 44', ['ПОЧЕМУ СНЕГ', 'СКРИПИТ?!'], .44, 100, 'left'
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.62, 0.36, 1.45), sky=False, sun=None, blur=2.4)
    sky(cv, [(30, 18, 96), (70, 40, 150), (150, 80, 190), (240, 130, 170), (255, 196, 170)], stars=80, seed=44)
    FX, FY, FR = .35, .42, .20; glow(cv, FX, FY, .36, col=(200, 225, 255), a=235); glow(cv, FX, FY, .20, col=(240, 248, 255), a=200)
    obj = A.layer(); risunki.arcs(obj, FX, FY, FR); flake(obj, FX, FY, FR); risunki.crack(obj, FX, FY, FR)
    items = [dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.84, bottom=1.04, h=.90, dx=.04, dy=.04, minh=.86, rot=-2, ff=.5),
             dict(name='Пик', im=spr('Пик', 'left_lupa_0_9'), cx=.56, bottom=.90, h=.46, dx=.05, dy=.05, minh=.82, rot=3)]
    order = ['OBJ', 'Пик', 'Топа']; SPX = (FX, FY); rim = (255, 170, 200); rk = .55
elif N == '45':   # «у вещи»: солнечный лес, огромная зелёная ёлка слева и голая берёза, группа справа показывает на ёлку
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 45', ['ПОЧЕМУ ЁЛКА', 'ЗИМОЙ ЗЕЛЁНАЯ?!'], .62, 92, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.40, 0.28, 1.25), sun=(.62, .07), blur=2.6)
    glow(cv, .27, .40, .34, col=(255, 244, 200), a=200)
    obj = A.layer()
    paste_h(obj, os.path.join(HERE, 'vesch', 'v_tree_birch_bare.png'), .70, .50, .72)
    paste_h(obj, os.path.join(HERE, 'vesch', 'v_tree_fir.png'), 1.02, .24, .86)
    items = [dict(name='Барсик', im=barsik(), cx=.64, bottom=1.03, h=.82, dx=.04, dy=.05, minh=.84, rot=-2, ff=.55),
             dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=.90, bottom=.88, h=.56, dx=.04, dy=.05, minh=.82, rot=-3),
             dict(name='Пик', im=spr('Пик', 'left_ura_0_9'), cx=.44, bottom=.68, h=.24, dx=.04, dy=.04, minh=.85)]
    order = ['OBJ', 'Пик', 'Рон', 'Барсик']; SPX = (.24, .30)
elif N == '39':   # «один крупно»: голубое небо, Филя крупно со снежинкой на лапе, огромная снежинка справа
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], .72, 92, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.26, 1.35), sun=(.18, .07), blur=2.6)
    FX, FY, FR = .72, .33, .22; glow(cv, FX, FY, .34, col=(255, 250, 228), a=235)
    obj = A.layer(); flake(obj, FX, FY, FR)
    for (x, y, r) in ((.55, .14, .05), (.93, .55, .045), (.47, .52, .035)): flake(obj, x, y, r)
    items = [dict(name='Филя', im=spr('Филя', 'right_flake_0_9'), cx=.30, bottom=1.05, h=.94, dx=.05, dy=.04, minh=.86, rot=2, ff=.5),
             dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.90, bottom=.80, h=.46, dx=.04, dy=.05, minh=.82, rot=-3)]
    order = ['OBJ', 'Топа', 'Филя']; SPX = (FX, FY)
elif N == '40':   # «движение»: зимний день, пустые санки сами мчатся с горки (полосы скорости), Рон крупно бежит и показывает, Филя и Пик удивлены на горке
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], .44, 100, 'right'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.45, 0.32, 1.35), sun=(.86, .08), blur=2.4)
    glow(cv, .55, .52, .30, col=(255, 240, 200), a=190)
    obj = A.layer(); d = ImageDraw.Draw(obj)
    for i, (y, l) in enumerate(((.40, .20), (.47, .26), (.54, .22), (.61, .17))):   # полосы скорости за санками
        x1 = .43 - i * .01; d.rounded_rectangle([BW * (x1 - l), BH * y - 7 * S, BW * x1, BH * y + 7 * S], 7 * S, fill=(255, 255, 255, 200))
    obj = obj.filter(ImageFilter.GaussianBlur(2 * S)); paste_h(obj, os.path.join(el, 'v_sled_GLAVNOE.png'), .42, .60, .78, rot=-12)
    items = [dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.17, bottom=1.04, h=.84, dx=.04, dy=.04, minh=.84, rot=4),
             dict(name='Филя', im=spr('Филя', 'left_cheer_0_9'), cx=.84, bottom=.58, h=.36, dx=.04, dy=.04, minh=.82),
             dict(name='Пик', im=spr('Пик', 'left_ura_0_9'), cx=.93, bottom=.60, h=.22, dx=.03, dy=.04, minh=.85)]
    order = ['Филя', 'Пик', 'OBJ', 'Рон']; SPX = (.62, .48)
elif N == '42':   # «один крупно»: вечерняя комната, за окном тьма, огромный будильник слева, Рон крупно справа удивлённо показывает
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 42', ['ПОЧЕМУ РАНО', 'ТЕМНЕЕТ?!'], .44, 100, 'left'
    cv = yarko.bright_scene(el, 'room_night', zoom=(0.52, 0.30, 1.45), sky=False, sun=None, blur=1.8)
    FX, FY = .33, .40; glow(cv, FX, FY, .34, col=(255, 190, 110), a=235); glow(cv, FX, FY, .18, col=(255, 236, 170), a=230)
    obj = A.layer(); paste_h(obj, os.path.join(el, 'v_clock_GLAVNOE.png'), .52, FX, .66, rot=8, bri=1.08, sat=1.18)
    items = [dict(name='Рон', im=spr('Рон', 'left_point_0_9'), cx=.78, bottom=1.04, h=.94, dx=.04, dy=.04, minh=.86, rot=-3, ff=.5),
             dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.55, bottom=.95, h=.30, dx=.04, dy=.04, minh=.85)]
    order = ['OBJ', 'Пик', 'Рон']; SPX = (FX, FY - .12); snow = False; rim = (255, 190, 120); rk = .55
elif N in ('46', '46b'):   # «один крупно»: морозное розовое утро, Рон крупно справа выдыхает огромное облако пара («Я дракон!»), Филя слева с маленьким облачком
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 46', ['ПОЧЕМУ ИЗО РТА', 'ИДЁТ ПАР?!'], .54, 96, 'left'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.30, 1.35), sky=False, sun=None, blur=2.6)
    sky(cv, [(64, 104, 200), (120, 140, 226), (226, 150, 190), (255, 176, 150), (255, 216, 170)], h0=.56, a0=240)
    glow(cv, .30, .08, .26, col=(255, 214, 160), a=150)
    obj = A.layer()
    BIG, SMALL = ('Филя', 'Рон') if N == '46' else ('Рон', 'Филя')   # 46b — запасная: Рон крупно («Я дракон!»), Филя слева
    MOUTH = {'Филя': (.35, .457, 335 / 760), 'Рон': (.395, .275, 362 / 542)}   # рот на спрайте «left_cheer»: доля ширины, доля высоты сверху; ширина/высота
    items = [dict(name=BIG, im=spr(BIG, 'left_cheer_0_9'), cx=.79, bottom=1.05, h=.95 if BIG == 'Филя' else .92, dx=.03, dy=.03, minh=.9, rot=-3, ff=.5),
             dict(name=SMALL, im=spr(SMALL, 'right_cheer_0_9'), cx=.13, bottom=.88, h=.50 if SMALL == 'Рон' else .52, dx=.04, dy=.04, minh=.85, rot=2)]
    order = [SMALL, BIG]; SPX = (.40, .32)
elif N in ('47', '47b'):   # «двое»: синее солнечное небо, между героями — прозрачный кубик льда (сквозь него видно небо) и белый-белый снежок; Пик слева, Рон крупно справа
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 47', ['ПОЧЕМУ СНЕГ', 'БЕЛЫЙ?!'], .46, 104, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.32, 1.30), sky=False, sun=None, blur=2.4)
    if os.environ.get('V6_ALL') == '1': sky(cv, [(40, 120, 226), (64, 152, 240), (104, 186, 250), (156, 214, 255), (214, 238, 255)], h0=.64, a0=255)   # 47 «все пятеро»: светлое дневное небо
    else: sky(cv, [(18, 62, 178), (30, 96, 214), (62, 136, 236), (110, 172, 246), (170, 206, 252)], h0=.64, a0=255)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу подкрасить голубым — не белое на белом
    for y in range(int(BH * .5), BH, 3): t = (y - BH * .5) / (BH * .5); d.rectangle([0, y, BW, y + 3], fill=(120, 170, 235, int(90 * t)))
    cv.alpha_composite(L)
    glow(cv, .63, .05, .20, col=(255, 236, 170), a=190)
    ALL = os.environ.get('V6_ALL') == '1'   # 07.12: вариант «все пятеро смеются» (стиль v5) — проба на «мёртвой» 47-й, Михаил: «может, ей обложку поменяю?»
    IX, IY, IR = (.40, .30, .115) if ALL else (.38, .36, .15); SX, SY, SR = (.61, .34, .10) if ALL else (.62, .43, .13)
    glow(cv, IX, IY, .28, col=(190, 230, 255), a=200); glow(cv, SX, SY, .22, col=(255, 248, 230), a=170)
    obj = A.layer(); R = IR * BH; rnd = random.Random(47)
    def P(u, v): return (IX * BW + u * R, IY * BH + v * R)
    F = [P(-1, -.55), P(.55, -.75), P(.62, 1.0), P(-.95, 1.05)]          # передняя грань (чуть повёрнута)
    T = [P(-1, -.55), P(-.45, -1.15), P(1.05, -1.3), P(.55, -.75)]      # верх
    Sd = [P(.55, -.75), P(1.05, -1.3), P(1.1, .5), P(.62, 1.0)]         # бок
    sh = A.layer(); ImageDraw.Draw(sh).polygon([(x + 12 * S, y + 20 * S) for (x, y) in F + [P(1.1, .5)]], fill=(10, 40, 110, 140)); obj.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * S)))
    out_ = A.layer(); od = ImageDraw.Draw(out_)
    for poly in (F, T, Sd): od.polygon(poly, fill=(255, 255, 255, 255))
    obj.alpha_composite(out_.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.2 * S)))
    edge = A.layer(); ed = ImageDraw.Draw(edge)
    for poly in (F, T, Sd): ed.polygon(poly, fill=(30, 110, 200, 255))
    obj.alpha_composite(edge.filter(ImageFilter.MaxFilter(5)))
    base = cv.copy()
    for poly, sh_, tint_, k, br in ((F, (-16, -8), (120, 210, 255), .28, 1.18), (T, (-6, 10), (210, 245, 255), .45, 1.30), (Sd, (10, -4), (60, 150, 230), .45, .92)):
        m = Image.new('L', (BW, BH), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
        bh = base.transform(cv.size, Image.AFFINE, (1, 0, sh_[0] * S, 0, 1, sh_[1] * S)).filter(ImageFilter.GaussianBlur(1.4 * S)).convert('RGBA')
        bh = Image.blend(bh, Image.new('RGBA', cv.size, tint_ + (255,)), k); bh = ImageEnhance.Brightness(bh).enhance(br); bh = ImageEnhance.Color(bh).enhance(1.3)
        bh.putalpha(m); obj.alpha_composite(bh)
    L = A.layer(); d = ImageDraw.Draw(L)   # блики и пузырьки внутри льда
    d.line([P(-.85, -.35), P(-.25, -.48)], fill=(255, 255, 255, 235), width=int(9 * S)); d.line([P(-.82, -.12), P(-.62, -.16)], fill=(255, 255, 255, 190), width=int(6 * S))
    d.line([P(-.2, .9), P(.45, .82)], fill=(255, 255, 255, 150), width=int(5 * S)); d.line([P(.72, -.6), P(.95, -.95)], fill=(255, 255, 255, 200), width=int(5 * S))
    for i in range(9):
        u, v, r = rnd.uniform(-.7, .4), rnd.uniform(-.3, .85), S * rnd.uniform(2, 4.5); x, y = P(u, v); d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 255, 255, 170), width=max(1, int(S)))
    obj.alpha_composite(L)
    # снежок: шар, сверху-слева белый, снизу-справа голубая тень, бугристый край, искорки
    sx, sy, sr = SX * BW, SY * BH, SR * BH
    L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([sx - sr + 10 * S, sy - sr * .9 + 18 * S, sx + sr + 10 * S, sy + sr + 18 * S], fill=(10, 40, 110, 130)); obj.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * S)))
    m = Image.new('L', (BW, BH), 0); md = ImageDraw.Draw(m); md.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=255)
    for i in range(46):
        a = i / 46 * 2 * math.pi; r = sr * rnd.uniform(.10, .16); x, y = sx + math.cos(a) * sr * .95, sy + math.sin(a) * sr * .95; md.ellipse([x - r, y - r, x + r, y + r], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.0 * S))
    ring = A.layer(); ring.paste(Image.new('RGBA', (BW, BH), (255, 255, 255, 255)), (0, 0), m.filter(ImageFilter.MaxFilter(13))); obj.alpha_composite(ring)
    ring = A.layer(); ring.paste(Image.new('RGBA', (BW, BH), (40, 110, 200, 255)), (0, 0), m.filter(ImageFilter.MaxFilter(5))); obj.alpha_composite(ring)
    g = Image.new('RGBA', (BW, BH)); gd = ImageDraw.Draw(g)
    for k in range(40, -1, -1):
        t = k / 40; rr = sr * 1.25 * t; cx_, cy_ = sx - sr * .35 * (1 - t), sy - sr * .40 * (1 - t)
        c = (int(255 - 95 * t ** 1.6), int(255 - 60 * t ** 1.6), int(255 - 12 * t ** 1.6), 255)
        gd.ellipse([cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr], fill=c)
    g.putalpha(m); obj.alpha_composite(g)
    d = ImageDraw.Draw(obj)
    for i in range(60):
        a = rnd.uniform(0, 2 * math.pi); q = math.sqrt(rnd.uniform(0, .8)); r = S * rnd.uniform(1.2, 3.2)
        x, y = sx + math.cos(a) * sr * q, sy + math.sin(a) * sr * q; d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255) if rnd.random() < .6 else (200, 225, 255, 255))
    items = [dict(name='Рон', im=spr('Рон', 'left_ura_0_9', flip=True), cx=.85, bottom=1.04, h=.90, dx=.03, dy=.03, minh=.88, rot=-2, ff=.5),
             dict(name='Пик', im=spr('Пик', 'right_point_0_9'), cx=.15, bottom=1.02, h=.70, dx=.04, dy=.04, minh=.85, rot=2)]
    order = ['OBJ', 'Пик', 'Рон']; SPX = (IX - .03, IY - .06); rim = (255, 226, 176); rk = .45
    if ALL:   # как v5: Барсик крупно справа, Рон слева, Филя и Топа дальше по бокам от вещей, Пик маленький между ними
        items = [dict(name='Барсик', im=barsik(), cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
                 dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2),
                 dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.27, bottom=.68, h=.42, dx=.05, dy=.04, minh=.8, rot=3),
                 dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.74, bottom=.68, h=.42, dx=.05, dy=.04, minh=.8, rot=-3),
                 dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.50, bottom=.69, h=.22, dx=.03, dy=.02, minh=.85)]
        order = ['Филя', 'Топа', 'OBJ', 'Пик', 'Барсик', 'Рон']; rim = (255, 214, 150)
elif N in ('48', '48b'):   # «движение»: солнечный зимний день, Рон крупно едет-падает по замёрзшей луже (полосы скорости), Филя на снегу справа смеётся
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 48', ['ПОЧЕМУ ЛЁД', 'СКОЛЬЗКИЙ?!'], float(os.environ.get('V6_MW', .46)), 102, 'right'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.30, 1.30), sky=False, sun=None, blur=2.4)
    sky(cv, [(18, 62, 178), (30, 96, 214), (62, 136, 236), (110, 172, 246), (170, 206, 252)], h0=.60, a0=255)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * .5), BH, 3): t = (y - BH * .5) / (BH * .5); d.rectangle([0, y, BW, y + 3], fill=(120, 170, 235, int(90 * t)))
    cv.alpha_composite(L)
    sun(cv, .80, .10, .05); glow(cv, .80, .10, .20, col=(255, 236, 170), a=170)
    ice(cv, .40, .80, .36, .15, seed=48)
    glow(cv, .40, .78, .26, col=(210, 236, 255), a=150)
    obj = A.layer(); d = ImageDraw.Draw(obj)
    for i, (y, l) in enumerate(((.38, .16), (.46, .22), (.54, .20), (.62, .15))):   # полосы скорости слева от Рона: он едет вправо
        x1 = .20 - i * .012; d.rounded_rectangle([BW * (x1 - l), BH * y - 7 * S, BW * x1, BH * y + 7 * S], 7 * S, fill=(255, 255, 255, 210))
    obj = obj.filter(ImageFilter.GaussianBlur(2 * S))
    items = [dict(name='Рон', im=spr('Рон', 'left_ura_0_9', flip=True), cx=.40, bottom=.90, h=.80, dx=.05, dy=.04, minh=.86, rot=-16, ff=.5),
             dict(name='Филя', im=spr('Филя', 'left_cheer_0_9'), cx=.86, bottom=.60, h=.42, dx=.04, dy=.04, minh=.84, rot=-2)]
    order = ['OBJ', 'Филя', 'Рон']; SPX = (.52, .74); rim = (255, 226, 176); rk = .45
elif N == '49':   # «у вещи»: синий зимний вечер, луна и звёзды (время спать), огромный бочонок мёда справа в тёплом сиянии, Топа крупно слева смеётся, Рон с будильником
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 49', ['ПОЧЕМУ МЕДВЕДИ', 'СПЯТ ВСЮ ЗИМУ?!'], float(os.environ.get('V6_MW', .56)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.34, 1.35), sky=False, sun=None, blur=2.6)
    sky(cv, [(12, 22, 92), (26, 48, 150), (60, 82, 190), (150, 120, 210), (255, 178, 160)], h0=.62, a0=255, stars=90, seed=49)
    MX, MY, MR = .60, .14, .075   # месяц: жёлтый круг минус сдвинутый круг цвета неба
    glow(cv, MX, MY, .22, col=(255, 236, 170), a=160)
    L = A.layer(); d = ImageDraw.Draw(L); r = MR * BH; d.ellipse([MX * BW - r, MY * BH - r, MX * BW + r, MY * BH + r], fill=(255, 232, 140, 255))
    m = Image.new('L', (BW, BH), 0); md = ImageDraw.Draw(m); r2 = r * .92; md.ellipse([MX * BW - r2 + r * .55, MY * BH - r2 - r * .22, MX * BW + r2 + r * .55, MY * BH + r2 - r * .22], fill=255)
    L.putalpha(ImageChops.subtract(L.split()[3], m)); cv.alpha_composite(L)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — тёплый от сияния, не белое на белом
    for y in range(int(BH * .55), BH, 3): t = (y - BH * .55) / (BH * .45); d.rectangle([0, y, BW, y + 3], fill=(90, 110, 200, int(80 * t)))
    cv.alpha_composite(L)
    HX, HY = .63, .52; glow(cv, HX, HY, .34, col=(255, 150, 70), a=190)
    HON = os.path.join(el, 'v_honey_GLAVNOE.png') if os.path.exists(os.path.join(el, 'v_honey_GLAVNOE.png')) else os.path.join(el, 'v_honey.png')
    obj = A.layer(); paste_h(obj, HON, .46, HX, .73, rot=-6, bri=1.04, sat=1.30)
    items = [dict(name='Топа', im=spr('Топа', 'left_cheer_0_9', flip=True), cx=.24, bottom=1.05, h=.92, dx=.03, dy=.03, minh=.88, rot=3, ff=.5),
             dict(name='Рон', im=spr('Рон', 'left_point_0_9'), cx=.90, bottom=.80, h=.44, dx=.04, dy=.04, minh=.84, rot=-2)]
    order = ['OBJ', 'Рон', 'Топа']; SPX = (HX, HY - .14); rim = (255, 200, 140); rk = .55
    if os.environ.get('V6_ALT'):   # запасная схема: вместо Рона — звенящий будильник справа (догадка Рона «нет будильника»)
        CX, CY = .86, .42; glow(cv, CX, CY, .20, col=(255, 210, 170), a=150)
        risunki.arcs(obj, CX, CY - .02, .13); paste_h(obj, os.path.join(el, 'v_clock.png'), .36, CX, .60, rot=10, bri=1.06, sat=1.2)
        items = items[:1]; order = ['OBJ', 'Топа']
elif N == '50':   # «двое»: яркое синее зимнее небо, морковка в тёплом сиянии посередине (её видно, а Филю на снегу — нет), Филя крупно слева смеётся, Рон справа показывает на него
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 50', ['ПОЧЕМУ ФИЛЮ', 'НЕ ВИДНО НА СНЕГУ?!'], float(os.environ.get('V6_MW', .60)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.45, 0.30, 1.35), sun=(.80, .07), blur=2.6)
    sky(cv, [(28, 92, 210), (52, 132, 236), (100, 176, 250), (176, 218, 255)], h0=.56, a0=245)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — голубой, не белое на белом
    for y in range(int(BH * .52), BH, 3): t = (y - BH * .52) / (BH * .48); d.rectangle([0, y, BW, y + 3], fill=(96, 140, 226, int(90 * t)))
    cv.alpha_composite(L)
    CX, CY = .56, .40; glow(cv, CX, CY, .26, col=(255, 226, 140), a=150); glow(cv, CX, CY, .13, col=(255, 248, 215), a=200)
    CAR = os.path.join(el, 'v_carrot_GLAVNOE.png') if os.path.exists(os.path.join(el, 'v_carrot_GLAVNOE.png')) else os.path.join(el, 'v_carrot.png')
    obj = A.layer(); paste_h(obj, CAR, .36, CX, .58, rot=-18, bri=1.05, sat=1.35)
    items = [dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.23, bottom=1.05, h=.92, dx=.04, dy=.03, minh=.86, rot=2, ff=.5),
             dict(name='Рон', im=spr('Рон', 'left_point_0_9'), cx=.87, bottom=.84, h=.52, dx=.04, dy=.04, minh=.84, rot=-2)]
    order = ['OBJ', 'Рон', 'Филя']; SPX = (CX, CY - .06); rim = (255, 214, 160); rk = .55
elif N == '51':   # «находка»: синяя зимняя ночь, большая луна, снег светится серебром; Филя крупно слева смеётся (белый — его видно и ночью), Рон справа у горящего фонарика показывает на светлый снег
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 51', ['ПОЧЕМУ НОЧЬЮ', 'НА СНЕГУ СВЕТЛО?!'], float(os.environ.get('V6_MW', .58)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_night', zoom=(0.55, 0.36, 1.30), sky=False, sun=None, blur=2.4)
    sky(cv, [(6, 12, 58), (14, 28, 100), (28, 54, 150), (60, 92, 196), (120, 150, 232)], h0=.58, a0=255, stars=120, seed=51)
    MX, MY, MR = float(os.environ.get('V6_MX', .50)), .17, .095   # полная луна
    glow(cv, MX, MY, .34, col=(200, 220, 255), a=150); glow(cv, MX, MY, .16, col=(250, 248, 225), a=210)
    L = A.layer(); d = ImageDraw.Draw(L); r = MR * BH; d.ellipse([MX * BW - r, MY * BH - r, MX * BW + r, MY * BH + r], fill=(255, 246, 205, 255))
    for (u, v, q) in ((-.3, -.2, .22), (.28, .12, .16), (-.05, .38, .12)): rr = q * r; d.ellipse([MX * BW + u * r - rr, MY * BH + v * r - rr, MX * BW + u * r + rr, MY * BH + v * r + rr], fill=(238, 228, 192, 255))
    cv.alpha_composite(L)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег светится от луны: серебристо-голубой, ярче к низу
    for y in range(int(BH * .50), BH, 3): t = (y - BH * .50) / (BH * .50); d.rectangle([0, y, BW, y + 3], fill=(205, 226, 255, int(60 + 70 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S)))
    glow(cv, .50, .80, .42, col=(226, 240, 255), a=130)
    LX, LY = .70, .56; glow(cv, LX, LY, .20, col=(255, 210, 130), a=210); glow(cv, LX, LY, .09, col=(255, 246, 210), a=220)
    LAN = next((os.path.join(el, f) for f in ('v_lantern_GLAVNOE.png', 'v_lantern.png', 'v_magnifier.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer(); paste_h(obj, LAN, .30, LX, .70, rot=-8, bri=1.12, sat=1.25)
    G = A.layer(); d = ImageDraw.Draw(G)   # фонарик горит: тёплый свет в стекле поверх вещи
    for (rr, a) in ((.075, 70), (.05, 120), (.03, 190), (.016, 240)): d.ellipse([(LX - rr * .8) * BW, (.565 - rr) * BH, (LX + rr * .8) * BW, (.565 + rr) * BH], fill=(255, 226, 150, a))
    obj.alpha_composite(G.filter(ImageFilter.GaussianBlur(6 * S)))
    items = [dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.22, bottom=1.05, h=.90, dx=.04, dy=.03, minh=.86, rot=2, ff=.5),
             dict(name='Рон', im=spr('Рон', 'left_point_0_9'), cx=.86, bottom=.88, h=.54, dx=.04, dy=.04, minh=.84, rot=-2)]
    order = ['OBJ', 'Рон', 'Филя']; SPX = (MX, MY); rim = (214, 230, 255); rk = .6
elif N in ('52', '52b'):   # «один крупно»: морозное розово-золотое утро, огромный снежок посередине рассыпается, как мука (крошки сыплются вниз), Барсик крупно справа смеётся, Топа слева маленький удивлён-радуется
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 52', ['ПОЧЕМУ СНЕЖОК', 'НЕ ЛЕПИТСЯ?!'], float(os.environ.get('V6_MW', .58)), 96, 'center'
    KEY = next((k for k in ('winter_morning', 'winter_day') if any(k in f for f in os.listdir(el))), 'winter_day')
    cv = yarko.bright_scene(el, KEY, zoom=(0.50, 0.32, 1.32), sky=False, sun=None, blur=2.6)
    sky(cv, [(40, 70, 190), (96, 110, 220), (214, 140, 200), (255, 176, 150), (255, 214, 170)], h0=.60, a0=255)
    sun(cv, .20, .12, .05); glow(cv, .20, .12, .24, col=(255, 224, 170), a=170)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — тёплый розово-голубой, не белое на белом
    for y in range(int(BH * .52), BH, 3): t = (y - BH * .52) / (BH * .48); d.rectangle([0, y, BW, y + 3], fill=(120, 140, 230, int(85 * t)))
    cv.alpha_composite(L)
    ALL = os.environ.get('V6_ALL') == '1'   # 08.12: вариант «все пятеро смеются» — опыт обложек 52 (v6/v5 по дням), Михаил 07.12: «попробуй на 1 серии»
    SX, SY, SH = (.50, .47, .30) if ALL else (.45, .50, .40)   # снежок: центр, низ, высота (доля кадра)
    glow(cv, SX, SY - .16, .30, col=(255, 236, 200), a=150)
    SNB = next((os.path.join(el, f) for f in ('v_snowball_GLAVNOE.png', 'v_snowball.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer(); paste_h(obj, SNB, SH, SX, SY, rot=-8, bri=1.02, sat=1.05)
    rnd = random.Random(52); D = A.layer(); dd = ImageDraw.Draw(D)   # крошки: сыплются из-под снежка вниз и в стороны, как мука
    for i in range(260):
        t = rnd.random() ** .8; x = SX + rnd.gauss(0, .05 + .07 * t); y = SY - .04 + t * .40
        r = S * rnd.uniform(2.2, 6.5) * (1.2 - .5 * t)
        dd.ellipse([x * BW - r, y * BH - r, x * BW + r, y * BH + r], fill=(150, 170, 230, 200))
        dd.ellipse([x * BW - r * .8, y * BH - r * .9, x * BW + r * .8, y * BH + r * .7], fill=(255, 255, 255, 245))
    obj.alpha_composite(D.filter(ImageFilter.GaussianBlur(.6 * S)))
    for (u, v, q, a) in ((-.11, .58, .07, 25), (.10, .63, .055, -30), (-.03, .72, .045, 60), (.15, .80, .04, 10)):   # кусочки
        paste_h(obj, SNB, q, SX + u, v, rot=a, bri=1.0, sat=1.0)
    items = [dict(name='Барсик', im=barsik(), cx=.80, bottom=1.05, h=.92, dx=.04, dy=.03, minh=.86, rot=-2, ff=.5),
             dict(name='Топа', im=spr('Топа', 'left_cheer_0_9', flip=True), cx=.13, bottom=.86, h=.46, dx=.04, dy=.04, minh=.84, rot=3)]
    order = ['OBJ', 'Топа', 'Барсик']; SPX = (SX, SY - .2); rim = (255, 214, 176); rk = .55
    if ALL:   # как v5: Барсик крупно справа, Рон слева, Филя и Топа дальше по бокам от снежка, Пик маленький под ним
        items = [dict(name='Барсик', im=barsik(), cx=.895, bottom=1.02, h=.80, dx=.04, dy=.06, minh=.82, rot=-2, ff=.55),
                 dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.10, bottom=1.02, h=.64, dx=.04, dy=.10, minh=.8, rot=2),
                 dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.27, bottom=.70, h=.42, dx=.05, dy=.04, minh=.8, rot=3),
                 dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.73, bottom=.70, h=.42, dx=.05, dy=.04, minh=.8, rot=-3),
                 dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.36, bottom=.74, h=.22, dx=.03, dy=.02, minh=.85)]
        order = ['Филя', 'Топа', 'OBJ', 'Пик', 'Барсик', 'Рон']; SPX = (SX, SY - .16)
elif N in ('53', '53b'):   # «у вещи»: морозный голубой день у пруда, огромная миска с водой слева — сверху лёд (как в серии на кухне), Филя крупно справа смеётся, Рон показывает на миску
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 53', ['КАК РЫБКИ ЗИМУЮТ', 'ПОДО ЛЬДОМ?!'], float(os.environ.get('V6_MW', .60)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.40, 1.22), sky=False, sun=None, blur=2.2)
    sky(cv, [(44, 116, 226), (84, 162, 246), (146, 204, 255), (206, 232, 255)], h0=.50, a0=235)
    sun(cv, .60, .10, .055); glow(cv, .60, .10, .26, col=(255, 244, 200), a=190)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — голубой, не белое на белом
    for y in range(int(BH * .55), BH, 3): t = (y - BH * .55) / (BH * .45); d.rectangle([0, y, BW, y + 3], fill=(110, 160, 236, int(70 * t)))
    cv.alpha_composite(L)
    BX, BY, BHH = .31, .66, .40
    glow(cv, BX, BY - .16, .30, col=(220, 240, 255), a=170)
    BOWL = next((os.path.join(el, f) for f in ('v_bowl_GLAVNOE.png', 'v_bowl.png') if os.path.exists(os.path.join(el, f))))
    im = Image.open(BOWL).convert('RGBA'); im = im.crop(im.getbbox())
    a = np.asarray(im).astype(np.int32); R_, G_, B_, A_ = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    water = (A_ > 200) & (B_ > 200) & (B_ - R_ > 45) & (G_ > 170)   # светло-голубая вода в миске
    ys, xs = np.nonzero(water); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    ice = np.zeros(a.shape, np.uint8)
    for y in range(a.shape[0]):
        t = (y - y0) / max(1, y1 - y0); ice[y, :, :3] = (int(232 - 40 * t), int(246 - 24 * t), 255)
    ice[..., 3] = (water * 255).astype(np.uint8)
    I = Image.fromarray(ice, 'RGBA'); d2 = ImageDraw.Draw(I); rnd = random.Random(53)
    for k in range(7):   # трещинки и иней — как лёд в миске у движка
        x, y = rnd.uniform(x0 + .2 * (x1 - x0), x1 - .2 * (x1 - x0)), rnd.uniform(y0 + .25 * (y1 - y0), y1 - .25 * (y1 - y0))
        pts = [(x, y)]
        for s in range(4): x += rnd.uniform(-.09, .09) * (x1 - x0); y += rnd.uniform(-.12, .12) * (y1 - y0); pts.append((x, y))
        d2.line(pts, fill=(255, 255, 255, 235), width=max(2, int((x1 - x0) * .006)))
    I.putalpha(ImageChops.multiply(I.split()[3], Image.fromarray((water * 255).astype(np.uint8))))
    im = Image.alpha_composite(im, I)
    hh = int(BH * BHH); im = im.resize((int(im.width * hh / im.height), hh), Image.LANCZOS); im = yarko.pop(im, bri=1.05, sat=1.15)
    obj = A.layer(); obj.alpha_composite(im, (int(BW * BX - im.width / 2), int(BH * BY - im.height)))
    items = [dict(name='Филя', im=spr('Филя', 'left_cheer_0_9'), cx=.80, bottom=1.05, h=.92, dx=.04, dy=.03, minh=.86, rot=-2, ff=.5),
             dict(name='Рон', im=spr('Рон', 'left_point_0_9'), cx=.60, bottom=.86, h=.50, dx=.04, dy=.04, minh=.84, rot=-2)]
    order = ['OBJ', 'Рон', 'Филя']; SPX = (BX, BY - .30); rim = (214, 232, 255); rk = .55
elif N in ('54',):   # «двое»: морозный яркий день, большое зеркальце посередине в сиянии (в нём проверяли «краску»), Рон крупно справа смеётся с красными щёками, Филя слева тоже румяный
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 54', ['ПОЧЕМУ НА МОРОЗЕ', 'КРАСНЕЮТ ЩЁКИ?!'], float(os.environ.get('V6_MW', .62)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.34, 1.28), sky=False, sun=None, blur=2.4)
    sky(cv, [(30, 90, 214), (60, 136, 240), (120, 186, 252), (196, 226, 255)], h0=.55, a0=245)
    sun(cv, .30, .09, .05); glow(cv, .30, .09, .22, col=(255, 240, 200), a=170)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — голубой, не белое на белом
    for y in range(int(BH * .52), BH, 3): t = (y - BH * .52) / (BH * .48); d.rectangle([0, y, BW, y + 3], fill=(104, 150, 232, int(85 * t)))
    cv.alpha_composite(L)
    MX, MY = .46, .74; glow(cv, MX, MY - .30, .26, col=(255, 236, 210), a=170)
    MIR = next((os.path.join(el, f) for f in ('v_mirror_GLAVNOE.png', 'v_mirror.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer(); paste_h(obj, MIR, .40, MX, MY, rot=78, bri=1.06, sat=1.25)
    BIG, SMALL = 'Филя', 'Рон'   # Филя белый — румянец на белой шёрстке виден лучше всего
    # в стекле зеркальца — отражение: голова Фили с румянцем (как Рон смотрелся в зеркальце в серии)
    oa = np.asarray(obj).astype(int); gm = (oa[..., 3] > 200) & (oa[..., 0] > 228) & (oa[..., 1] > 228) & (oa[..., 2] > 228)
    lab, nn = ndimage.label(gm); sz = ndimage.sum(gm, lab, range(1, nn + 1)); gm = lab == (1 + int(np.argmax(sz)))
    ys, xs = np.nonzero(gm); gx0, gx1, gy0, gy1 = xs.min(), xs.max(), ys.min(), ys.max()
    hs = Image.open(SP + 's_Филя_right_cheer_0_9.png').convert('RGBA'); hs = hs.crop(hs.getbbox()); hs = hs.crop((0, int(hs.height * .2), hs.width, int(hs.height * .62)))
    k = (gy1 - gy0) * .95 / hs.height; hs = hs.resize((max(1, int(hs.width * k)), max(1, int(hs.height * k))), Image.LANCZOS)
    hs = yarko.pop(hs, bri=1.06, sat=1.15); HL = Image.new('RGBA', obj.size, (0, 0, 0, 0)); HL.alpha_composite(hs, (int((gx0 + gx1) / 2 - hs.width / 2), int(gy0 + (gy1 - gy0) * .06)))
    hd = ImageDraw.Draw(HL); hx, hy, hr = (gx0 + gx1) / 2, gy0 + (gy1 - gy0) * .58, (gx1 - gx0) * .16
    for sx in (-1, 1):
        for i in range(8): q = 1 - i / 8; hd.ellipse([hx + sx * (gx1 - gx0) * .22 - hr * q, hy - hr * q * .7, hx + sx * (gx1 - gx0) * .22 + hr * q, hy + hr * q * .7], fill=(255, 60, 90, 30 + 18 * i))
    HL.putalpha(ImageChops.multiply(HL.split()[3], Image.fromarray((gm * 235).astype(np.uint8))))
    sky_t = Image.new('RGBA', obj.size, (190, 220, 255, 0)); sky_t.putalpha(Image.fromarray((gm * 120).astype(np.uint8)))
    obj.alpha_composite(sky_t); obj.alpha_composite(HL)
    MOUTH = {'Филя': (.35, .457, 335 / 760), 'Рон': (.395, .275, 362 / 542)}   # рот на спрайте «left_cheer» (как у 46)
    items = [dict(name=BIG, im=spr(BIG, 'left_cheer_0_9'), cx=.79, bottom=1.05, h=.95, dx=.03, dy=.03, minh=.9, rot=-3, ff=.5),
             dict(name=SMALL, im=spr(SMALL, 'right_cheer_0_9'), cx=.14, bottom=.88, h=.50, dx=.04, dy=.04, minh=.85, rot=2)]
    order = ['OBJ', SMALL, BIG]; SPX = (MX, MY - .36); rim = (255, 214, 176); rk = .5
elif N in ('55',):   # «движение»: зимний вечер, огромное закатное солнце быстро садится за снежный горизонт (полосы движения вниз), Топа крупно справа удивлённо показывает, Филя слева с фонарём
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 55', ['ПОЧЕМУ ЗИМОЙ', 'ТАК РАНО ТЕМНЕЕТ?!'], float(os.environ.get('V6_MW', .62)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.36, 1.25), sky=False, sun=None, blur=2.6)
    sky(cv, [(16, 22, 84), (52, 44, 140), (150, 70, 150), (250, 120, 90), (255, 186, 110)], h0=.60, a0=255, stars=70, seed=55)
    SX, SY, SR = .47, .50, .16
    glow(cv, SX, SY, .40, col=(255, 170, 90), a=190); glow(cv, SX, SY, .2, col=(255, 230, 160), a=210)
    obj = A.layer(); d = ImageDraw.Draw(obj); r = SR * BH
    for (k, c) in ((1.0, (255, 150, 60, 255)), (.86, (255, 186, 80, 255)), (.7, (255, 214, 110, 255))): d.ellipse([SX * BW - r * k, SY * BH - r * k, SX * BW + r * k, SY * BH + r * k], fill=c)
    for i, (dx, l) in enumerate(((-.10, .10), (-.03, .14), (.04, .12), (.11, .09))):   # полосы движения: солнце уходит вниз
        x = SX + dx; y0 = SY - SR - .04 - l; d.rounded_rectangle([BW * x - 6 * S, BH * y0, BW * x + 6 * S, BH * (SY - SR - .03)], 6 * S, fill=(255, 236, 190, 200))
    obj_sun = obj; obj = A.layer()   # солнце и полосы — в фон (за холмом), в OBJ — только фонарь
    cv.alpha_composite(obj_sun)
    H = A.layer(); dh = ImageDraw.Draw(H)   # снежный холм перекрывает низ солнца — «садится»
    HY = SY + .03; dh.ellipse([-.3 * BW, HY * BH, 1.3 * BW, (HY + .9) * BH], fill=(214, 222, 255, 255))
    Hm = H.split()[3]; G2 = Image.new('RGBA', (BW, BH)); dg2 = ImageDraw.Draw(G2)
    for y in range(int(HY * BH) - 40, BH, 3): t = max(0, (y - HY * BH) / (BH * (1 - HY))); dg2.rectangle([0, y, BW, y + 3], fill=(int(236 - 110 * t), int(226 - 100 * t), int(255 - 50 * t), 255))
    G2.putalpha(Hm); cv.alpha_composite(G2.filter(ImageFilter.GaussianBlur(2 * S)))
    glow(cv, SX, HY, .30, col=(255, 190, 120), a=120)
    LAN = next((os.path.join(el, f) for f in ('v_lantern_GLAVNOE.png', 'v_lantern.png') if os.path.exists(os.path.join(el, f))))
    LX, LY = .30, .80; G = A.layer(); dg = ImageDraw.Draw(G)
    for (rr, a) in ((.16, 80), (.10, 140), (.05, 220)): dg.ellipse([(LX - rr) * BW, (LY - .12 - rr) * BH, (LX + rr) * BW, (LY - .12 + rr) * BH], fill=(255, 220, 140, a))
    obj.alpha_composite(G.filter(ImageFilter.GaussianBlur(14 * S))); paste_h(obj, LAN, .26, LX, LY, rot=6, bri=1.12, sat=1.2)
    items = [dict(name='Топа', im=spr('Топа', 'left_point_0_9'), cx=.80, bottom=1.05, h=.92, dx=.03, dy=.03, minh=.9, rot=-3, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.12, bottom=.92, h=.54, dx=.04, dy=.04, minh=.85, rot=2)]
    order = ['OBJ', 'Филя', 'Топа']; SPX = (SX, SY - .2); rim = (255, 196, 150); rk = .6; snow = True
elif N in ('56', '56b'):   # «один крупно»: яркий зимний день, огромный золотой колокольчик качается и звенит (дуги звука), Рон крупно справа смеётся, Филя слева маленький (упал с колокольчиком)
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 56', ['ПОЧЕМУ КОЛОКОЛЬЧИК', 'ЗВЕНИТ?!'], float(os.environ.get('V6_MW', .62)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.34, 1.28), sky=False, sun=None, blur=2.6)
    sky(cv, [(24, 80, 206), (50, 124, 236), (110, 176, 252), (190, 222, 255)], h0=.56, a0=245)
    glow(cv, .62, .06, .22, col=(255, 240, 200), a=150)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — голубой, не белое на белом
    for y in range(int(BH * .52), BH, 3): t = (y - BH * .52) / (BH * .48); d.rectangle([0, y, BW, y + 3], fill=(100, 146, 230, int(90 * t)))
    cv.alpha_composite(L)
    BX, BY, BHt = float(os.environ.get('V6_BX', .45)), .66, .46   # колокольчик: центр, низ, высота
    glow(cv, BX, BY - .22, .30, col=(255, 226, 140), a=170); glow(cv, BX, BY - .22, .15, col=(255, 248, 215), a=190)
    BELL = next((os.path.join(el, f) for f in ('v_bell_GLAVNOE.png', 'v_bell.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer(); risunki.arcs(obj, BX, BY - .22, .13)
    paste_h(obj, BELL, BHt, BX, BY, rot=14, bri=1.08, sat=1.30)
    items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=.82, bottom=1.05, h=.92, dx=.03, dy=.03, minh=.88, rot=-3, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.12, bottom=.92, h=.50, dx=.04, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Филя', 'Рон']; SPX = (BX, BY - .30); rim = (255, 214, 170); rk = .55; snow = True
elif N in ('57', '57b'):   # «у вещи» (Рождество): синий-розовый зимний вечер, огромная ёлка слева в разноцветных огоньках и со звездой, Барсик крупно справа смеётся, Филя рядом радуется, снег
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 57', ['ПОЧЕМУ ЁЛКУ УКРАШАЮТ', 'ОГОНЬКАМИ?!'], float(os.environ.get('V6_MW', .64)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.36, 1.25), sky=False, sun=None, blur=2.6)
    sky(cv, [(14, 22, 92), (44, 46, 150), (120, 70, 170), (236, 110, 130), (255, 176, 120)], h0=.60, a0=255, stars=90, seed=57)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег — сиренево-голубой от вечернего неба, не белое на белом
    for y in range(int(BH * .54), BH, 3): t = (y - BH * .54) / (BH * .46); d.rectangle([0, y, BW, y + 3], fill=(120, 120, 220, int(80 * t)))
    cv.alpha_composite(L)
    TX, TB, TH = float(os.environ.get('V6_TX', .27)), .97, .89   # ёлка: центр, низ, высота
    glow(cv, TX, TB - .45, .42, col=(255, 200, 120), a=150)
    obj = A.layer(); paste_h(obj, os.path.join(HERE, 'vesch', 'v_tree_fir.png'), TH, TX, TB, bri=1.06, sat=1.25)
    oa = np.asarray(obj.split()[3]) > 150; ys, xs = np.nonzero(oa); top = ys.min()
    rnd = random.Random(57); G = A.layer(); dg = ImageDraw.Draw(G); B = A.layer(); db = ImageDraw.Draw(B)
    COLS = [(255, 60, 70), (255, 210, 60), (70, 150, 255), (90, 230, 120), (255, 120, 220), (255, 160, 50)]
    for row in range(9):   # гирлянда: огоньки по ярусам, по дуге, внутри силуэта ёлки
        yy = top + (row + 1.3) / 10.5 * (oa.shape[0] * TB - top) * .92
        y = int(yy); cols = np.nonzero(oa[min(y, oa.shape[0] - 1)])[0]
        if len(cols) < 8: continue
        x0, x1 = cols.min() + (cols.max() - cols.min()) * .10, cols.max() - (cols.max() - cols.min()) * .10
        n = max(2, int((x1 - x0) / (BW * .045)))
        for i in range(n):
            u = (i + .5) / n; x = x0 + (x1 - x0) * u; y2 = y + (1 - (2 * u - 1) ** 2) * BH * .018
            if not oa[min(int(y2), oa.shape[0] - 1), min(int(x), oa.shape[1] - 1)]: continue
            c = COLS[(row * 3 + i) % len(COLS)]; r = BH * rnd.uniform(.013, .017)
            dg.ellipse([x - r * 3.2, y2 - r * 3.2, x + r * 3.2, y2 + r * 3.2], fill=c + (130,))
            db.ellipse([x - r, y2 - r, x + r, y2 + r], fill=c + (255,)); db.ellipse([x - r * .45, y2 - r * .55, x + r * .15, y2 - r * .05], fill=(255, 255, 255, 230))
    obj.alpha_composite(G.filter(ImageFilter.GaussianBlur(9 * S))); obj.alpha_composite(B)
    sx_, sy_, sr = float(xs[ys < top + 30].mean()), top - BH * .025, BH * .06   # звезда на макушке
    glow(obj, sx_ / BW, sy_ / BH, .12, col=(255, 230, 120), a=220)
    S5 = A.layer(); d5 = ImageDraw.Draw(S5)
    pts = [(sx_ + (sr if k % 2 == 0 else sr * .45) * math.sin(math.pi * k / 5), sy_ - (sr if k % 2 == 0 else sr * .45) * math.cos(math.pi * k / 5)) for k in range(10)]
    d5.polygon([(x, y + 3 * S) for x, y in pts], fill=(200, 120, 20, 255)); d5.polygon(pts, fill=(255, 214, 60, 255))
    obj.alpha_composite(S5)
    items = [dict(name='Барсик', im=barsik(), cx=.80, bottom=1.05, h=.90, dx=.04, dy=.03, minh=.86, rot=-2, ff=.5),
             dict(name='Филя', im=spr('Филя', 'left_cheer_0_9'), cx=.57, bottom=.92, h=.48, dx=.04, dy=.04, minh=.85, rot=-2)]
    order = ['OBJ', 'Филя', 'Барсик']; SPX = (TX, .12); rim = (255, 200, 150); rk = .6; snow = True
elif N in ('58',):   # «движение»: яркий зимний день, огромная снежинка плывёт вниз «качелями» (пунктир-след волной), рядом снежок падает камнем (полосы скорости), Топа крупно справа смеётся, Филя слева со снежинкой в лапе
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 58', ['ПОЧЕМУ СНЕЖИНКИ', 'ПАДАЮТ МЕДЛЕННО?!'], float(os.environ.get('V6_MW', .62)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.34, 1.28), sky=False, sun=None, blur=2.6)
    sky(cv, [(20, 70, 196), (44, 112, 230), (96, 164, 248), (176, 214, 255)], h0=.58, a0=250)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — голубой, не белое на белом
    for y in range(int(BH * .52), BH, 3): t = (y - BH * .52) / (BH * .48); d.rectangle([0, y, BW, y + 3], fill=(96, 140, 228, int(95 * t)))
    cv.alpha_composite(L)
    FX, FY, FR = float(os.environ.get('V6_FX', .40)), float(os.environ.get('V6_FY', .40)), float(os.environ.get('V6_FR', .17))   # снежинка: центр, радиус (доля высоты)
    glow(cv, FX, FY, .30, col=(170, 214, 255), a=130); glow(cv, FX, FY, .13, col=(235, 246, 255), a=120)
    obj = A.layer(); d = ImageDraw.Draw(obj)
    # след снежинки: волна из точек сверху-слева (плывёт, качается), точки мельче к началу
    for i in range(16):
        t = i / 15; x = FX - .30 + .27 * t + .035 * math.sin(t * 3 * math.pi); y = FY - .36 + .27 * t
        r = S * (2.2 + 4.4 * t); d.ellipse([x * BW - r, y * BH - r, x * BW + r, y * BH + r], fill=(255, 255, 255, int(120 + 120 * t)))
    def flake(layer, cx, cy, R, rot=8):
        cx, cy, R = cx * BW, cy * BH, R * BH
        def seg(d_, w, col):
            for k in range(6):
                a = math.radians(rot + 60 * k); ux, uy = math.sin(a), -math.cos(a)
                d_.line([(cx, cy), (cx + ux * R, cy + uy * R)], fill=col, width=int(w))
                for (p, l) in ((.42, .34), (.68, .26), (.86, .14)):   # веточки
                    bx, by = cx + ux * R * p, cy + uy * R * p
                    for sgn in (-1, 1):
                        b = a + sgn * math.radians(55); d_.line([(bx, by), (bx + math.sin(b) * R * l, by - math.cos(b) * R * l)], fill=col, width=int(w * .8))
                r2 = w * .9; ex, ey = cx + ux * R, cy + uy * R; d_.ellipse([ex - r2, ey - r2, ex + r2, ey + r2], fill=col)
            rc = R * .16; d_.regular_polygon((cx, cy, rc), 6, rotation=rot, fill=col)
        Ls = A.layer(); seg(ImageDraw.Draw(Ls), R * .16, (20, 60, 150, 150)); layer.alpha_composite(Ls.transform(Ls.size, Image.AFFINE, (1, 0, -10 * S, 0, 1, -16 * S)).filter(ImageFilter.GaussianBlur(10 * S)))
        Lb = A.layer(); seg(ImageDraw.Draw(Lb), R * .15, (40, 110, 220, 255)); layer.alpha_composite(Lb)
        Lw = A.layer(); seg(ImageDraw.Draw(Lw), R * .095, (255, 255, 255, 255)); layer.alpha_composite(Lw)
        Lh = A.layer(); seg(ImageDraw.Draw(Lh), R * .035, (200, 232, 255, 255)); layer.alpha_composite(Lh)
    flake(obj, FX, FY, FR)
    for (x, y, r, ro) in ((.62, .16, .045, 20), (.18, .20, .035, 40)): flake(obj, x, y, r, ro)   # маленькие снежинки вокруг
    BX, BB, BHh = float(os.environ.get('V6_BX', .64)), .64, .13   # снежок: падает камнем (вертикальные полосы скорости над ним)
    d = ImageDraw.Draw(obj)
    for i, (dx, l) in enumerate(((-.035, .13), (0, .19), (.035, .13))):
        x = BX + dx; y1 = BB - BHh - .01; d.rounded_rectangle([BW * x - 6 * S, BH * (y1 - l), BW * x + 6 * S, BH * y1], 6 * S, fill=(255, 255, 255, 220))
    paste_h(obj, os.path.join(el, 'v_snowball.png'), BHh, BX, BB, bri=1.02, sat=1.0)
    items = [dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.84, bottom=1.05, h=.90, dx=.03, dy=.03, minh=.88, rot=-3, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_flake_0_9'), cx=.13, bottom=.80, h=.46, dx=.04, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Филя', 'Топа']; SPX = (FX, FY); rim = (255, 220, 170); rk = .5; snow = True
elif N in ('59', '59b'):   # «один крупно»: яркий зимний день, сверху край снежной крыши, с него огромные сосульки острием вниз, на кончиках капельки; Филя крупно справа смеётся, Рон слева маленький показывает вверх
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 59', ['ПОЧЕМУ СОСУЛЬКИ', 'РАСТУТ ВНИЗ?!'], float(os.environ.get('V6_MW', .56)), 96, 'center'
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.40, 1.25), sky=False, sun=None, blur=2.6)
    sky(cv, [(22, 76, 200), (46, 120, 234), (104, 172, 250), (186, 220, 255)], h0=.60, a0=250)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — голубой, не белое на белом
    for y in range(int(BH * .52), BH, 3): t = (y - BH * .52) / (BH * .48); d.rectangle([0, y, BW, y + 3], fill=(96, 140, 228, int(95 * t)))
    cv.alpha_composite(L)
    obj = A.layer(); d = ImageDraw.Draw(obj)
    E0, E1 = .205, .245   # нижний край крыши слева и справа (доля высоты)
    eave = lambda x: E0 + (E1 - E0) * x
    sh = A.layer(); ImageDraw.Draw(sh).polygon([(0, BH * (eave(0) - .02)), (BW, BH * (eave(1) - .02)), (BW, BH * (eave(1) + .03)), (0, BH * (eave(0) + .03))], fill=(20, 40, 90, 120)); obj.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
    d.polygon([(0, BH * (eave(0) - .11)), (BW, BH * (eave(1) - .11)), (BW, BH * eave(1)), (0, BH * eave(0))], fill=(150, 70, 50, 255))   # доска карниза
    d.polygon([(0, BH * (eave(0) - .17)), (BW, BH * (eave(1) - .17)), (BW, BH * (eave(1) - .07)), (0, BH * (eave(0) - .07))], fill=(250, 252, 255, 255))   # снег на крыше
    for i in range(14):   # снежный край волнами
        x = (i + .5) / 14; y = eave(x) - .07; r = BH * .028; d.ellipse([BW * x - r * 1.6, BH * y - r, BW * x + r * 1.6, BH * y + r], fill=(250, 252, 255, 255))
    rnd = random.Random(59)
    def icicle(x, ln, w):
        y0 = eave(x) - .005; X, Y0, Ln, Wd = BW * x, BH * y0, BH * ln, BW * w
        pts = [(X - Wd, Y0), (X + Wd, Y0)]; n = 6
        for k in range(1, n + 1):   # правый край вниз с наплывами
            t = k / n; pts.append((X + Wd * (1 - t) ** .9 * (1 + .12 * math.sin(t * 13 + x * 9)), Y0 + Ln * t))
        for k in range(n, 0, -1):
            t = k / n; pts.append((X - Wd * (1 - t) ** .9 * (1 + .12 * math.sin(t * 11 + x * 7)), Y0 + Ln * t))
        out_ = A.layer(); ImageDraw.Draw(out_).polygon(pts, fill=(30, 90, 190, 255)); obj.alpha_composite(out_.filter(ImageFilter.MaxFilter(7)))
        m = Image.new('L', (BW, BH), 0); ImageDraw.Draw(m).polygon(pts, fill=255)
        g2 = Image.new('RGBA', (BW, BH)); gd = ImageDraw.Draw(g2)
        for k in range(30): t = k / 29; c = (int(120 + 120 * t), int(196 + 52 * t), 255, 255); gd.rectangle([X - Wd * (1 - .9 * t) - 2, 0, X + Wd * (1 - .9 * t) + 2, BH], fill=c) if False else None
        gd.rectangle([0, 0, BW, BH], fill=(150, 214, 255, 255)); gd.rectangle([X - Wd * .15, 0, X + Wd * .9, BH], fill=(110, 186, 246, 255))
        g2.putalpha(m); obj.alpha_composite(g2)
        hl = A.layer(); ImageDraw.Draw(hl).line([(X - Wd * .5, Y0 + Ln * .06), (X - Wd * .12, Y0 + Ln * .72)], fill=(255, 255, 255, 235), width=int(max(3, Wd * .22)))
        obj.alpha_composite(hl.filter(ImageFilter.GaussianBlur(1.2 * S)))
        dy = Y0 + Ln + BH * .022; r = BH * .018   # капелька на кончике
        dr = A.layer(); dd = ImageDraw.Draw(dr); dd.polygon([(X, dy - r * 2.0), (X - r * .9, dy - r * .1), (X + r * .9, dy - r * .1)], fill=(60, 150, 240, 255)); dd.ellipse([X - r, dy - r, X + r, dy + r], fill=(60, 150, 240, 255)); dd.ellipse([X - r * .45, dy - r * .6, X - r * .05, dy - r * .2], fill=(255, 255, 255, 240))
        obj.alpha_composite(dr)
    for (x, ln, w) in ((.35, .22, .026), (.43, .31, .032), (.515, .37, .038), (.60, .28, .030), (.68, .33, .034), (.76, .19, .024), (.27, .14, .020), (.19, .09, .016)): icicle(x, ln, w)
    glow(cv, .52, .40, .16, col=(200, 236, 255), a=120)
    items = [dict(name='Филя', im=spr('Филя', 'left_cheer_0_9'), cx=.86, bottom=1.08, h=1.0, dx=.03, dy=.03, minh=.9, rot=-3, ff=.5),
             dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.12, bottom=.95, h=.50, dx=.04, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Рон', 'Филя']; SPX = (.52, .74); rim = (255, 220, 170); rk = .5; snow = True
elif N in ('60', '60b'):   # «двое»: розово-золотой зимний вечер, воробей Чирик крупно слева — круглый пушистый шарик в тёплом сиянии, вокруг голубые пузырьки воздуха; Филя крупно справа смеётся; между ними пёрышко в сиянии
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 60', os.environ.get('V6_LINES', 'ВОРОБЕЙ-ШАРИК?!').split('|'), float(os.environ.get('V6_MW', .62)), 120, 'center'   # 12.12: Михаил — «у нас все мультики почему да почему» → впереди картинка-удивление
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.40, 1.25), sky=False, sun=None, blur=2.6)
    sky(cv, [(96, 54, 168), (206, 92, 150), (252, 150, 110), (255, 206, 150)], h0=.62, a0=250)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — тёплый сиреневый, не белое на белом
    for y in range(int(BH * .52), BH, 3): t = (y - BH * .52) / (BH * .48); d.rectangle([0, y, BW, y + 3], fill=(170, 110, 190, int(90 * t)))
    cv.alpha_composite(L)
    CX = float(os.environ.get('V6_CX', .27))
    glow(cv, CX, .44, .34, col=(255, 200, 130), a=200); glow(cv, CX, .44, .17, col=(255, 236, 200), a=150)
    FX, FY = float(os.environ.get('V6_FX', .55)), float(os.environ.get('V6_FY', .44))
    glow(cv, FX, FY, .20, col=(200, 236, 255), a=150)
    obj = A.layer(); paste_h(obj, os.path.join(el, 'v_feather_GLAVNOE.png'), .40, FX, FY + .20, rot=-28, bri=1.05, sat=1.15)
    BY = float(os.environ.get('V6_BY', .74)); d = ImageDraw.Draw(obj)   # снежная ветка, на ней сидит Чирик
    d.line([(-10, BH * (BY + .02)), (BW * .56, BH * (BY - .03))], fill=(92, 56, 30, 255), width=int(BH * .045)); d.line([(BW * .42, BH * (BY - .015)), (BW * .52, BH * (BY - .10))], fill=(92, 56, 30, 255), width=int(BH * .022))
    for i in range(12): x = (i + .3) / 12 * .56; y = BY + .02 - .05 * x / .56 - .028; r_ = BH * .022; d.ellipse([BW * x - r_ * 1.8, BH * y - r_, BW * x + r_ * 1.8, BH * y + r_], fill=(252, 250, 255, 255))
    def chirik():
        im = yarko.defringe(yarko.pop(sprite(os.path.join(el, 'g6_Чирик_smeh.png'), tk=0), bri=1.06, sat=1.18, con=1.08))
        return im
    items = [dict(name='Чирик', im=chirik(), cx=CX, bottom=BY - .02, h=float(os.environ.get('V6_CH', .60)), dx=.03, dy=.01, minh=.92, rot=2, ff=.5),
             dict(name='Филя', im=spr('Филя', 'left_cheer_0_9'), cx=.84, bottom=1.08, h=.92, dx=.03, dy=.03, minh=.88, rot=-3, ff=.5)]
    order = ['OBJ', 'Чирик', 'Филя']; SPX = (FX, FY); rim = (255, 214, 160); rk = .5; snow = True
elif N in ('61', '61b'):   # «у вещи»: морозный день у домика, огромная красная железная лопатка в сиянии блестит, как леденец; Рон крупно тянется к ней лапой (язык не трогает!), Барсик смеётся рядом
    # 61 — синее морозное небо с золотом у горизонта, лопатка справа, Рон в центре тянется вправо, Барсик слева, Топа маленький справа; 61b — запасная: сиренево-золотой закат, лопатка слева, домик, Рон справа, Барсик и Пик
    # на языках: oblozhka_lang.py v6.py … <язык> 61 el/61b … — свиток тот же широкий; V6_MW меньше .84 сужает свиток (мельче буквы, у Барсика виден край вырезки) — хинди тоже без него
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 61', os.environ.get('V6_LINES', 'ЯЗЫК ПРИЛИП К ЛОПАТКЕ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'   # одна строка-удивление, как у 60 (V6_BASE=92 — если на языке в две строки)
    _b0 = A.C.banner   # свиток во всю ширину: надпись до 84 % кадра, по центру (у compose «center» — не шире 74 %, длинная строка мельчает); на языках — тот же свиток
    def _wide(img, lines, where, maxw=.52, base=None):
        if where != 'wide': return _b0(img, lines, where, maxw, base)
        L = Image.new('RGBA', img.size, (0, 0, 0, 0)); _b0(L, lines, 'left', maxw, base)
        bb = L.getbbox(); dx = (img.width - (bb[2] - bb[0])) // 2 - bb[0]
        img.alpha_composite(L.crop(bb), (bb[0] + dx, bb[1]))
    A.C.banner = _wide
    ALT = N == '61b'
    cv = yarko.bright_scene(el, 'winter_evening' if ALT else 'winter_day', zoom=(0.42, 0.36, 1.25) if ALT else (0.40, 0.36, 1.25), sky=False, sun=None, blur=2.6)
    if ALT:
        sky(cv, [(26, 40, 140), (70, 60, 176), (176, 86, 164), (255, 140, 84), (255, 200, 120)], h0=.62, a0=255, stars=60, seed=61)   # закат: синее → сиреневое → оранжево-золотое (у 60 — розовое)
        snowc = (120, 100, 210)
    else:
        sky(cv, [(24, 96, 222), (44, 140, 244), (96, 186, 255), (170, 222, 255), (255, 226, 160)], h0=.62, a0=255)   # яркое синее морозное небо, у горизонта золото
        sun(cv, .14, .10, .045); glow(cv, .14, .10, .20, col=(255, 236, 180), a=160)
        snowc = (96, 140, 228)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег внизу — цветной, не белое на белом
    for y in range(int(BH * .46), BH, 3): t = (y - BH * .46) / (BH * .54); d.rectangle([0, y, BW, y + 3], fill=snowc + (int(95 + 75 * t),))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    # лопатка: из движка (красная, деревянный черенок), блестит — блики-полосы на ковше, как на леденце; ковш вверху, черенок уходит вниз за край
    SHV = next((os.path.join(el, f) for f in ('v_shovel_GLAVNOE.png', 'v_shovel.png') if os.path.exists(os.path.join(el, f))))
    sv = yarko.pop(Image.open(SHV).convert('RGBA'), bri=1.08, sat=1.20, con=1.06); sv = sv.crop(sv.getbbox())
    a = np.asarray(sv).astype(int); red = (a[..., 3] > 200) & (a[..., 0] > 150) & (a[..., 1] < 110); red[:int(sv.height * .55)] = False   # ковш — красное в нижней половине
    ys, xs = np.nonzero(red); ky0, ky1, kx0, kx1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max()); kw, kh = kx1 - kx0, ky1 - ky0
    G = Image.new('RGBA', sv.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(G)
    for (u0, w, al) in ((.16, .20, 235), (.50, .08, 200), (.66, .05, 160)):   # косые блики через ковш
        x0 = kx0 + kw * u0; dg.polygon([(x0, ky0), (x0 + kw * w, ky0), (x0 + kw * w - kw * .42, ky1), (x0 - kw * .42, ky1)], fill=(255, 250, 252, al))
    G = G.filter(ImageFilter.GaussianBlur(max(1, kw * .03))); G.putalpha(ImageChops.multiply(G.split()[3], Image.fromarray((red * 255).astype(np.uint8))))
    sv.alpha_composite(G)
    SL = float(os.environ.get('V6_SL', 1.36)); ROT = 200 if not ALT else 160   # длина лопатки (доля высоты кадра) и поворот: ковш вверх, наклон к Рону
    BXc, BYc = (.735, .31) if not ALT else (.335, .35)   # где центр ковша на кадре
    k = BH * SL / sv.height; sv = sv.resize((max(1, int(sv.width * k)), int(sv.height * k)), Image.LANCZOS)
    pcx, pcy = (kx0 + kx1) / 2 * k - sv.width / 2, (ky0 + ky1) / 2 * k - sv.height / 2   # центр ковша от центра картинки
    sv = sv.rotate(ROT, expand=True, resample=Image.BICUBIC); th = math.radians(ROT)
    qx, qy = pcx * math.cos(th) + pcy * math.sin(th), -pcx * math.sin(th) + pcy * math.cos(th)   # поворот против часовой (как у PIL)
    Rl = A.layer(); dr = ImageDraw.Draw(Rl); rx_, ry_ = BW * BXc, BH * BYc   # сияние: лучи от ковша, к краю гаснут
    for i in range(18):
        t0 = 2 * math.pi * i / 18 + .12; t1 = t0 + math.pi / 18 * .6
        dr.polygon([(rx_, ry_), (rx_ + math.cos(t0) * BW, ry_ + math.sin(t0) * BW), (rx_ + math.cos(t1) * BW, ry_ + math.sin(t1) * BW)], fill=(255, 236, 170, 110))
    Mr = Image.new('L', (BW, BH), 0); ImageDraw.Draw(Mr).ellipse([rx_ - BH * .34, ry_ - BH * .34, rx_ + BH * .34, ry_ + BH * .34], fill=255); Mr = Mr.filter(ImageFilter.GaussianBlur(BH * .10))
    Rl = Rl.filter(ImageFilter.GaussianBlur(4 * S)); Rl.putalpha(ImageChops.multiply(Rl.split()[3], Mr)); cv.alpha_composite(Rl)
    glow(cv, BXc, BYc, .24, col=(255, 214, 120) if not ALT else (255, 220, 150), a=215, soft=40); glow(cv, BXc, BYc, .12, col=(255, 248, 220), a=225, soft=30)   # золотое сияние — на синем небе ярче всего
    obj = A.layer(); obj.alpha_composite(sv, (int(BW * BXc - sv.width / 2 - qx), int(BH * BYc - sv.height / 2 - qy)))
    if ALT:
        items = [dict(name='Рон', im=spr('Рон', 'left_point_0_9'), cx=.66, bottom=1.10, h=1.0, dx=.04, dy=.03, minh=.88, rot=-3, ff=.5),
                 dict(name='Барсик', im=barsik(), cx=.91, bottom=.88, h=.58, dx=.04, dy=.03, minh=.84, rot=-2, ff=.55),
                 dict(name='Пик', im=spr('Пик', 'right_cheer_0_9'), cx=.10, bottom=.80, h=.30, dx=.04, dy=.04, minh=.85, rot=3)]
        order = ['OBJ', 'Пик', 'Барсик', 'Рон']; rim = (255, 200, 170); rk = .6
    else:
        items = [dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.43, bottom=1.10, h=1.0, dx=.04, dy=.03, minh=.88, rot=3, ff=.5),
                 dict(name='Барсик', im=barsik(flip=True), cx=.12, bottom=.86, h=.60, dx=.04, dy=.04, minh=.84, rot=2, ff=.55),
                 dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=.92, bottom=.82, h=.34, dx=.03, dy=.04, minh=.85, rot=-3)]   # третий — маленький справа под лопаткой, радуется (иначе там пустой снег)
        order = ['OBJ', 'Топа', 'Барсик', 'Рон']; rim = (255, 220, 170); rk = .5
    SPX = (BXc, BYc); snow = True
elif N in ('62', '62b'):   # «один крупно»: тёплая комната днём, большое окно — стекло в белой дымке, на нём пальцем нарисовано солнышко с улыбкой, от лучиков стекают капли; Филя крупно слева смеётся и показывает на солнышко, Топа маленький слева внизу, чашка чая с паром на подоконнике
    # 62 — день: окно справа, солнышко в правом нижнем стёклышке, за окном синее небо и золотое солнце; 62b — запасная: тёплый вечер, закат за окном, окно слева, рядом с солнышком портрет Рона пальцем, Филя справа, Рон слева внизу
    # окно и рамы — из фона серии (f3_room_day / f4_room_evening), поверх в PIL только дымка, рисунок пальцем, капли и пар над чашкой (как блики и сияние у других серий)
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 62" "THE WINDOW FOGGED UP?!" en 62 el/62 out/v6_62/cover_en.jpg — свиток тот же широкий, V6_MW не нужен; ar — AR_FONT=DejaVuSans-Bold.ttf
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 62', os.environ.get('V6_LINES', 'ОКНО ЗАПОТЕЛО?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '62b'; snow = False
    KEY = 'room_evening' if ALT else 'room_day'
    Z = tuple(float(v) for v in os.environ.get('V6_Z', '0.5245,0.357,2.9' if ALT else '0.418,0.357,2.9').split(','))
    cv = yarko.bright_scene(el, KEY, zoom=Z, sky=False, sun=None, blur=1.0)
    SRC = Image.open(os.path.join(el, bgf(el, KEY))).convert('RGB'); sa = np.asarray(SRC).astype(int)
    _w, _h = SRC.width / Z[2], SRC.height / Z[2]
    _x0 = min(max(0, Z[0] * SRC.width - _w / 2), SRC.width - _w); _y0 = min(max(0, Z[1] * SRC.height - _h / 2), SRC.height - _h)
    s2f = lambda sx, sy: ((sx - int(_x0)) / int(_w), (sy - int(_y0)) / int(_h))   # точка фона 1920×1080 → доля кадра
    def to_frame(m):   # маска на фоне → маска кадра (та же вырезка, что у afisha.background)
        im = Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8)).crop((int(_x0), int(_y0), int(_x0 + _w), int(_y0 + _h)))
        return im.resize((BW, BH), Image.LANCZOS)
    # стекло окна на фоне: 822–1082 × 261–476, рамы-перекладины x 952–960, y 323–328; цветы на подоконнике стоят перед стеклом
    gm = np.zeros(sa.shape[:2], float); gm[261:476, 822:1083] = 1; gm[:, 951:962] = 0; gm[322:330, :] = 0
    r_, g_, b_ = sa[..., 0], sa[..., 1], sa[..., 2]
    plant = ndimage.binary_dilation(ndimage.binary_opening((g_ > r_ + 10) & (g_ > b_ + 4) & (g_ < 200)), iterations=3)
    gm[plant] = 0
    sky_s = np.clip((b_ - r_ - 8) / 30, 0, 1) if not ALT else np.clip((r_ - b_ - 40) / 40, 0, 1)   # где за стеклом небо (а не снежные холмы)
    GM = to_frame(gm).filter(ImageFilter.GaussianBlur(1.2 * S)); SKY_M = ImageChops.multiply(GM, to_frame(sky_s).filter(ImageFilter.GaussianBlur(2 * S)))
    (gx0, gy0), (gx1, gy1) = s2f(822, 261), s2f(1083, 476)
    # солнышко над цветами, лучи заходят за рамы
    (px0, py0), (px1, py1) = s2f(962, 330), s2f(1083, 425)   # солнышко — в правом нижнем стёклышке; у 62b в левом — портрет Рона («А я нарисую себя! Ушки, нос и кепку!»)
    SX = float(os.environ.get('V6_SX', (px0 + px1) / 2)); SY = float(os.environ.get('V6_SY', py0 + .05)); SR = float(os.environ.get('V6_SR', .112))   # над цветами: капли видно; верх кружка заходит за перекладину
    # 1) за окном — цветное зимнее небо (у 62 синее с золотым солнцем, у 62b — розово-сиреневый закат), солнце — за нарисованным солнышком
    cols = [(70, 50, 170), (190, 80, 170), (255, 110, 130), (255, 170, 110)] if ALT else [(20, 80, 214), (40, 128, 244), (96, 178, 255), (255, 206, 140)]
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * gy0) - 4, int(BH * gy1) + 4, 2): d.rectangle([0, y, BW, y + 2], fill=grad(cols, min(1, max(0, (y / BH - gy0) / (gy1 - gy0)))) + (255,))
    L.putalpha(SKY_M); cv.alpha_composite(L)
    L = A.layer(); d = ImageDraw.Draw(L); x, y = BW * SX, BH * SY
    for i in range(24):   # золотое солнце за стеклом: насыщенное, до концов лучиков — сквозь рисунок пальцем видно золото
        q = 1 - i / 24; rr = BH * SR * 2.35 * q; c = grad([(255, 120, 40), (255, 160, 40), (255, 200, 60), (255, 226, 120)], 1 - q)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=c + (255 if i else 200,))
    L = L.filter(ImageFilter.GaussianBlur(5 * S)); L.putalpha(ImageChops.multiply(L.split()[3], GM)); cv.alpha_composite(L)
    # 2) рисунок пальцем: кружок, лучики, глазки, улыбка + капли, стекающие вниз (по ним стекло прозрачное)
    SM = Image.new('L', (BW, BH), 0); d = ImageDraw.Draw(SM); x, y, R = BW * SX, BH * SY, BH * SR; wd = int(BH * float(os.environ.get('V6_SW', .026)))
    d.ellipse([x - R, y - R, x + R, y + R], outline=255, width=wd)
    for i in range(10):
        t = 2 * math.pi * i / 10 + .16; r0, r1 = R + BH * .045, R + BH * (.115 if i % 2 else .095)
        d.line([(x + math.cos(t) * r0, y + math.sin(t) * r0), (x + math.cos(t) * r1, y + math.sin(t) * r1)], fill=255, width=wd)
        for (rr_, xx, yy) in ((wd / 2, x + math.cos(t) * r0, y + math.sin(t) * r0), (wd / 2, x + math.cos(t) * r1, y + math.sin(t) * r1)): d.ellipse([xx - rr_, yy - rr_, xx + rr_, yy + rr_], fill=255)
    for ex in (-.36, .36):   # глазки — точки пальцем
        er = wd * .78; d.ellipse([x + ex * R - er, y - .30 * R - er * 1.25, x + ex * R + er, y - .30 * R + er * 1.25], fill=255)
    d.arc([x - .58 * R, y - .42 * R, x + .58 * R, y + .62 * R], 20, 160, fill=255, width=wd)
    for t_ in (20, 160):
        a_ = math.radians(t_); ex_, ey_ = x + .58 * R * math.cos(a_), y + .10 * R + .52 * R * math.sin(a_); d.ellipse([ex_ - wd / 2, ey_ - wd / 2, ex_ + wd / 2, ey_ + wd / 2], fill=255)
    if ALT:   # портрет Рона пальцем: голова, длинные висячие ушки, кепка с козырьком, глазки, нос, улыбка — линии тоньше, чем у солнышка (главное — солнышко)
        (qx0, qy0), (qx1, qy1) = s2f(822, 330), s2f(951, 425); RX, RY, RR = (qx0 + qx1) / 2 * BW, (qy0 + .10) * BH, BH * .085; w2 = int(wd * .62)
        d.ellipse([RX - RR * .82, RY - RR * .80, RX + RR * .82, RY + RR * .85], outline=255, width=w2)
        for sx in (-1, 1): d.ellipse([RX + sx * RR * 1.02 - RR * .24, RY - RR * .62, RX + sx * RR * 1.02 + RR * .24, RY + RR * .62], outline=255, width=w2)
        d.arc([RX - RR * .74, RY - RR * 1.42, RX + RR * .74, RY - RR * .30], 185, 355, fill=255, width=w2); d.line([(RX - RR * .80, RY - RR * .82), (RX + RR * 1.40, RY - RR * .82)], fill=255, width=w2)
        for ex in (-.32, .32): er = w2 * .8; d.ellipse([RX + ex * RR - er, RY - .18 * RR - er, RX + ex * RR + er, RY - .18 * RR + er], fill=255)
        d.ellipse([RX - RR * .15, RY + RR * .06, RX + RR * .15, RY + RR * .28], fill=255)
        d.arc([RX - .42 * RR, RY + .02 * RR, RX + .42 * RR, RY + .62 * RR], 25, 155, fill=255, width=w2)
    rnd = random.Random(62); drops = []
    for (ang, rs, ln) in ((117.2, R + BH * .115, .07), (132, R, .095), (97, R, .028)):   # капли бегут вниз от низа кружка и концов нижних лучиков («солнышко плачет»)
        t = math.radians(ang); x1, y1 = x + math.cos(t) * rs, y + math.sin(t) * rs; pts = []
        for k in range(16): q = k / 15; pts.append((x1 + math.sin(q * 4 + ang) * BH * .003, y1 + q * BH * ln))
        d.line(pts, fill=255, width=max(4, int(wd * .36)), joint='curve'); drops.append((pts[-1][0], pts[-1][1] + BH * .012))
    for (dx_, dy_) in drops:   # капля-слёзка: снизу круглая, сверху острая
        rr_ = BH * .015; d.ellipse([dx_ - rr_, dy_ - rr_, dx_ + rr_, dy_ + rr_], fill=255); d.polygon([(dx_ - rr_ * .92, dy_ - rr_ * .35), (dx_ + rr_ * .92, dy_ - rr_ * .35), (dx_, dy_ - rr_ * 2.3)], fill=255)
    SM = SM.filter(ImageFilter.GaussianBlur(1.3 * S))
    # 3) дымка: белая, внизу гуще; у солнышка — тёплая (солнце светит сквозь); край штриха — плотнее (палец собрал капельки)
    tt = np.clip((np.arange(BH) / BH - gy0) / (gy1 - gy0), 0, 1)[:, None] * np.ones((1, BW))
    lowf = np.asarray(Image.effect_noise((BW // 32, BH // 32), 40).resize((BW, BH), Image.BICUBIC)).astype(float) / 255 - .5
    _, bar_y = s2f(0, 326); prof = np.clip((np.arange(BH) / BH - gy0) / (bar_y + .08 - gy0), 0, 1)[:, None] ** .7 * np.ones((1, BW))   # вверху стекло почти чистое (видно синее небо), ниже — густая белая дымка
    fa = np.clip(.30 + float(os.environ.get('V6_FOG', .64)) * prof + .04 * tt + .06 * lowf, 0, 1) * (np.asarray(GM) / 255.) * (1 - np.asarray(SM) / 255.)
    ring = np.asarray(ImageChops.subtract(SM.filter(ImageFilter.MaxFilter(int(5 * S) * 2 + 1)), SM).filter(ImageFilter.GaussianBlur(1.5 * S))) / 255.
    fa = np.clip(fa + .35 * ring * (np.asarray(GM) / 255.), 0, 1)
    yy, xx = np.mgrid[0:BH, 0:BW]; dd = np.sqrt(((xx - BW * SX) / BH) ** 2 + ((yy - BH * SY) / BH) ** 2); wk = np.clip(1 - dd / (SR * 2.6), 0, 1) ** 1.5
    fc = np.stack([248 + 7 * wk, 250 - 6 * wk, 253 - 20 * wk], -1)
    FOG = Image.fromarray(np.dstack([fc, fa * 255]).astype(np.uint8), 'RGBA'); cv.alpha_composite(FOG)
    L = A.layer(); d = ImageDraw.Draw(L)   # капельки на дымке (видно крупно, на мини — просто белое)
    gm_a = np.asarray(GM)
    for i in range(500):
        px_, py_ = rnd.uniform(gx0, gx1) * BW, rnd.uniform(gy0, gy1) * BH
        if gm_a[int(min(BH - 1, py_)), int(min(BW - 1, px_))] < 200 or np.asarray(SM)[int(min(BH - 1, py_)), int(min(BW - 1, px_))] > 40: continue
        rr_ = S * rnd.choice((1.0, 1.0, 1.3, 1.6, 2.6)); d.ellipse([px_ - rr_, py_ - rr_, px_ + rr_, py_ + rr_], fill=(255, 255, 255, rnd.randint(110, 190)))
        if rr_ > 2.5 * S: d.ellipse([px_ - rr_ * .6, py_ + rr_ * .2, px_ + rr_ * .6, py_ + rr_ * 1.0], fill=(150, 170, 200, 90))
    cv.alpha_composite(L)
    L = A.layer(); d = ImageDraw.Draw(L)   # капли на концах дорожек: прозрачные слёзки — голубоватые, тонкий тёмный край, блик
    for (dx_, dy_) in drops:
        rr_ = BH * .015
        if gm_a[int(min(BH - 1, dy_)), int(min(BW - 1, dx_))] < 128: continue
        tear = [(dx_ + rr_ * math.cos(math.radians(a_)), dy_ + rr_ * math.sin(math.radians(a_))) for a_ in range(-20, 201, 10)] + [(dx_, dy_ - rr_ * 2.3)]
        d.polygon(tear, fill=(190, 225, 255, 110), outline=(50, 110, 200, 210), width=int(2 * S))
        d.ellipse([dx_ - rr_ * .55, dy_ - rr_ * .45, dx_ - rr_ * .1, dy_ + rr_ * .05], fill=(255, 255, 255, 250))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(.5 * S)))
    glow(cv, SX, SY, SR * 1.9, col=(255, 226, 150), a=60, soft=30)   # свет солнышка — самое яркое пятно кадра
    # 4) чашка чая на подоконнике, над ней вьётся пар к стеклу (из сцены «окно возле чашки запотело»)
    obj = A.layer()
    CUPX = float(os.environ.get('V6_CUPX', s2f(942, 0)[0])); _, CUPB = s2f(0, 478)   # между цветами, у перекладины
    CUPH = float(os.environ.get('V6_CUPH', .13))
    paste_h(obj, os.path.join(el, 'v_cup.png'), CUPH, CUPX, CUPB, bri=1.06, sat=1.15)
    St = A.layer(); d = ImageDraw.Draw(St)
    for (ox, ph, ln) in ((-.012, 0, .20), (.010, 1.7, .24), (.0, 3.4, .16)):
        pts = [(BW * (CUPX + ox + .012 * math.sin(q * 7 + ph) * (q + .3)), BH * (CUPB - CUPH * .92 - q * ln)) for q in [k / 30 for k in range(31)]]
        for k in range(30): d.line([pts[k], pts[k + 1]], fill=(255, 255, 255, int(200 * (1 - k / 30) ** .8)), width=int(BH * .016 * (1 - k / 45)))
    St = St.filter(ImageFilter.GaussianBlur(2.5 * S)); obj.alpha_composite(St)
    if ALT:
        items = [dict(name='Филя', im=spr('Филя', 'left_point_0_9'), cx=float(os.environ.get('V6_FX', .81)), bottom=float(os.environ.get('V6_FB', 1.21)), h=float(os.environ.get('V6_FH', 1.02)), dx=.04, dy=.02, minh=.96, rot=2, ff=.5),   # справа плашка «СЕРИЯ» сверху и свиток снизу: крупнее не помещается
                 dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.09, bottom=.97, h=.48, dx=.03, dy=.03, minh=.85, rot=3)]   # Рон маленький слева, показывает на свой портрет
        order = ['OBJ', 'Рон', 'Филя']; rim = (255, 206, 150); rk = .55
    else:
        items = [dict(name='Филя', im=spr('Филя', 'right_point_0_9'), cx=float(os.environ.get('V6_FX', .40)), bottom=float(os.environ.get('V6_FB', 1.25)), h=float(os.environ.get('V6_FH', 1.14)), dx=.04, dy=.03, minh=.92, rot=-2, ff=.5),
                 dict(name='Топа', im=spr('Топа', 'left_cheer_0_9', flip=True), cx=.11, bottom=.95, h=.46, dx=.03, dy=.03, minh=.85, rot=3)]   # Топа маленький слева внизу, под логотипом, смотрит на окно
        order = ['OBJ', 'Топа', 'Филя']; rim = (255, 226, 170); rk = .5
    om_extra = np.asarray(Image.fromarray((np.asarray(SM) > 30).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(9)).resize((GW, GH))) > 0   # рисунок не закрывать
    SPX = (SX, SY)
elif N in ('63', '63b'):   # «находка»: солнечная кухня, большое синее ведро в тёплом сиянии, из него во все стороны дуги звука — ведро «отвечает» (эхо); Топа крупно справа удивлённо вскинул лапы (у спрайта «left_point» Топы дырка в лапе — не брать), Рон маленький слева радуется
    # 63 — ведро слева-в-центре, дуги звука: ближние яркие (громкое «Ау!»), дальние бледнее (тихое эхо); Топа справа, Рон слева; 63b — запасная: ведро справа, Филя крупно слева («Ой! Кто это? Ведро отвечает!»), Барсик справа маленький
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 63" "THE BUCKET ANSWERS?!" en 63 el/63 out/v6_63/cover_en.jpg — свиток широкий, как у 61/62; ar — AR_FONT=DejaVuSans-Bold.ttf
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 63', os.environ.get('V6_LINES', 'ВЕДРО ОТВЕЧАЕТ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '63b'; snow = False
    cv = yarko.bright_scene(el, 'kitchen_day', zoom=(0.50, 0.36, 1.22), sky=False, sun=None, blur=2.6)
    L = A.layer(); d = ImageDraw.Draw(L)   # тёплый солнечный свет сверху и мягкая голубоватая тень на полу — ведро и герои ярче фона
    for y in range(0, int(BH * .40), 3): t = y / (BH * .40); d.rectangle([0, y, BW, y + 3], fill=(255, 232, 170, int(70 * (1 - t))))
    for y in range(int(BH * .62), BH, 3): t = (y - BH * .62) / (BH * .38); d.rectangle([0, y, BW, y + 3], fill=(70, 120, 200, int(70 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    BX = float(os.environ.get('V6_BX', .66 if ALT else .38)); BB = float(os.environ.get('V6_BB', .74)); BHt = float(os.environ.get('V6_BH', .50))   # ведро: центр, низ, высота
    MY = BB - BHt * .80   # где отверстие ведра (дуги звука — от него)
    glow(cv, BX, MY + .12, .34, col=(255, 214, 130), a=190, soft=40); glow(cv, BX, MY + .12, .16, col=(255, 246, 215), a=200, soft=30)
    BUCK = next((os.path.join(el, f) for f in ('v_bucket_GLAVNOE.png', 'v_bucket.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer()
    Ar = A.layer(); da = ImageDraw.Draw(Ar); cx_, cy_ = BW * BX, BH * (MY + .04)
    for sx in (-1, 1):   # дуги звука: ближние — яркие (громкое «Ау!»), дальние — бледнее (тихое эхо)
        for i, (k, al) in enumerate(((.17, 255), (.23, 255), (.29, 255), (.38, 150), (.44, 110))):
            rr = BH * k; a0, a1 = (196, 244) if sx < 0 else (-64, -16)
            box = [cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr]; w = int(BH * (.020 if i < 3 else .014))
            da.arc(box, a0, a1, fill=(255, 255, 255, al), width=w)
            da.arc(box, a0 + 3, a1 - 3, fill=((255, 140, 60) if i % 2 == 0 else (255, 205, 70)) + (al,), width=max(1, w // 2))
    obj.alpha_composite(Ar)
    paste_h(obj, BUCK, BHt, BX, BB, rot=-8 if not ALT else 8, bri=1.10, sat=1.30)
    if ALT:
        items = [dict(name='Филя', im=spr('Филя', 'right_point_0_9'), cx=.22, bottom=1.10, h=1.0, dx=.04, dy=.03, minh=.88, rot=2, ff=.5),
                 dict(name='Барсик', im=barsik(), cx=.92, bottom=.86, h=.48, dx=.04, dy=.04, minh=.84, rot=-2, ff=.55)]
        order = ['OBJ', 'Барсик', 'Филя']; rim = (255, 220, 170); rk = .5
    else:
        items = [dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=float(os.environ.get('V6_TX', .80)), bottom=1.10, h=float(os.environ.get('V6_TH', 1.0)), dx=.04, dy=.03, minh=.88, rot=-3, ff=.5),
                 dict(name='Рон', im=spr('Рон', 'right_cheer_0_9'), cx=.10, bottom=.88, h=.46, dx=.03, dy=.04, minh=.85, rot=3)]
        order = ['OBJ', 'Рон', 'Топа']; rim = (255, 220, 170); rk = .5
    SPX = (BX, MY)
elif N in ('64', '64m'):   # «двое» зеркально (63 и 65 — крупный герой справа, тут слева): солнечная зима, огромный вафельный рожок со снежком вместо мороженого в холодном сиянии; Рон крупно слева радуется («сейчас съем!»), Барсик справа; со снежка сыплются снежинки
    # рожок рисуется здесь же (вафля — сетка, снежок — шар с тенями и искрами), элемент сборки не нужен; на языках: python3 yazyki.py 64 64m
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 64', os.environ.get('V6_LINES', 'СНЕЖНОЕ МОРОЖЕНОЕ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, 'winter_day', zoom=(0.50, 0.34, 1.26), sky=False, sun=None, blur=2.6)
    sky(cv, [(20, 110, 235), (60, 160, 250), (130, 205, 255), (205, 238, 255)], h0=.60, a0=235)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * .58), BH, 3): t = (y - BH * .58) / (BH * .42); d.rectangle([0, y, BW, y + 3], fill=(60, 120, 225, int(90 * t)))
    cv.alpha_composite(L)
    CX, CT, CR = float(os.environ.get('V6_CX', .57)), float(os.environ.get('V6_CT', .335)), float(os.environ.get('V6_CR', .185))   # снежок: центр x, центр y, радиус (доли высоты)
    Ry = A.layer(); rd_ = ImageDraw.Draw(Ry)   # солнечные лучи за рожком — вместо жёлтого ореола (на голубом он грязно-зелёный)
    for k in range(16):
        a0_, a1_ = math.radians(k * 22.5 + 3), math.radians(k * 22.5 + 12); RR = BW * .8
        rd_.polygon([(BW * CX, BH * CT), (BW * CX + math.cos(a0_) * RR, BH * CT + math.sin(a0_) * RR), (BW * CX + math.cos(a1_) * RR, BH * CT + math.sin(a1_) * RR)], fill=(255, 255, 255, 70))
    cv.alpha_composite(Ry.filter(ImageFilter.GaussianBlur(5 * S)))
    glow(cv, CX, CT, .44, col=(225, 244, 255), a=210, soft=44); glow(cv, CX, CT, .26, col=(255, 255, 255), a=220, soft=32)
    obj = A.layer(); Kn = Image.new('RGBA', (int(BH * 1.0), int(BH * 1.0)), (0, 0, 0, 0)); q = Kn.width; kx, ky, r = q * .5, q * .30, BH * CR
    kd = ImageDraw.Draw(Kn); yb = ky + r * .42; hw = r * .86; tip = ky + r * 2.75   # рожок
    cm = Image.new('L', Kn.size, 0); ImageDraw.Draw(cm).polygon([(kx - hw, yb), (kx + hw, yb), (kx + r * .07, tip), (kx - r * .07, tip)], fill=255)
    cg = np.zeros((q, q, 4), np.uint8); xx = np.arange(q)[None, :].repeat(q, 0); yy = np.arange(q)[:, None].repeat(q, 1)
    u = np.clip((xx - kx) / np.maximum(hw * (tip - yy) / (tip - yb), 1), -1, 1); sh = 1.06 - .34 * np.clip(u * .9 + .15, 0, 1) - .10 * np.clip(-u - .55, 0, 1)
    g1 = np.abs(((xx - kx) * .86 + (yy - yb) * .5) % (r * .30) - r * .15) < r * .030; g2 = np.abs(((xx - kx) * -.86 + (yy - yb) * .5) % (r * .30) - r * .15) < r * .030
    base = np.array([244, 172, 84], float); ln = np.array([196, 112, 40], float)
    col = np.where((g1 | g2)[..., None], ln, base) * sh[..., None]; cg[..., :3] = np.clip(col, 0, 255); cg[..., 3] = np.asarray(cm)
    Kn.alpha_composite(Image.fromarray(cg).filter(ImageFilter.GaussianBlur(.8 * S)))
    rim_ = Image.new('RGBA', Kn.size, (0, 0, 0, 0)); rd = ImageDraw.Draw(rim_)   # край рожка
    rd.rounded_rectangle([kx - hw * 1.10, yb - r * .10, kx + hw * 1.10, yb + r * .20], r * .14, fill=(222, 138, 56, 255)); rd.rounded_rectangle([kx - hw * 1.06, yb - r * .08, kx + hw * 1.06, yb + r * .04], r * .08, fill=(255, 200, 118, 255)); Kn.alpha_composite(rim_)
    rs = random.Random(64); lum = np.zeros((q, q), float); dist = np.sqrt((xx - kx) ** 2 + (yy - ky) ** 2)   # снежок — шар со светом сверху-слева, снизу голубая тень, бугорки
    ang = np.arctan2(yy - ky, xx - kx); rr_ = r * (1 + .022 * np.sin(ang * 5 + 1) + .016 * np.sin(ang * 9 + 2) + .010 * np.sin(ang * 17)); nz = np.sqrt(np.clip(1 - (dist / rr_) ** 2, 0, 1))
    lam = np.clip((-(xx - kx) / rr_ * .45 - (yy - ky) / rr_ * .62 + nz * .64), 0, 1); nr = np.random.RandomState(64)
    tex = ndimage.gaussian_filter(nr.randn(q, q), 5 * S); tex /= tex.std(); fin = ndimage.gaussian_filter(nr.randn(q, q), 1.3 * S); fin /= fin.std()
    k_ = np.clip(.18 + .92 * lam + .050 * tex + .018 * fin, 0, 1)[..., None]; c0, c1 = np.array([120, 170, 240.]), np.array([255, 255, 255.])
    sn = np.zeros((q, q, 4), np.uint8); sn[..., :3] = np.clip(c0 + (c1 - c0) * k_ ** .75, 0, 255); sn[..., 3] = (np.clip((rr_ - dist) / (1.5 * S) + .5, 0, 1) * 255).astype(np.uint8); Kn.alpha_composite(Image.fromarray(sn))
    sp = Image.new('RGBA', Kn.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)   # искры на снежке
    for k in range(26):
        a_, l_ = rs.uniform(0, 6.283), r * .86 * rs.random() ** .5; x, y, w_ = kx + math.cos(a_) * l_, ky + math.sin(a_) * l_, S * rs.uniform(1.6, 3.6)
        sd.ellipse([x - w_, y - w_, x + w_, y + w_], fill=(255, 255, 255, 235))
    for (a_, l_, z) in ((-2.3, .52, .20), (-.7, .70, .13), (-1.5, .84, .10)):
        x, y, w_ = kx + math.cos(a_) * l_ * r, ky + math.sin(a_) * l_ * r, r * z
        sd.polygon([(x, y - w_), (x + w_ * .16, y - w_ * .16), (x + w_, y), (x + w_ * .16, y + w_ * .16), (x, y + w_), (x - w_ * .16, y + w_ * .16), (x - w_, y), (x - w_ * .16, y - w_ * .16)], fill=(255, 255, 255, 255))
    Kn.alpha_composite(sp); Kn = Kn.rotate(float(os.environ.get('V6_CROT', -10)), center=(kx, ky), resample=Image.BICUBIC)
    ol = Kn.split()[3].filter(ImageFilter.GaussianBlur(7 * S)).point(lambda v: min(255, int(v * 1.5))); sh_ = Image.new('RGBA', Kn.size, (20, 50, 130, 0)); sh_.putalpha(ol.point(lambda v: int(v * .55)))
    px, py = int(BW * CX - kx), int(BH * CT - ky); pad = Image.new('RGBA', (BW + q * 2, BH + q * 2), (0, 0, 0, 0)); pad.alpha_composite(sh_, (px + q + int(5 * S), py + q + int(7 * S))); pad.alpha_composite(Kn, (px + q, py + q)); obj.alpha_composite(pad.crop((q, q, q + BW, q + BH)))
    for (x, y, rr) in ((CX - .145, .13, .040), (CX + .150, .20, .034), (CX + .115, .52, .026), (CX - .125, .50, .024)): flake(obj, x, y, rr)
    items = [dict(name='Рон', im=spr('Рон', os.environ.get('V6_RON', 'right_cheer_0_9')), cx=float(os.environ.get('V6_TX', .235)), bottom=float(os.environ.get('V6_TB', 1.08)), h=float(os.environ.get('V6_TH', .96)), dx=.04, dy=.03, minh=.88, rot=3, ff=.5),
             dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_BX', .87)), bottom=.97, h=float(os.environ.get('V6_BH', .70)), dx=.04, dy=.04, minh=.84, rot=-3, ff=.55)]
    order = ['OBJ', 'Барсик', 'Рон']; rim = (255, 226, 190); rk = .5
    SPX = (CX, CT)
elif N in ('65', '65b'):   # «двое»: солнечная комната, Барсик крупно справа смеётся, а из спины у него торчит большой золотой ключик, как у заводной игрушки (ключ крутится — дуги); Рон слева показывает на него, перед Роном на полу заводная машинка
    # 65 — Барсик справа, ключ за спиной справа, Рон слева; 65b — запасная: зеркально — Барсик слева (смотрит вправо), ключ слева, Топа справа смеётся
    # ключ рисуется после расстановки героев (по месту Барсика) в слой вещей — под Барсиком, видно только то, что торчит из спины
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 65" "IS BARSIK A WIND-UP TOY?!" en 65 el/65 out/v6_65/cover_en.jpg — свиток широкий, как у 61–63
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 65', os.environ.get('V6_LINES', 'БАРСИК ЗАВОДНОЙ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '65b'; snow = False
    cv = yarko.bright_scene(el, 'room_day', zoom=(0.50, 0.36, 1.22), sky=False, sun=None, blur=2.6)
    L = A.layer(); d = ImageDraw.Draw(L)   # тёплый свет сверху, голубоватая тень на полу
    for y in range(0, int(BH * .40), 3): t = y / (BH * .40); d.rectangle([0, y, BW, y + 3], fill=(255, 226, 160, int(70 * (1 - t))))
    for y in range(int(BH * .62), BH, 3): t = (y - BH * .62) / (BH * .38); d.rectangle([0, y, BW, y + 3], fill=(70, 120, 200, int(60 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    BXh = float(os.environ.get('V6_BX', .64 if not ALT else .36))
    glow(cv, BXh, .42, .36, col=(255, 214, 130), a=170, soft=40)
    CAR = next((os.path.join(el, f) for f in ('v_car_GLAVNOE.png', 'v_car.png') if os.path.exists(os.path.join(el, f))), None)
    obj = A.layer()
    if CAR: paste_h(obj, CAR, .17, .34 if not ALT else .66, .80, rot=-6 if not ALT else 6, bri=1.08, sat=1.25)
    if ALT:
        items = [dict(name='Барсик', im=barsik(flip=True), cx=BXh, bottom=float(os.environ.get('V6_BB', 1.02)), h=float(os.environ.get('V6_BH', .80)), dx=.04, dy=.03, minh=.88, rot=2, ff=.55),
                 dict(name='Топа', im=spr('Топа', 'left_laugh_0_9'), cx=.88, bottom=.90, h=.54, dx=.04, dy=.04, minh=.84, rot=-3)]
        order = ['OBJ', 'Топа', 'Барсик']; rim = (255, 220, 170); rk = .55
    else:
        items = [dict(name='Барсик', im=barsik(), cx=BXh, bottom=float(os.environ.get('V6_BB', 1.02)), h=float(os.environ.get('V6_BH', .80)), dx=.04, dy=.03, minh=.88, rot=-2, ff=.55),
                 dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=.14, bottom=.92, h=.58, dx=.04, dy=.04, minh=.84, rot=3)]
        order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 220, 170); rk = .55
    SPX = (BXh, .30)
elif N in ('66', '66b'):   # «у вещи»: солнечная кухня, огромный бутерброд в золотом сиянии слева (Рон бежал с ним и упал), Рон крупно справа смеётся, а живот у него бурчит — волнистые дуги «бур-р-р» по бокам живота; Филя маленький слева внизу смеётся
    # 66 — бутерброд слева, Рон справа; 66b — запасная: зеркально, бутерброд справа, Рон слева, Топа маленький справа внизу
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 66" "TUMMY RUMBLING?!" en 66 el/66 out/v6_66/cover_en.jpg — свиток широкий, как у 61–65
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 66', os.environ.get('V6_LINES', 'ЖИВОТ БУРЧИТ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '66b'; snow = False
    cv = yarko.bright_scene(el, 'kitchen_day', zoom=(0.50, 0.36, 1.22), sky=False, sun=None, blur=2.6)
    L = A.layer(); d = ImageDraw.Draw(L)   # тёплый солнечный свет сверху, голубоватая тень на полу
    for y in range(0, int(BH * .40), 3): t = y / (BH * .40); d.rectangle([0, y, BW, y + 3], fill=(255, 226, 150, int(80 * (1 - t))))
    for y in range(int(BH * .62), BH, 3): t = (y - BH * .62) / (BH * .38); d.rectangle([0, y, BW, y + 3], fill=(70, 120, 200, int(65 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    SX = float(os.environ.get('V6_SX', .33 if not ALT else .67)); SB = float(os.environ.get('V6_SB', .66)); SH = float(os.environ.get('V6_SH', .40))   # бутерброд: центр, низ, высота
    glow(cv, SX, SB - SH * .5, .34, col=(255, 210, 120), a=200, soft=40); glow(cv, SX, SB - SH * .5, .17, col=(255, 246, 215), a=210, soft=30)
    SAND = next((os.path.join(el, f) for f in ('v_sandwich_GLAVNOE.png', 'v_sandwich.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer(); paste_h(obj, SAND, SH, SX, SB, rot=-10 if not ALT else 10, bri=1.10, sat=1.30)
    if ALT:
        items = [dict(name='Рон', im=spr('Рон', 'right_laugh_0_9'), cx=float(os.environ.get('V6_RX', .27)), bottom=float(os.environ.get('V6_RB', 1.06)), h=float(os.environ.get('V6_RH', .92)), dx=.04, dy=.03, minh=.88, rot=3, ff=.5),
                 dict(name='Топа', im=spr('Топа', 'left_laugh_0_9'), cx=.90, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=-3)]
        order = ['OBJ', 'Топа', 'Рон']; rim = (255, 220, 170); rk = .5
    else:
        items = [dict(name='Рон', im=spr('Рон', os.environ.get('V6_RS', 'left_cheer_0_9')), cx=float(os.environ.get('V6_RX', .70)), bottom=float(os.environ.get('V6_RB', 1.06)), h=float(os.environ.get('V6_RH', .92)), dx=.04, dy=.03, minh=.88, rot=-3, ff=.5),
                 dict(name='Филя', im=spr('Филя', os.environ.get('V6_FS', 'right_cheer_0_9')), cx=.10, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=3)]
        order = ['OBJ', 'Филя', 'Рон']; rim = (255, 220, 170); rk = .5
    SPX = (SX, SB - SH * .9)
elif N in ('67', '67b'):   # «движение»: ночной двор, небо цветное (синее → сиреневое → розово-золотое у горизонта), огромная луна в сиянии справа, за ней тающие «следы» — луна будто идёт за Роном; Рон крупно слева показывает на неё, Топа маленький справа внизу смеётся
    # 67 — Рон слева, луна справа; 67b — запасная: зеркально, луна слева, Рон справа, Филя маленький слева внизу
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 67" "THE MOON FOLLOWS ME?!" en 67 el/67 out/v6_67/cover_en.jpg — свиток широкий, как у 61–66
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 67', os.environ.get('V6_LINES', 'ЛУНА ИДЁТ ЗА МНОЙ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '67b'; snow = False
    ZIMA = has('winter_night')   # 16.12.2026: зимой — снежная ночь (двор с травой — только летом)
    cv = yarko.bright_scene(el, 'winter_night' if ZIMA else 'yard_night', zoom=(0.50, 0.40, 1.20) if not ZIMA else (0.46, 0.36, 1.30), sky=False, sun=None, blur=2.6 if not ZIMA else 2.0)
    sky(cv, [(18, 30, 110), (44, 52, 160), (110, 70, 176), (220, 110, 160), (255, 176, 120)], h0=.66 if not ZIMA else .52, a0=255 if not ZIMA else 215, stars=80, seed=67)
    L = A.layer(); d = ImageDraw.Draw(L)   # трава внизу — тёплее и светлее (луна светит), не чёрная; снег — серебристо-голубой
    for y in range(int(BH * .55), BH, 3): t = (y - BH * .55) / (BH * .45); d.rectangle([0, y, BW, y + 3], fill=(60, 150, 120, int(70 + 50 * t)) if not ZIMA else (150, 176, 255, int(30 + 60 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    MX = float(os.environ.get('V6_MX', .70 if not ALT else .30)); MY = float(os.environ.get('V6_MY', .34)); MH = float(os.environ.get('V6_MH', .40))
    MOON = next((os.path.join(el, f) for f in ('v_moon_GLAVNOE.png', 'v_moon.png') if os.path.exists(os.path.join(el, f))))
    glow(cv, MX, MY, .46, col=(255, 236, 170), a=170, soft=50); glow(cv, MX, MY, .26, col=(255, 250, 220), a=210, soft=34)
    obj = A.layer(); sg = 1 if not ALT else -1
    mo = yarko.pop(Image.open(MOON).convert('RGBA'), bri=1.10, sat=1.15); mo = mo.crop(mo.getbbox())
    for k, (dx, dy, sc, al) in enumerate(((.30, -.10, .55, 60), (.20, -.06, .70, 95), (.11, -.03, .85, 140))):   # «следы» луны: откуда она пришла — меньше и прозрачнее
        hh = int(BH * MH * sc); g = mo.resize((int(mo.width * hh / mo.height), hh), Image.LANCZOS)
        a = g.split()[3].point(lambda q, al=al: q * al // 255); g.putalpha(a)
        obj.alpha_composite(g, (int(BW * (MX + sg * dx) - g.width / 2), int(BH * (MY + dy) - g.height / 2)))
    hh = int(BH * MH); g = mo.resize((int(mo.width * hh / mo.height), hh), Image.LANCZOS)
    obj.alpha_composite(g, (int(BW * MX - g.width / 2), int(BH * MY - g.height / 2)))
    if ALT:
        items = [dict(name='Рон', im=spr('Рон', 'left_point_0_9'), cx=float(os.environ.get('V6_RX', .72)), bottom=float(os.environ.get('V6_RB', 1.06)), h=float(os.environ.get('V6_RH', .92)), dx=.04, dy=.03, minh=.88, rot=-3, ff=.5),
                 dict(name='Филя', im=spr('Филя', 'right_laugh_0_9'), cx=.10, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=3)]
        order = ['OBJ', 'Филя', 'Рон']; rim = (200, 210, 255); rk = .6
    else:
        items = [dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=float(os.environ.get('V6_RX', .28)), bottom=float(os.environ.get('V6_RB', 1.06)), h=float(os.environ.get('V6_RH', .92)), dx=.04, dy=.03, minh=.88, rot=3, ff=.5),
                 dict(name='Топа', im=spr('Топа', 'left_laugh_0_9'), cx=.90, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=-3)]
        order = ['OBJ', 'Топа', 'Рон']; rim = (200, 210, 255); rk = .6
    SPX = (MX, MY - MH * .4)
elif N in ('68', '68b'):   # «один крупно»: солнечный двор, Рон крупно справа (рот открыт), нос блестит мокрым — блики и капельки, косточка в золотом сиянии слева, Филя маленький слева внизу смеётся
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 68" "A WET NOSE?!" en 68 el/68 out/v6_68/cover_en.jpg — свиток широкий, как у 61–67
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 68', os.environ.get('V6_LINES', 'НОС МОКРЫЙ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '68b'; snow = False
    ZIMA = has('winter_day')
    cv = yarko.bright_scene(el, 'winter_day' if ZIMA else 'yard_day', zoom=(0.50, 0.38, 1.22) if not ZIMA else (0.50, 0.34, 1.28), sky=False, sun=None, blur=2.6)
    sky(cv, [(30, 110, 230), (60, 150, 250), (120, 196, 255), (190, 230, 255), (255, 236, 180)] if not ZIMA else [(20, 70, 196), (44, 112, 230), (96, 164, 248), (176, 214, 255)], h0=.50 if not ZIMA else .58, a0=235 if not ZIMA else 250)
    if ZIMA:   # снег внизу — голубее, чтобы белая мордочка и косточка читались
        L = A.layer(); d = ImageDraw.Draw(L)
        for y in range(int(BH * .45), BH, 3): t = (y - BH * .45) / (BH * .55); d.rectangle([0, y, BW, y + 3], fill=(90, 150, 240, int(60 + 70 * t)))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S))); snow = True
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, int(BH * .40), 3): t = y / (BH * .40); d.rectangle([0, y, BW, y + 3], fill=(255, 232, 170, int(60 * (1 - t))))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    BX = float(os.environ.get('V6_BX', .30 if not ALT else .70)); BYb = float(os.environ.get('V6_BB', .62)); BHt = float(os.environ.get('V6_BH', .26))
    glow(cv, BX, BYb - BHt * .5, .30, col=(255, 214, 120), a=200, soft=40); glow(cv, BX, BYb - BHt * .5, .15, col=(255, 248, 220), a=210, soft=30)
    BONE = next((os.path.join(el, f) for f in ('v_bone_GLAVNOE.png', 'v_bone.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer(); paste_h(obj, BONE, BHt, BX, BYb, rot=-14 if not ALT else 14, bri=1.10, sat=1.25)
    MOUTH = {'Рон': (.395, .275, 362 / 542)}
    if ALT:
        items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9', flip=True), cx=float(os.environ.get('V6_RX', .30)), bottom=float(os.environ.get('V6_RB', 1.06)), h=float(os.environ.get('V6_RH', .94)), dx=.04, dy=.03, minh=.88, rot=3, ff=.5),
                 dict(name='Топа', im=spr('Топа', 'left_laugh_0_9'), cx=.90, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=-3)]
        order = ['OBJ', 'Топа', 'Рон']; rim = (255, 226, 170); rk = .5
    else:
        items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_RX', .70)), bottom=float(os.environ.get('V6_RB', 1.06)), h=float(os.environ.get('V6_RH', .94)), dx=.04, dy=.03, minh=.88, rot=-3, ff=.5),
                 dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.10, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=3)]
        order = ['OBJ', 'Филя', 'Рон']; rim = (255, 226, 170); rk = .5
    SPX = (BX, BYb - BHt)
elif N in ('69', '69b'):   # «движение»: солнечный двор и небо, огромный красный шарик в сиянии рвётся вверх вправо и тянет за ниточку Рона — Рон крупно летит за ним (наклон, рот открыт), под ним чёрточки «вверх!», Топа маленький справа внизу смеётся
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 69" "THE BALLOON IS RUNNING AWAY?!" en 69 el/69 out/v6_69/cover_en.jpg — свиток широкий, как у 61–68
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 69', os.environ.get('V6_LINES', 'ШАРИК УБЕГАЕТ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '69b'; snow = False; sg = 1 if not ALT else -1
    ZIMA = has('winter_day')
    cv = yarko.bright_scene(el, 'winter_day' if ZIMA else 'playground_day' if not ALT else 'yard_day', zoom=(0.50, 0.40, 1.20) if not ZIMA else (0.50, 0.34, 1.26), sky=False, sun=None, blur=2.6)
    sky(cv, [(20, 90, 220), (50, 140, 250), (110, 192, 255), (190, 230, 255), (255, 236, 180)] if not ZIMA else [(40, 70, 190), (96, 110, 220), (214, 140, 200), (255, 176, 150), (255, 214, 170)], h0=.56 if not ZIMA else .60, a0=240 if not ZIMA else 250)
    if ZIMA:
        L = A.layer(); d = ImageDraw.Draw(L)
        for y in range(int(BH * .45), BH, 3): t = (y - BH * .45) / (BH * .55); d.rectangle([0, y, BW, y + 3], fill=(110, 140, 240, int(60 + 70 * t)))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S))); snow = True
    BAX = float(os.environ.get('V6_BAX', .625 if not ALT else .375)); BAY = float(os.environ.get('V6_BAY', .30)); BAH = float(os.environ.get('V6_BAH', .52))
    glow(cv, BAX, BAY, .50, col=(255, 240, 170), a=170, soft=50); glow(cv, BAX, BAY, .32, col=(255, 252, 225), a=200, soft=36)
    bl = np.asarray(Image.open(os.path.join(el, 'v_airball.png')).convert('RGBA')).astype(np.float32)   # синий шарик крупнее снят (красный — вместе с длинной ниточкой) → перекрасить в красный
    hi = bl[..., :3].min(axis=2); gg, bb_ = bl[..., 1] - hi, bl[..., 2] - hi
    bl[..., 0] = hi + bb_ * 1.06; bl[..., 1] = hi + gg * .18; bl[..., 2] = hi + gg * .42
    ball = Image.fromarray(np.clip(bl, 0, 255).astype(np.uint8), 'RGBA'); ball = ball.crop(ball.getbbox())
    hh = int(BH * BAH); ball = ball.resize((int(ball.width * hh / ball.height), hh), Image.LANCZOS).rotate(-12 * sg, expand=True, resample=Image.BICUBIC)
    obj = A.layer()
    bxc, byc = BW * BAX, BH * BAY; obj.alpha_composite(ball, (int(bxc - ball.width / 2), max(0, int(byc - ball.height / 2))))
    KNX, KNY = bxc - sg * hh * .12, byc + hh * .47   # узелок
    items = [dict(name='Рон', im=spr('Рон', 'right_ura_0_9' if not ALT else 'right_ura_0_9', flip=ALT), cx=float(os.environ.get('V6_RX', .325 if not ALT else .675)), bottom=float(os.environ.get('V6_RB', 1.00)), h=float(os.environ.get('V6_RH', .86)), dx=.03, dy=.03, minh=.9, rot=10 * sg, ff=.5),
             dict(name='Топа', im=spr('Топа', 'left_laugh_0_9' if not ALT else 'right_laugh_0_9'), cx=.905 if not ALT else .095, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=-3 * sg)]
    order = ['OBJ', 'Топа', 'Рон']; rim = (255, 226, 170); rk = .5
    SPX = (BAX + sg * .10, BAY - .18)
elif N in ('70', '70b'):   # «двое»: вечерняя комната в тёплом свете, Рон крупно слева и Топа крупно справа зевают во весь рот (глаза закрыты), от одного к другому прыгает зевота — дуга из кружков со звёздочкой; Филя маленький посередине тоже зевает
    # рты рисует zevok.py (у поз laugh рот закрыт). На языках: oblozhka_lang.py v6.py x.jpg "EPISODE 70" "FEEL LIKE YAWNING?!" en 70 el/70 out/v6_70/cover_en.jpg — свиток широкий, как у 61–69
    import zevok
    def zsp(name, side):
        o = f'/tmp/v6z_{os.getpid()}_{name}_{side}.png'; zevok.zev(SP + f's_{name}_{side}_laugh_0_9.png', o, name, side)
        return yarko.defringe(yarko.pop(sprite(o, tk=0), bri=1.10, sat=1.22, con=1.06))
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 70', os.environ.get('V6_LINES', 'ХОЧЕТСЯ ЗЕВАТЬ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '70b'; snow = False
    cv = yarko.bright_scene(el, 'room_evening' if not ALT else 'room_day', zoom=(0.50, 0.36, 1.24), sky=False, sun=None, blur=2.8)
    L = A.layer(); d = ImageDraw.Draw(L)   # сиреневый вечер сверху и по краям — герои на нём ярче
    for y in range(0, int(BH * .55), 3): t = y / (BH * .55); d.rectangle([0, y, BW, y + 3], fill=((70, 50, 190) if not ALT else (60, 130, 240)) + (int(150 * (1 - t)),))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    glow(cv, .50, .36, .40, col=(255, 224, 140), a=190, soft=46); glow(cv, .50, .34, .20, col=(255, 248, 214), a=190, soft=34)
    obj = A.layer(); L1, L2 = ('Рон', 'Топа') if not ALT else ('Топа', 'Рон')
    items = [dict(name=L1, im=zsp(L1, 'right'), cx=float(os.environ.get('V6_AX', .265)), bottom=float(os.environ.get('V6_AB', 1.10)), h=float(os.environ.get('V6_AH', .90)), dx=.05, dy=.03, minh=.88, rot=-4, ff=.5),
             dict(name=L2, im=zsp(L2, 'left'), cx=float(os.environ.get('V6_BX', .745)), bottom=float(os.environ.get('V6_BB', 1.10)), h=float(os.environ.get('V6_BH', .90)), dx=.05, dy=.03, minh=.88, rot=4, ff=.5),
             dict(name='Филя', im=zsp('Филя', 'right'), cx=.505, bottom=.86, h=.42, dx=.03, dy=.04, minh=.85, rot=0)]
    order = ['OBJ', 'Филя', L1, L2]; rim = (255, 214, 170); rk = .55
    SPX = (.50, .12)
elif N in ('71', '71b'):   # «у вещи»: синий морозный день, огромный горшок мёда в золотом сиянии слева, Топа крупно справа (рот «о»), от горшка к поднятой лапе тянутся золотые нити мёда; Филя маленький слева смеётся
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 71" "STICKY PAW?!" en 71 el/71 out/v6_71/cover_en.jpg — свиток широкий, как у 61–70
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 71', os.environ.get('V6_LINES', 'ЛАПКА ПРИЛИПЛА?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '71b'
    cv = yarko.bright_scene(el, 'winter_day' if not ALT else 'kitchen_day', zoom=(0.50, 0.34, 1.28), sky=False, sun=None, blur=2.8)
    if not ALT:
        sky(cv, [(20, 70, 196), (44, 112, 230), (96, 164, 248), (176, 214, 255)], h0=.58, a0=250)
        L = A.layer(); d = ImageDraw.Draw(L)
        for y in range(int(BH * .45), BH, 3): t = (y - BH * .45) / (BH * .55); d.rectangle([0, y, BW, y + 3], fill=(90, 150, 240, int(60 + 70 * t)))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    snow = not ALT
    HX = float(os.environ.get('V6_HX', .335)); HB = float(os.environ.get('V6_HB', .70)); HH = float(os.environ.get('V6_HH', .56))   # горшок: центр, низ, высота
    glow(cv, HX, HB - HH * .42, .46, col=(255, 206, 110), a=190, soft=46); glow(cv, HX, HB - HH * .42, .26, col=(255, 244, 205), a=200, soft=34)
    HON = next((os.path.join(el, f) for f in ('v_honey_GLAVNOE.png', 'v_honey.png') if os.path.exists(os.path.join(el, f))))
    obj = A.layer(); paste_h(obj, HON, HH, HX, HB, rot=-8, bri=1.10, sat=1.28)
    items = [dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=float(os.environ.get('V6_TX', .72)), bottom=float(os.environ.get('V6_TB', 1.06)), h=float(os.environ.get('V6_TH', .95)), dx=.04, dy=.03, minh=.88, rot=2, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.085, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Филя', 'Топа']; rim = (255, 226, 170); rk = .5
    SPX = (HX, HB - HH * .95)
elif N in ('72', '72b'):   # «движение»: комната днём, Топа крупно слева чихает (рот широко открыт, глаза закрыты — zevok.py), от него вправо летит вихрь — белые и голубые струи, пёрышко и пушинки, Рона сдувает
    # на языках: oblozhka_lang.py v6.py x.jpg "EPISODE 72" "ACHOO?!" en 72 el/72 out/v6_72/cover_en.jpg — свиток широкий, как у 61–71
    import zevok
    def zsp(name, side):
        o = f'/tmp/v6z_{os.getpid()}_{name}_{side}.png'; zevok.zev(SP + f's_{name}_{side}_laugh_0_9.png', o, name, side)
        return yarko.defringe(yarko.pop(sprite(o, tk=0), bri=1.10, sat=1.22, con=1.06))
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 72', os.environ.get('V6_LINES', 'АПЧХИ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner()
    ALT = N == '72b'; snow = ALT
    cv = yarko.bright_scene(el, 'room_day' if not ALT else 'winter_day', zoom=(0.50, 0.36, 1.24), sky=False, sun=None, blur=3.0)
    L = A.layer(); d = ImageDraw.Draw(L)   # голубой холодок справа — куда дует: струи и герои на нём ярче
    for x in range(int(BW * .35), BW, 3): t = (x - BW * .35) / (BW * .65); d.rectangle([x, 0, x + 3, BH], fill=(50, 130, 240, int(120 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(20 * S)))
    glow(cv, .46, .42, .34, col=(255, 250, 225), a=190, soft=46)
    obj = A.layer()
    items = [dict(name='Топа', im=zsp('Топа', 'right'), cx=float(os.environ.get('V6_TX', .25)), bottom=float(os.environ.get('V6_TB', 1.16)), h=float(os.environ.get('V6_TH', 1.02)), dx=.04, dy=.03, minh=.88, rot=8, ff=.5),
             dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_RX', .80)), bottom=float(os.environ.get('V6_RB', .86)), h=float(os.environ.get('V6_RH', .70)), dx=.04, dy=.04, minh=.90, rot=-20, ff=.5)]
    order = ['OBJ', 'Рон', 'Топа']; rim = (255, 240, 200); rk = .5
    SPX = (.52, .16)
elif N in ('73', '73b', '73c'):   # «находка» (Рождество 25.12): вечерняя комната в тёплом свете, слева наряженная ёлка, в центре огромный подарок в сиянии, Рон крупно справа удивлён (красный колпак), Филя маленький слева радуется
    # на языках: python3 yazyki.py 73 73b
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 73', os.environ.get('V6_LINES', 'С РОЖДЕСТВОМ!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, 'room_evening', zoom=(0.50, 0.36, 1.24), sky=False, sun=None, blur=3.0)
    L = A.layer(); d = ImageDraw.Draw(L)   # сине-сиреневый вечер сверху и справа — ёлка, подарок и колпак на нём горят
    for y in range(0, int(BH * .75), 3): t = y / (BH * .75); d.rectangle([0, y, BW, y + 3], fill=(40, 50, 170, int(175 * (1 - t))))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(8 * S)))
    PDX, PDB, PDH = float(os.environ.get('V6_GX', .455)), float(os.environ.get('V6_GB', .70)), float(os.environ.get('V6_GH', .37))
    obj = A.layer(); elka(obj, float(os.environ.get('V6_EX', .225)), .86, .74)
    glow(obj, PDX, PDB - PDH * .5, .34, col=(255, 206, 110), a=170, soft=40); glow(obj, PDX, PDB - PDH * .5, .18, col=(255, 248, 215), a=200, soft=30)
    paste_h(obj, os.path.join(el, next(f for f in ('v_gift_GLAVNOE.png', 'v_gift.png') if os.path.exists(os.path.join(el, f)))), PDH, PDX, PDB, rot=-6, bri=1.14, sat=1.30)
    items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_RX', .775)), bottom=float(os.environ.get('V6_RB', 1.13)), h=float(os.environ.get('V6_RH', .88)), dx=.04, dy=.03, minh=.88, rot=2, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.075, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Филя', 'Рон']; rim = (255, 220, 170); rk = .55
    SPX = (PDX + .02, PDB - PDH * 1.15)
elif N in ('74', '74b'):   # 17.12.2026 «отражение»: яркая новогодняя комната, справа огромный красный ёлочный шар на золотой нитке — в нём Рон с гигантским носом (рыбий глаз), слева живой Рон крупно ахает, внизу справа Пик
    # на языках: YT=…/yt74_shar — oblozhka_lang.py v6.py x.jpg "EPISODE 74" "HUGE NOSE?!" en 74 el/74 out/v6_74/cover_en.jpg
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 74', os.environ.get('V6_LINES', 'НОС ОГРОМНЫЙ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = False
    cv = yarko.bright_scene(el, next(k for k in ('room_day', 'room_evening') if has(k)), zoom=(0.50, 0.36, 1.24), sky=False, sun=None, blur=3.2)
    L = A.layer(); d = ImageDraw.Draw(L)   # сине-бирюзовый воздух сверху и справа: красный шар на нём горит
    for y in range(0, int(BH * .85), 3): t = y / (BH * .85); d.rectangle([0, y, BW, y + 3], fill=(18, 96, 205, int(185 * (1 - t) ** .8)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    HX, HY, HR = float(os.environ.get('V6_HX', .645)), float(os.environ.get('V6_HY', .435)), float(os.environ.get('V6_HR', .325))   # шар: центр и радиус (доля высоты)
    glow(cv, HX, HY, .62, col=(255, 214, 120), a=170, soft=50); glow(cv, HX, HY, .42, col=(255, 250, 225), a=150, soft=34)
    obj = A.layer(); elka(obj, .955, .92, .80, seed=74)
    def shar(D):   # шар: лицо Рона «рыбьим глазом», красный отлив к краю, блик-окно, золотая шапочка
        src = next(os.path.join(el, f) for f in sorted(os.listdir(el)) if f.endswith('_Рон_udiv.png')); f_ = Image.open(src).convert('RGBA'); bg = Image.new('RGBA', f_.size, (255, 222, 170, 255)); bg.alpha_composite(f_)
        F = np.asarray(bg.convert('RGB').resize((f_.width * 2, f_.height * 2), Image.LANCZOS)).astype(np.float32); cx0, cy0 = float(os.environ.get('V6_NX', .36)) * F.shape[1], float(os.environ.get('V6_NY', .255)) * F.shape[0]; RR = .42 * F.shape[1]
        yy, xx = np.mgrid[0:D, 0:D]; u, v = (xx + .5) / D * 2 - 1, (yy + .5) / D * 2 - 1; r = np.hypot(u, v); k = .25 + .78 * r ** 1.9   # середина раздута в 5 раз
        sx, sy = cx0 + u * k * RR, cy0 + v * k * RR; out_ = np.stack([ndimage.map_coordinates(F[..., c], [sy, sx], order=1, mode='constant', cval=(238, 190, 130)[c]) for c in range(3)], -1)
        t = np.clip((r - .35) / .65, 0, 1)[..., None] ** 1.6 * .93; red = np.array([214, 16, 44], np.float32); out_ = out_ * (1 - .10) + red * .10; out_ = out_ * (1 - t) + red * t
        dk = np.clip((r - .80) / .20, 0, 1)[..., None] * .55; out_ = out_ * (1 - dk) + np.array([92, 0, 20], np.float32) * dk
        im = Image.fromarray(np.dstack([out_.clip(0, 255), (np.clip((1 - r) * D / 2, 0, 1) * 255)]).astype(np.uint8), 'RGBA')
        G = Image.new('RGBA', (D, D), (0, 0, 0, 0)); g = ImageDraw.Draw(G); g.pieslice([D * .07, D * .06, D * .93, D * .92], 200, 250, fill=(255, 255, 255, 0)); g.ellipse([D * .17, D * .10, D * .40, D * .24], fill=(255, 255, 255, 235)); g.ellipse([D * .12, D * .27, D * .17, D * .34], fill=(255, 255, 255, 200)); g.arc([D * .06, D * .06, D * .94, D * .94], 20, 80, fill=(255, 190, 200, 170), width=int(D * .022))
        im.alpha_composite(G.filter(ImageFilter.GaussianBlur(D * .008))); return im
    D = int(BH * HR * 2); SH = shar(D); d = ImageDraw.Draw(obj); x0, y0 = BW * HX, BH * HY - D / 2
    d.line([(x0, 0), (x0, y0)], fill=(255, 214, 90, 255), width=int(7 * S)); cw, ch = D * .13, D * .10
    obj.alpha_composite(SH, (int(x0 - D / 2), int(y0)))
    d = ImageDraw.Draw(obj); d.rounded_rectangle([x0 - cw, y0 - ch * .65, x0 + cw, y0 + ch * .45], radius=int(D * .03), fill=(246, 190, 50, 255), outline=(150, 92, 10, 255), width=int(4 * S)); d.rectangle([x0 - cw * .7, y0 - ch * .45, x0 - cw * .35, y0 + ch * .25], fill=(255, 240, 180, 255))
    d.arc([x0 - D * .055, y0 - ch * 1.75, x0 + D * .055, y0 - ch * .55], 0, 360, fill=(246, 190, 50, 255), width=int(8 * S))
    items = [dict(name='Рон', im=spr('Рон', 'right_cheer_0_9'), cx=float(os.environ.get('V6_RX', .235)), bottom=float(os.environ.get('V6_RB', 1.22)), h=float(os.environ.get('V6_RH', 1.02)), dx=.03, dy=.03, minh=.88, rot=-2, ff=.5),
             dict(name='Пик', im=spr('Пик', 'left_ura_0_9'), cx=.925, bottom=.93, h=.40, dx=.03, dy=.03, minh=.85, rot=-3)]
    order = ['OBJ', 'Пик', 'Рон']; rim = (255, 236, 190); rk = .55; SPX = (HX + .10, HY - HR * .9)
elif N in ('75', '75b'):   # 17.12.2026 «движение»: вечерняя кухня, огромный красный чайник слева свистит — из носика белая струя пара и дуги звука, Барсик крупно справа смеётся, Рон маленький слева ахает
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 75', os.environ.get('V6_LINES', 'КТО СВИСТИТ НА КУХНЕ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = False
    cv = yarko.bright_scene(el, next(k for k in ('kitchen_evening', 'kitchen_day') if has(k)), zoom=(0.45, 0.36, 1.30), sky=False, sun=None, blur=3.2)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, int(BH * .9), 3): t = y / (BH * .9); d.rectangle([0, y, BW, y + 3], fill=(96, 30, 190, int(190 * (1 - t) ** .8)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .37)), float(os.environ.get('V6_HB', .775)), float(os.environ.get('V6_HH', .66))
    glow(cv, HX, HB - HH * .5, .60, col=(255, 190, 90), a=170, soft=50); glow(cv, HX, HB - HH * .5, .40, col=(255, 246, 210), a=170, soft=36); obj = A.layer()
    SVX, SVY = chajnik(obj, HX, HB, HH)
    items = [dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .80)), bottom=float(os.environ.get('V6_TB', 1.08)), h=float(os.environ.get('V6_TH', .90)), dx=.03, dy=.03, minh=.88, rot=-2, ff=.5),
             dict(name='Рон', im=spr('Рон', 'right_cheer_0_9'), cx=.085, bottom=.92, h=.42, dx=.03, dy=.04, minh=.85, rot=-4)]
    order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 220, 160); rk = .55; SPX = (HX, HB - HH * .95)
elif N in ('76', '76b'):   # 17.12.2026 «двое»: розово-золотой зимний закат, огромный снеговик в красном шарфе посередине-слева, с него капают капельки; Топа крупно справа пугается, Филя слева обнимает лапками воздух
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 76', os.environ.get('V6_LINES', 'СНЕГОВИК В ШАРФЕ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, next(k for k in ('winter_day', 'winter_evening') if has(k)), zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=2.8)
    sky(cv, [(18, 92, 214), (60, 140, 244), (130, 190, 255), (255, 206, 190), (255, 176, 130)], h0=.60, a0=250)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * .5), BH, 3): t = (y - BH * .5) / (BH * .5); d.rectangle([0, y, BW, y + 3], fill=(90, 140, 240, int(120 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(6 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .40)), float(os.environ.get('V6_HB', .86)), float(os.environ.get('V6_HH', .80))
    glow(cv, HX, HB - HH * .5, .50, col=(235, 246, 255), a=150, soft=50)
    obj = A.layer(); paste_h(obj, next(os.path.join(el, f) for f in ('v_snowman_GLAVNOE.png', 'v_snowman.png') if os.path.exists(os.path.join(el, f))), HH, HX, HB, rot=4, bri=1.04, sat=1.35)
    items = [dict(name='Топа', im=spr('Топа', 'left_cheer_0_9'), cx=float(os.environ.get('V6_TX', .785)), bottom=float(os.environ.get('V6_TB', 1.08)), h=float(os.environ.get('V6_TH', .94)), dx=.03, dy=.03, minh=.88, rot=2, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.12, bottom=.95, h=.52, dx=.03, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Филя', 'Топа']; rim = (255, 214, 160); rk = .55; SPX = (HX, HB - HH * .98)
elif N in ('77', '77b'):   # 17.12.2026 «у вещи»: солнечная кухня, огромный сыр с дырками в золотом сиянии посередине, Пик крупно справа ахает («Это не я!»), Рон слева показывает на неё
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 77', os.environ.get('V6_LINES', 'КТО ПРОГРЫЗ СЫР?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = False
    cv = yarko.bright_scene(el, next(k for k in ('kitchen_day', 'kitchen_evening') if has(k)), zoom=(0.50, 0.36, 1.30), sky=False, sun=None, blur=3.2)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, int(BH * .9), 3): t = y / (BH * .9); d.rectangle([0, y, BW, y + 3], fill=(70, 60, 215, int(205 * (1 - t) ** .75)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .47)), float(os.environ.get('V6_HB', .765)), float(os.environ.get('V6_HH', .62))
    glow(cv, HX, HB - HH * .5, .62, col=(255, 170, 190), a=150, soft=50); glow(cv, HX, HB - HH * .5, .46, col=(255, 246, 225), a=190, soft=36); obj = A.layer()
    paste_h(obj, next(os.path.join(el, f) for f in ('v_cheese_GLAVNOE.png', 'v_cheese.png') if os.path.exists(os.path.join(el, f))), HH, HX, HB, rot=-5, bri=1.10, sat=1.30)
    items = [dict(name='Пик', im=spr('Пик', 'left_ura_0_9'), cx=float(os.environ.get('V6_TX', .835)), bottom=float(os.environ.get('V6_TB', 1.04)), h=float(os.environ.get('V6_TH', .90)), dx=.03, dy=.03, minh=.88, rot=2, ff=.5),
             dict(name='Рон', im=spr('Рон', 'right_point_0_9'), cx=float(os.environ.get('V6_RX', .135)), bottom=1.02, h=.70, dx=.03, dy=.04, minh=.85, rot=-2)]
    order = ['OBJ', 'Рон', 'Пик']; rim = (255, 232, 170); rk = .55; SPX = (HX, HB - HH * .98)
elif N in ('78', '78b'):   # 18.12.2026 «один крупно»: вечерняя кухня, огромное печенье в золотом сиянии слева, Рон крупно справа ахает от икоты, Топа маленький слева смеётся
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 78', os.environ.get('V6_LINES', 'ИКОТА НАПАЛА?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = False
    cv = yarko.bright_scene(el, next(k for k in ('kitchen_evening', 'kitchen_day') if has(k)), zoom=(0.45, 0.36, 1.30), sky=False, sun=None, blur=3.2)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, int(BH * .9), 3): t = y / (BH * .9); d.rectangle([0, y, BW, y + 3], fill=(40, 120, 220, int(195 * (1 - t) ** .8)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .33)), float(os.environ.get('V6_HB', .74)), float(os.environ.get('V6_HH', .50))
    glow(cv, HX, HB - HH * .5, .58, col=(255, 200, 90), a=170, soft=50); glow(cv, HX, HB - HH * .5, .40, col=(255, 246, 210), a=180, soft=36); obj = A.layer()
    paste_h(obj, next(os.path.join(el, f) for f in ('v_cookie_GLAVNOE.png', 'v_cookie.png') if os.path.exists(os.path.join(el, f))), HH, HX, HB, rot=-8, bri=1.10, sat=1.30)
    items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_TX', .79)), bottom=float(os.environ.get('V6_TB', .97)), h=float(os.environ.get('V6_TH', .86)), dx=.03, dy=.03, minh=.86, rot=4, ff=.5),
             dict(name='Топа', im=spr('Топа', 'right_laugh_0_9'), cx=.09, bottom=.95, h=.46, dx=.03, dy=.04, minh=.85, rot=-3)]
    order = ['OBJ', 'Топа', 'Рон']; rim = (255, 220, 160); rk = .55; SPX = (HX, HB - HH * .98)
elif N in ('79', '79b'):   # 18.12.2026 «у вещи»: синий морозный день, посередине-слева огромная заснеженная ёлка (фон двора крупно) в светлом сиянии, Рон крупно справа (хотел унести ёлку греться), Филя маленький слева радуется
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 79', os.environ.get('V6_LINES', 'ЁЛКА НЕ МЁРЗНЕТ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, next(k for k in ('winter_day', 'winter_evening') if has(k)), zoom=(float(os.environ.get('V6_ZX', .50)), float(os.environ.get('V6_ZY', .28)), float(os.environ.get('V6_ZK', 1.6))), sky=False, sun=None, blur=0.6)
    _c = ImageEnhance.Contrast(ImageEnhance.Color(cv.convert('RGB')).enhance(1.6)).enhance(1.12); cv.paste(_c.convert('RGBA'))
    sky(cv, [(18, 92, 214), (50, 130, 244), (110, 180, 255), (190, 225, 255)], h0=.42, a0=230)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * .55), BH, 3): t = (y - BH * .55) / (BH * .45); d.rectangle([0, y, BW, y + 3], fill=(90, 150, 245, int(110 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(6 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .44)), float(os.environ.get('V6_HB', .80)), float(os.environ.get('V6_HH', .80))
    glow(cv, HX, HB - HH * .55, .40, col=(255, 236, 170), a=45, soft=50); obj = A.layer()
    items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_TX', .80)), bottom=float(os.environ.get('V6_TB', 1.04)), h=float(os.environ.get('V6_TH', .88)), dx=.03, dy=.03, minh=.86, rot=3, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.10, bottom=.96, h=.50, dx=.03, dy=.04, minh=.85, rot=-3)]
    order = ['OBJ', 'Филя', 'Рон']; rim = (255, 230, 190); rk = .55; SPX = (HX, HB - HH * 1.0)
elif N in ('80', '80b'):   # 19.12.2026 «двое»: солнечная комната под сиренево-синим «грозовым» небом, Рон крупно слева (лапы вверх, рот открыт), к груди сам прилип синий шарик; Барсик справа смеётся; вокруг шарика и головы Рона — нарисованные молнии-искорки («щёлк»). 80b — запасная: Барсик крупно слева, шарик прилип к нему, Рон справа
    # шёрстку дыбом движок не рисует — только искорки поверх. На языках: python3 yazyki.py 80 80
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 80', os.environ.get('V6_LINES', 'ШЁРСТКА ДЫБОМ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = False; ALT = N == '80b'
    cv = yarko.bright_scene(el, next(k for k in ('room_day', 'room_evening') if has(k)), zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=3.0)
    L = A.layer(); d = ImageDraw.Draw(L)   # сверху — сине-сиреневый «электрический» свет: жёлтые искры на нём горят
    for y in range(0, int(BH * .95), 3): t = y / (BH * .95); d.rectangle([0, y, BW, y + 3], fill=grad([(40, 40, 190), (90, 60, 220), (160, 90, 225)], t) + (int(float(os.environ.get('V6_FA', 225)) * (1 - t) ** .7),))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    glow(cv, .55, .45, .40, col=(255, 226, 150), a=int(os.environ.get('V6_GA', 90)), soft=50)
    obj = A.layer()
    BALL = next(os.path.join(el, f) for f in ('v_airball_GLAVNOE.png', 'v_airball.png') if os.path.exists(os.path.join(el, f)))
    if not ALT:
        items = [dict(name='Рон', im=spr('Рон', 'right_cheer_0_9'), cx=float(os.environ.get('V6_RX', .41)), bottom=float(os.environ.get('V6_RB', 1.12)), h=float(os.environ.get('V6_RH', 1.06)), dx=.04, dy=.03, minh=.94, rot=-3, ff=.5),
                 dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_BX', .80)), bottom=float(os.environ.get('V6_BB', 1.02)), h=float(os.environ.get('V6_BH', .80)), dx=.04, dy=.04, minh=.86, rot=3, ff=.55)]
        order = ['OBJ', 'Барсик', 'Рон']
    else:
        items = [dict(name='Барсик', im=barsik(flip=True), cx=float(os.environ.get('V6_BX', .32)), bottom=float(os.environ.get('V6_BB', 1.10)), h=float(os.environ.get('V6_BH', .92)), dx=.04, dy=.03, minh=.88, rot=-2, ff=.55),
                 dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_RX', .80)), bottom=float(os.environ.get('V6_RB', 1.00)), h=float(os.environ.get('V6_RH', .78)), dx=.04, dy=.04, minh=.86, rot=4, ff=.5)]
        order = ['OBJ', 'Рон', 'Барсик']
    rim = (255, 226, 180); rk = .55; SPX = (.62, .20) if not ALT else (.56, .22)
elif N == '74n':   # 16.12.2026: новогодняя стала серией 74 (номера — по порядку выхода), раньше была 64   # «один крупно» (Новый год): синяя новогодняя ночь, салют, слева огромные часы в золотом сиянии, Барсик крупно справа смеётся, позади наряженная ёлка, Топа маленький слева
    # на языках: python3 yazyki.py 64 64c
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 74', os.environ.get('V6_LINES', 'ГДЕ НОВЫЙ ГОД РАНЬШЕ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=2.6)
    sky(cv, [(10, 18, 90), (28, 40, 150), (70, 60, 190), (150, 90, 200), (230, 140, 190)], h0=.64, a0=255, stars=110, seed=64)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * .5), BH, 3): t = (y - BH * .5) / (BH * .5); d.rectangle([0, y, BW, y + 3], fill=(90, 110, 230, int(110 * t)))
    cv.alpha_composite(L)
    F = A.layer(); fd = ImageDraw.Draw(F); rf = random.Random(64)   # салют
    for (fx, fy, fr, c) in ((.50, .17, .13, (255, 214, 70)), (.90, .33, .10, (255, 110, 170)), (.135, .46, .08, (110, 230, 255)), (.62, .36, .07, (140, 255, 150))):
        for k in range(18):
            a_ = 2 * math.pi * k / 18 + rf.uniform(-.08, .08); l_ = fr * rf.uniform(.8, 1.05)
            for q in range(9): u = .25 + .75 * q / 8; r_ = S * (2.2 + 3.2 * u); x, y = BW * fx + math.cos(a_) * l_ * BH * u, BH * fy + math.sin(a_) * l_ * BH * u + BH * .02 * u * u; fd.ellipse([x - r_, y - r_, x + r_, y + r_], fill=c + (int(120 + 135 * u),))
    cv.alpha_composite(F.filter(ImageFilter.GaussianBlur(6 * S))); cv.alpha_composite(F)
    HX, HB, HH = float(os.environ.get('V6_HX', .345)), float(os.environ.get('V6_HB', .70)), float(os.environ.get('V6_HH', .52))
    obj = A.layer(); elka(obj, float(os.environ.get('V6_EX', .575)), .82, .56)
    glow(obj, HX, HB - HH * .48, .42, col=(255, 206, 110), a=170, soft=44); glow(obj, HX, HB - HH * .48, .24, col=(255, 246, 210), a=190, soft=32)
    paste_h(obj, os.path.join(el, 'v_clock_GLAVNOE.png'), HH, HX, HB, rot=-7, bri=1.12, sat=1.25)
    items = [dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .785)), bottom=float(os.environ.get('V6_TB', 1.06)), h=float(os.environ.get('V6_TH', .88)), dx=.04, dy=.03, minh=.88, rot=-2, ff=.5),
             dict(name='Топа', im=spr('Топа', 'left_cheer_0_9', flip=True), cx=.085, bottom=.90, h=.40, dx=.03, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Топа', 'Барсик']; rim = (255, 226, 190); rk = .55
    SPX = (HX, HB - HH * .95)
elif N == '82':   # 21.12.2026: «двое» (С Новым годом, 01.01): синяя новогодняя ночь, салют, позади наряженная ёлка, в центре огромная гроздь винограда в золотом сиянии (12 виноградин Испании); Рон крупно слева смеётся, Барсик крупно справа смеётся
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 82', os.environ.get('V6_LINES', 'С НОВЫМ ГОДОМ!').split('|'), float(os.environ.get('V6_MW', .80)), int(os.environ.get('V6_BASE', 124)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, 'winter_evening', zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=2.6)
    sky(cv, [(12, 16, 84), (34, 36, 150), (90, 56, 190), (170, 84, 196), (240, 140, 180)], h0=.64, a0=255, stars=110, seed=82)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * .5), BH, 3): t = (y - BH * .5) / (BH * .5); d.rectangle([0, y, BW, y + 3], fill=(96, 110, 230, int(110 * t)))
    cv.alpha_composite(L)
    F = A.layer(); fd = ImageDraw.Draw(F); rf = random.Random(82)   # салют
    for (fx, fy, fr, c) in ((.30, .15, .11, (255, 214, 70)), (.66, .13, .10, (255, 110, 170)), (.92, .40, .08, (110, 230, 255)), (.08, .40, .07, (140, 255, 150)), (.50, .30, .06, (255, 150, 80))):
        for k in range(18):
            a_ = 2 * math.pi * k / 18 + rf.uniform(-.08, .08); l_ = fr * rf.uniform(.8, 1.05)
            for q in range(9): u = .25 + .75 * q / 8; r_ = S * (2.2 + 3.2 * u); x, y = BW * fx + math.cos(a_) * l_ * BH * u, BH * fy + math.sin(a_) * l_ * BH * u + BH * .02 * u * u; fd.ellipse([x - r_, y - r_, x + r_, y + r_], fill=c + (int(120 + 135 * u),))
    cv.alpha_composite(F.filter(ImageFilter.GaussianBlur(6 * S))); cv.alpha_composite(F)
    HX, HB, HH = float(os.environ.get('V6_HX', .50)), float(os.environ.get('V6_HB', .72)), float(os.environ.get('V6_HH', .40))
    obj = A.layer(); elka(obj, float(os.environ.get('V6_EX', .60)), .80, .60, seed=82)
    glow(obj, HX, HB - HH * .48, .36, col=(255, 206, 110), a=175, soft=44); glow(obj, HX, HB - HH * .48, .20, col=(255, 246, 210), a=190, soft=32)
    paste_h(obj, os.path.join(el, 'v_grapes_GLAVNOE.png'), HH, HX, HB, rot=-8, bri=1.12, sat=1.3)
    items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9', flip=True), cx=float(os.environ.get('V6_RX', .20)), bottom=1.04, h=float(os.environ.get('V6_RH', .80)), dx=.04, dy=.03, minh=.86, rot=3),
             dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .80)), bottom=float(os.environ.get('V6_TB', 1.06)), h=float(os.environ.get('V6_TH', .86)), dx=.04, dy=.03, minh=.86, rot=-2, ff=.5)]
    order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 226, 190); rk = .55
    SPX = (HX, HB - HH * .95)
elif N == '83':   # 22.12.2026 «у вещи» (Рождество два раза, 02.01): тёплая вечерняя комната под сине-сиреневым светом, слева большая наряженная ёлка, посередине ДВА подарка в золотом сиянии («два раза»), Рон крупно справа ликует (хочет открыть подарок ещё раз), Пик маленький слева у ёлки смеётся
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 83', os.environ.get('V6_LINES', 'РОЖДЕСТВО ДВА РАЗА?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = False
    cv = yarko.bright_scene(el, next(k for k in ('room_evening', 'room_day') if has(k)), zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=3.0)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, int(BH * .95), 3): t = y / (BH * .95); d.rectangle([0, y, BW, y + 3], fill=grad([(26, 30, 150), (70, 50, 200), (150, 80, 210)], t) + (int(float(os.environ.get('V6_FA', 215)) * (1 - t) ** .75),))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .47)), float(os.environ.get('V6_HB', .76)), float(os.environ.get('V6_HH', .40))
    obj = A.layer(); elka(obj, float(os.environ.get('V6_EX', .20)), .86, float(os.environ.get('V6_EH', .74)), seed=83)
    glow(obj, HX, HB - HH * .45, .46, col=(255, 200, 90), a=175, soft=46); glow(obj, HX, HB - HH * .45, .26, col=(255, 246, 210), a=190, soft=32)
    GIFT = next(os.path.join(el, f) for f in ('v_gift_GLAVNOE.png', 'v_gift.png') if os.path.exists(os.path.join(el, f)))
    paste_h(obj, GIFT, HH * .72, HX + float(os.environ.get('V6_G2', .115)), HB + .01, rot=9, bri=1.10, sat=1.30)   # второй подарок — «два раза»
    paste_h(obj, GIFT, HH, HX, HB, rot=-7, bri=1.12, sat=1.32)
    items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_TX', .81)), bottom=float(os.environ.get('V6_TB', 1.04)), h=float(os.environ.get('V6_TH', .88)), dx=.03, dy=.03, minh=.86, rot=3, ff=.5),
             dict(name='Пик', im=spr('Пик', 'right_laugh_0_9'), cx=float(os.environ.get('V6_PX', .15)), bottom=.98, h=.44, dx=.03, dy=.04, minh=.85, rot=-3)]
    order = ['OBJ', 'Пик', 'Рон']; rim = (255, 226, 190); rk = .55
    SPX = (HX, HB - HH * .95)
elif N == '84':   # 23.12.2026 «один крупно» (Кот любит коробки, 03.01): тёплая вечерняя комната в оранжево-розовом свете, справа большая открытая картонная коробка — из неё выглядывает Барсик крупно и смеётся (клапаны в стороны, сияние); слева Рон смеётся и показывает на него; свиток слева в 2 строки — коробка не под свитком
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 84', os.environ.get('V6_LINES', 'КОТ ЛЮБИТ|КОРОБКИ?!').split('|'), float(os.environ.get('V6_MW', .46)), int(os.environ.get('V6_BASE', 104)), 'left'
    snow = False
    cv = yarko.bright_scene(el, next(k for k in ('room_evening', 'room_day') if has(k)), zoom=(0.40, 0.40, 1.22), sky=False, sun=None, blur=3.2)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, BH, 3): t = y / BH; d.rectangle([0, y, BW, y + 3], fill=grad([(10, 70, 150), (20, 120, 170), (70, 60, 180)], t) + (int(float(os.environ.get('V6_FA', 200)) * (1 - .45 * t) ** .8),))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    BXc = float(os.environ.get('V6_BX', .70))
    glow(cv, BXc, .55, .46, col=(255, 210, 120), a=170, soft=46); glow(cv, BXc, .50, .24, col=(255, 246, 215), a=170, soft=32)
    obj = A.layer()
    items = [dict(name='Барсик', im=barsik(), cx=BXc, bottom=float(os.environ.get('V6_TB', 1.04)), h=float(os.environ.get('V6_TH', .80)), dx=.02, dy=.02, minh=.90, rot=-3, ff=.5),
             dict(name='Рон', im=spr('Рон', os.environ.get('V6_RS', 'right_point_0_9')), cx=float(os.environ.get('V6_RX', .25)), bottom=float(os.environ.get('V6_RB', .78)), h=float(os.environ.get('V6_RH', .58)), dx=.04, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 226, 190); rk = .55
    SPX = (BXc + .12, .50)
elif N == '85':   # 24.12.2026 «двое» (Часы тикают, 04.01): вечерняя комната в тёплом малиново-золотом свете, посередине огромный красный будильник в золотом сиянии, по бокам — дуги «тик-так»; Рон крупно слева ликует (нашёл, кто тикает), Барсик крупно справа смеётся; свиток во всю ширину
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 85', os.environ.get('V6_LINES', 'ЧАСЫ ТИКАЮТ?!').split('|'), float(os.environ.get('V6_MW', .80)), int(os.environ.get('V6_BASE', 124)), 'wide'
    wide_banner(); snow = False
    cv = yarko.bright_scene(el, next(k for k in ('room_evening', 'room_day') if has(k)), zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=3.0)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, int(BH * .95), 3): t = y / (BH * .95); d.rectangle([0, y, BW, y + 3], fill=grad([(110, 20, 120), (190, 40, 100), (245, 120, 60)], t) + (int(float(os.environ.get('V6_FA', 205)) * (1 - t) ** .75),))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .50)), float(os.environ.get('V6_HB', .74)), float(os.environ.get('V6_HH', .52))
    obj = A.layer()
    glow(obj, HX, HB - HH * .50, .38, col=(255, 206, 110), a=180, soft=44); glow(obj, HX, HB - HH * .50, .20, col=(255, 246, 210), a=190, soft=32)
    risunki.arcs(obj, HX, HB - HH * .52, float(os.environ.get('V6_AR', .185)))
    paste_h(obj, os.path.join(el, 'v_clock_GLAVNOE.png'), HH, HX, HB, rot=-6, bri=1.10, sat=1.25)
    items = [dict(name='Рон', im=spr('Рон', 'left_cheer_0_9', flip=True), cx=float(os.environ.get('V6_RX', .18)), bottom=1.04, h=float(os.environ.get('V6_RH', .80)), dx=.04, dy=.03, minh=.86, rot=3),
             dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .82)), bottom=float(os.environ.get('V6_TB', 1.06)), h=float(os.environ.get('V6_TH', .86)), dx=.04, dy=.03, minh=.86, rot=-2, ff=.5)]
    order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 226, 190); rk = .55
    SPX = (HX, HB - HH * .95)
elif N == '86':   # 25.12.2026 «находка» (Чьи следы на снегу, 05.01): розово-золотое зимнее утро, по снегу из левого нижнего угла к середине — цепочка следов-крестиков парами (три пальчика вперёд, один назад), в конце в тёплом сиянии сидит воробей Чирик, рядом — отпечатки крылышек; Пик с лупой слева разглядывает след, Барсик крупно справа смеётся; надпись во всю ширину
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 86', os.environ.get('V6_LINES', 'ЧЬИ СЛЕДЫ НА СНЕГУ?!').split('|'), float(os.environ.get('V6_MW', .86)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, next(k for k in ('winter_day', 'winter_evening') if has(k)), zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=2.8)
    sky(cv, [(60, 70, 190), (150, 90, 200), (250, 140, 150), (255, 200, 150)], h0=.58, a0=250)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег — тёплый сиреневый, не белое на белом
    for y in range(int(BH * .50), BH, 3): t = (y - BH * .50) / (BH * .50); d.rectangle([0, y, BW, y + 3], fill=(176, 120, 200, int(70 + 50 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S)))
    CX, CB, CH = float(os.environ.get('V6_CX', .52)), float(os.environ.get('V6_CB', .70)), float(os.environ.get('V6_CH', .40))
    glow(cv, CX, CB - CH * .45, .36, col=(255, 206, 130), a=210); glow(cv, CX, CB - CH * .45, .18, col=(255, 240, 205), a=170)
    T = A.layer(); dt = ImageDraw.Draw(T)   # следы-крестики парами: от левого нижнего угла к Чирику, ближние крупнее
    P0, P1 = (.10, .86), (CX - .10, CB - .02); n = int(os.environ.get('V6_NT', 6))
    def kres(x, y, k, ang):
        Lk = BH * .060 * k; w = max(3, int(BH * .016 * k)); ca, sa = math.cos(ang), math.sin(ang)
        for (a, ln) in ((-.78, .95), (0, 1.1), (.78, .95), (math.pi, .62)):
            dx, dy = math.cos(a) * ln * Lk, math.sin(a) * ln * Lk * .80; ex, ey = dx * ca - dy * sa, dx * sa + dy * ca
            for (col, ww) in (((120, 96, 190, 235), w + int(4 * S)), ((70, 52, 140, 255), w)):
                dt.line([(BW * x, BH * y), (BW * x + ex, BH * y + ey)], fill=col, width=ww)
    ang = math.atan2((P1[1] - P0[1]) * BH, (P1[0] - P0[0]) * BW)
    for i in range(n):
        u = i / (n - 1); x, y = P0[0] + (P1[0] - P0[0]) * u, P0[1] + (P1[1] - P0[1]) * u; k = 1.25 - .55 * u
        ox, oy = -math.sin(ang) * .036 * k, math.cos(ang) * .036 * k * 1.6
        kres(x + ox, y + oy, k, ang); kres(x - ox, y - oy, k, ang)
    for sg in (-1, 1):   # отпечатки крылышек — веер полосок по бокам от последней пары
        for j in range(5):
            a = ang + sg * (1.25 + j * .16); r0, r1 = BH * .05, BH * .12
            dt.line([(BW * P1[0] + math.cos(a) * r0, BH * P1[1] + math.sin(a) * r0 * .5), (BW * P1[0] + math.cos(a) * r1, BH * P1[1] + math.sin(a) * r1 * .5)], fill=(132, 104, 196, 150), width=int(BH * .008))
    cv.alpha_composite(T)
    obj = A.layer()
    def chirik():
        return yarko.defringe(yarko.pop(sprite(os.path.join(el, 'g6_Чирик_smeh.png'), tk=0), bri=1.06, sat=1.18, con=1.08))
    items = [dict(name='Чирик', im=chirik(), cx=CX, bottom=CB, h=CH, dx=.02, dy=.01, minh=.92, rot=2, ff=.5),
             dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .83)), bottom=float(os.environ.get('V6_TB', 1.05)), h=float(os.environ.get('V6_TH', .86)), dx=.03, dy=.03, minh=.86, rot=-2, ff=.5),
             dict(name='Пик', im=spr('Пик', 'right_lupa_0_9'), cx=float(os.environ.get('V6_PX', .13)), bottom=float(os.environ.get('V6_PB', .80)), h=float(os.environ.get('V6_PH', .50)), dx=.03, dy=.03, minh=.85, rot=-3)]
    order = ['OBJ', 'Пик', 'Чирик', 'Барсик']; rim = (255, 214, 160); rk = .5; SPX = (CX, CB - CH * 1.05)
elif N == 'sb50-52':   # сборник 50–52 (сб 19.12): синяя зимняя ночь, большая луна (51), посередине огромный снежок (52) и морковка (50) в тёплом сиянии, фонарик; Барсик крупно справа смеётся, Филя слева; надпись в одну строку. Запуск: python3 v6.py sb50-52 el/sb50 out/sb50-52.jpg
    SER, LINES, MW, BASE, WHERE = os.environ.get('V6_PILL', '25 МИНУТ'), ['3 СЕРИИ ПОДРЯД!'], float(os.environ.get('V6_MW', .80)), 110, 'wide'; wide_banner()
    cv = yarko.bright_scene(el, 'winter_night', zoom=(0.55, 0.36, 1.30), sky=False, sun=None, blur=2.4)
    sky(cv, [(10, 18, 84), (24, 44, 140), (48, 84, 196), (96, 130, 226), (160, 180, 245)], h0=.58, a0=255, stars=120, seed=50)
    MX, MY, MR = .555, .165, .115; glow(cv, MX, MY, .34, col=(200, 220, 255), a=150); glow(cv, MX, MY, .17, col=(250, 248, 225), a=210)
    L = A.layer(); d = ImageDraw.Draw(L); r = MR * BH; d.ellipse([MX * BW - r, MY * BH - r, MX * BW + r, MY * BH + r], fill=(255, 246, 205, 255))
    for (u, v, q) in ((-.3, -.2, .22), (.28, .12, .16), (-.05, .38, .12)): rr = q * r; d.ellipse([MX * BW + u * r - rr, MY * BH + v * r - rr, MX * BW + u * r + rr, MY * BH + v * r + rr], fill=(238, 228, 192, 255))
    cv.alpha_composite(L); L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(int(BH * .50), BH, 3): t = (y - BH * .50) / (BH * .50); d.rectangle([0, y, BW, y + 3], fill=(150, 186, 250, int(60 + 60 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S)))
    glow(cv, .47, .56, .40, col=(190, 222, 255), a=190); glow(cv, .47, .56, .22, col=(240, 248, 255), a=170)   # сияние снежное: жёлтое на синем выходило серым
    LX, LY = .325, .60; glow(cv, LX, LY, .16, col=(255, 190, 90), a=235)
    V = lambda k: next(os.path.join(el, f) for f in (f'v_{k}_GLAVNOE.png', f'v_{k}.png') if os.path.exists(os.path.join(el, f)))
    obj = A.layer(); paste_h(obj, V('snowball'), .30, .455, .74, rot=-8, bri=1.0, sat=1.05); rnd = random.Random(52); D = A.layer(); dd = ImageDraw.Draw(D)
    for i in range(120):   # крошки снежка (52)
        t = rnd.random(); x, y = .455 + rnd.gauss(0, .06 + .05 * t), .715 + t * .07; r = S * rnd.uniform(2.2, 6); dd.ellipse([x * BW - r, y * BH - r, x * BW + r, y * BH + r], fill=(150, 176, 236, 210)); dd.ellipse([x * BW - r * .8, y * BH - r * .9, x * BW + r * .8, y * BH + r * .7], fill=(255, 255, 255, 250))
    obj.alpha_composite(D); paste_h(obj, V('carrot'), .40, .592, .77, rot=-16, bri=1.08, sat=1.4)
    paste_h(obj, V('lantern'), .30, LX, .78, rot=5, bri=1.15, sat=1.25); G = A.layer(); d = ImageDraw.Draw(G)
    for (rr, a) in ((.07, 80), (.047, 130), (.028, 200), (.015, 245)): d.ellipse([(LX - rr * .8) * BW, (.655 - rr) * BH, (LX + rr * .8) * BW, (.655 + rr) * BH], fill=(255, 222, 140, a))
    obj.alpha_composite(G.filter(ImageFilter.GaussianBlur(6 * S)))
    items = [dict(name='Барсик', im=barsik(), cx=.815, bottom=1.05, h=.90, dx=.03, dy=.03, minh=.88, rot=-2, ff=.5),
             dict(name='Филя', im=spr('Филя', 'right_cheer_0_9'), cx=.155, bottom=1.02, h=.74, dx=.02, dy=.04, minh=.86, rot=2)]
    order = ['OBJ', 'Филя', 'Барсик']; SPX = (.49, .40); rim = (214, 230, 255); rk = .6
elif N == 'sb-rn':   # 25.12.2026 сборник «Рождество и Новый год с Барсиком» (вс 27.12 06:00): вечерняя комната под сине-сиреневым светом, слева большая наряженная ёлка, в центре подарок и ёлочный шар в золотом сиянии, Барсик крупно справа смеётся, Рон слева у ёлки ликует; надпись в одну строку во всю ширину, плашка «5 СЕРИЙ». Запуск: python3 v6.py sb-rn el/83 out/sb-rn.jpg (шар — v_bauble из el/74)
    SER, LINES, MW, BASE, WHERE = os.environ.get('V6_PILL', '5 СЕРИЙ'), os.environ.get('V6_LINES', 'РОЖДЕСТВО И НОВЫЙ ГОД!').split('|'), float(os.environ.get('V6_MW', .90)), int(os.environ.get('V6_BASE', 112)), 'wide'
    wide_banner(); snow = False
    cv = yarko.bright_scene(el, next(k for k in ('room_evening', 'room_day') if has(k)), zoom=(0.50, 0.36, 1.26), sky=False, sun=None, blur=3.0)
    L = A.layer(); d = ImageDraw.Draw(L)
    for y in range(0, int(BH * .95), 3): t = y / (BH * .95); d.rectangle([0, y, BW, y + 3], fill=grad([(26, 30, 150), (70, 50, 200), (150, 80, 210)], t) + (int(float(os.environ.get('V6_FA', 215)) * (1 - t) ** .75),))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(10 * S)))
    HX, HB, HH = float(os.environ.get('V6_HX', .50)), float(os.environ.get('V6_HB', .76)), float(os.environ.get('V6_HH', .36))
    obj = A.layer(); elka(obj, float(os.environ.get('V6_EX', .19)), .86, float(os.environ.get('V6_EH', .74)), seed=27)
    glow(obj, HX, HB - HH * .45, .46, col=(255, 200, 90), a=175, soft=46); glow(obj, HX, HB - HH * .45, .26, col=(255, 246, 210), a=190, soft=32)
    GIFT = next(os.path.join(el, f) for f in ('v_gift_GLAVNOE.png', 'v_gift.png') if os.path.exists(os.path.join(el, f)))
    BAU = next(os.path.join(d_, f) for d_ in (el, os.path.join(os.path.dirname(el.rstrip('/')), '74')) for f in ('v_bauble_GLAVNOE.png', 'v_bauble.png') if os.path.exists(os.path.join(d_, f)))
    paste_h(obj, GIFT, HH, HX - float(os.environ.get('V6_GX', .045)), HB, rot=-7, bri=1.12, sat=1.32)
    paste_h(obj, BAU, HH * float(os.environ.get('V6_BK', .66)), HX + float(os.environ.get('V6_BX', .10)), HB - .01, rot=8, bri=1.10, sat=1.30)
    items = [dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .82)), bottom=float(os.environ.get('V6_TB', 1.05)), h=float(os.environ.get('V6_TH', .88)), dx=.03, dy=.03, minh=.86, rot=-2, ff=.5),
             dict(name='Рон', im=spr('Рон', 'right_cheer_0_9'), cx=float(os.environ.get('V6_RX', .17)), bottom=1.02, h=float(os.environ.get('V6_RH', .62)), dx=.03, dy=.04, minh=.85, rot=3)]
    order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 226, 190); rk = .55
    SPX = (HX, HB - HH * .95)
elif N == '87':   # 26.12.2026 «двое» (Первая звезда, 06.01): зимний вечер, небо густо-синее → фиолетовое → розово-золотой закат; вверху по центру одна большая первая звезда в тёплом сиянии с лучами, рядом крошечные бледные; Рон крупно слева ликует, Барсик крупно справа смеётся, между ними внизу тёплый фонарик; надпись во всю ширину. Запуск: python3 v6.py 87 el/87 out/87.jpg
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 87', os.environ.get('V6_LINES', 'ПЕРВАЯ ЗВЕЗДА?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, next(k for k in ('winter_evening', 'winter_day') if has(k)), zoom=(0.62, 0.36, 1.34), sky=False, sun=None, blur=2.8)
    sky(cv, [(12, 16, 84), (34, 34, 138), (92, 48, 166), (196, 84, 160), (255, 150, 120), (255, 200, 110)], h0=.62, a0=255)
    L = A.layer(); d = ImageDraw.Draw(L)   # вверху — ещё гуще: ёлки и дымка не спорят со звездой
    for y in range(0, int(BH * .55), 3): t = y / (BH * .55); d.rectangle([0, y, BW, y + 3], fill=(14, 16, 82, int(170 * (1 - t) ** 1.3)))
    cv.alpha_composite(L)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег — сиреневый, не белое на белом
    for y in range(int(BH * .50), BH, 3): t = (y - BH * .50) / (BH * .50); d.rectangle([0, y, BW, y + 3], fill=(112, 88, 200, int(75 + 65 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S)))
    SX, SY, SH = float(os.environ.get('V6_SX', .50)), float(os.environ.get('V6_SY', .27)), float(os.environ.get('V6_SH', .30))
    L = A.layer(); d = ImageDraw.Draw(L); rnd = random.Random(87)   # крошечные бледные звёздочки
    for (x, y) in ((.29, .10), (.37, .30), (.335, .46), (.64, .09), (.69, .25), (.62, .44), (.24, .04), (.73, .05)):
        r = S * rnd.uniform(2.2, 3.8); d.ellipse([x * BW - r, y * BH - r, x * BW + r, y * BH + r], fill=(235, 236, 255, rnd.randint(150, 215)))
    cv.alpha_composite(L)
    glow(cv, SX, SY, .32, col=(255, 176, 110), a=105, soft=50); glow(cv, SX, SY, .21, col=(255, 224, 135), a=225, soft=32); glow(cv, SX, SY, .14, col=(255, 250, 220), a=255, soft=20)
    L = A.layer(); d = ImageDraw.Draw(L); px, py = SX * BW, SY * BH   # 8 лучей: 4 длинных и 4 коротких
    for k in range(8):
        a_ = math.pi * k / 4; ln = BH * ((.27 if k == 6 else .22 if k == 2 else .26) if k % 2 == 0 else .18); w = BH * (.022 if k % 2 == 0 else .015)
        d.polygon([(px + math.cos(a_) * ln, py + math.sin(a_) * ln), (px - math.sin(a_) * w, py + math.cos(a_) * w), (px + math.sin(a_) * w, py - math.cos(a_) * w)], fill=(255, 244, 190, 250))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(5 * S))); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(1 * S)))
    L = A.layer(); ImageDraw.Draw(L).ellipse([BW * .455, BH * .725, BW * .545, BH * .765], fill=(60, 30, 110, 150)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(5 * S)))   # тень под фонарём
    obj = A.layer()
    paste_h(obj, os.path.join(el, 'v_star_GLAVNOE.png'), SH, SX, SY + SH * .52, rot=0, bri=1.30, sat=1.15)
    LX, LY = .50, .745; glow(cv, LX, LY - .09, .17, col=(255, 180, 80), a=225)
    paste_h(obj, os.path.join(el, 'v_lantern.png'), .22, LX, LY, rot=3, bri=1.25, sat=1.25)
    G = A.layer(); d = ImageDraw.Draw(G)
    for (rr, a) in ((.04, 90), (.026, 160), (.013, 240)): d.ellipse([(LX - rr * .6) * BW, (LY - .075 - rr) * BH, (LX + rr * .6) * BW, (LY - .075 + rr) * BH], fill=(255, 220, 130, a))
    obj.alpha_composite(G.filter(ImageFilter.GaussianBlur(6 * S)))
    items = [dict(name='Рон', im=spr('Рон', 'right_cheer_0_9'), cx=float(os.environ.get('V6_RX', .19)), bottom=1.04, h=float(os.environ.get('V6_RH', .86)), dx=.04, dy=.03, minh=.86, rot=3),
             dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .82)), bottom=float(os.environ.get('V6_TB', 1.06)), h=float(os.environ.get('V6_TH', .88)), dx=.04, dy=.03, minh=.86, rot=-2, ff=.5)]
    order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 206, 160); rk = .55; SPX = (SX, SY)
elif N == '88':   # 28.12.2026 «у вещи — шествие» (С Рождеством, 07.01): розово-золотой зимний вечер; слева большая рождественская звезда на палочке в тёплом сиянии — её несёт Топа; посередине Рон ликует, справа Барсик крупно смеётся; между ними колокольчик звенит; надпись во всю ширину. Запуск: python3 v6.py 88 el/88 out/88.jpg
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 88', os.environ.get('V6_LINES', 'С РОЖДЕСТВОМ!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, next(k for k in ('winter_evening', 'winter_day') if has(k)), zoom=(0.55, 0.36, 1.30), sky=False, sun=None, blur=2.8)
    sky(cv, [(46, 30, 128), (118, 58, 176), (214, 96, 170), (255, 156, 120), (255, 206, 128)], h0=.62, a0=255)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег — розово-сиреневый, не белое на белом
    for y in range(int(BH * .50), BH, 3): t = (y - BH * .50) / (BH * .50); d.rectangle([0, y, BW, y + 3], fill=(168, 92, 186, int(60 + 60 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S)))
    SX, SY, SH = float(os.environ.get('V6_SX', .335)), float(os.environ.get('V6_SY', .30)), float(os.environ.get('V6_SH', .27))
    glow(cv, SX, SY, .30, col=(255, 170, 110), a=110, soft=48); glow(cv, SX, SY, .19, col=(255, 222, 135), a=225, soft=30); glow(cv, SX, SY, .12, col=(255, 250, 220), a=255, soft=18)
    obj = A.layer(); d = ImageDraw.Draw(obj)   # палочка: от звезды вниз к лапам Топы
    x0, y0, x1, y1 = SX * BW, (SY + SH * .30) * BH, (SX + .035) * BW, .86 * BH; w = BH * .020
    d.line([(x0, y0), (x1, y1)], fill=(92, 50, 22, 255), width=int(w + 6 * S)); d.line([(x0, y0), (x1, y1)], fill=(196, 120, 56, 255), width=int(w)); d.line([(x0 - w * .2, y0), (x1 - w * .2, y1)], fill=(236, 178, 104, 255), width=int(w * .3))
    for (u, c) in ((.10, (230, 40, 60)), (.16, (40, 170, 80))):   # ленточки под звездой
        yy = y0 + (y1 - y0) * u; xx = x0 + (x1 - x0) * u
        d.polygon([(xx, yy), (xx - BH * .07, yy + BH * .03), (xx - BH * .05, yy + BH * .07)], fill=c + (255,)); d.polygon([(xx, yy), (xx + BH * .07, yy + BH * .035), (xx + BH * .045, yy + BH * .075)], fill=c + (255,))
    paste_h(obj, os.path.join(el, 'v_star.png'), SH, SX, SY + SH * .52, rot=-4, bri=1.30, sat=1.15)
    L = A.layer(); dl = ImageDraw.Draw(L); px, py = SX * BW, SY * BH   # лучи звезды
    for k in range(8):
        a_ = math.pi * k / 4 + .2; ln = BH * (.24 if k % 2 == 0 else .16); ww = BH * (.020 if k % 2 == 0 else .013)
        dl.polygon([(px + math.cos(a_) * ln, py + math.sin(a_) * ln), (px - math.sin(a_) * ww, py + math.cos(a_) * ww), (px + math.sin(a_) * ww, py - math.cos(a_) * ww)], fill=(255, 244, 190, 235))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(5 * S))); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(1 * S)))
    BX, BB, BHh = float(os.environ.get('V6_BX', .715)), float(os.environ.get('V6_BB', .50)), float(os.environ.get('V6_BHH', .15))
    glow(cv, BX, BB - BHh * .5, .12, col=(255, 210, 110), a=170, soft=30)
    paste_h(obj, os.path.join(el, 'v_bell.png'), BHh, BX, BB, rot=-18, bri=1.25, sat=1.25)
    G = A.layer(); dg = ImageDraw.Draw(G)   # дуги «дзинь» вокруг колокольчика
    for i, rr in enumerate((.11, .145)):
        for a0_ in (200, 290):
            box = [BX * BW - BH * rr, (BB - BHh * .55) * BH - BH * rr, BX * BW + BH * rr, (BB - BHh * .55) * BH + BH * rr]
            dg.arc(box, a0_, a0_ + 50, fill=(255, 255, 255, 255), width=int(BH * .012)); dg.arc(box, a0_ + 4, a0_ + 46, fill=(255, 200, 70, 255) if i == 0 else (255, 140, 60, 255), width=int(BH * .006))
    obj.alpha_composite(G)
    items = [dict(name='Топа', im=spr('Топа', 'right_cheer_0_9'), cx=float(os.environ.get('V6_PX', .31)), bottom=1.02, h=float(os.environ.get('V6_PH', .58)), dx=.03, dy=.03, minh=.86, rot=-2),
             dict(name='Рон', im=spr('Рон', 'left_cheer_0_9'), cx=float(os.environ.get('V6_RX', .57)), bottom=1.04, h=float(os.environ.get('V6_RH', .72)), dx=.04, dy=.03, minh=.86, rot=3),
             dict(name='Барсик', im=barsik(), cx=float(os.environ.get('V6_TX', .84)), bottom=float(os.environ.get('V6_TB', 1.06)), h=float(os.environ.get('V6_TH', .88)), dx=.04, dy=.03, minh=.86, rot=-2, ff=.5)]
    order = ['OBJ', 'Топа', 'Рон', 'Барсик']; rim = (255, 212, 170); rk = .55; SPX = (SX, SY)
elif N == '89':   # 29.12.2026 «находка» (Снег белый?!, 08.01): розово-золотое зимнее утро; с заснеженного карниза свисает огромная прозрачная сосулька в золотом сиянии (сквозь неё виден фон), рядом сияющий снежок из крошечных льдинок; Рон крупно справа удивлён и тянется к ним, Барсик слева смеётся; надпись во всю ширину. Запуск: python3 v6.py 89 el/89 out/89.jpg
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 89', os.environ.get('V6_LINES', 'СНЕГ БЕЛЫЙ?!').split('|'), float(os.environ.get('V6_MW', .80)), int(os.environ.get('V6_BASE', 122)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, next(k for k in ('winter_day', 'winter_evening') if has(k)), zoom=(0.50, 0.36, 1.28), sky=False, sun=None, blur=2.6)
    sky(cv, [(34, 46, 160), (84, 84, 200), (176, 110, 196), (255, 150, 140), (255, 206, 120)], h0=.62, a0=255)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег — сиренево-голубой, не белое на белом
    for y in range(int(BH * .50), BH, 3): t = (y - BH * .50) / (BH * .50); d.rectangle([0, y, BW, y + 3], fill=(120, 96, 200, int(85 + 70 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S)))
    IX, IY0, IY1, IW = float(os.environ.get('V6_IX', .435)), -.02, float(os.environ.get('V6_IY', .745)), float(os.environ.get('V6_IW', .094))   # ось, верх, кончик, полуширина сосульки
    KX, KY, KH = float(os.environ.get('V6_KX', .605)), float(os.environ.get('V6_KY', .735)), float(os.environ.get('V6_KH', .35))   # снежок: центр, низ, высота
    glow(cv, IX, .34, .36, col=(255, 190, 80), a=200, soft=48); glow(cv, IX, .34, .20, col=(255, 236, 160), a=215, soft=30)
    glow(cv, KX, KY - KH * .5, .27, col=(150, 205, 255), a=215, soft=36); glow(cv, KX, KY - KH * .5, .19, col=(255, 255, 250), a=240, soft=24)
    obj = A.layer()
    def side(sg):   # край сосульки: наплывы и сужение к кончику
        pts = []
        for i in range(121):
            u = i / 120; y = IY0 + (IY1 - IY0) * u
            w = IW * (1 - u) ** .78 * (1 + .13 * math.sin(u * 27 + sg * 1.3) * (1 - u * .5)) + .0045
            x = IX + .012 * math.sin(u * 4.2) + sg * w; pts.append((BW * x, BH * y))
        return pts
    ice = side(-1) + side(1)[::-1]
    M = Image.new('L', (BW, BH), 0); ImageDraw.Draw(M).polygon(ice, fill=255)
    # сквозь лёд виден фон — сдвинутый и увеличенный (преломление), чуть голубой
    bg_ = cv.convert('RGB'); ref = bg_.resize((int(BW * 1.22), int(BH * 1.08)), Image.LANCZOS).crop((int(BW * .16), int(BH * .05), int(BW * .16) + BW, int(BH * .05) + BH))
    ref = ImageEnhance.Brightness(ref).enhance(1.28); ref = Image.blend(ref, Image.new('RGB', ref.size, (170, 235, 255)), .22)
    body = ref.convert('RGBA'); body.putalpha(M); obj.alpha_composite(body)
    def inside(layer, blur):   # слой только внутри льда
        layer = layer.filter(ImageFilter.GaussianBlur(blur * S)); layer.putalpha(ImageChops.multiply(layer.split()[3], M)); obj.alpha_composite(layer)
    L = A.layer(); ImageDraw.Draw(L).line(side(-1), fill=(40, 130, 232, 225), width=int(26 * S), joint='curve'); inside(L, 8)   # толща у краёв — гуще
    L = A.layer(); ImageDraw.Draw(L).line(side(1), fill=(70, 160, 245, 225), width=int(30 * S), joint='curve'); inside(L, 9)
    eL, eR = side(-1), side(1); ys_ = np.array([q[1] for q in eL]); yy, xx = np.mgrid[0:BH, 0:BW]
    xl = np.interp(yy[:, 0], ys_, [q[0] for q in eL])[:, None]; xr = np.interp(yy[:, 0], ys_, [q[0] for q in eR])[:, None]; q_ = np.clip((xx - xl) / np.maximum(1, xr - xl), 0, 1)
    def grad_(col, al):
        g = np.zeros((BH, BW, 4), np.uint8); g[..., :3] = col; g[..., 3] = (np.clip(al, 0, 1) * 255).astype(np.uint8); g = Image.fromarray(g, 'RGBA'); g.putalpha(ImageChops.multiply(g.split()[3], M)); obj.alpha_composite(g)
    grad_((24, 84, 196), np.clip((q_ - .48) / .46, 0, 1) ** 1.2 * .80)   # тень вдоль правого края
    grad_((245, 253, 255), np.exp(-((q_ - .17) / .11) ** 2) * .85)   # широкий блик вдоль левого
    def stripe(k, u0, u1, w, col, sg=-1):
        e = side(sg); c = side(-sg); pts = []
        for i in range(int(u0 * 120), int(u1 * 120)): pts.append((e[i][0] + (c[i][0] - e[i][0]) * k, e[i][1]))
        L = A.layer(); ImageDraw.Draw(L).line(pts, fill=col, width=int(w * S), joint='curve'); inside(L, 1.5)
    stripe(.22, .08, .62, 17, (255, 255, 255, 245)); stripe(.20, .66, .80, 9, (255, 255, 255, 235)); stripe(.40, .12, .40, 5, (255, 255, 255, 215)); stripe(.16, .10, .55, 8, (255, 232, 150, 220), sg=1)
    d = ImageDraw.Draw(obj); d.line(ice + [ice[0]], fill=(22, 46, 130, 255), width=int(6 * S), joint='curve')
    d.line(side(-1)[8:112], fill=(230, 250, 255, 255), width=int(2.5 * S), joint='curve')
    # заснеженный карниз, с него свисают сосульки
    for (x, y1, w) in ((IX - .115, .185, .020), (IX + .112, .225, .022), (IX + .150, .135, .014)):
        p = [(BW * (x - w), BH * .03), (BW * (x + w), BH * .03), (BW * (x + .002), BH * y1)]
        d.polygon(p, fill=(185, 232, 255, 225)); d.line(p + [p[0]], fill=(36, 70, 160, 255), width=int(3.5 * S), joint='curve'); d.line([(BW * (x - w * .4), BH * .05), (BW * (x - w * .05), BH * (y1 * .72))], fill=(255, 255, 255, 250), width=int(4 * S))
    for (col, ex, y0_, y1_) in (((74, 34, 30, 255), 6, .0, .122), ((150, 84, 52, 255), 0, .0, .122), ((204, 130, 80, 255), 0, .094, .106)):   # деревянный край крыши — иначе снег читается как облако
        d.rounded_rectangle([BW * (IX - .190) - ex * S, BH * y0_ - ex * S, BW * (IX + .190) + ex * S, BH * y1_ + ex * S], radius=int(14 * S), fill=col)
    C = [(IX - .165 + .033 * i, .028 + .018 * math.sin(i * 2.1), .050 + .016 * math.sin(i * 1.7 + 1) + (.008 if 3 <= i <= 7 else 0)) for i in range(11)]
    for (col, ex, dy) in (((66, 66, 160, 255), 6 * S, 0), ((196, 206, 250, 255), 0, 0), ((255, 255, 255, 255), -9 * S, -.010)):
        for (x, y, r) in C: rr = r * BH + ex; d.ellipse([x * BW - rr, (y + dy) * BH - rr, x * BW + rr, (y + dy) * BH + rr], fill=col)
    # снежок: настоящий 3D-снежок движка (16:29 — без плоского круга и узоров): объём светом, голубая тень снизу
    S_ = A.layer(); paste_h(S_, os.path.join(el, 'v_snowball.png'), KH, KX, KY, bri=1.06, sat=1.15, con=1.10)
    sm = S_.split()[3]; bx0, by0, bx1, by1 = sm.getbbox(); rr = (by1 - by0) / 2; cx_, cy_ = (bx0 + bx1) / 2, (by0 + by1) / 2
    a_ = np.asarray(S_).astype(np.float32); yy, xx = np.mgrid[0:BH, 0:BW]; u = (xx - cx_) / rr; v = (yy - cy_) / rr
    nz = np.sqrt(np.clip(1 - u * u - v * v, 0, 1)); lit = np.clip(-.42 * u - .58 * v + .70 * nz, 0, 1)
    k = np.clip((.92 - lit) / .80, 0, 1)[..., None]   # 0 — на свету, 1 — в тени
    a_[..., :3] = a_[..., :3] * (1 - k) + a_[..., :3] * np.array([.58, .72, .97], np.float32) * k
    hl = (np.clip(-.40 * u - .55 * v + .73 * nz, 0, 1) ** 9)[..., None]; a_[..., :3] += (255 - a_[..., :3]) * hl * .85
    rs = np.random.RandomState(89); bump = np.zeros((BH, BW), np.float32)   # снежная крупка: мелкие бугорки со светом слева сверху, рыхлый край
    for sig, amp in ((3.0, 1.0), (8.0, 1.0)):
        n_ = ndimage.gaussian_filter(rs.rand(BH, BW).astype(np.float32), sig * S); em = n_ - np.roll(n_, (int(sig * S), int(sig * S)), (0, 1)); bump += amp * em / (em.std() + 1e-6)
    a_[..., :3] += (bump * 7.0)[..., None]
    dx_ = ndimage.gaussian_filter(rs.rand(BH, BW).astype(np.float32), 4 * S) - .5; dy_ = ndimage.gaussian_filter(rs.rand(BH, BW).astype(np.float32), 4 * S) - .5
    amp = 4.5 * S; co = [np.clip(yy + dy_ / (dy_.std() + 1e-6) * amp * .6, 0, BH - 1), np.clip(xx + dx_ / (dx_.std() + 1e-6) * amp * .6, 0, BW - 1)]
    a_ = np.dstack([ndimage.map_coordinates(a_[..., c_], co, order=1) for c_ in range(4)])
    S_ = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8), 'RGBA')
    R_ = A.layer(); dr = ImageDraw.Draw(R_)   # снежок сияет: лучи во все стороны — свет отскакивает
    for k in range(14):
        a_ = math.tau * k / 14 + .1; r0, r1 = rr * 1.10, rr * (1.62 if k % 2 == 0 else 1.38); w = rr * .07
        p0 = (cx_ + math.cos(a_) * r0, cy_ + math.sin(a_) * r0); p1 = (cx_ + math.cos(a_) * r1, cy_ + math.sin(a_) * r1)
        dr.polygon([(p0[0] - math.sin(a_) * w, p0[1] + math.cos(a_) * w), p1, (p0[0] + math.sin(a_) * w, p0[1] - math.cos(a_) * w)], fill=(255, 250, 205, 255))
    cv.alpha_composite(R_.filter(ImageFilter.GaussianBlur(4 * S))); cv.alpha_composite(R_.filter(ImageFilter.GaussianBlur(1 * S)))
    obj.alpha_composite(S_); d = ImageDraw.Draw(obj)
    def zv(x, y, s, col):   # радужная искорка
        px, py = x * BW, y * BH; s *= BH; P = [(px + (s if k % 2 == 0 else s * .22) * math.sin(math.pi * k / 4), py - (s if k % 2 == 0 else s * .22) * math.cos(math.pi * k / 4)) for k in range(8)]
        G_ = A.layer(); ImageDraw.Draw(G_).ellipse([px - s, py - s, px + s, py + s], fill=col + (170,)); obj.alpha_composite(G_.filter(ImageFilter.GaussianBlur(8 * S)))
        dd = ImageDraw.Draw(obj); dd.polygon(P, fill=col + (255,)); dd.ellipse([px - s * .17, py - s * .17, px + s * .17, py + s * .17], fill=(255, 255, 255, 255))
    for (x, y, s, c) in ((IX - .078, .21, .040, (255, 110, 120)), (IX + .082, .30, .050, (255, 225, 80)), (IX - .062, .43, .032, (110, 240, 150)), (IX + .052, .53, .030, (110, 210, 255)), (IX - .030, .66, .026, (230, 140, 255)),
                         (KX - .075, KY - KH * .98, .038, (255, 255, 235)), (KX + .085, KY - KH * .86, .030, (255, 225, 80)), (KX + .012, KY - KH * 1.20, .024, (255, 255, 255))): zv(x, y, s, c)
    def ron():   # удивлённый Рон из элементов серии (тянется лапой влево)
        im = yarko.defringe(yarko.pop(sprite(os.path.join(el, 'g2_Рон_udiv.png'), tk=0), bri=1.07, sat=1.20, con=1.08), 2)
        return im.transpose(Image.FLIP_LEFT_RIGHT)
    items = [dict(name='Рон', im=ron(), cx=float(os.environ.get('V6_RX', .825)), bottom=float(os.environ.get('V6_RB', 1.06)), h=float(os.environ.get('V6_RH', .90)), dx=.04, dy=.03, minh=.90, rot=3),
             dict(name='Барсик', im=barsik(flip=True), cx=float(os.environ.get('V6_TX', .175)), bottom=float(os.environ.get('V6_TB', 1.06)), h=float(os.environ.get('V6_TH', .83)), dx=.04, dy=.04, minh=.90, rot=2, ff=.5)]
    order = ['OBJ', 'Рон', 'Барсик']; rim = (255, 214, 170); rk = .55; SPX = (KX + .03, KY - KH * .8)
elif N == '90':   # 31.12.2026 «один крупно» (Волшебные усы?!, 09.01): сиренево-золотой зимний вечер; Барсик крупно справа смеётся, его усы — золотые светящиеся линии с искорками и дугами ветерка (рисуются после героев); Рон поменьше слева удивлён и тянет лапу к усам; надпись во всю ширину. Запуск: python3 v6.py 90 el/90 out/90.jpg
    SER, LINES, MW, BASE, WHERE = 'СЕРИЯ 90', os.environ.get('V6_LINES', 'ВОЛШЕБНЫЕ УСЫ?!').split('|'), float(os.environ.get('V6_MW', .84)), int(os.environ.get('V6_BASE', 120)), 'wide'
    wide_banner(); snow = True
    cv = yarko.bright_scene(el, next(k for k in ('winter_evening', 'winter_day') if has(k)), zoom=(0.52, 0.34, 1.30), sky=False, sun=None, blur=2.8)
    sky(cv, [(46, 22, 128), (112, 44, 170), (214, 78, 176), (255, 132, 128), (255, 202, 92)], h0=.64, a0=255, stars=26, seed=90)
    L = A.layer(); d = ImageDraw.Draw(L)   # снег — сиреневый, не белое на белом
    for y in range(int(BH * .46), BH, 3): t = (y - BH * .46) / (BH * .54); d.rectangle([0, y, BW, y + 3], fill=(124, 72, 188, int(120 + 70 * t)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S)))
    TX = float(os.environ.get('V6_TX', .655))
    glow(cv, TX, .42, .40, col=(255, 188, 84), a=190, soft=48); glow(cv, TX, .50, .22, col=(255, 232, 160), a=150, soft=34)
    glow(cv, .20, .62, .24, col=(255, 170, 110), a=130, soft=40); glow(cv, .93, .60, .18, col=(255, 190, 90), a=150, soft=34)
    obj = A.layer()
    def ron():   # удивлённый Рон из элементов серии тянет лапу вправо — к усам
        return yarko.defringe(yarko.pop(sprite(os.path.join(el, 'g2_Рон_udiv.png'), tk=0), bri=1.05, sat=1.20, con=1.08), 2)
    items = [dict(name='Барсик', im=barsik(), cx=TX, bottom=float(os.environ.get('V6_TB', 1.103)), h=float(os.environ.get('V6_TH', 1.03)), dx=.01, dy=.01, minh=.97, rot=-2, ff=.5),
             dict(name='Рон', im=ron(), cx=float(os.environ.get('V6_RX', .245)), bottom=float(os.environ.get('V6_RB', 1.04)), h=float(os.environ.get('V6_RH', .72)), dx=.03, dy=.03, minh=.90, rot=-4)]
    order = ['Рон', 'Барсик']; rim = (255, 214, 170); rk = .55
else:
    sys.exit('нет схемы для серии ' + N)
import random
SER = os.environ.get('V6_SER', SER)   # 16.12.2026: другой номер на той же обложке (перенумерация 55–62)
lg, pl, bn = zones(SER, LINES, MW, BASE, WHERE)
forbid_face = zone_mask([grow(lg), grow(pl), grow(bn)]); forbid_body = zone_mask([grow(lg, 0), grow(pl, 0)])
om = np.asarray(obj.split()[3].resize((GW, GH))) > 40
if om_extra is not None: om = om | om_extra   # то, что нельзя закрывать героями, но что не в obj (рисунок на стекле у 62)
res = solve(items, forbid_face, forbid_body, om); R = {r['name']: r for r in res}
for r in res: print(r['name'], 'cx %.3f bottom %.3f h %.3f наложение %.3f лицо закрыто %.3f' % (r['cx'], r['bottom'], r['h'], r['overlap'], r['face_hidden']))
if N in ('65', '65b'):   # золотой ключик заводной игрушки из спины Барсика (в слой вещей — под Барсиком); вокруг — дуги «крутится»
    r = R['Барсик']; bb = r['im'].getbbox() or (0, 0, r['im'].width, r['im'].height)
    wf = r['h'] * (bb[2] - bb[0]) / (bb[3] - bb[1]) * BH / BW   # ширина Барсика — доля кадра
    sgn = 1 if N == '65' else -1   # 65: смотрит влево — спина справа; 65b: наоборот
    KX = r['cx'] + sgn * wf * float(os.environ.get('V6_KX', .56)); KY = r['bottom'] - r['h'] * float(os.environ.get('V6_KY', .40)); KS = BH * float(os.environ.get('V6_KS', .10))
    kx, ky = BW * KX, BH * KY
    K = A.layer(); dk = ImageDraw.Draw(K)
    gold, dark, hi_ = (255, 196, 40, 255), (150, 92, 10, 255), (255, 240, 170, 255)
    sx0 = kx - sgn * KS * 1.6; dk.rounded_rectangle([min(sx0, kx), ky - KS * .16, max(sx0, kx), ky + KS * .16], radius=int(KS * .1), fill=gold, outline=dark, width=int(KS * .07))   # стержень уходит в спину
    for dy_ in (-1, 1):   # два «ушка» ключа — как у бабочки
        cx_, cy_ = kx + sgn * KS * .62, ky + dy_ * KS * .58
        dk.ellipse([cx_ - KS * .62, cy_ - KS * .55, cx_ + KS * .62, cy_ + KS * .55], fill=gold, outline=dark, width=int(KS * .08))
        dk.ellipse([cx_ - KS * .16, cy_ - KS * .13, cx_ + KS * .16, cy_ + KS * .13], fill=(150, 92, 10, 255))
        dk.ellipse([cx_ - KS * .45, cy_ - KS * .40, cx_ - KS * .10, cy_ - KS * .18], fill=hi_)   # блик
    dk.ellipse([kx - KS * .26, ky - KS * .26, kx + KS * .26, ky + KS * .26], fill=gold, outline=dark, width=int(KS * .07))   # втулка
    for i, rr in enumerate((1.75, 2.15)):   # дуги «ключ крутится»
        box = [kx + sgn * KS * .55 - KS * rr, ky - KS * rr, kx + sgn * KS * .55 + KS * rr, ky + KS * rr]
        a0, a1 = ((-60, 20) if sgn > 0 else (160, 240))
        dk.arc(box, a0, a1, fill=(255, 255, 255, 255), width=int(KS * .14)); dk.arc(box, a0 + 4, a1 - 4, fill=(255, 140, 60, 255) if i == 0 else (255, 205, 70, 255), width=int(KS * .07))
    sh = Image.new('RGBA', K.size, (0, 0, 0, 0)); sh.paste((60, 30, 10, 120), (int(6 * S), int(8 * S)), K.split()[3].filter(ImageFilter.GaussianBlur(6 * S)))
    obj.alpha_composite(sh); obj.alpha_composite(K); SPX = (KX + sgn * .04, KY - .10)
if N == '84':   # коробка вокруг Барсика: задний клапан и тёмная внутренность — под Барсиком (в слой вещей)
    r = R['Барсик']; bb = r['im'].getbbox(); sc_ = r['h'] * BH / (bb[3] - bb[1]); wf = (bb[2] - bb[0]) * sc_ / BW
    TOP = r['bottom'] - r['h'] * float(os.environ.get('V6_KT', .34))   # верх передней стенки — по шарфику
    X0, X1 = r['cx'] - wf * float(os.environ.get('V6_KL', .78)), r['cx'] + wf * float(os.environ.get('V6_KR', .70)); DX, DY = .045, .055   # передняя стенка; сдвиг задней кромки (вид чуть справа сверху)
    KB = dict(X0=X0, X1=X1, TOP=TOP, DX=DX, DY=DY); P_ = lambda pts: [(BW * x, BH * y) for x, y in pts]
    B = A.layer(); d = ImageDraw.Draw(B); ol = (104, 58, 22, 255); w_ = int(5 * S)
    d.polygon(P_([(X0 + DX, TOP - DY), (X1 + DX, TOP - DY), (X1 + DX - .02, TOP - DY - .17), (X0 + DX + .03, TOP - DY - .16)]), fill=(226, 168, 98, 255), outline=ol, width=w_)   # задний клапан стоит
    d.polygon(P_([(X0, TOP), (X0 + DX, TOP - DY), (X1 + DX, TOP - DY), (X1, TOP)]), fill=(96, 56, 24, 255), outline=ol, width=w_)   # внутри темно
    obj.alpha_composite(B); SPX = (X1 + .06, TOP - .22)
if snow: yarko.flurries(cv, n=26)
for k in order:
    if k == 'OBJ': cv.alpha_composite(obj); sostav.sparkle(cv, SPX[0], SPX[1], .2, n=9, seed=5)
    else: draw_hero(cv, R[k], rim=rim, rk=rk, shadow=.30)
if N == '90':   # волшебные усы: золотые светящиеся линии поверх усов Барсика, искорки на кончиках, дуги ветерка
    r = R['Барсик']; W0, H0_ = r['im'].size; k_ = BH * r['h'] / H0_; a_ = math.radians(r.get('rot', 0))
    rh = W0 * k_ * abs(math.sin(a_)) + H0_ * k_ * abs(math.cos(a_)); ox, oy = BW * r['cx'], BH * r['bottom'] - rh / 2
    def M_(X, Y):   # точка по вырезке лица (×3, от 20 % высоты спрайта) → пиксели кадра
        dx, dy = (X / 3 - W0 / 2) * k_, (Y / 3 + int(H0_ * .2) - H0_ / 2) * k_
        return (ox + dx * math.cos(a_) + dy * math.sin(a_), oy - dx * math.sin(a_) + dy * math.cos(a_))
    W = (((540, 655), (330, 630), (110, 645)), ((505, 668), (300, 662), (60, 697)), ((530, 688), (310, 695), (85, 755)), ((520, 720), (300, 770), (72, 855)),
         ((745, 665), (950, 665), (1165, 706)), ((810, 688), (1000, 700), (1215, 766)), ((780, 705), (980, 745), (1182, 822)), ((765, 737), (960, 815), (1185, 922)))
    lines, tips = [], []
    for n_, (p0, pm, p2) in enumerate(W):
        c = (2 * pm[0] - (p0[0] + p2[0]) / 2, 2 * pm[1] - (p0[1] + p2[1]) / 2)   # квадратичная кривая через середину уса, чуть длиннее самого уса
        P = [M_(*[(1 - t) ** 2 * p0[j] + 2 * (1 - t) * t * c[j] + t * t * p2[j] for j in (0, 1)]) for t in [i / 40 * (1.40, 1.22, 1.34, 1.14)[n_ % 4] for i in range(41)]]
        lines.append(P); tips.append(P[-1])
    def stroke(P, w0, w1, col, al, blur=0):   # линия, сужающаяся к кончику
        L = A.layer(); d = ImageDraw.Draw(L); n = len(P)
        for i in range(n - 1):
            w = (w0 + (w1 - w0) * i / (n - 1)) * S; d.line([P[i], P[i + 1]], fill=col + (al,), width=max(1, int(w))); x, y = P[i + 1]; d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col + (al,))
        if blur: L = L.filter(ImageFilter.GaussianBlur(blur * S))
        cv.alpha_composite(L)
    for P in lines: stroke(P, 14, 18, (255, 172, 20), 175, 8)
    for P in lines: stroke(P, 5.4, 3.4, (214, 120, 0), 230)
    for P in lines: stroke(P, 4.0, 2.4, (255, 226, 70), 255); stroke(P, 1.6, 1.0, (255, 255, 224), 255)
    def zv(x, y, s):   # золотая искорка
        s *= BH; G_ = A.layer(); ImageDraw.Draw(G_).ellipse([x - s, y - s, x + s, y + s], fill=(255, 196, 50, 200)); cv.alpha_composite(G_.filter(ImageFilter.GaussianBlur(7 * S)))
        P = [(x + (s if k % 2 == 0 else s * .22) * math.sin(math.pi * k / 4), y - (s if k % 2 == 0 else s * .22) * math.cos(math.pi * k / 4)) for k in range(8)]
        d = ImageDraw.Draw(cv); d.line(P + [P[0]], fill=(226, 128, 0, 255), width=int(2 * S), joint='curve'); d.polygon(P, fill=(255, 232, 80, 255)); d.ellipse([x - s * .2, y - s * .2, x + s * .2, y + s * .2], fill=(255, 255, 255, 255))
    for i, (x, y) in enumerate(tips): zv(x, y, (.046, .028, .040, .030)[i % 4])
    def veter(x0, y0, x1, y1, amp, sg):   # лёгкая дуга ветерка: волна от кончиков наружу с завитком на конце (доли кадра)
        P = [(BW * (x0 + (x1 - x0) * i / 40), BH * (y0 + (y1 - y0) * i / 40 - amp * math.sin(math.pi * i / 40))) for i in range(41)]
        (xa, ya), (x, y) = P[-4], P[-1]; t = math.atan2(y - ya, x - xa); r2 = BH * .030; turn = -sg
        qx, qy = x + math.cos(t + turn * math.pi / 2) * r2, y + math.sin(t + turn * math.pi / 2) * r2
        P += [(qx + math.cos(t - turn * math.pi / 2 + turn * math.radians(10 * i)) * r2 * (1 - i / 55), qy + math.sin(t - turn * math.pi / 2 + turn * math.radians(10 * i)) * r2 * (1 - i / 55)) for i in range(1, 30)]
        stroke(P, 9, 18, (90, 205, 255), 165, 6); stroke(P, 2.5, 7.5, (228, 250, 255), 250)
    for sg in (-1, 1):
        q = tips[:4] if sg < 0 else tips[4:]; mx = sum(p[0] for p in q) / 4 / BW; my = sum(p[1] for p in q) / 4 / BH
        veter(mx - sg * .012, my - .105, mx + sg * .088, my - .150, .050, sg)
        veter(mx + sg * .028, my - .006, mx + sg * .125, my - .022, .034, sg)
        veter(mx - sg * .002, my + .085, mx + sg * .074, my + .070, -.022, sg)
if N in ('46', '46b'):   # облака пара рисуем после героев: из открытого рта, вбок, растут и светлеют (как «пых» в серии)
    def puff(cv, x, y, r, k=1.0):
        L = A.layer(); d = ImageDraw.Draw(L)
        C = [(0, 0, 1), (-.62, .18, .68), (.6, .2, .7), (-.25, -.42, .72), (.3, -.4, .66), (-.95, -.12, .5), (.95, -.05, .5)]
        for (u, v, q) in C: rr = r * q * BH + 5 * S; d.ellipse([x * BW + u * r * BH - rr, y * BH + v * r * BH - rr, x * BW + u * r * BH + rr, y * BH + v * r * BH + rr], fill=(112, 146, 200, int(215 * k)))
        L = L.filter(ImageFilter.GaussianBlur(2 * S)); cv.alpha_composite(L)
        L = A.layer(); d = ImageDraw.Draw(L)
        for (u, v, q) in C: rr = r * q * BH; d.ellipse([x * BW + u * r * BH - rr, y * BH + v * r * BH - rr, x * BW + u * r * BH + rr, y * BH + v * r * BH + rr], fill=(250, 252, 255, int(250 * k)))
        L = L.filter(ImageFilter.GaussianBlur(1.2 * S)); cv.alpha_composite(L)
        L = A.layer(); d = ImageDraw.Draw(L)   # голубая тень снизу
        for (u, v, q) in C: rr = r * q * BH * .8; d.ellipse([x * BW + u * r * BH - rr, y * BH + (v + q * .45) * r * BH - rr * .55, x * BW + u * r * BH + rr, y * BH + (v + q * .45) * r * BH + rr * .55], fill=(196, 214, 240, int(120 * k)))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(5 * S)))
    def mouth(nm, mirror):
        r = R[nm]; ux, uy, ar = MOUTH[nm]; wf = r['h'] * ar * (BH / BW); ux = 1 - ux if mirror else ux
        return r['cx'] + (ux - .5) * wf, r['bottom'] - (1 - uy) * r['h']
    mx, my = mouth(BIG, False); mx -= .012
    for (dx, dy, r) in ((-.035, .0, .032), (-.09, -.014, .055), (-.18, -.035, .088), (-.31, -.06, .125)): puff(cv, mx + dx, my + dy, r)
    sostav.sparkle(cv, mx - .28, my - .14, .16, n=7, seed=46)
    fx, fy = mouth(SMALL, True); fx += .008
    for (dx, dy, r) in ((.025, .0, .022), (.065, -.012, .036)): puff(cv, fx + dx, fy + dy, r, .95)
if N in ('54',):   # румянец: мягкие красные пятна на щеках по обе стороны от рта (рот — по MOUTH, как у 46)
    def mouth54(nm, mirror):
        r = R[nm]; ux, uy, ar = MOUTH[nm]; wf = r['h'] * ar * (BH / BW); ux = 1 - ux if mirror else ux
        return r['cx'] + (ux - .5) * wf, r['bottom'] - (1 - uy) * r['h'], wf
    for nm, mirror, kx, ky, kr in ((BIG, False, float(os.environ.get('B_KX', .30)), float(os.environ.get('B_KY', .045)), float(os.environ.get('B_KR', .085))),
                                   (SMALL, True, float(os.environ.get('S_KX', .26)), float(os.environ.get('S_KY', .03)), float(os.environ.get('S_KR', .075)))):
        mx, my, wf = mouth54(nm, mirror)
        for sx in (-1, 1):
            kxs = kx * (.42 if (sx < 0) != mirror else 1.0)   # лицо в три четверти: ближняя к носу щека ближе ко рту
            cx_, cy_, rr = float((mx + sx * kxs * wf) * BW), float((my - ky * R[nm]['h']) * BH), float(kr * wf * BW * (.85 if (sx < 0) != mirror else 1.0))
            L = A.layer(); d = ImageDraw.Draw(L)
            for i in range(10): q = 1 - i / 10; d.ellipse([cx_ - rr * q, cy_ - rr * q * .7, cx_ + rr * q, cy_ + rr * q * .7], fill=(255, 50, 85, int(40 + 15 * i)))
            cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(float(rr) * .35)))
if N in ('60', '60b'):   # голубые пузырьки воздуха между пёрышками — по краю Чирика (как на рисунке в серии)
    r = R['Чирик']; cx_, top_, hh = r['cx'], r['bottom'] - r['h'], r['h']; L = A.layer(); d = ImageDraw.Draw(L)
    for (u, v, q) in ((-.30, .30, .030), (.30, .26, .026), (-.36, .52, .024), (.36, .50, .028), (-.26, .72, .022), (.30, .74, .024), (-.08, .10, .020), (.16, .08, .018)):
        x0, y0, rr = (cx_ + u * hh * BH / BW) * BW, (top_ + v * hh) * BH, q * BH
        d.ellipse([x0 - rr, y0 - rr, x0 + rr, y0 + rr], fill=(150, 215, 255, 235), outline=(255, 255, 255, 255), width=int(3 * S))
        d.ellipse([x0 - rr * .5, y0 - rr * .55, x0 - rr * .1, y0 - rr * .15], fill=(255, 255, 255, 230))
    cv.alpha_composite(L)
if N in ('66', '66b'):   # живот бурчит: волнистые дуги «бур-р-р» по обе стороны живота Рона (после героев, поверх)
    r = R['Рон']; bb = r['im'].getbbox() or (0, 0, r['im'].width, r['im'].height)
    wf = r['h'] * (bb[2] - bb[0]) / (bb[3] - bb[1]) * BH / BW
    TY = r['bottom'] - r['h'] * float(os.environ.get('V6_TY', .44)); TX = r['cx']
    L = A.layer(); d = ImageDraw.Draw(L)
    for sx in (-1, 1):
        for i, (off, ln, al) in enumerate(((.52, .12, 255), (.66, .14, 235), (.80, .15, 200))):
            x0 = BW * (TX + sx * wf * off); pts = []
            for q in range(25):
                u = q / 24; y = BH * (TY - ln / 2 + ln * u); x = x0 + sx * BH * .022 * math.sin(u * math.pi * 3)
                pts.append((x, y))
            w = int(BH * (.026 - i * .004))
            d.line(pts, fill=(255, 255, 255, al), width=w + int(4 * S), joint='curve')
            d.line(pts, fill=((255, 130, 40) if i % 2 == 0 else (255, 200, 60)) + (al,), width=w, joint='curve')
    cv.alpha_composite(L)
if N in ('68', '68b'):   # мокрый нос Рона: белые блики на носу и голубые капельки рядом (после героев, поверх)
    r = R['Рон']; ux, uy, ar = MOUTH['Рон']; mirror = (N == '68b'); ux = 1 - ux if mirror else ux
    wf = r['h'] * ar * (BH / BW)
    NX = r['cx'] + (ux - .5) * wf + float(os.environ.get('V6_NDX', -.004)) * (-1 if mirror else 1); NY = r['bottom'] - (1 - uy) * r['h'] - float(os.environ.get('V6_NDY', .075)) * r['h']
    L = A.layer(); d = ImageDraw.Draw(L); x0, y0 = NX * BW, NY * BH; s_ = BH * r['h']
    for (u, v, q, a) in ((-.010, -.010, .013, 250), (.012, -.012, .008, 235), (.000, .006, .005, 210)):   # блики на носу
        rr = s_ * q; d.ellipse([x0 + u * s_ - rr, y0 + v * s_ - rr * .8, x0 + u * s_ + rr, y0 + v * s_ + rr * .8], fill=(255, 255, 255, a))
    sg = -1 if not mirror else 1
    for (u, v, q) in ((.065, -.025, .024), (.105, .010, .019), (.095, -.075, .015), (.135, -.035, .012)):   # капельки разлетаются от носа вбок-вверх (не вниз — иначе похоже на слёзы)
        cx_, cy_, rr = x0 + sg * u * s_, y0 + v * s_, s_ * q
        d.polygon([(cx_, cy_ - rr * 1.9), (cx_ - rr * .9, cy_ - rr * .2), (cx_ + rr * .9, cy_ - rr * .2)], fill=(120, 200, 255, 245))
        d.ellipse([cx_ - rr, cy_ - rr, cx_ + rr, cy_ + rr], fill=(120, 200, 255, 245), outline=(255, 255, 255, 255), width=int(3 * S))
        d.ellipse([cx_ - rr * .5, cy_ - rr * .55, cx_ - rr * .1, cy_ - rr * .15], fill=(255, 255, 255, 235))
    cv.alpha_composite(L)
if N in ('69', '69b'):   # ниточка от узелка шарика к лапе Рона (поверх) и чёрточки «вверх» под шариком
    r = R['Рон']; im_ = r['im']; a_ = np.asarray(im_.split()[3]) > 120; ys, xs = np.nonzero(a_)
    k_ = (xs.max() if sg > 0 else xs.min()); sel = np.abs(xs - k_) < im_.width * .03   # кончик вытянутой лапы — крайняя точка спрайта
    bb = im_.getbbox(); sc = r['h'] * BH / (bb[3] - bb[1])
    PX = BW * r['cx'] + (k_ - (bb[0] + bb[2]) / 2) * sc - sg * .012 * BW; PY = BH * r['bottom'] - (bb[3] - ys[sel].mean()) * sc - .012 * BH
    L = A.layer(); d = ImageDraw.Draw(L); pts = []
    for q in range(41):
        u = q / 40; pts.append((KNX + (PX - KNX) * u + math.sin(u * math.pi * 2) * BW * .010, KNY + (PY - KNY) * u))
    d.line(pts, fill=(120, 60, 60, 160), width=int(9 * S), joint='curve'); d.line(pts, fill=(255, 255, 255, 255), width=int(5.5 * S), joint='curve')
    for (ox, oy, ln) in ((-.085, .30, .085), (.02, .335, .10), (.115, .30, .08)):   # чёрточки движения
        x0, y0 = BW * (BAX + sg * (.03 + ox)), BH * (BAY + oy); x1, y1 = x0 - sg * BH * ln * .22, y0 + BH * ln
        d.line([(x0, y0), (x1, y1)], fill=(255, 255, 255, 235), width=int(9 * S)); 
        for (x, y) in ((x0, y0), (x1, y1)): d.ellipse([x - 4.5 * S, y - 4.5 * S, x + 4.5 * S, y + 4.5 * S], fill=(255, 255, 255, 235))
    cv.alpha_composite(L)
if N in ('70', '70b'):   # «зевота прыгает»: дуга из кружков ото рта левого героя ко рту правого, на вершине — звёздочка
    def rot_(nm, side):
        r = R[nm]; bb = r['im'].getbbox(); wf = r['h'] * (bb[2] - bb[0]) / (bb[3] - bb[1]) * BH / BW; fx, fy = zevok.ROT[(nm, side)]
        return r['cx'] + (fx - .5) * wf, r['bottom'] - (1 - fy) * r['h']
    (xa, ya), (xb, yb) = rot_(L1, 'right'), rot_(L2, 'left'); xa += .055; xb -= .055; L = A.layer(); d = ImageDraw.Draw(L)
    top_ = min(ya, yb) - float(os.environ.get('V6_ARC', .17))
    for q in range(1, 10):
        u = q / 10; x = xa + (xb - xa) * u; y = (1 - u) ** 2 * ya + 2 * u * (1 - u) * (2 * top_ - (ya + yb) / 2) + u * u * yb
        rr = BH * (.010 + .012 * math.sin(math.pi * u))
        d.ellipse([x * BW - rr - 3 * S, y * BH - rr - 3 * S, x * BW + rr + 3 * S, y * BH + rr + 3 * S], fill=(255, 130, 60, 235)); d.ellipse([x * BW - rr, y * BH - rr, x * BW + rr, y * BH + rr], fill=(255, 255, 255, 255))
    cv.alpha_composite(L)
if N in ('71', '71b'):   # нити мёда от горлышка горшка к лапе Топы (поверх): толстые у концов, тонкие в середине, провисают; капля стекает
    r = R['Топа']; im_ = r['im']; a_ = np.asarray(im_.split()[3]) > 120; ys, xs = np.nonzero(a_); bb = im_.getbbox(); sc = r['h'] * BH / (bb[3] - bb[1])
    top = ys < bb[1] + (bb[3] - bb[1]) * .45; k_ = xs[top].min(); sel = top & (np.abs(xs - k_) < im_.width * .07)   # кончик поднятой левой лапы
    PX = BW * r['cx'] + (xs[sel].mean() - (bb[0] + bb[2]) / 2) * sc; PY = BH * r['bottom'] - (bb[3] - ys[sel].mean()) * sc
    GX, GY = BW * (HX + float(os.environ.get('V6_GX', .060))), BH * (HB - HH * float(os.environ.get('V6_GY', .675)))
    L = A.layer(); d = ImageDraw.Draw(L)
    def nit(x0, y0, x1, y1, sag, w0, w1, col):
        for q in range(241):
            u = q / 240; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u + sag * BH * 4 * u * (1 - u)
            w = (w1 + (w0 - w1) * (2 * abs(u - .5)) ** 2.2) * S; d.ellipse([x - w, y - w, x + w, y + w], fill=col)
    ST = ((0, -.030, -.010, -.028, .030, 15, 6), (.006, .010, 0, .002, .075, 18, 7.5), (.0, .055, .006, .034, .125, 15, 5.5))
    for (ax, ay, bx, by, sg_, w0, w1) in ST: nit(GX + ax * BW, GY + ay * BH, PX + bx * BW, PY + by * BH, sg_, w0 + 4, w1 + 3.5, (150, 78, 6, 235))
    d.ellipse([PX - 34 * S, PY - 30 * S, PX + 30 * S, PY + 34 * S], fill=(150, 78, 6, 235)); d.ellipse([PX - 30 * S, PY - 26 * S, PX + 26 * S, PY + 30 * S], fill=(255, 176, 24, 255))   # мёд на лапе
    for (ax, ay, bx, by, sg_, w0, w1) in ST: nit(GX + ax * BW, GY + ay * BH, PX + bx * BW, PY + by * BH, sg_, w0, w1, (255, 176, 24, 255))
    for (ax, ay, bx, by, sg_, w0, w1) in ST: nit(GX + ax * BW, GY + ay * BH - 4 * S, PX + bx * BW, PY + by * BH - 4 * S, sg_, w0 * .30, w1 * .34, (255, 236, 150, 255))
    mx, my = (GX + PX) / 2, (GY + PY) / 2 + BH * .165; nit(mx, my, mx, my + BH * .06, 0, 7, 5, (255, 176, 24, 255)); d.ellipse([mx - 15 * S, my + BH * .05, mx + 15 * S, my + BH * .05 + 36 * S], fill=(255, 176, 24, 255), outline=(150, 78, 6, 235), width=int(3 * S)); d.ellipse([mx - 8 * S, my + BH * .05 + 8 * S, mx - 1 * S, my + BH * .05 + 17 * S], fill=(255, 244, 190, 255))
    cv.alpha_composite(L)
if N in ('72', '72b'):   # вихрь чиха: струи веером ото рта Топы, пёрышко и пушинки летят
    r = R['Топа']; bb = r['im'].getbbox(); wf = r['h'] * (bb[2] - bb[0]) / (bb[3] - bb[1]) * BH / BW; fx, fy = zevok.ROT[('Топа', 'right')]
    MX_, MY_ = BW * (r['cx'] + (fx - .5) * wf + .030), BH * (r['bottom'] - (1 - fy) * r['h'])
    L = A.layer(); d = ImageDraw.Draw(L); rq = random.Random(72)
    for k, (ang, ln, w, col) in enumerate(((-34, .30, 15, (255, 255, 255, 240)), (-22, .27, 12, (120, 206, 255, 245)), (-9, .25, 20, (255, 255, 255, 250)), (4, .27, 13, (120, 206, 255, 245)), (17, .28, 17, (255, 255, 255, 240)))):
        a_ = math.radians(ang)
        for q in range(221):
            u = q / 220; rr = BW * (.02 + ln * u); wob = math.sin(u * math.pi * 1.6 + k) * BH * .020 * u
            x, y = MX_ + math.cos(a_) * rr, MY_ + math.sin(a_) * rr + wob; ww = w * S * math.sin(math.pi * min(1, u * .92 + .06)) ** .7
            d.ellipse([x - ww, y - ww * .8, x + ww, y + ww * .8], fill=col)
    for q in range(26):   # пушинки и капельки
        u, a_ = rq.uniform(.08, .36), math.radians(rq.uniform(-38, 24)); x, y, rr = MX_ + math.cos(a_) * BW * u, MY_ + math.sin(a_) * BW * u, S * rq.uniform(4, 9)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 240))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(.8 * S)))
    PER = next((os.path.join(el, f) for f in ('v_feather_GLAVNOE.png', 'v_feather.png') if os.path.exists(os.path.join(el, f))), None)
    if PER: P_ = A.layer(); paste_h(P_, PER, float(os.environ.get('V6_PH', .30)), float(os.environ.get('V6_PX', .565)), float(os.environ.get('V6_PY', .40)), rot=62, bri=1.12, sat=1.35); cv.alpha_composite(P_)
if N in ('73', '73b'):   # красный колпак на Роне: поверх белой кепки — колпак с белой опушкой и помпоном
    r = R['Рон']; im_ = r['im']; bb = im_.getbbox(); sc = r['h'] * BH / (bb[3] - bb[1]); X = lambda fx: BW * r['cx'] + (fx - .5) * (bb[2] - bb[0]) * sc; Y = lambda fy: BH * r['bottom'] - (1 - fy) * (bb[3] - bb[1]) * sc
    f_ = [float(q) for q in os.environ.get('V6_KOL', '.30,.085,.86,.135').split(',')]; xa, ya, xb, yb = X(f_[0]), Y(f_[1]), X(f_[2]), Y(f_[3]); W_ = xb - xa
    L = A.layer(); d = ImageDraw.Draw(L); px_, py_ = xb + W_ * .16, ya - W_ * .02   # кончик колпака свисает вправо
    def bez(p0, p1, p2, n=30): return [((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]) for u in [k / n for k in range(n + 1)]]
    ol = bez((xa, ya), (xa + W_ * .16, ya - W_ * .62), (xa + W_ * .62, ya - W_ * .50)) + bez((xa + W_ * .62, ya - W_ * .50), (xb + W_ * .10, ya - W_ * .42), (px_, py_)) + bez((px_, py_), (xb - W_ * .02, ya - W_ * .20), (xb, yb))
    d.polygon(ol, fill=(226, 24, 40, 255)); SH = A.layer(); ds = ImageDraw.Draw(SH); ds.polygon(bez((xa + W_ * .55, yb), (xa + W_ * .75, ya - W_ * .30), (px_, py_)) + [(xb, yb)], fill=(130, 4, 22, 150)); ds.ellipse([xa + W_ * .20, ya - W_ * .42, xa + W_ * .52, ya - W_ * .12], fill=(255, 120, 120, 130))
    SH = SH.filter(ImageFilter.GaussianBlur(10 * S)); SH.putalpha(Image.composite(SH.split()[3], Image.new('L', SH.size, 0), L.split()[3])); L.alpha_composite(SH); d = ImageDraw.Draw(L); rk_ = random.Random(73)
    def puh(x, y, rr):   # пушистый белый шарик: тень снизу, свет сверху
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(206, 216, 236, 255)); d.ellipse([x - rr * .94, y - rr * 1.02, x + rr * .86, y + rr * .78], fill=(255, 255, 255, 255))
    for k in range(17): u = k / 16; puh(xa + (xb - xa) * u, ya + (yb - ya) * u - math.sin(math.pi * u) * W_ * .045 + rk_.uniform(-2, 2) * S, W_ * .072)
    puh(px_ + W_ * .02, py_ + W_ * .05, W_ * .12); cv.alpha_composite(L)
if N in ('75', '75b'):   # струя пара из носика и дуги свиста
    def klub(x, y, r):   # клуб пара: синеватая кайма, белые комки, голубая тень снизу
        C = [(0, 0, 1), (-.72, .16, .66), (.70, .20, .68), (-.32, -.48, .70), (.36, -.46, .66)]
        for col, ex, dy, kk in (((96, 120, 205, 235), 6 * S, 0, 1), ((255, 255, 255, 255), 0, 0, 1), ((186, 208, 246, 130), 0, .42, .62)):
            L = A.layer(); d = ImageDraw.Draw(L)
            for u, v, q in C: rr = r * q * kk * BH + ex; d.ellipse([x * BW + u * r * BH - rr, y * BH + (v + dy) * r * BH - rr * (.5 if dy else 1), x * BW + u * r * BH + rr, y * BH + (v + dy) * r * BH + rr * (.5 if dy else 1)], fill=col)
            cv.alpha_composite(L.filter(ImageFilter.GaussianBlur((4 if dy else 1.2) * S)))
    for dx, dy, r in ((.004, -.045, .020), (.016, -.098, .031), (.034, -.170, .044), (.056, -.262, .058)): klub(SVX + dx, SVY + dy, r)
    L = A.layer(); d = ImageDraw.Draw(L); cx_, cy_ = BW * SVX, BH * SVY   # дуги свиста — вправо от свистка
    for i, rr in enumerate((.085, .130, .175)):
        R_ = BH * rr; bx = [cx_ - R_, cy_ - R_, cx_ + R_, cy_ + R_]
        d.arc(bx, -22, 38, fill=(255, 255, 255, 255), width=int(BH * .022)); d.arc(bx, -19, 35, fill=((255, 110, 30, 255), (255, 190, 30, 255), (255, 110, 30, 255))[i], width=int(BH * .013))
    cv.alpha_composite(L)
if N in ('76', '76b'):   # капельки тают со снеговика
    L = A.layer(); d = ImageDraw.Draw(L)
    for (u, v, q) in ((-.115, .40, .020), (-.135, .55, .026), (.105, .46, .022), (.135, .62, .028), (-.02, .70, .020)):
        x, y, rr = BW * (HX + u), BH * (HB - HH * (1 - v)), BH * q
        d.polygon([(x, y - rr * 2.0), (x - rr * .9, y - rr * .25), (x + rr * .9, y - rr * .25)], fill=(60, 170, 255, 250)); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(60, 170, 255, 250), outline=(255, 255, 255, 255), width=int(3 * S)); d.ellipse([x - rr * .5, y - rr * .5, x - rr * .05, y - rr * .05], fill=(255, 255, 255, 240))
    cv.alpha_composite(L)
if N in ('80', '80b'):   # синий шарик сам прилип к шёрстке (без лап) и электрические искорки «щёлк» — свои рисунки поверх героев
    WHO = 'Рон' if not ALT else 'Барсик'; r = R[WHO]; im_ = r['im']; bb = im_.getbbox(); sc = r['h'] * BH / (bb[3] - bb[1])
    X = lambda fx: BW * r['cx'] + (fx - .5) * (bb[2] - bb[0]) * sc; Y = lambda fy: BH * r['bottom'] - (1 - fy) * (bb[3] - bb[1]) * sc
    bf = [float(q) for q in os.environ.get('V6_BALL', '.50,.56,.34,8' if not ALT else '.99,.50,.30,-10').split(',')]   # центр шарика (доли фигуры), высота (доля фигуры), наклон
    ball = yarko.pop(Image.open(BALL).convert('RGBA'), bri=1.06, sat=1.30, con=1.08); ball = ball.crop(ball.getbbox())
    hh = int(bf[2] * r['h'] * BH); ball = ball.resize((int(ball.width * hh / ball.height), hh), Image.LANCZOS).rotate(bf[3], expand=True, resample=Image.BICUBIC)
    BX, BY = X(bf[0]), Y(bf[1]); RB = hh * .45   # центр и «радиус» шарика в пикселях кадра
    sh = A.layer(); ImageDraw.Draw(sh).ellipse([BX - RB * .95, BY - RB * .80, BX + RB * 1.05, BY + RB * 1.10], fill=(20, 20, 70, 110)); cv.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * S)))   # тень шарика на шёрстке
    G = A.layer(); ImageDraw.Draw(G).ellipse([BX - RB * 1.25, BY - RB * 1.30, BX + RB * 1.25, BY + RB * 1.20], fill=(120, 190, 255, 120)); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(26 * S)))   # голубое сияние
    cv.alpha_composite(ball, (int(BX - ball.width / 2), int(BY - ball.height / 2)))
    rq = random.Random(80)
    def tresk(pts_from, pts_to, w=6, col=(200, 236, 255)):   # трещащая дуга-разряд: ломаная с дрожанием, белая сердцевина в голубом ореоле
        (x0, y0), (x1, y1) = pts_from, pts_to; n = 7; P = [(x0, y0)]
        for k in range(1, n): u = k / n; nx, ny = -(y1 - y0), (x1 - x0); ln = math.hypot(nx, ny) + 1e-6; j = rq.uniform(-1, 1) * ln * .16; P.append((x0 + (x1 - x0) * u + nx / ln * j, y0 + (y1 - y0) * u + ny / ln * j))
        P.append((x1, y1)); L = A.layer(); d = ImageDraw.Draw(L); d.line(P, fill=col + (230,), width=int(w * 3.2 * S), joint='curve'); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(5 * S)))
        L = A.layer(); d = ImageDraw.Draw(L); d.line(P, fill=(255, 255, 255, 255), width=int(w * S), joint='curve'); cv.alpha_composite(L)
    def molniya(cx, cy, s, ang, col=(255, 222, 40)):   # мультяшная молния ⚡: тёмный край, жёлтая заливка, светлый блик, тёплое свечение
        base = [(.12, -1.0), (.62, -1.0), (.22, -.18), (.60, -.18), (-.30, 1.0), (-.02, .10), (-.40, .10)]
        a = math.radians(ang); rot_ = lambda p, k=1.0: (cx + (p[0] * math.cos(a) - p[1] * math.sin(a)) * s * k, cy + (p[0] * math.sin(a) + p[1] * math.cos(a)) * s * k)
        P = [rot_(p) for p in base]; L = A.layer(); d = ImageDraw.Draw(L); d.polygon(P, fill=(255, 200, 60, 200)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(s * .30)))
        L = A.layer(); d = ImageDraw.Draw(L); d.line(P + [P[0]], fill=(150, 60, 0, 255), width=int(s * .16), joint='curve'); d.polygon(P, fill=col + (255,))
        d.polygon([rot_(p, .55) for p in [(.24, -1.4), (.62, -1.4), (.30, -.50)]], fill=(255, 252, 214, 255)); cv.alpha_composite(L)
    def zvezda(x, y, s, col=(255, 250, 220)):
        L = A.layer(); d = ImageDraw.Draw(L); d.polygon([(x, y - s * 2), (x + s * .35, y - s * .35), (x + s * 2, y), (x + s * .35, y + s * .35), (x, y + s * 2), (x - s * .35, y + s * .35), (x - s * 2, y), (x - s * .35, y - s * .35)], fill=col + (255,))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(s * .5))); cv.alpha_composite(L)
    sg = 1 if not ALT else -1   # в какую сторону от главного — второй герой
    for a_ in ((205 if not ALT else 335), (150 if not ALT else 30), (-20 if not ALT else 200), (25 if not ALT else 155)):   # дуги от края шарика в шёрстку — «трещит»
        t = math.radians(a_); x0, y0 = BX + math.cos(t) * RB * .96, BY + math.sin(t) * RB * 1.02; x1, y1 = BX + math.cos(t) * RB * 1.75, BY + math.sin(t) * RB * 1.60
        tresk((x0, y0), (x1, y1), w=7)
    MZ = [float(q) for q in os.environ.get('V6_MZ', '').split(',') if q] or ([.625, .30, .095, 18, .67, .11, .070, -12, .205, .43, .065, -16] if not ALT else [.40, .30, .085, -18, .60, .12, .070, 12, .62, .42, .060, -24])
    for k in range(0, len(MZ), 4):   # молнии: x, y (доли кадра), размер (доля высоты кадра), наклон
        molniya(BW * MZ[k], BH * MZ[k + 1], BH * MZ[k + 2], MZ[k + 3])
    for (u, v, q) in (((.705, .30, 6), (.62, .50, 5), (.20, .62, 6), (.60, .05, 5), (.64, .66, 4)) if not ALT else ((.66, .30, 6), (.56, .50, 5), (.47, .12, 5), (.70, .06, 5), (.62, .62, 4))):   # звёздочки — мимо лиц
        zvezda(BW * u, BH * v, S * q)
if N == '84':   # передняя стенка, бок и клапаны — поверх Барсика: он сидит в коробке
    X0, X1, TOP, DX, DY = (KB[k] for k in ('X0', 'X1', 'TOP', 'DX', 'DY')); P_ = lambda pts: [(BW * x, BH * y) for x, y in pts]
    ol = (104, 58, 22, 255); w_ = int(5 * S); rq = random.Random(84)
    def panel(pts, c0, c1):   # грань: градиент сверху вниз, картонные крапинки, тёмный край
        M = A.layer(); ImageDraw.Draw(M).polygon(P_(pts), fill=(255, 255, 255, 255)); m = M.split()[3]
        G = A.layer(); g = ImageDraw.Draw(G); ys = [q[1] for q in pts]; xs = [q[0] for q in pts]; y0, y1 = min(ys), max(ys)
        for y in range(int(BH * y0), int(BH * y1) + 3, 3): t = min(1, max(0, (y / BH - y0) / max(1e-6, y1 - y0))); g.rectangle([0, y, BW, y + 3], fill=grad([c0, c1], t) + (255,))
        cm = tuple(int(c * .84) for c in grad([c0, c1], .5)) + (110,)
        for i in range(700): x, y = rq.uniform(min(xs), max(xs)), rq.uniform(y0, y1); rr = S * rq.uniform(1.2, 2.8); g.ellipse([BW * x - rr, BH * y - rr, BW * x + rr, BH * y + rr], fill=cm)
        F = A.layer(); F.paste(G, (0, 0), m); cv.alpha_composite(F); ImageDraw.Draw(cv).line(P_(pts + pts[:1]), fill=ol, width=w_, joint='curve')
    sh = A.layer(); ImageDraw.Draw(sh).rectangle([BW * X0, BH * (TOP - .035), BW * X1, BH * TOP], fill=(70, 30, 5, 100)); cv.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9 * S)))   # тень от кромки на шарфике
    panel([(X1, TOP), (X1 + DX, TOP - DY), (X1 + DX, 1.06), (X1, 1.06)], (196, 128, 64), (150, 92, 40))   # правый бок
    panel([(X0, TOP), (X1, TOP), (X1, 1.06), (X0, 1.06)], (240, 178, 100), (204, 138, 68))   # передняя стенка
    panel([(X0, TOP), (X0 + DX, TOP - DY), (X0 - .05, TOP - DY - .14), (X0 - .10, TOP - .09)], (244, 192, 122), (224, 162, 94))   # левый клапан — наружу
    panel([(X1, TOP), (X1 + DX, TOP - DY), (X1 + DX + .13, TOP - DY - .10), (X1 + .12, TOP - .03)], (230, 170, 100), (208, 148, 82))   # правый клапан — наружу
    panel([(X0 - .01, TOP), (X1 + .01, TOP), (X1 + .035, TOP + .10), (X0 - .035, TOP + .10)], (250, 202, 134), (230, 172, 104))   # передний клапан — откинут вниз
    mx = (X0 + X1) / 2; T = A.layer(); ImageDraw.Draw(T).polygon(P_([(mx - .026, TOP), (mx + .026, TOP), (mx + .03, 1.06), (mx - .03, 1.06)]), fill=(252, 230, 182, 190)); cv.alpha_composite(T)   # скотч
    sostav.sparkle(cv, X1 + .05, TOP - .24, .14, n=7, seed=84)
vignette(cv, .10)
from PIL import ImageEnhance as IE
_r = IE.Color(IE.Contrast(cv.convert('RGB')).enhance(1.10)).enhance(1.12); cv.paste(_r.convert('RGBA'))
A.C.logo(cv, .8); A.C.pill(cv, SER); A.C.PAD = 30; A.C.banner(cv, LINES, WHERE, maxw=MW, base=BASE)
res = cv.convert('RGB').resize((A.W, A.H), Image.LANCZOS); res = IE.Contrast(res).enhance(1.06); res = IE.Color(res).enhance(1.08)
res.save(out, quality=93, optimize=True); res.resize((320, 180), Image.LANCZOS).save(out.replace('.jpg', '_mini.jpg'), quality=88)
res.resize((168, 94), Image.LANCZOS).save(out.replace('.jpg', '_168.jpg'), quality=90); print(out)
