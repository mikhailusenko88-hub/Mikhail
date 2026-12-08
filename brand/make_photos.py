"""Картинки для переписок «[photo:имя]» — нарисованные «скриншоты» (баланс карты, дневник, погода, чек…).
08.12.2026, Oila chati: разнообразие роликов. Людей и чужих логотипов нет. Запуск: python3 brand/make_photos.py
Кладёт PNG в brand/photos/. Текст — на узбекском (латиница); для других каналов — добавить свой набор."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "photos"
FONTS = HERE.parent / "fonts"
W = 600


def f(size, w="Regular"):
    return ImageFont.truetype(str(FONTS / f"FiraSans-{w}.ttf"), size)


def card(h, bg=(255, 255, 255)):
    im = Image.new("RGB", (W, h), bg)
    return im, ImageDraw.Draw(im)


def center(d, y, text, font, fill):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)


def balans(name, amount, note):
    im, d = card(560, (244, 246, 250))
    d.rectangle([0, 0, W, 90], fill=(30, 90, 170))
    d.text((32, 24), "Asosiy karta", font=f(38, "SemiBold"), fill=(255, 255, 255))
    d.rounded_rectangle([32, 120, W - 32, 330], radius=28, fill=(38, 110, 200))
    d.text((64, 150), "Balans", font=f(34), fill=(210, 228, 255))
    sz = 84
    while d.textlength(amount, font=f(sz, "SemiBold")) > W - 140:
        sz -= 4
    d.text((64, 200 + (84 - sz) // 2), amount, font=f(sz, "SemiBold"), fill=(255, 255, 255))
    for i, b in enumerate(["To'ldirish", "O'tkazma", "To'lovlar"]):
        x = 32 + i * 182
        d.rounded_rectangle([x, 360, x + 166, 440], radius=20, fill=(255, 255, 255))
        d.text((x + (166 - d.textlength(b.replace("'", "ʻ"), font=f(28))) / 2, 383), b.replace("'", "ʻ"),
               font=f(28), fill=(30, 90, 170))
    center(d, 462, note, f(26), (120, 128, 140))
    im.save(OUT / f"{name}.png")


def kundalik():
    im, d = card(560)
    d.rectangle([0, 0, W, 90], fill=(46, 140, 90))
    d.text((32, 24), "Elektron kundalik", font=f(38, "SemiBold"), fill=(255, 255, 255))
    rows = [("Ona tili", "5", (46, 140, 90)), ("Ingliz tili", "4", (46, 140, 90)),
            ("Matematika", "2", (215, 50, 50)), ("Tarix", "5", (46, 140, 90))]
    for i, (s, g, c) in enumerate(rows):
        y = 120 + i * 104
        d.line([(32, y + 92), (W - 32, y + 92)], fill=(225, 228, 232), width=2)
        d.text((32, y + 22), s, font=f(42), fill=(40, 44, 52))
        d.ellipse([W - 122, y + 8, W - 42, y + 88], outline=c, width=5)
        d.text((W - 82 - d.textlength(g, font=f(52, "SemiBold")) / 2, y + 16), g, font=f(52, "SemiBold"), fill=c)
    im.save(OUT / "uz_kundalik_2.png")


def ob_havo():
    im, d = card(560, (70, 120, 180))
    d.text((40, 36), "Toshkent", font=f(48, "SemiBold"), fill=(255, 255, 255))
    d.text((40, 100), "Qor yog'moqda".replace("'", "ʻ"), font=f(34), fill=(220, 235, 255))
    d.text((40, 160), "−18°", font=f(170, "SemiBold"), fill=(255, 255, 255))
    for k in range(18):          # снежинки
        x, y = 360 + (k * 53) % 210, 150 + (k * 37) % 190
        for a, b in (((-12, 0), (12, 0)), ((0, -12), (0, 12)), ((-8, -8), (8, 8)), ((-8, 8), (8, -8))):
            d.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], fill=(255, 255, 255), width=3)
    days = [("Du", "−16°"), ("Se", "−19°"), ("Ch", "−21°"), ("Pa", "−14°"), ("Ju", "−9°")]
    for i, (dd, t) in enumerate(days):
        x = 40 + i * 108
        d.text((x, 420), dd, font=f(32), fill=(220, 235, 255))
        d.text((x, 465), t, font=f(36, "SemiBold"), fill=(255, 255, 255))
    im.save(OUT / "uz_ob_havo.png")


def chek():
    im, d = card(700, (252, 252, 248))
    center(d, 30, "BOZOR", f(44, "SemiBold"), (40, 40, 40))
    center(d, 86, "Sotuv cheki", f(30), (110, 110, 110))
    items = [("Kartoshka 5 kg", "35 000"), ("Sabzi 3 kg", "18 000"), ("Go'sht 2 kg", "220 000"),
             ("Guruch 3 kg", "54 000"), ("Piyoz 2 kg", "10 000"), ("Non 6 ta", "24 000"), ("Tort", "126 000")]
    for i, (n, p) in enumerate(items):
        y = 150 + i * 56
        n = n.replace("'", "ʻ")
        d.text((40, y), n, font=f(34), fill=(50, 50, 50))
        d.text((W - 40 - d.textlength(p, font=f(34)), y), p, font=f(34), fill=(50, 50, 50))
    y = 150 + len(items) * 56 + 16
    for x in range(40, W - 40, 16):
        d.line([(x, y), (x + 8, y)], fill=(150, 150, 150), width=2)
    d.text((40, y + 24), "JAMI:", font=f(44, "SemiBold"), fill=(30, 30, 30))
    t = "487 000 so'm".replace("'", "ʻ")
    d.text((W - 40 - d.textlength(t, font=f(44, "SemiBold")), y + 24), t, font=f(44, "SemiBold"), fill=(200, 40, 40))
    im.save(OUT / "uz_chek.png")


def taksi():
    im, d = card(460, (255, 248, 225))
    d.rectangle([0, 0, W, 90], fill=(250, 200, 40))
    d.text((32, 24), "Safar yakunlandi", font=f(38, "SemiBold"), fill=(40, 40, 40))
    for i, (a, b) in enumerate([("Masofa", "62 km"), ("Vaqt", "1 soat 40 daqiqa"), ("Yo'l haqi", "145 000 so'm")]):
        y = 130 + i * 96
        a, b = a.replace("'", "ʻ"), b.replace("'", "ʻ")
        d.text((40, y), a, font=f(36), fill=(110, 100, 80))
        fb = f(40, "SemiBold") if i == 2 else f(38)
        d.text((W - 40 - d.textlength(b, font=fb), y), b, font=fb, fill=(200, 40, 40) if i == 2 else (40, 40, 40))
    im.save(OUT / "uz_taksi_narx.png")


def batareya():
    im, d = card(420, (24, 24, 28))
    d.rounded_rectangle([130, 110, 430, 260], radius=26, outline=(235, 235, 235), width=8)
    d.rounded_rectangle([430, 158, 458, 212], radius=8, fill=(235, 235, 235))
    d.rounded_rectangle([148, 128, 166, 242], radius=6, fill=(230, 50, 50))
    center(d, 290, "1%", f(70, "SemiBold"), (230, 50, 50))
    im.save(OUT / "uz_batareya.png")


def qadam():
    im, d = card(460, (250, 246, 255))
    d.text((36, 30), "Bugun", font=f(40, "SemiBold"), fill=(60, 40, 120))
    d.arc([150, 100, 450, 400], 135, 405, fill=(225, 218, 245), width=28)
    d.arc([150, 100, 450, 400], 135, 150, fill=(130, 90, 220), width=28)
    center(d, 180, "312", f(90, "SemiBold"), (60, 40, 120))
    center(d, 285, "qadam", f(32), (130, 120, 160))
    center(d, 410, "Maqsad: 10 000", f(30), (130, 120, 160))
    im.save(OUT / "uz_qadam.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    balans("uz_balans_0", "0 soʻm", "Oxirgi to'lov: Restoran — 1 250 000 so'm".replace("'", "ʻ"))
    balans("uz_balans_oylik", "8 450 000 soʻm", "Oylik tushdi 🙂".replace("🙂", ""))
    kundalik(); ob_havo(); chek(); taksi(); batareya(); qadam()
    print(sorted(p.name for p in OUT.iterdir()))
