# Весёлый рот на 3D-вырезке героя: находит открытый рот «О» и рисует поверх широкую улыбку (rot.mouth). Claude, 02.12.2026
import numpy as np
from PIL import Image
from scipy import ndimage
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'covers'))
import rot, rot2
EXP = {'Топа': .26, 'Филя': .46, 'Рон': .32, 'Пик': .38, 'Барсик': .33}   # где рот по высоте фигуры (доля от макушки)
def find_mouth(src, who=None):
    """открытый рот «О»: тёмно-красная компактная область; из нескольких — ближняя к обычному месту рта у этого героя"""
    import os
    who = who or next((k for k in EXP if k in os.path.basename(src)), None)
    im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(int); r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    ys, xs = np.nonzero(al > 200); top = ys.min(); H = ys.max() - top
    m = (r - g > 45) & (r > 70) & (r < 175) & (g < 65) & (b < 95) & (al > 200)
    m[:top + int(H * .1)] = False; m[top + int(H * .55):] = False
    lab, n = ndimage.label(ndimage.binary_closing(m, iterations=1)); best = None; ey = EXP.get(who, .35)
    for i in range(1, n + 1):
        yy, xx = np.nonzero(lab == i); ar = len(yy)
        if ar < 25: continue
        w = xx.max() - xx.min() + 1; h = yy.max() - yy.min() + 1
        if w / h > 2.2 or h / w > 2.5 or ar / (w * h) < .2: continue
        d = abs((yy.mean() - top) / H - ey); sc = ar / (1 + (d / .04) ** 2)
        if best is None or sc > best['score']: best = dict(x0=xx.min(), x1=xx.max(), y0=yy.min(), y1=yy.max(), area=ar, H=H, score=sc)
    return best
def find_mouth_old(src):
    im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(int); r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    ys, xs = np.nonzero(al > 200); top, bot = ys.min(), ys.max(); H = bot - top; L, R = xs.min(), xs.max()
    y0, y1 = top + int(H * .12), top + int(H * .48)
    cx = (L + R) / 2; x0, x1 = int(cx - (R - L) * .35), int(cx + (R - L) * .35)
    m = np.zeros(al.shape, bool)
    dark = (r > g + 30) & (g < 80) & (b < 110) & (al > 200) & ((r + g + b) < 330)
    m[y0:y1, x0:x1] = dark[y0:y1, x0:x1]
    lab, n = ndimage.label(ndimage.binary_closing(m, iterations=2))
    if not n: return None
    sizes = ndimage.sum(m, lab, range(1, n + 1)); i = int(np.argmax(sizes)) + 1
    yy, xx = np.nonzero(lab == i)
    return dict(x0=xx.min(), x1=xx.max(), y0=yy.min(), y1=yy.max(), area=int(sizes[i - 1]), H=H)
def smile(src, out, wide=1.0, k=None):
    m = find_mouth(src)
    if not m or m['area'] < 30: Image.open(src).save(out); return None
    w = m['x1'] - m['x0'] + 1; h = m['y1'] - m['y0'] + 1; cxm = (m['x0'] + m['x1']) / 2; cym = (m['y0'] + m['y1']) / 2
    sz = max(w * 1.1, h * 1.3, m['H'] * .040) * wide
    # ошейник/шарф под ртом: ярко-красное (Рон) — низ рта выше него
    a = np.asarray(Image.open(src).convert('RGBA')).astype(int); r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    col = (r > 170) & (g < 90) & (b < 90) & (al > 200); xs0, xs1 = int(cxm - sz), int(cxm + sz); cl = None
    for yy in range(int(m['y0']), min(a.shape[0], int(m['y1'] + sz * 2))):
        if col[yy, max(0, xs0):xs1].sum() > sz * .5: cl = yy; break
    ytop = m['y0'] - h * .10
    rot2.mouth(src, out, cxm, ytop, sz * 1.05, max(h * 1.25, sz * .95), clamp_y=cl)
    return dict(m, collar=cl)
