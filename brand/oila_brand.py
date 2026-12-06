import sys, os
sys.path.insert(0, '/tmp/quotes'); os.chdir('/tmp/quotes')
import render_fun as rf, quotecard as qc
from PIL import Image, ImageDraw, ImageFilter
import random

def bub(text, side, size=58, scale=1.0):
    fnt = qc.font(rf.F_SANS, size); ft = qc.font(rf.F_SANS, int(size*0.52))
    im = rf.bubble(text, side, fnt, ft, "19:30")
    if scale != 1: im = im.resize((int(im.size[0]*scale), int(im.size[1]*scale)), Image.LANCZOS)
    return im

# ---------- аватар 800x800
A = 800
av = Image.new("RGBA", (A, A), (0, 0, 0, 0))
g = Image.new("RGBA", (A, A))
d = ImageDraw.Draw(g)
for y in range(A):
    t = y / A
    c = (int(32 + 20*t), int(150 - 40*t), int(160 - 30*t))
    d.line([(0, y), (A, y)], fill=c + (255,))
av.alpha_composite(g)
d = ImageDraw.Draw(av)
# пузырь 1 (белый, слева вверху)
def big_bubble(box, col, tail_left):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", (A, A), (0,0,0,0)); ds = ImageDraw.Draw(sh)
    ds.rounded_rectangle([x0+6, y0+12, x1+6, y1+12], radius=70, fill=(0,0,0,70))
    av.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d.rounded_rectangle(box, radius=70, fill=col)
    if tail_left:
        d.polygon([(x0+30, y1-90), (x0-35, y1+35), (x0+110, y1-4)], fill=col)
    else:
        d.polygon([(x1-30, y1-90), (x1+35, y1+35), (x1-110, y1-4)], fill=col)
big_bubble((150, 170, 560, 400), (255, 255, 255, 255), True)
# три точки «печатает»
for k in range(3):
    cx = 270 + k*85
    d.ellipse([cx-28, 285-28, cx+28, 285+28], fill=(150, 150, 150, 255))
big_bubble((270, 430, 660, 640), (252, 236, 200, 255), False)
emo = rf.EMO["laugh"].resize((150, 150), Image.LANCZOS)
av.alpha_composite(emo, (335, 460))
heart = rf.EMO["heart"].resize((110, 110), Image.LANCZOS)
av.alpha_composite(heart, (520, 480))
av.convert("RGB").save("/tmp/brand/avatar.png")

# ---------- шапка 2560x1440
W, H = 2560, 1440
bn = Image.new("RGBA", (W, H), rf.BG + (255,))
pap = rf.paper(None, 77)
pap = pap.resize((W, int(W * pap.size[1] / pap.size[0])))
pap = pap.crop((0, 0, W, H)) if pap.size[1] >= H else pap.resize((W, H))
bn = Image.blend(bn, pap, 0.35)
# бледные пузыри по краям (видны на ТВ)
rnd = random.Random(5)
faint = ["Bolam, yaxshimisan?", "Xo'p, oyi", "Qayerdasan?", "Ok", "Non olib kel", "Rahmat",
         "Kel, choy ichamiz", "Xo'p", "Sen qachon uylanasan?", "Yetib keldim", "Osh qildim", "Dam olish kuni"]
faint = [t.replace("o'", "oʻ").replace("O'", "Oʻ") for t in faint]
layer = Image.new("RGBA", (W, H), (0,0,0,0))
pos = [(80, 90), (110, 560), (110, 1180), (90, 800), (1980, 120), (2140, 560), (1420, 1220), (2160, 860),
       (690, 90), (860, 1230), (2070, 1200), (1360, 60)]
for (x, y), t in zip(pos, faint):
    im = bub(t, rnd.choice(["me", "them"]), 52)
    layer.alpha_composite(im, (x, y))
layer.putalpha(layer.getchannel("A").point(lambda p: int(p * 0.45)))
bn.alpha_composite(layer)
# безопасная зона 1546x423 по центру
sx0, sy0 = (W - 1546)//2, (H - 423)//2
d = ImageDraw.Draw(bn)
ft = qc.font(rf.F_SANS_B, 170)
d.text((sx0 + 10, sy0 + 30), "Oila chati", font=ft, fill=(35, 110, 120, 255))
fs = qc.font(rf.F_SANS_M, 50)
d.text((sx0 + 16, sy0 + 230), "Kulgili oilaviy yozishmalar", font=fs, fill=(60, 60, 60, 255))
fs2 = qc.font(rf.F_SANS, 42)
d.text((sx0 + 16, sy0 + 300), "Смешные семейные переписки", font=fs2, fill=(110, 95, 80, 255))
# три пузыря справа
b1 = bub("Bolam, ovqatlandingmi?", "them", 50)
b2 = bub("Ha, oyi :smile:", "me", 50)
b3 = bub("Uyga kel, osh qildim :love:", "them", 50)
x_r = sx0 + 1546 - 10
bn.alpha_composite(b1, (x_r - 690, sy0 + 40))
bn.alpha_composite(b2, (x_r - b2.size[0] + 10, sy0 + 40 + b1.size[1] - 10))
bn.alpha_composite(b3, (x_r - 690, sy0 + 40 + b1.size[1] + b2.size[1] - 20))
bn.convert("RGB").save("/tmp/brand/banner.jpg", quality=90)
print(b1.size, b2.size, b3.size)
