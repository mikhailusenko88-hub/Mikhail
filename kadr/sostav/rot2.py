# Улыбка «как в мультфильмах Диснея»: широкий рот-«D», уголки вверх, белые верхние зубки, розовый язык, тёмный контур,
# ямочки в уголках. Низ рта не заходит на ошейник (clamp_y). Claude, 02.12.2026
import math
from PIL import Image, ImageDraw, ImageFilter
def mouth(src, out, cx, ytop, half, depth, lift=.30, k=4, clamp_y=None, line=(60, 22, 26)):
    im = Image.open(src).convert('RGBA'); W, H = im.size
    if clamp_y is not None: depth = min(depth, clamp_y - ytop - 3)
    S = lambda x, y: (x * k, y * k)
    top = []; bot = []
    for i in range(61):
        t = i / 60; x = cx - half + 2 * half * t; s = math.sin(math.pi * t)
        yc = ytop - lift * depth * (1 - s) * 1.0          # уголки приподняты
        top.append((x, yc + depth * .10 * s))              # верхняя губа чуть прогнута вниз
        bot.append((x, yc + depth * (s ** .85)))           # нижняя — глубокая «D»
    poly = [S(*p) for p in top] + [S(*p) for p in reversed(bot)]
    M = Image.new('RGBA', (W * k, H * k), (0, 0, 0, 0)); d = ImageDraw.Draw(M)
    d.polygon(poly, fill=(78, 16, 30, 255))
    mask = Image.new('L', M.size, 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
    L = Image.new('RGBA', M.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(L)
    # язык
    tw, th = half * .62, depth * .42; ty = ytop + depth * .78 - lift * 0
    dl.ellipse([S(cx - tw, ty - th), S(cx + tw, ty + th * 1.2)], fill=(236, 110, 124, 255))
    dl.line([S(cx, ty - th * .7), S(cx, ty + th * .1)], fill=(196, 74, 92, 255), width=int(1.6 * k))
    # верхние зубки — белая полоса под верхней губой
    teeth = [S(x, y) for x, y in top[6:-6]] + [S(x, y + depth * .17 * math.sin(math.pi * (j + 6) / 60) ** .6) for j, (x, y) in reversed(list(enumerate(top[6:-6])))]
    dl.polygon(teeth, fill=(250, 248, 244, 255))
    M.paste(L, (0, 0), Image.composite(L.split()[3], Image.new('L', M.size, 0), mask))
    d = ImageDraw.Draw(M)
    d.line([S(*p) for p in top], fill=line + (255,), width=int(2.4 * k), joint='curve'); d.line([S(*p) for p in bot], fill=line + (255,), width=int(2.4 * k), joint='curve')
    for sgn in (-1, 1):   # ямочки
        x0 = cx + sgn * half; y0 = ytop - lift * depth
        d.arc([S(x0 - depth * .22, y0 - depth * .20), S(x0 + depth * .22, y0 + depth * .24)], 90 + sgn * 60 - 30, 90 + sgn * 60 + 30, fill=line + (200,), width=int(1.8 * k))
    M = M.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.3))
    im.alpha_composite(M); im.save(out)
