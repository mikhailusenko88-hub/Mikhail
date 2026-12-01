# Взгляд в сторону: радужка сдвигается внутри глаза (белок закрашивается заново). EYES — глаза героев в вырезках поз «smeh».
#   look(src, out, eyes, dx, dy) — dx, dy в долях радиуса радужки (−1…1), «+» — вправо/вниз
import math
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
EYES = {   # (центр глаза x, y, полуоси rx, ry; центр радужки x, y, радиус)
 'Барсик': [(143, 288, 41, 41, 148, 286, 35), (301, 298, 43, 40, 298, 296, 37)],
 'Рон':    [(117, 132, 21, 30, 115, 132, 22), (221, 130, 28, 31, 219, 127, 22)],
 'Филя':   [(153, 428, 42, 66, 147, 427, 36), (307, 427, 60, 65, 295, 427, 36)],
 'Топа':   [(205, 166, 41, 54, 205, 165, 38), (383, 167, 46, 53, 374, 165, 39)],
 'Пик':    [(168, 226, 37, 44, 169, 225, 28), (286, 225, 37, 43, 282, 225, 29)],
}
def look(src, out, eyes, dx, dy=0.0, k=4):
    im = Image.open(src).convert('RGBA'); W, H = im.size; a = np.asarray(im).astype(np.float32); res = im.copy()
    for (ex, ey, rx, ry, ix, iy, ir) in eyes:
        # цвет белка — светлые пиксели внутри глаза вне радужки
        yy, xx = np.mgrid[0:H, 0:W]
        inE = ((xx - ex) / rx) ** 2 + ((yy - ey) / ry) ** 2 <= 1
        outI = (xx - ix) ** 2 + (yy - iy) ** 2 > (ir * 1.08) ** 2
        lum = a[..., :3].mean(-1)
        m = inE & outI & (lum > 150)
        col = np.median(a[m][:, :3], 0) if m.sum() > 20 else np.array([235, 238, 242.])
        # белок: заливка с мягкой тенью сверху (веко)
        sc = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sc)
        for i in range(int(ey - ry), int(ey + ry) + 1):
            t = (i - (ey - ry)) / (2 * ry); sh = .80 + .20 * min(1, t / .45)
            d.line([(ex - rx, i), (ex + rx, i)], fill=tuple(int(c * sh) for c in col) + (255,))
        ME = Image.new('L', (W * k, H * k), 0); ImageDraw.Draw(ME).ellipse([(ex - rx + 1) * k, (ey - ry + 1) * k, (ex + rx - 1) * k, (ey + ry - 1) * k], fill=255)
        ME = ME.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7))
        # радужка из исходника, сдвинутая
        MI = Image.new('L', (W * k, H * k), 0); r2 = ir * 1.04; ImageDraw.Draw(MI).ellipse([(ix - r2) * k, (iy - r2) * k, (ix + r2) * k, (iy + r2) * k], fill=255)
        MI = MI.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))
        iris = im.copy(); iris.putalpha(MI)
        ox, oy = int(round(dx * ir)), int(round(dy * ir))
        sh_ = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh_.alpha_composite(iris, (ox, oy))
        layer = sc.copy(); layer.alpha_composite(sh_)
        layer.putalpha(ImageChops.multiply(layer.split()[3], ME))
        res.alpha_composite(layer)
    res.putalpha(im.split()[3]); res.save(out)
if __name__ == '__main__':
    import sys
    from PIL import Image as I
    tiles = []
    for nm, fn in [('Барсик', 'g1_Барсик_smeh.png'), ('Рон', 'g2_Рон_smeh.png'), ('Филя', 'g3_Филя_smeh.png'), ('Топа', 'g4_Топа_smeh.png'), ('Пик', 'g5_Пик_smeh.png')]:
        for dx in (-.55, .55):
            o = f'/tmp/look_{nm}_{dx}.png'; look('smeh/' + fn, o, EYES[nm], dx, .1); tiles.append(o)
    print(tiles)
