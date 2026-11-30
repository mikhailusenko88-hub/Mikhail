# Обложки «крупно и ярко» (Михаил 30.11.2026): на старые обложки (20, 24, 28) нажимали заметно чаще, чем на 29–39. У старых: яркая цветная сцена на весь кадр,
# 2–4 героя крупно и с эмоцией, предмет загадки крупно, КРУПНАЯ надпись-вопрос на свитке внизу. У новых — бледный фон (зимой белое на белом),
# герои мелко по краям, пусто, крошечная табличка. Правило с 30.11 (multik-pravila, раздел 4): крупная надпись 1–2 строки (читается на мини 168×94),
# 2–3 героя крупно (лицо главного ≥ 1/3 высоты кадра) с эмоцией, предмет загадки в центре, насыщенный цвет, без белого фона (зимой — цветное небо, тёплый свет).
#   from stil30 import *;  cv = scene(el, 'winter_day', sky='zakat'); ... heroes/thing ...; finish(cv, el, 'СЕРИЯ 39', ['ПОЧЕМУ У СНЕЖИНКИ', 'ЛУЧИКИ?!'], out)
import os, sys, glob, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import afisha as A
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
BW, BH, S = A.BW, A.BH, A.S

def bgf(el, *keys):
    for k in keys:
        f = sorted(glob.glob(os.path.join(el, f'f*_{k}.jpg')))
        if f: return os.path.basename(f[0])
    raise SystemExit('нет фона ' + str(keys))

def pick(el, name, *poses):
    for p in poses:
        f = sorted(glob.glob(os.path.join(el, f'g*_{name}_{p}.png')))
        if f: return os.path.basename(f[0])
    raise SystemExit('нет героя ' + name)

def thing(el, *names):
    for n in names:
        f = sorted(glob.glob(os.path.join(el, f'v_{n}*.png')))
        if f: return os.path.basename(f[0])
    f = sorted(glob.glob(os.path.join(el, 'v_*GLAVNOE*.png')))
    if f: return os.path.basename(f[0])
    raise SystemExit('нет вещи ' + str(names))

SKY = {   # верх → низ (к горизонту)
    'zakat': [(38, 52, 150), (120, 70, 170), (255, 120, 90), (255, 190, 110)],     # синее → сиреневое → розово-оранжевое
    'den': [(30, 110, 230), (70, 160, 250), (140, 205, 255), (255, 225, 160)],      # насыщенное голубое дневное
    'vecher': [(20, 30, 100), (70, 50, 150), (200, 90, 140), (255, 160, 90)],
    'noch': [(10, 18, 70), (30, 40, 120), (70, 60, 150), (150, 90, 160)],
}

def grad(cols, k):
    n = len(cols) - 1; i = min(int(k * n), n - 1); t = k * n - i
    a, b = cols[i], cols[i + 1]
    return tuple(int(a[j] + (b[j] - a[j]) * t) for j in range(3))

def scene(el, key, zoom=(0.5, 0.5, 1.12), sky=None, hz=0.55, warm=True, blur=3, sat=1.5, bri=0.98):
    """Место серии, но сочное: насыщенность, цветное небо вместо белого, холодная тень на снегу, тёплый свет."""
    cv = A.background({"bg": bgf(el, key) if not key.startswith('f') else key, "bg_zoom": list(zoom), "blur": blur, "sat": sat, "bri": bri}, el)
    if sky:
        # небо: цветной градиент сверху до горизонта, к горизонту мягко уходит в картинку
        L = A.layer(); d = ImageDraw.Draw(L); H0 = int(BH * hz)
        for y in range(0, H0, 3):
            k = y / H0; c = grad(SKY[sky], k); a = int(235 * (1 - max(0, (k - .55) / .45) ** 1.6))
            d.rectangle([0, y, BW, y + 3], fill=c + (a,))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(6 * S)))
        # снег и белое внизу — в холодный голубой с сиреневым (не белое на белом)
        rgb = cv.convert('RGB'); lum = rgb.convert('L').point(lambda v: 255 if v > 200 else (0 if v < 150 else (v - 150) * 5))
        tint = Image.new('RGBA', (BW, BH), (110, 150, 235, 0)); tint.putalpha(lum.point(lambda v: int(v * .45)))
        M = Image.new('L', (BW, BH), 0); ImageDraw.Draw(M).rectangle([0, int(BH * hz * .8), BW, BH], fill=255)
        tint.putalpha(ImageChops.multiply(tint.split()[3], M.filter(ImageFilter.GaussianBlur(40 * S))))
        cv.alpha_composite(tint)
    if warm:
        L = A.layer(); ImageDraw.Draw(L).rectangle([0, 0, BW, BH], fill=(255, 150, 60, 28)); cv.alpha_composite(L)
    return cv

