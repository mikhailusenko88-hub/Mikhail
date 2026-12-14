"""Аватар (800×800) и баннер (2560×1440, важное — в середине 1546×423) канала «Үй-бүлө чаты» (14.12.2026).
Аватар — белая юрта-пузырёк переписки с түндүком (как на флаге) на красном фоне.
python3 make_brand.py <папка ветки quotes: fonts/, brand/emoji/> -> brand/avatar.png, brand/banner.png"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

Q = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/quotes")
RED1, RED2, GOLD = (232, 36, 52), (168, 16, 40), (255, 200, 30)


def grad(w, h, a=RED1, b=RED2):
    t = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray((np.array(a) + (np.array(b) - np.array(a)) * t * np.ones((1, w, 1))).astype(np.uint8))


def font(name, size):
    return ImageFont.truetype(str(Q / "fonts" / name), size)


def emoji(name, size):
    return Image.open(Q / "brand" / "emoji" / f"{name}.png").convert("RGBA").resize((size, size), Image.LANCZOS)


def tunduk(img, cx, cy, r, line):
    """Түндүк: жёлтый круг, внутри по три перекрещенные дуги (как на флаге), всё обрезано по кругу."""
    S = r * 2 + 8
    t = Image.new("RGBA", (S, S))
    d = ImageDraw.Draw(t)
    c = S // 2
    d.ellipse((c - r, c - r, c + r, c + r), fill=GOLD + (255,))
    w = max(3, r // 8)
    for k in (-1, 0, 1):
        off = k * r * 0.45
        d.arc((c - r * 1.9 + off, c - r * 1.05, c + r * 0.1 + off, c + r * 1.05), -70, 70, fill=line, width=w)
        d.arc((c - r * 0.1 + off, c - r * 1.05, c + r * 1.9 + off, c + r * 1.05), 110, 250, fill=line, width=w)
    m = Image.new("L", (S, S))
    ImageDraw.Draw(m).ellipse((c - r, c - r, c + r, c + r), fill=255)
    t.putalpha(Image.fromarray(np.minimum(np.array(t.split()[3]), np.array(m))))
    ImageDraw.Draw(t).ellipse((c - r, c - r, c + r, c + r), outline=line, width=w)
    img.paste(t, (cx - c, cy - c), t)


def avatar():
    S = 1600
    img = grad(S, S).convert("RGBA")
    lay = Image.new("RGBA", (S, S))
    sh = Image.new("RGBA", (S, S))
    cx = S // 2
    dome = (cx - 470, 330, cx + 470, 1010)          # купол юрты — верхняя половина эллипса
    body = (cx - 470, 660, cx + 470, 1180)
    tail = [(cx - 330, 1140), (cx - 420, 1330), (cx - 150, 1170)]
    for d_, col, o in ((ImageDraw.Draw(sh), (90, 0, 15, 120), 24), (ImageDraw.Draw(lay), (255, 255, 255, 255), 0)):
        d_.pieslice(tuple(v + o for v in dome), 180, 360, fill=col)
        d_.rounded_rectangle(tuple(v + o for v in body), 90, fill=col)
        d_.polygon([(x + o, y + o) for x, y in tail], fill=col)
    d = ImageDraw.Draw(lay)
    d.rectangle((cx - 470, 640, cx + 470, 672), fill=RED1 + (255,))   # пояс-баскур юрты
    for i, col in enumerate([RED1, GOLD, (37, 164, 120)]):           # «жазып жатат…»
        x = cx - 250 + i * 250
        d.ellipse((x - 85, 915 - 85, x + 85, 915 + 85), fill=col + (255,))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(22)))
    tunduk(lay, cx, 470, 120, RED1 + (255,))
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
    bubs = [("l", "Балам, тамак ичтиңби?", None), ("r", "Ооба, апа", "sweat"), ("l", "Эмне жедиң?", None),
            ("r", "Шаурма", None), ("l", "Үйгө кел. Азыр.", "angry")]
    y = SY0 + 2
    for side, text, em in bubs:
        tw = d.textlength(text, font=fb) + (60 if em else 0)
        bw, bh = int(tw + 56), 72
        x0 = SX0 + 10 if side == "l" else SX0 + 640 - bw
        sh = Image.new("RGBA", (W, H))
        ImageDraw.Draw(sh).rounded_rectangle((x0 + 4, y + 6, x0 + bw + 4, y + bh + 6), 26, fill=(80, 0, 10, 80))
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
    d.text((tx + 5, SY0 + 56), "Үй-бүлө чаты", font=t1, fill=(90, 0, 15, 110))
    d.text((tx, SY0 + 50), "Үй-бүлө чаты", font=t1, fill=(255, 255, 255))
    l2 = "Кыргызча жазышуулар"
    t2 = font("FiraSans-Medium.ttf", 54)
    d.text((tx + 6, SY0 + 215), l2, font=t2, fill=(255, 240, 200))
    e = emoji("laugh", 64)
    img.paste(e, (int(tx + 6 + d.textlength(l2, font=t2) + 16), SY0 + 214), e)
    d.text((tx + 6, SY0 + 305), "Күн сайын 3 жаңы чат · 13:00 · 17:00 · 20:00", font=font("FiraSans-Regular.ttf", 34),
           fill=(255, 225, 190))
    img.save("brand/banner.png")


avatar()
banner()
print("ok")
