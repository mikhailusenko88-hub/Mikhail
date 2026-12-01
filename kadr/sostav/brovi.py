# Барсик для обложек v5: смех-вырезка → взгляд влево на предмет (gaze) → «радостные глаза» (glaza) → радостные брови вместо «домика».
# Готовый итог лежит в geroi/barsik_v5.png — пересобирать только если меняется исходник. Координаты глаз — для исходника 448×709
# (geroi/barsik_smeh_src.png = g1_Барсик_smeh.png из elementy.zip сборок 39g/40b; у 42c он другого размера — не подходит).
#   python3 brovi.py geroi/barsik_smeh_src.png geroi/barsik_v5.png
import sys
from PIL import Image, ImageDraw, ImageFilter
import gaze, glaza
EYEBOX = [(100, 246, 186, 331), (257, 256, 346, 340)]
def barsik(src, out, dx=-.55, dy=.12):
    tmp = out + '.tmp.png'
    gaze.look(src, tmp, gaze.EYES['Барсик'], dx, dy); glaza.eyes(tmp, tmp, EYEBOX, peak=.40)
    im = Image.open(tmp).convert('RGBA'); W, H = im.size; res = im.copy()
    for (x0, y0, x1, y1) in EYEBOX:                       # старые брови «домиком» закрыть шерстью со лба
        M = Image.new('L', (W, H), 0); d = ImageDraw.Draw(M)
        d.ellipse([x0 - 14, y0 - 34, x1 + 14, y0 + 6], fill=255); d.ellipse([x0 + 2, y0 + 2, x1 - 2, y1 - 2], fill=0)
        M = M.filter(ImageFilter.GaussianBlur(3)); fur = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fur.paste(im, (0, 38))
        res = Image.composite(fur, res, M)
    L = Image.new('RGBA', (W * 4, H * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for (x0, y0, x1, y1) in EYEBOX:                       # новые брови — мягкие дуги
        cx = (x0 + x1) / 2; w = (x1 - x0) * .85; yb = y0 - 16
        d.arc([(cx - w / 2) * 4, (yb - 10) * 4, (cx + w / 2) * 4, (yb + 22) * 4], 200, 340, fill=(120, 62, 26, 210), width=18)
    L = L.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)); res.alpha_composite(L)
    res.putalpha(im.split()[3]); res.save(out)
    import os; os.remove(tmp)
if __name__ == '__main__':
    barsik(sys.argv[1], sys.argv[2])