def glow(cv, cx, cy, r, col=(255, 214, 120), a=200, soft=55):
    G = A.layer(); d = ImageDraw.Draw(G); x, y, R = BW * cx, BH * cy, BH * r
    d.ellipse([x - R, y - R, x + R, y + R], fill=tuple(col) + (a,)); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(soft * S)))
    G = A.layer(); d = ImageDraw.Draw(G); R2 = R * .5; d.ellipse([x - R2, y - R2, x + R2, y + R2], fill=(255, 248, 215, int(a * .8))); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(soft * .5 * S)))

def rays(cv, cx, cy, n=16, col=(255, 235, 170), a=60, r=1.2):
    L = A.layer(); d = ImageDraw.Draw(L); x, y = BW * cx, BH * cy
    for i in range(n):
        t0 = 2 * math.pi * i / n; t1 = t0 + math.pi / n * .55
        d.polygon([(x, y), (x + math.cos(t0) * BW * r, y + math.sin(t0) * BW * r), (x + math.cos(t1) * BW * r, y + math.sin(t1) * BW * r)], fill=tuple(col) + (a,))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(6 * S)))

def snow(cv, n=180, seed=1, keep=None):
    rnd = random.Random(seed); L = A.layer(); d = ImageDraw.Draw(L)
    for i in range(n):
        x = rnd.uniform(0, 1) * BW; y = rnd.uniform(0, .62) * BH
        if keep and abs(x - BW * keep[0]) < BW * keep[2] and abs(y - BH * keep[1]) < BH * keep[2] * 1.5: continue
        rr = S * rnd.choice([1.6, 2.2, 3.0, 4.0]); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, rnd.randint(150, 230)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(.6 * S)))

def vignette(cv, k=.45):
    M = Image.new('L', (BW, BH), 0); d = ImageDraw.Draw(M); d.ellipse([-BW * .25, -BH * .3, BW * 1.25, BH * 1.3], fill=255)
    M = M.filter(ImageFilter.GaussianBlur(120 * S)); dark = Image.new('RGBA', (BW, BH), (20, 10, 30, 0)); dark.putalpha(M.point(lambda v: int((255 - v) * k)))
    cv.alpha_composite(dark)

def put(cv, el, items):
    for it in items: A.place(cv, it, el)

def finish(cv, el, series, lines, out, maxw=.74, base=88):
    A.C.logo(cv, .8); A.C.pill(cv, series); A.C.PAD = 30
    A.C.banner(cv, lines, 'center', maxw=maxw, base=base)   # крупно: 88 (по умолчанию compose — 100/112; 88 — свиток ниже, рты героев над ним), сама уменьшится, если не влезает
    res = cv.convert('RGB').resize((A.W, A.H), Image.LANCZOS); res = ImageEnhance.Contrast(res).enhance(1.06); res = ImageEnhance.Color(res).enhance(1.08)
    res.save(out, quality=93, optimize=True); res.resize((320, 180), Image.LANCZOS).save(out.replace('.jpg', '_mini.jpg'), quality=88)
    res.resize((168, 94), Image.LANCZOS).save(out.replace('.jpg', '_168.jpg'), quality=90); print(out)

