# «Улыбающиеся глаза»: нижнее веко поднимается дугой (щёки при смехе) и закрывает низ глаза шерстью со лба.
#   eyes(src, out, [(x0, y0, x1, y1), ...], peak=.5, src_dy=-130) — рамки глаз (белок), peak — до какой доли высоты глаза поднимается веко,
#   src_dy — откуда брать шерсть (сдвиг по y; отрицательный — со лба)
import math
from PIL import Image, ImageDraw, ImageFilter
def eyes(src, out, boxes, peak=.5, src_dy=-130, line=(96, 54, 30), lw=3.0, k=4, pad=4):
    im = Image.open(src).convert('RGBA'); W, H = im.size; res = im.copy()
    for (x0, y0, x1, y1) in boxes:
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad
        ypk = y1 - (y1 - y0) * peak
        arc = []
        for i in range(81):
            t = i / 80; x = cx - rx + 2 * rx * t
            yb = cy + ry * math.sqrt(max(0, 1 - ((x - cx) / rx) ** 2))
            ya = yb - (yb - ypk) * math.sin(math.pi * t) ** .6
            arc.append((x, ya, yb))
        M = Image.new('L', (W * k, H * k), 0); d = ImageDraw.Draw(M)
        poly = [(x * k, ya * k) for x, ya, yb in arc] + [(x * k, (yb + 1.5) * k) for x, ya, yb in reversed(arc)]
        d.polygon(poly, fill=255); M = M.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1))
        fur = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fur.paste(im, (0, -src_dy))   # сдвиг: пиксель (x, y) берётся из (x, y + src_dy)
        res = Image.composite(fur, res, M)
        L = Image.new('RGBA', (W * k, H * k), (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
        P = [(x * k, ya * k) for x, ya, yb in arc[6:-6]]
        dl.line(P, fill=line + (120,), width=int(lw * 2.6 * k), joint='curve'); L = L.filter(ImageFilter.GaussianBlur(2.0 * k))
        dl = ImageDraw.Draw(L); dl.line(P, fill=line + (255,), width=int(lw * k), joint='curve')
        res.alpha_composite(L.resize((W, H), Image.LANCZOS))
    res.putalpha(im.split()[3]); res.save(out)
if __name__ == '__main__':
    import sys
    eyes('smeh/g1_Барсик_smeh.png', 'barsik_happy.png', [(100, 246, 186, 331), (257, 256, 346, 340)], peak=float(sys.argv[1]) if len(sys.argv) > 1 else .5)
