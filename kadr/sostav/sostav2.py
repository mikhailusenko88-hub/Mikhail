# Обложка-раскладка без наложений (Claude, 02.12.2026). Михаил 01.12: «одного выше, одного ниже, одного повёрнутым… чтобы
# ничего друг друга не задевало, ни предметы, чтобы фон был виден». Подбор: каждому герою — своё место (слот), раскладчик
# двигает и чуть уменьшает героя, пока он не перестанет задевать соседей, вещь, логотип, плашку серии и свиток (лицо — всегда целиком).
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'covers')); sys.path.insert(0, HERE)   # рядом: afisha.py, compose.py, covers/stil30.py, covers/rot.py (ветка studio)
from stil30 import *
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
import numpy as np
G = 4   # сетка проверки: 1 клетка = 4 пикселя кадра 1280×720
GW, GH = 1280 // G, 720 // G
def zone_mask(boxes):
    m = np.zeros((GH, GW), bool)
    for (x0, y0, x1, y1) in boxes: m[int(y0 * GH):int(y1 * GH), int(x0 * GW):int(x1 * GW)] = True
    return m
def sprite(path, flip=False, sat=1.12, tint=(255, 170, 110), tk=.08):
    im = Image.open(path).convert('RGBA'); bb = im.getbbox(); im = im.crop(bb)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    rgb = ImageEnhance.Color(im.convert('RGB')).enhance(sat); rgb = Image.blend(rgb, Image.new('RGB', rgb.size, tint), tk)
    return Image.merge('RGBA', (*rgb.split(), im.split()[3]))
def mask_of(im, cx, bottom, h, rot=0, ff=.5):
    """маска на сетке + рамка лица (верхние 42 % фигуры)"""
    hh = h * 720; ww = im.width * hh / im.height; s = im.resize((max(1, int(ww / G)), max(1, int(hh / G))), Image.BILINEAR)
    if rot: s = s.rotate(rot, expand=True)
    a = np.asarray(s.split()[3]) > 60; m = np.zeros((GH, GW), bool); face = np.zeros((GH, GW), bool)
    x0 = int(cx * GW - s.width / 2); y0 = int(bottom * GH - s.height)
    ys, xs = np.nonzero(a); ys = ys + y0; xs = xs + x0; ok = (ys >= 0) & (ys < GH) & (xs >= 0) & (xs < GW)
    m[ys[ok], xs[ok]] = True
    top = ys.min() if len(ys) else 0; fl = top + int((ys.max() - top) * ff) if len(ys) else 0
    f = ok & (ys <= fl); face[ys[f], xs[f]] = True
    fall = (ys <= fl).sum(); out_face = 1 - f.sum() / max(1, fall)   # доля лица за краем кадра
    return m, face, out_face
def solve(items, forbid_face, forbid_body, objs_mask, tries=None):
    """items: [{im, cx, bottom, h, rot, dx, dy, dh}] — по порядку важности. Возвращает подобранные cx, bottom, h."""
    taken = objs_mask.copy(); res = []
    for it in items:
        best = None
        for dh in np.linspace(1.0, it.get('minh', .78), 6):
            for ddx in [0] + [s * v for v in np.linspace(.01, it.get('dx', .07), 5) for s in (1, -1)]:
                for ddy in [0] + [s * v for v in np.linspace(.01, it.get('dy', .05), 4) for s in (1, -1)]:
                    cx, bt, h = it['cx'] + ddx, it['bottom'] + ddy, it['h'] * dh
                    m, face, fo = mask_of(it['im'], cx, bt, h, it.get('rot', 0), it.get('ff', .5))
                    area = m.sum() + 1
                    tk = taken & ~objs_mask if it.get('on_obj') else taken
                    ov = (m & tk).sum() / area; fz = (face & forbid_face).sum() / (face.sum() + 1); bz = (m & forbid_body).sum() / area
                    cost = ov * 40 + fz * 60 + fo * 80 + bz * 6 + (1 - dh) * 2 + abs(ddx) * 6 + abs(ddy) * 6
                    if best is None or cost < best[0]: best = (cost, cx, bt, h, m, ov, fz)
            if best and best[5] < .01 and best[6] < .005: break
        cost, cx, bt, h, m, ov, fz = best; taken |= m
        res.append(dict(it, cx=cx, bottom=bt, h=h, overlap=round(float(ov), 3), face_hidden=round(float(fz), 3)))
    return res
