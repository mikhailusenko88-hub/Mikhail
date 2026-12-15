"""Аватар (800×800) и баннер (2560×1440) канала «Чат с продавцом» (16.12.2026): пузырь переписки с пакетом покупок.
python3 make_brand_shop.py <папка ветки quotes: fonts/, brand/emoji/> -> brand_shop/avatar.png, brand_shop/banner.png"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

Q = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/quotes")
C1, C2, ORANGE = (28, 150, 140), (16, 96, 110), (255, 168, 40)


def grad(w, h):
    t = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray((np.array(C1) + (np.array(C2) - np.array(C1)) * t * np.ones((1, w, 1))).astype(np.uint8))


def font(n, s):
    return ImageFont.truetype(str(Q / "fonts" / n), s)


def emoji(n, s):
    return Image.open(Q / "brand" / "emoji" / f"{n}.png").convert("RGBA").resize((s, s), Image.LANCZOS)


def avatar():
    S = 1600
    img = grad(S, S).convert("RGBA")
    sh, lay = Image.new("RGBA", (S, S)), Image.new("RGBA", (S, S))
    for d, col, o in ((ImageDraw.Draw(sh), (0, 40, 40, 120), 24), (ImageDraw.Draw(lay), (255, 255, 255, 255), 0)):
        d.rounded_rectangle((330 + o, 420 + o, 1270 + o, 1120 + o), 120, fill=col)
        d.polygon([(470 + o, 1080 + o), (380 + o, 1300 + o), (680 + o, 1110 + o)], fill=col)
    d = ImageDraw.Draw(lay)
    # пакет покупок
    d.rounded_rectangle((610, 600, 990, 1000), 40, fill=ORANGE + (255,))
    d.arc((680, 470, 920, 720), 180, 360, fill=ORANGE + (255,), width=36)
    for i, col in enumerate([C1, ORANGE, C2]):                       # «печатает…»
        x = 700 + i * 100
        d.ellipse((x - 28, 860 - 28, x + 28, 860 + 28), fill=(255, 255, 255, 255))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(22)))
    img = Image.alpha_composite(img, lay).convert("RGB").resize((800, 800), Image.LANCZOS)
    img.save("brand_shop/avatar.png")


def banner():
    W, H, X0, Y0 = 2560, 1440, 507, 508
    img = grad(W, H)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(0, W, 90):
        for j in range(0, H, 90):
            x = i + (j // 90 % 2) * 45
            d.ellipse((x, j, x + 8, j + 8), fill=(255, 255, 255, 24))
    fb = font("FiraSans-Medium.ttf", 44)
    bubs = [("l", "Последняя цена?", None), ("r", "60 000 тг", None), ("l", "А за 6 000 отдадите?", None),
            ("r", "Это в 10 раз меньше", "eyes"), ("l", "Я честно сказал, сколько есть", "smile")]
    y = Y0 + 2
    for side, text, em in bubs:
        tw = d.textlength(text, font=fb) + (60 if em else 0)
        bw, bh = int(tw + 56), 72
        x0 = X0 + 10 if side == "l" else X0 + 700 - bw
        d.rounded_rectangle((x0, y, x0 + bw, y + bh), 26, fill=(255, 255, 255) if side == "l" else (220, 248, 198))
        d.text((x0 + 28, y + 12), text, font=fb, fill=(30, 30, 30))
        if em:
            e = emoji(em, 46)
            img.paste(e, (int(x0 + 28 + d.textlength(text, font=fb) + 12), y + 13), e)
        y += bh + 12
    tx = X0 + 780
    t1 = font("FiraSans-SemiBold.ttf", 96)
    d.text((tx + 5, Y0 + 66), "Чат с продавцом", font=t1, fill=(0, 40, 40, 110))
    d.text((tx, Y0 + 60), "Чат с продавцом", font=t1, fill=(255, 255, 255))
    l2 = "Смешные переписки покупателей"
    t2 = font("FiraSans-Medium.ttf", 46)
    d.text((tx + 4, Y0 + 210), l2, font=t2, fill=(255, 235, 200))
    d.text((tx + 4, Y0 + 300), "Каждый день · 15:00 · 17:00 · 19:00 (Астана)", font=font("FiraSans-Regular.ttf", 34),
           fill=(225, 245, 240))
    img.save("brand_shop/banner.png")


avatar()
banner()
print("ok")
