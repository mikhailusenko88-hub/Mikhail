"""Баннер канала Ghar Ki Chat (2560×1440; всё важное — в середине 1546×423, её видно на телефоне).
python3 make_banner.py <папка с шрифтами и brand/emoji ветки quotes> -> brand/banner.png"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

Q = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/quotes")
W, H = 2560, 1440
SX0, SY0, SX1, SY1 = 507, 508, 2053, 931            # безопасная зона


def font(name, size):
    return ImageFont.truetype(str(Q / "fonts" / name), size)


def emoji(name, size):
    return Image.open(Q / "brand" / "emoji" / f"{name}.png").convert("RGBA").resize((size, size), Image.LANCZOS)


img = Image.new("RGB", (W, H))
px = img.load()
for y in range(H):                                     # тёплый вечер: шафран → терракота
    t = y / (H - 1)
    c = tuple(int(a + (b - a) * t) for a, b in zip((255, 176, 59), (214, 92, 62)))
    for x in range(W):
        px[x, y] = c
d = ImageDraw.Draw(img, "RGBA")
for i in range(0, W, 90):                              # лёгкий узор точками
    for j in range(0, H, 90):
        d.ellipse((i + (j // 90 % 2) * 45, j, i + (j // 90 % 2) * 45 + 8, j + 8), fill=(255, 255, 255, 28))

# пузыри переписки слева
fb = font("FiraSans-Medium.ttf", 44)
ft = font("FiraSans-Regular.ttf", 24)
bubs = [("l", "Beta, khana khaya?", None), ("r", "Haan Mummy", "sweat"), ("l", "Kya khaya?", None),
        ("r", "Maggi", None), ("l", "Ghar aa jao. Abhi.", "angry")]
y = SY0 + 2
for side, text, em in bubs:
    tw = d.textlength(text, font=fb) + (60 if em else 0)
    bw, bh = int(tw + 56), 72
    x0 = SX0 + 10 if side == "l" else SX0 + 600 - bw
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 4, y + 6, x0 + bw + 4, y + bh + 6), 26, fill=(90, 30, 10, 70))
    img.paste(sh.filter(ImageFilter.GaussianBlur(6)), (0, 0), sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(img, "RGBA")
    col = (255, 255, 255, 255) if side == "l" else (220, 248, 198, 255)
    d.rounded_rectangle((x0, y, x0 + bw, y + bh), 26, fill=col)
    d.text((x0 + 28, y + 12), text, font=fb, fill=(30, 30, 30))
    if em:
        e = emoji(em, 46)
        img.paste(e, (int(x0 + 28 + d.textlength(text, font=fb) + 12), y + 13), e)
    y += bh + 12

# название и подписи справа
ft1 = font("FiraSans-SemiBold.ttf", 136)
ft2 = font("FiraSans-Medium.ttf", 58)
ft3 = font("FiraSans-Regular.ttf", 42)
tx = SX0 + 700
d.text((tx + 5, SY0 + 40 + 6), "Ghar Ki Chat", font=ft1, fill=(120, 40, 15, 110))
d.text((tx, SY0 + 40), "Ghar Ki Chat", font=ft1, fill=(255, 255, 255))
line2 = "Family group chats"
d.text((tx + 6, SY0 + 215), line2, font=ft2, fill=(255, 246, 225))
e = emoji("laugh", 64)
img.paste(e, (int(tx + 6 + d.textlength(line2, font=ft2) + 16), SY0 + 215), e)
d.text((tx + 6, SY0 + 305), "Roz 3 nayi chats  ·  12:30  ·  6 PM  ·  10 PM", font=ft3, fill=(255, 236, 205))
img.save(sys.argv[2] if len(sys.argv) > 2 else "brand/banner.png", optimize=True)
print("ok")