def flake(cv, fx, fy, fr):
    """Снежинка-наклейка (как у обложки 39 v1): белая обводка, синий контур, лёд, блики. fx, fy — центр (доли кадра), fr — радиус (доля высоты)."""
    cx, cy, R = BW * fx, BH * fy, BH * fr
    def bar(d, x0, y0, ang, L, W, col):
        ca, sa = math.cos(ang), math.sin(ang); px, py = -sa, ca
        pts = [(x0 + px * W / 2, y0 + py * W / 2), (x0 + ca * (L - W * .6) + px * W / 2, y0 + sa * (L - W * .6) + py * W / 2), (x0 + ca * L, y0 + sa * L),
               (x0 + ca * (L - W * .6) - px * W / 2, y0 + sa * (L - W * .6) - py * W / 2), (x0 - px * W / 2, y0 - py * W / 2)]
        d.polygon(pts, fill=col)
    def fl(d, k, dl, col):
        for i in range(6):
            a = -math.pi / 2 + i * math.pi / 3
            bar(d, cx, cy, a, R + dl, R * .085 * k, col)
            for t0, l0, w0 in ((.38, .42, .065), (.66, .30, .055), (.86, .14, .045)):
                bx, by = cx + math.cos(a) * R * t0, cy + math.sin(a) * R * t0
                for sg in (-1, 1): bar(d, bx, by, a + sg * math.pi / 3, R * l0 + dl, R * w0 * k, col)
        rr = R * .16 + dl; d.polygon([(cx + rr * math.cos(math.pi / 6 + j * math.pi / 3), cy + rr * math.sin(math.pi / 6 + j * math.pi / 3)) for j in range(6)], fill=col)
    L1 = A.layer(); d1 = ImageDraw.Draw(L1)
    fl(d1, 2.0, 9 * S, (255, 255, 255, 255)); fl(d1, 1.6, 5 * S, (36, 104, 190, 255)); fl(d1, 1.0, 0, (226, 244, 255, 255))
    sh = L1.split()[3].filter(ImageFilter.GaussianBlur(10 * S)); shl = Image.new('RGBA', (BW, BH), (10, 30, 80, 0)); shl.putalpha(sh.point(lambda v: int(v * .55)))
    cv.alpha_composite(shl, (0, 8 * S)); cv.alpha_composite(L1)
    d = ImageDraw.Draw(cv)
    for i in range(6):
        a = -math.pi / 2 + i * math.pi / 3; x, y = cx + math.cos(a) * R * .55, cy + math.sin(a) * R * .55
        d.ellipse([x - 5 * S, y - 5 * S, x + 5 * S, y + 5 * S], fill=(255, 255, 255, 230))

def img(el, name, h_frac=None, w_frac=None):
    im = Image.open(os.path.join(el, name)).convert('RGBA'); im = im.crop(im.getbbox())
    k = (BH * h_frac / im.height) if h_frac else (BW * w_frac / im.width)
    return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)

def ghost(cv, el, name, cx, bottom, h):
    """Пунктирный контур вещи, которой нет («был тут») — как у обложки 36 v3."""
    sm = img(el, name, h_frac=h); a = sm.split()[3].point(lambda v: 255 if v > 90 else 0)
    edge = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(21)), a)
    dash = Image.new('L', sm.size, 0); dd = ImageDraw.Draw(dash)
    for y in range(0, sm.height, 34): dd.rectangle([0, y, sm.width, y + 18], fill=255)
    edge = ImageChops.multiply(edge, dash)
    g = Image.new('RGBA', sm.size, (255, 255, 255, 0)); g.putalpha(edge)
    fill = Image.new('RGBA', sm.size, (255, 255, 255, 0)); fill.putalpha(a.point(lambda v: int(v * .22)))
    gx, gy = int(BW * cx - sm.width / 2), int(BH * bottom - sm.height)
    cv.alpha_composite(fill, (gx, gy)); sh = Image.new('RGBA', sm.size, (30, 50, 100, 0)); sh.putalpha(edge.filter(ImageFilter.GaussianBlur(3 * S)).point(lambda v: min(255, v * 2)))
    cv.alpha_composite(sh, (gx + 3 * S, gy + 3 * S)); cv.alpha_composite(g, (gx, gy))

def sun(cv, fx, fy, fr):
    L = A.layer(); d = ImageDraw.Draw(L); sx, sy, sr = BW * fx, BH * fy, BH * fr
    d.ellipse([sx - sr * 2, sy - sr * 2, sx + sr * 2, sy + sr * 2], fill=(255, 225, 130, 110)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(26 * S)))
    L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 210, 60, 255)); cv.alpha_composite(L)

