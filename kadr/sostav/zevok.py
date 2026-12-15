# Зевающий рот на 3D-вырезке героя с закрытыми глазами (поза laugh) — большой овал с язычком и верхними зубками. Claude, 16.12.2026 (серия 70)
# Место рта — доли от рамки фигуры (bbox): у поз laugh рот закрыт, ulybka.find_mouth его не видит и у Топы рисовала улыбку на веке.
from PIL import Image, ImageDraw, ImageFilter
ROT = {('Рон', 'left'): (.318, .268), ('Рон', 'right'): (.682, .268), ('Топа', 'left'): (.385, .268), ('Топа', 'right'): (.735, .275), ('Филя', 'left'): (.305, .425), ('Филя', 'right'): (.695, .425)}   # центр рта (x, y)
RAZ = {'Рон': (.095, .068), 'Топа': (.105, .062), 'Филя': (.10, .050)}   # полуоси: доля ширины, доля высоты
def zev(src, out, who, side, k=4, scale=1.0, dx=0, dy=0):
    im = Image.open(src).convert('RGBA'); im = veki(im, side) if who == 'Топа' else im; W, H = im.size; x0, y0, x1, y1 = im.getbbox(); w, h = x1 - x0, y1 - y0
    fx, fy = ROT[(who, side)]; rx, ry = RAZ[who]; cx, cy = x0 + (fx + dx) * w, y0 + (fy + dy) * h; rx, ry = rx * w * scale, ry * h * scale
    M = Image.new('RGBA', (W * k, H * k), (0, 0, 0, 0)); d = ImageDraw.Draw(M); box = lambda a, b, c, e: [a * k, b * k, c * k, e * k]
    mask = Image.new('L', M.size, 0); ImageDraw.Draw(mask).ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=(84, 16, 32, 255))
    L = Image.new('RGBA', M.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
    dl.ellipse(box(cx - rx * .55, cy - ry * .25, cx + rx * .55, cy + ry * .55), fill=(52, 6, 18, 255))   # глубина
    dl.ellipse(box(cx - rx * .78, cy + ry * .28, cx + rx * .78, cy + ry * 1.35), fill=(240, 112, 128, 255))   # язычок
    dl.line([(cx * k, (cy + ry * .42) * k), (cx * k, (cy + ry * .9) * k)], fill=(200, 76, 94, 255), width=int(1.5 * k))
    dl.chord(box(cx - rx * .80, cy - ry * 1.15, cx + rx * .80, cy - ry * .55), 0, 180, fill=(252, 250, 246, 255))   # зубки сверху
    M.paste(L, (0, 0), Image.composite(L.split()[3], Image.new('L', M.size, 0), mask))
    ImageDraw.Draw(M).ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), outline=(60, 22, 26, 255), width=int(2.4 * k))
    im.alpha_composite(M.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.3))); im.save(out)
# 16.12: веки Топы в позах laugh — бордовые, после «ярче» краснеют («красные глаза»); перекрасить в цвет шерсти. Центры век — в точках исходного спрайта 353×639.
VEKI = {'left': ((113, 75), (212, 83)), 'right': ((161, 91), (277, 103))}
def veki(im, side):
    import numpy as np
    a = np.asarray(im.convert('RGBA')).astype(np.float32).copy(); H, W = a.shape[:2]; k = H / 639; yy, xx = np.mgrid[0:H, 0:W]
    for cx, cy in VEKI[side]:
        z = (((xx - cx * k) / (44 * k)) ** 2 + ((yy - cy * k) / (42 * k)) ** 2) < 1
        m = z & (a[..., 0] - a[..., 1] > 32) & (a[..., 2] < 42) & (a[..., 3] > 120)
        for c, v in enumerate((150, 98, 60)): a[..., c][m] = a[..., c][m] * .45 + v * .55
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
def topa_smeh(src, out, side):   # Топа смеётся: ulybka.find_mouth принимала бордовое веко за рот — улыбка стояла на глазу (обложки 67 и 69)
    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'covers')); import rot2
    im = veki(Image.open(src), side); im.save(out); x0, y0, x1, y1 = im.getbbox(); w, h = x1 - x0, y1 - y0; fx, fy = ROT[('Топа', side)]
    rot2.mouth(out, out, x0 + fx * w, y0 + (fy - .035) * h, .115 * w, .072 * h)
