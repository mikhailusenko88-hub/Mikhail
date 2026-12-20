"""Аватар (800×800) и баннер (2560×1440, важное — в середине 1546×423) канала «Yaari Chat» (бывш. Ghar Ki Chat, 20.12.2026).
Аватар — белый пузырёк переписки со смеющимся эмодзи и тремя точками «typing…» на оранжево-розовом фоне.
python3 make_brand.py <папка ветки quotes: fonts/, brand/emoji/> -> brand/avatar.png, brand/banner.png"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

Q = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/quotes")
RED1, RED2, GOLD = (255, 120, 30), (205, 30, 120), (255, 196, 40)   # оранжево-розовый фон канала
RED = (230, 50, 120)
TEA = (176, 52, 20)


def grad(w, h, a=RED1, b=RED2):
    t = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray((np.array(a) + (np.array(b) - np.array(a)) * t * np.ones((1, w, 1))).astype(np.uint8))


def font(name, size):
    return ImageFont.truetype(str(Q / "fonts" / name), size)


def emoji(name, size):
    return Image.open(Q / "brand" / "emoji" / f"{name}.png").convert("RGBA").resize((size, size), Image.LANCZOS)


def cay(d, cx, cy, k):
    """Турецкий стакан чая «ince belli» на блюдце: тюльпан с талией, чай внутри."""
    S = 150 * k
    d.ellipse((cx - S * 1.5, cy + S * 1.25, cx + S * 1.5, cy + S * 1.6), fill=GOLD + (255,))          # блюдце
    pts = []
    for i in range(41):                                       # контур тюльпана: шире сверху и снизу, талия в середине
        y = -1.2 + 2.4 * i / 40
        w = 0.62 + 0.18 * (abs(y) ** 1.6) - 0.08 * (1 if abs(y) < 0.3 else 0)
        pts.append((cx + w * S, cy + y * S))
    glass = pts + [(cx - x + cx - cx, y) for x, y in reversed(pts)]
    glass = pts + [(2 * cx - x, y) for x, y in reversed(pts)]
    d.polygon(glass, fill=(235, 240, 245, 255))
    tea = [(x, y) for x, y in pts if y > cy - 0.85 * S]
    d.polygon(tea + [(2 * cx - x, y) for x, y in reversed(tea)], fill=TEA + (255,))
    d.line([pts[0], (2 * cx - pts[0][0], pts[0][1])], fill=(200, 205, 210, 255), width=max(4, int(S * 0.05)))


def avatar():
    S = 1600
    img = grad(S, S).convert("RGBA")
    lay = Image.new("RGBA", (S, S))
    sh = Image.new("RGBA", (S, S))
    cx = S // 2
    body = (cx - 520, 380, cx + 520, 1120)
    tail = [(cx - 330, 1080), (cx - 430, 1320), (cx - 130, 1110)]
    for d_, col, o in ((ImageDraw.Draw(sh), (0, 40, 20, 120), 24), (ImageDraw.Draw(lay), (255, 255, 255, 255), 0)):
        d_.rounded_rectangle(tuple(v + o for v in body), 200, fill=col)
        d_.polygon([(x + o, y + o) for x, y in tail], fill=col)
    d = ImageDraw.Draw(lay)
    for i, col in enumerate([RED, GOLD, (110, 70, 210)]):          # «typing…»
        x = cx - 250 + i * 250
        d.ellipse((x - 75, 930 - 75, x + 75, 930 + 75), fill=col + (255,))
    e = emoji("laugh", 330)
    lay.paste(e, (cx - 165, 470), e)
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(22)))
    img = Image.alpha_composite(img, lay).convert("RGB").resize((800, 800), Image.LANCZOS)
    img.save("brand/avatar.png")
    m = Image.new("L", (800, 800))
    ImageDraw.Draw(m).ellipse((0, 0, 799, 799), fill=255)
    circ = Image.new("RGB", (800, 800), (255, 255, 255))
    circ.paste(img, mask=m)
    prev = Image.new("RGB", (1000, 820), (245, 245, 245))
    prev.paste(circ, (10, 10))
    prev.paste(circ.resize((98, 98), Image.LANCZOS), (860, 30))
    prev.paste(circ.resize((48, 48), Image.LANCZOS), (885, 160))
    prev.save("brand/avatar_preview.png")


def banner():
    W, H = 2560, 1440
    SX0, SY0 = 507, 508
    img = grad(W, H)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(0, W, 90):
        for j in range(0, H, 90):
            x = i + (j // 90 % 2) * 45
            d.ellipse((x, j, x + 8, j + 8), fill=(255, 255, 255, 26))
    fb = font("FiraSans-Medium.ttf", 44)
    bubs = [("l", "Bhai kal exam hai?", None), ("r", "Haan, kyun?", "sweat"), ("l", "Kitna padha?", None),
            ("r", "Index padh liya", None), ("l", "Main cover page tak", "laugh")]
    y = SY0 + 2
    for side, text, em in bubs:
        tw = d.textlength(text, font=fb) + (60 if em else 0)
        bw, bh = int(tw + 56), 72
        x0 = SX0 + 10 if side == "l" else SX0 + 640 - bw
        sh = Image.new("RGBA", (W, H))
        ImageDraw.Draw(sh).rounded_rectangle((x0 + 4, y + 6, x0 + bw + 4, y + bh + 6), 26, fill=(90, 0, 50, 80))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        img.paste(sh, (0, 0), sh)
        d = ImageDraw.Draw(img, "RGBA")
        d.rounded_rectangle((x0, y, x0 + bw, y + bh), 26, fill=(255, 255, 255) if side == "l" else (220, 248, 198))
        d.text((x0 + 28, y + 12), text, font=fb, fill=(30, 30, 30))
        if em:
            e = emoji(em, 46)
            img.paste(e, (int(x0 + 28 + d.textlength(text, font=fb) + 12), y + 13), e)
        y += bh + 12
    tx = SX0 + 720
    t1 = font("FiraSans-SemiBold.ttf", 104)
    d.text((tx + 5, SY0 + 56), "Yaari Chat", font=t1, fill=(90, 0, 50, 110))
    d.text((tx, SY0 + 50), "Yaari Chat", font=t1, fill=(255, 255, 255))
    l2 = "Dosti, pyaar aur padhai"
    t2 = font("FiraSans-Medium.ttf", 54)
    d.text((tx + 6, SY0 + 215), l2, font=t2, fill=(255, 240, 200))
    e = emoji("laugh", 64)
    img.paste(e, (int(tx + 6 + d.textlength(l2, font=t2) + 16), SY0 + 214), e)
    d.text((tx + 6, SY0 + 305), "Roz 3 nayi chat · 12:30 · 18:00 · 22:00 IST", font=font("FiraSans-Regular.ttf", 34),
           fill=(255, 225, 190))
    img.save("brand/banner.png")


avatar()
banner()
print("ok")
