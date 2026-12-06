import sys, os, random
sys.path.insert(0, '/tmp/quotes'); os.chdir('/tmp/quotes')
import render_fun as rf, quotecard as qc
from PIL import Image, ImageDraw, ImageFilter

def bub(text, side, size=58):
    fnt = qc.font(rf.F_SANS, size); ft = qc.font(rf.F_SANS, int(size*0.52))
    return rf.bubble(text, side, fnt, ft, "3:14 PM")

# ---------- аватар 800x800
A = 800
av = Image.new("RGBA", (A, A))
d = ImageDraw.Draw(av)
for y in range(A):
    t = y / A
    d.line([(0, y), (A, y)], fill=(int(70 + 30*t), int(52 + 10*t), int(150 - 30*t), 255))
def big_bubble(box, col, tail_left, rad=80):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", (A, A), (0,0,0,0)); ds = ImageDraw.Draw(sh)
    ds.rounded_rectangle([x0+6, y0+14, x1+6, y1+14], radius=rad, fill=(0,0,0,80))
    av.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d.rounded_rectangle(box, radius=rad, fill=col)
    if tail_left:
        d.polygon([(x0+30, y1-90), (x0-35, y1+35), (x0+110, y1-4)], fill=col)
    else:
        d.polygon([(x1-30, y1-90), (x1+35, y1+35), (x1-110, y1-4)], fill=col)
big_bubble((140, 150, 600, 470), (255, 255, 255, 255), True)
f = qc.font(rf.F_SANS_B, 230)
tw = f.getlength("?!"); asc, dsc = f.getmetrics()
d.text((370 - tw/2, 310 - (asc+dsc)/2 + 10), "?!", font=f, fill=(90, 60, 170, 255))
big_bubble((380, 470, 660, 650), (252, 236, 200, 255), False, rad=70)
emo = rf.EMO["eyes"].resize((130, 130), Image.LANCZOS)
av.alpha_composite(emo, (455, 495))
av.convert("RGB").save("/tmp/brand2/avatar.png")

# ---------- шапка 2560x1440
W, H = 2560, 1440
bn = Image.new("RGBA", (W, H), rf.BG + (255,))
pap = rf.paper(None, 91)
pap = pap.resize((W, int(W * pap.size[1] / pap.size[0])))
pap = pap.crop((0, 0, W, H)) if pap.size[1] >= H else pap.resize((W, H))
bn = Image.blend(bn, pap, 0.35)
rnd = random.Random(7)
faint = ["Where are you?", "Turn around.", "Mom, why?!", "Who is Jake?", "Wrong number", "Prove it",
         "That's not my cat", "...", "Hi Grandma!", "Surprise?", "I know", "Plot twist"]
pos = [(80, 90), (110, 560), (110, 1180), (90, 800), (1980, 120), (2140, 560), (1420, 1220), (2160, 860),
       (690, 90), (860, 1230), (2070, 1200), (1360, 60)]
layer = Image.new("RGBA", (W, H), (0,0,0,0))
for (x, y), t in zip(pos, faint):
    layer.alpha_composite(bub(t, rnd.choice(["me", "them"]), 52), (x, y))
layer.putalpha(layer.getchannel("A").point(lambda p: int(p * 0.45)))
bn.alpha_composite(layer)
sx0, sy0 = (W - 1546)//2, (H - 423)//2
d = ImageDraw.Draw(bn)
d.text((sx0 + 20, sy0 + 70), "Plot Twist Texts", font=qc.font(rf.F_SANS_B, 128), fill=(80, 55, 160, 255))
d.text((sx0 + 26, sy0 + 245), "Text stories with a twist ending", font=qc.font(rf.F_SANS_M, 50), fill=(60, 60, 60, 255))
d.text((sx0 + 26, sy0 + 312), "New every day", font=qc.font(rf.F_SANS, 42), fill=(110, 95, 80, 255))
b1 = bub("Where are you?", "them", 50)
b2 = bub("At the library :pray:", "me", 50)
b3 = bub("Turn around.", "them", 50)
x_r = sx0 + 1546 - 40
bn.alpha_composite(b1, (x_r - 560, sy0 + 55))
bn.alpha_composite(b2, (x_r - b2.size[0] + 10, sy0 + 55 + b1.size[1] - 10))
bn.alpha_composite(b3, (x_r - 560, sy0 + 55 + b1.size[1] + b2.size[1] - 20))
bn.convert("RGB").save("/tmp/brand2/banner.jpg", quality=90)
