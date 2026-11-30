import sys, math, os
sys.path.insert(0, os.environ.get('OBLOZHKA', '.'))
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import compose as C
S, W, H = C.S, C.W, C.H
E = os.environ.get('EL', 'el') + '/'

def hero(name, h, flip=False):
    im = Image.open(name if name.startswith('/') else E + name).convert('RGBA')
    im = im.crop(im.getbbox())
    k = h / im.height
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def shadowed(img, el, xy, blur=14, alpha=110):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    a = el.split()[3].point(lambda v: v * alpha // 255)
    blk = Image.new('RGBA', el.size, (20, 10, 30, 255)); blk.putalpha(a)
    sh.alpha_composite(blk, (xy[0] + 10 * S, xy[1] + 14 * S))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur * S)))
    img.alpha_composite(el, xy)

def glow(img, cx, cy, r, col):
    g = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * .45)))

import os
LINES=['ПОЧЕМУ РАНО', 'ТЕМНЕЕТ?!']
BARS=os.environ.get('BARS','g1_Барсик_udiv.png'); RON=os.environ.get('RON','g2_Рон_udiv.png')
BH,RH,BX,BY,RX,RY=[int(v) for v in os.environ.get('GEO','560,540,-10,40,10,60').split(',')]
def main(variant, out):
    bg = Image.open(E + 'f1_winter_evening.jpg').convert('RGB').resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Color(bg).enhance(1.5); bg = ImageEnhance.Contrast(bg).enhance(1.12); bg = ImageEnhance.Brightness(bg).enhance(1.08)
    img = bg.convert('RGBA')
    # небо: закат сверху (оранжевый → малиновый), справа — уже ночь
    sky = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sky)
    for y in range(int(H * .62)):
        t = y / (H * .62)
        c = (int(255 * (1 - t) + 200 * t), int(150 * (1 - t) + 80 * t), int(60 * (1 - t) + 190 * t), int(120 * (1 - t * .8)))
        sd.line([(0, y), (W, y)], fill=c)
    img.alpha_composite(sky)
    night = Image.new('RGBA', (W, H), (0, 0, 0, 0)); nd = ImageDraw.Draw(night)
    for x in range(W):
        t = max(0, (x - W * .55) / (W * .45))
        nd.line([(x, 0), (x, H)], fill=(25, 30, 95, int(200 * t ** 1.3)))
    img.alpha_composite(night)
    d = ImageDraw.Draw(img)
    import random; random.seed(4)
    for _ in range(40):
        x = random.randint(int(W * .70), W - 10 * S); y = random.randint(10 * S, int(H * .45)); r = random.choice([2, 3, 4]) * S
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, 230))
    # луна справа, солнце садится слева
    glow(img, int(W * .90), int(H * .16), 90 * S, (255, 250, 210, 170))
    d.ellipse([W * .90 - 46 * S, H * .16 - 46 * S, W * .90 + 46 * S, H * .16 + 46 * S], fill=(255, 248, 205, 255))
    d.ellipse([W * .90 - 26 * S, H * .16 - 58 * S, W * .90 + 64 * S, H * .16 + 30 * S], fill=(40, 44, 120, 255))
    glow(img, int(W * .13), int(H * .50), 160 * S, (255, 180, 60, 200))
    # будильник по центру с сиянием
    clock = hero('v_clock_GLAVNOE.png', 500 * S).rotate(-8, resample=Image.BICUBIC, expand=True)
    glow(img, W // 2, int(H * .40), 260 * S, (255, 236, 160, 210))
    shadowed(img, clock, (W // 2 - clock.width // 2, int(H * .03)))
    # герои крупно
    bars = hero(BARS, BH * S)
    ron = hero(RON, RH * S, flip=True)
    shadowed(img, bars, (BX * S, H - bars.height + BY * S))
    shadowed(img, ron, (W - ron.width + RX * S, H - ron.height + RY * S))
    if variant == 'pik':
        pik = hero('g3_Пик_udiv.png', 300 * S)
        shadowed(img, pik, (int(W * .26), int(H * .30)))
    C.logo(img, .62)
    C.pill(img, 'СЕРИЯ 42')
    C.banner(img, LINES, 'center', float(os.environ.get('BMW','.56')), int(os.environ.get('BFS','88')))
    fin = img.convert('RGB').resize((1280, 720), Image.LANCZOS)
    fin.save(out, quality=93)
    fin.resize((320, 180), Image.LANCZOS).save(out.replace('.jpg', '_mini.png'))
    fin.resize((168, 94), Image.LANCZOS).save(out.replace('.jpg', '_mini168.png'))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
