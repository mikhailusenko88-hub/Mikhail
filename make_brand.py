"""Аватар (800×800) и баннер (2560×1440, важное — в середине 1546×423) канала «Чати оилавӣ» (20.12.2026).
Аватар — белый пузырёк переписки с чайником и тремя точками «пишет…» (красная, золотая, зелёная) на зелёном фоне.
python3 make_brand.py <папка ветки quotes: fonts/, brand/emoji/> -> brand/avatar.png, brand/banner.png"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

Q = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/quotes")
RED1, RED2, GOLD = (0, 150, 90), (0, 92, 62), (255, 196, 40)   # здесь RED* — зелёный фон канала
RED = (214, 40, 50)


def grad(w, h, a=RED1, b=RED2):
    t = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray((np.array(a) + (np.array(b) - np.array(a)) * t * np.ones((1, w, 1))).astype(np.uint8))


def font(name, size):
    return ImageFont.truetype(str(Q / "fonts" / name), size)


def emoji(name, size):
    return Image.open(Q / "brand" / "emoji" / f"{name}.png").convert("RGBA").resize((size, size), Image.LANCZOS)


def choynak(d, cx, cy, s, col):
    """Чайник (чойник) — тело, крышка, носик, ручка."""
    d.ellipse((cx - s, cy - s * 0.75, cx + s, cy + s * 0.75), fill=col)
    d.rounded_rectangle((cx - s * 0.45, cy - s * 1.0, cx + s * 0.45, cy - s * 0.6), int(s * 0.15), fill=col)
    d.ellipse((cx - s * 0.15, cy - s * 1.2, cx + s * 0.15, cy - s * 0.9), fill=col)
    d.polygon([(cx + s * 0.8, cy - s * 0.1), (cx + s * 1.55, cy - s * 0.75), (cx + s * 1.62, cy - s * 0.6),
               (cx + s * 0.95, cy + s * 0.35)], fill=col)
    w = max(6, int(s * 0.18))
    d.arc((cx - s * 1.55, cy - s * 0.55, cx - s * 0.55, cy + s * 0.45), 90, 270, fill=col, width=w)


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
    choynak(d, cx - 20, 640, 150, GOLD + (255,))
    for i, col in enumerate([RED, GOLD, RED1]):                   # «менависад…»
        x = cx - 250 + i * 250
        d.ellipse((x - 75, 930 - 75, x + 75, 930 + 75), fill=col + (255,))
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
    bubs = [("l", "Фаррух, хӯрок хӯрдӣ?", None), ("r", "Ҳа, оча", "sweat"), ("l", "Чӣ хӯрдӣ?", None),
            ("r", "Доширак", None), ("l", "Ҳозир меоям.", "angry")]
    y = SY0 + 2
    for side, text, em in bubs:
        tw = d.textlength(text, font=fb) + (60 if em else 0)
        bw, bh = int(tw + 56), 72
        x0 = SX0 + 10 if side == "l" else SX0 + 640 - bw
        sh = Image.new("RGBA", (W, H))
        ImageDraw.Draw(sh).rounded_rectangle((x0 + 4, y + 6, x0 + bw + 4, y + bh + 6), 26, fill=(0, 40, 20, 80))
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
    d.text((tx + 5, SY0 + 56), "Чати оилавӣ", font=t1, fill=(0, 40, 20, 110))
    d.text((tx, SY0 + 50), "Чати оилавӣ", font=t1, fill=(255, 255, 255))
    l2 = "Чатҳои тоҷикӣ"
    t2 = font("FiraSans-Medium.ttf", 54)
    d.text((tx + 6, SY0 + 215), l2, font=t2, fill=(255, 240, 200))
    e = emoji("laugh", 64)
    img.paste(e, (int(tx + 6 + d.textlength(l2, font=t2) + 16), SY0 + 214), e)
    d.text((tx + 6, SY0 + 305), "Ҳар рӯз 3 чати нав · 13:00 · 17:00 · 20:00", font=font("FiraSans-Regular.ttf", 34),
           fill=(255, 225, 190))
    img.save("brand/banner.png")


avatar()
banner()
print("ok")
