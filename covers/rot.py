# Нарисовать открытый смеющийся рот поверх вырезки героя: углы (lx,ly),(rx,ry), центр верхней губы cy, глубина низа by.
import sys, math
from PIL import Image, ImageDraw, ImageFilter
def mouth(src, out, lx, ly, rx, ry, cy, by, k=4, keep_center=None):
    im = Image.open(src).convert('RGBA'); W, H = im.size
    M = Image.new('RGBA', (W * k, H * k), (0, 0, 0, 0)); d = ImageDraw.Draw(M)
    S = lambda p: (p[0] * k, p[1] * k)
    top = []; bot = []
    for i in range(41):
        t = i / 40; x = lx + (rx - lx) * t; yb = ly + (ry - ly) * t
        top.append(S((x, yb + (cy - (ly + ry) / 2) * math.sin(math.pi * t))))
        bot.append(S((x, yb + (by - (ly + ry) / 2) * math.sin(math.pi * t) ** .8)))
    poly = top + bot[::-1]
    d.polygon(poly, fill=(92, 24, 30, 255))
    # язык
    tx = (lx + rx) / 2; tw = (rx - lx) * .30; tyb = by - 1.5; th = (by - cy) * .48
    tm = Image.new('L', M.size, 0); ImageDraw.Draw(tm).polygon(poly, fill=255)
    T = Image.new('RGBA', M.size, (0, 0, 0, 0)); ImageDraw.Draw(T).ellipse([S((tx - tw, tyb - th)), S((tx + tw, tyb + th * .7))], fill=(232, 112, 120, 255))
    ImageDraw.Draw(T).line([S((tx, tyb - th * .8)), S((tx, tyb - th * .1))], fill=(190, 70, 85, 255), width=k)
    M.paste(T, (0, 0), Image.composite(T.split()[3], Image.new('L', M.size, 0), tm))
    # верхние зубки-блик
    d.line(top, fill=(70, 34, 34, 255), width=int(2.2 * k), joint='curve'); d.line(bot, fill=(70, 34, 34, 255), width=int(2.2 * k), joint='curve')
    M = M.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.35))
    im.alpha_composite(M); im.save(out)
if __name__ == '__main__':
    a = sys.argv; mouth(a[1], a[2], *map(float, a[3:9]))
