# Обложка «как у 20–26, но нашими героями»: все пятеро у предмета, разные по глубине, смеются и СМОТРЯТ на предмет,
# без белых «наклеек» — тень на земле, тёплый контровой свет, общий тон сцены. Claude, 01.12.2026.
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'covers')); sys.path.insert(0, HERE)   # рядом: afisha.py, compose.py, covers/stil30.py, covers/rot.py (ветка studio)
from stil30 import *
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops
import gaze, glaza
FILES = {'Барсик': 'g1_Барсик_smeh.png', 'Рон': 'g2_Рон_smeh.png', 'Филя': 'g3_Филя_smeh.png', 'Топа': 'g4_Топа_smeh.png', 'Пик': 'g5_Пик_smeh.png'}
def prep(name, dx, dy=.1, happy=True):
    o = f'/tmp/h_{name}_{dx:+.2f}_{dy:+.2f}_{int(happy)}.png'
    if not os.path.exists(o):
        gaze.look(os.path.join(HERE, 'smeh', FILES[name]), o, gaze.EYES[name], dx, dy)
        if name == 'Барсик' and happy: glaza.eyes(o, o, [(100, 246, 186, 331), (257, 256, 346, 340)], peak=.40)
    return o
def hero(cv, name, cx, bottom, h, dx, flip=False, rot=0, tint=(255, 170, 110), tk=.10, rim=(255, 205, 150), rk=.55, shadow=.45, happy=True):
    im = Image.open(prep(name, -dx if flip else dx, happy=happy)).convert('RGBA')
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    hh = int(BH * h); ww = int(im.width * hh / im.height); im = im.resize((ww, hh), Image.LANCZOS)
    rgb = ImageEnhance.Color(im.convert('RGB')).enhance(1.12); rgb = Image.blend(rgb, Image.new('RGB', rgb.size, tint), tk)   # общий тон сцены
    a = im.split()[3]; im = Image.merge('RGBA', (*rgb.split(), a))
    er = a.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(5)); edge = ImageChops.subtract(a, er)   # контровой свет по краю
    rl = Image.new('RGBA', im.size, rim + (0,)); rl.putalpha(edge.point(lambda v: int(v * rk))); im.alpha_composite(rl)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    x = int(BW * cx - im.width / 2); y = int(BH * bottom - im.height)
    L = A.layer(); d = ImageDraw.Draw(L); fw = im.width * .62; fy = BH * bottom - hh * .02
    d.ellipse([BW * cx - fw / 2, fy - hh * .035, BW * cx + fw / 2, fy + hh * .035], fill=(40, 20, 50, int(255 * shadow)))   # тень на земле
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(14 * S)))
    sh = Image.new('RGBA', im.size, (30, 15, 40, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(18 * S)).point(lambda v: int(v * .25))); cv.alpha_composite(sh, (x + 10 * S, y + 6 * S))
    cv.alpha_composite(im, (x, y))
def sparkle(cv, cx, cy, r, n=14, seed=3, col=(255, 250, 220)):
    rnd = random.Random(seed); L = A.layer(); d = ImageDraw.Draw(L)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); rr = BH * r * rnd.uniform(.6, 1.1); x = BW * cx + math.cos(a) * rr * 1.2; y = BH * cy + math.sin(a) * rr * .8; s = S * rnd.uniform(5, 13)
        d.polygon([(x, y - s * 2), (x + s * .35, y - s * .35), (x + s * 2, y), (x + s * .35, y + s * .35), (x, y + s * 2), (x - s * .35, y + s * .35), (x - s * 2, y), (x - s * .35, y - s * .35)], fill=col + (235,))
    cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(5 * S))); cv.alpha_composite(L)