def draw_hero(cv, it, rim=(255, 205, 150), rk=.5, shadow=.42, mound=None):
    im = it['im']; hh = int(BH * it['h']); ww = int(im.width * hh / im.height); im = im.resize((ww, hh), Image.LANCZOS)
    a = im.split()[3]; er = a.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(5)); edge = ImageChops.subtract(a, er)
    rl = Image.new('RGBA', im.size, rim + (0,)); rl.putalpha(edge.point(lambda v: int(v * rk))); im.alpha_composite(rl)
    if it.get('rot'): im = im.rotate(it['rot'], resample=Image.BICUBIC, expand=True)
    x = int(BW * it['cx'] - im.width / 2); y = int(BH * it['bottom'] - im.height)
    if mound:   # сугроб/кочка под ногами — кто «выше», тот стоит на горке, а не висит в воздухе
        L = A.layer(); d = ImageDraw.Draw(L); w = im.width * mound; fy = BH * it['bottom']
        d.ellipse([BW * it['cx'] - w, fy - hh * .06, BW * it['cx'] + w, fy + hh * .55], fill=(252, 238, 242, 255))
        L2 = A.layer(); ImageDraw.Draw(L2).ellipse([BW * it['cx'] - w * .9, fy + hh * .02, BW * it['cx'] + w * .9, fy + hh * .55], fill=(170, 140, 200, 120))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(4 * S))); cv.alpha_composite(L2.filter(ImageFilter.GaussianBlur(18 * S)))
    L = A.layer(); d = ImageDraw.Draw(L); fw = im.width * .6; fy = BH * it['bottom']
    d.ellipse([BW * it['cx'] - fw / 2, fy - hh * .03, BW * it['cx'] + fw / 2, fy + hh * .03], fill=(40, 20, 60, int(255 * shadow)))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(12 * S)))
    cv.alpha_composite(im, (x, y))
def debug(res, forbid_face, forbid_body, objs, out):
    img = np.zeros((GH, GW, 3), np.uint8); img[forbid_body] = (80, 80, 80); img[forbid_face] = (160, 40, 40); img[objs] = (40, 160, 40)
    for i, it in enumerate(res):
        m, face, _ = mask_of(it['im'], it['cx'], it['bottom'], it['h'], it.get('rot', 0)); c = np.array([(60, 120, 255), (255, 200, 0), (200, 80, 255), (0, 220, 220), (255, 120, 60)][i % 5])
        img[m] = (img[m] * .4 + c * .6).astype(np.uint8)
    Image.fromarray(img).resize((640, 360), Image.NEAREST).save(out)
def chrome_zones(series, lines, maxw=.56, base=96):
    """где на кадре логотип, «СЕРИЯ N» и свиток (доли кадра)"""
    cv = Image.new('RGBA', (BW, BH), (0, 0, 0, 0))
    A.C.logo(cv, .8); lg = np.asarray(cv.split()[3]) > 20
    cv2 = Image.new('RGBA', (BW, BH), (0, 0, 0, 0)); A.C.pill(cv2, series); pl = np.asarray(cv2.split()[3]) > 20
    cv3 = Image.new('RGBA', (BW, BH), (0, 0, 0, 0)); A.C.PAD = 30; A.C.banner(cv3, lines, 'center', maxw=maxw, base=base); bn = np.asarray(cv3.split()[3]) > 20
    def box(m):
        ys, xs = np.nonzero(m); return (xs.min() / BW, ys.min() / BH, (xs.max() + 1) / BW, (ys.max() + 1) / BH)
    return box(lg), box(pl), box(bn)