def ice(cv, fx, fy, frx, fry, seed=5):
    """Замёрзшая лужа (как у обложки 37 v1): иней по краю, голубая гладь, трещинки, блики."""
    cx, cy, rx, ry = BW * fx, BH * fy, BW * frx, BH * fry
    def blob(cx, cy, rx, ry, sd, n=90):
        return [(cx + math.cos(i / n * 2 * math.pi) * rx * (1 + .1 * math.sin(i / n * 2 * math.pi * 3 + sd) + .06 * math.sin(i / n * 2 * math.pi * 5 + sd * 2.3)),
                 cy + math.sin(i / n * 2 * math.pi) * ry * (1 + .1 * math.sin(i / n * 2 * math.pi * 3 + sd) + .06 * math.sin(i / n * 2 * math.pi * 5 + sd * 2.3))) for i in range(n)]
    L = A.layer(); d = ImageDraw.Draw(L); d.polygon(blob(cx, cy + 8 * S, rx * 1.06, ry * 1.12, 1.3), fill=(40, 70, 140, 120)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * S)))
    L = A.layer(); d = ImageDraw.Draw(L); d.polygon(blob(cx, cy, rx * 1.04, ry * 1.08, 1.3), fill=(246, 251, 255, 255)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(2 * S)))
    m = Image.new('L', (BW, BH), 0); ImageDraw.Draw(m).polygon(blob(cx, cy, rx * .95, ry * .95, 1.3), fill=255)
    g = Image.new('RGBA', (BW, BH)); gd = ImageDraw.Draw(g)
    for y in range(int(cy - ry * 1.1), int(cy + ry * 1.1)):
        t = min(1, max(0, (y - (cy - ry)) / (2 * ry))); gd.line([(cx - rx * 1.2, y), (cx + rx * 1.2, y)], fill=(int(90 + 80 * t), int(170 + 50 * t), int(240 + 10 * t), 255))
    g.putalpha(m); cv.alpha_composite(g)
    L = A.layer(); d = ImageDraw.Draw(L); rnd = random.Random(seed)
    for (x0, y0, ln, a) in [(-.45, -.1, .5, .25), (.05, .25, .45, -.4), (.35, -.2, .35, .9), (-.1, -.35, .3, 2.6), (-.6, .3, .25, -.2)]:
        px, py = cx + x0 * rx, cy + y0 * ry; pts = [(px, py)]
        for k in range(5): a += rnd.uniform(-.5, .5); px += math.cos(a) * ln * rx / 5; py += math.sin(a) * ln * ry / 5 * 1.6; pts.append((px, py))
        d.line(pts, fill=(255, 255, 255, 230), width=3 * S)
    for (x0, y0, w0, h0) in [(-.25, -.3, .32, .1), (.3, .15, .18, .06)]:
        d.ellipse([cx + (x0 - w0) * rx, cy + (y0 - h0) * ry, cx + (x0 + w0) * rx, cy + (y0 + h0) * ry], fill=(255, 255, 255, 140))
    L2 = Image.new('RGBA', (BW, BH)); L2.paste(L, (0, 0), m); cv.alpha_composite(L2)

def stars(cv, n=90, seed=7, y1=.5, big=((.30, .14, 20), (.72, .1, 24), (.86, .32, 15))):
    """Звёзды на ночном небе: россыпь точек и несколько больших жёлтых звёзд с ореолом."""
    rnd = random.Random(seed); L = A.layer(); d = ImageDraw.Draw(L)
    for i in range(n):
        x = rnd.uniform(0, 1) * BW; y = rnd.uniform(0, y1) * BH; r = S * rnd.choice([1.4, 2, 2.6, 3.2]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, rnd.randint(150, 255)))
    cv.alpha_composite(L)
    def sp(cx, cy, R, r, n=5): return [(cx + (R if i % 2 == 0 else r) * math.cos(-math.pi / 2 + i * math.pi / n), cy + (R if i % 2 == 0 else r) * math.sin(-math.pi / 2 + i * math.pi / n)) for i in range(2 * n)]
    for (fx, fy, R) in big:
        cx, cy = BW * fx, BH * fy
        G = A.layer(); dg = ImageDraw.Draw(G); dg.ellipse([cx - R * 2.6 * S, cy - R * 2.6 * S, cx + R * 2.6 * S, cy + R * 2.6 * S], fill=(255, 236, 150, 140)); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(R * S)))
        L = A.layer(); dl = ImageDraw.Draw(L); dl.polygon(sp(cx, cy, R * S, R * S * .45), fill=(255, 226, 100, 255)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(.8 * S)))
