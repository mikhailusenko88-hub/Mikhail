"""Картинки для переписок «[photo:имя]» — нарисованные «скриншоты» (баланс карты, дневник, погода, чек…).
08.12.2026: разнообразие роликов. Людей и чужих логотипов нет. Запуск: python3 brand/make_photos.py
Кладёт PNG в brand/photos/: uz_* — на узбекском (сум), kz_* — на казахском (тенге), en_* — на английском ($).
Михаил 08.12: на «Oila chati» картинки пока не ставим (идея на потом), пробуем на «Білесің бе?»."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "photos"
FONTS = HERE.parent / "fonts"
W = 600

UZ = dict(card="Asosiy karta", bal="Balans", btn=["Toʻldirish", "Oʻtkazma", "Toʻlovlar"],
          diary="Elektron kundalik", subj=["Ona tili", "Ingliz tili", "Matematika", "Tarix"],
          city="Toshkent", snow="Qor yogʻmoqda", temp="−18°",
          days=[("Du", "−16°"), ("Se", "−19°"), ("Ch", "−21°"), ("Pa", "−14°"), ("Ju", "−9°")],
          shop="BOZOR", check="Sotuv cheki", total="JAMI:",
          items=[("Kartoshka 5 kg", "35 000"), ("Sabzi 3 kg", "18 000"), ("Goʻsht 2 kg", "220 000"),
                 ("Guruch 3 kg", "54 000"), ("Piyoz 2 kg", "10 000"), ("Non 6 ta", "24 000"), ("Tort", "126 000")],
          sum_total="487 000 soʻm", trip="Safar yakunlandi",
          trip_rows=[("Masofa", "62 km"), ("Vaqt", "1 soat 40 daqiqa"), ("Yoʻl haqi", "145 000 soʻm")],
          today="Bugun", steps="qadam", goal="Maqsad: 10 000",
          bal0="0 soʻm", bal0_note="Oxirgi toʻlov: Restoran — 1 250 000 soʻm",
          salary="8 450 000 soʻm", salary_note="Oylik tushdi")
KZ = dict(card="Негізгі карта", bal="Баланс", btn=["Толтыру", "Аудару", "Төлемдер"],
          diary="Электронды күнделік", subj=["Қазақ тілі", "Ағылшын тілі", "Математика", "Тарих"],
          city="Астана", snow="Қар жауып тұр", temp="−25°",
          days=[("Дс", "−22°"), ("Сс", "−27°"), ("Ср", "−30°"), ("Бс", "−24°"), ("Жм", "−18°")],
          shop="БАЗАР", check="Сатып алу чегі", total="ЖИЫНЫ:",
          items=[("Картоп 5 кг", "1 750"), ("Сәбіз 3 кг", "750"), ("Ет 2 кг", "7 600"), ("Күріш 3 кг", "1 950"),
                 ("Пияз 2 кг", "500"), ("Нан 6 дана", "900"), ("Торт", "6 500")],
          sum_total="19 950 ₸", trip="Сапар аяқталды",
          trip_rows=[("Қашықтық", "62 км"), ("Уақыт", "1 сағ 40 мин"), ("Жол ақысы", "14 500 ₸")],
          today="Бүгін", steps="қадам", goal="Мақсат: 10 000",
          bal0="0 ₸", bal0_note="Соңғы төлем: Мейрамхана — 45 000 ₸",
          salary="450 000 ₸", salary_note="Жалақы түсті")

EN = dict(card="Checking", bal="Available balance", btn=["Deposit", "Transfer", "Pay"],
          diary="Report Card", subj=["English", "Science", "Math", "History"], grades=["A", "B", "F", "A"],
          city="New York", snow="Heavy snow", temp="12°F",
          days=[("Mon", "10°"), ("Tue", "7°"), ("Wed", "3°"), ("Thu", "14°"), ("Fri", "20°")],
          shop="GROCERY", check="Sales receipt", total="TOTAL:",
          items=[("Potatoes 10 lb", "6.99"), ("Carrots 3 lb", "4.49"), ("Steak 2 lb", "31.98"),
                 ("Rice 5 lb", "8.99"), ("Onions 2 lb", "2.99"), ("Bread x2", "7.98"), ("Cake", "38.00")],
          sum_total="$101.42", trip="Trip completed",
          trip_rows=[("Distance", "62 mi"), ("Time", "1 h 40 min"), ("Fare", "$148.50")],
          today="Today", steps="steps", goal="Goal: 10,000",
          bal0="$0.00", bal0_note="Last payment: Steakhouse — $450.00",
          salary="$4,250.00", salary_note="Direct deposit received")


def f(size, w="Regular"):
    return ImageFont.truetype(str(FONTS / f"FiraSans-{w}.ttf"), size)


def text_m(d, xy, t, font, fill):
    """Текст; «₸» в шрифте нет — рисуем знак тенге сами: «Т» и черта над ней."""
    x, y = xy
    if "₸" not in t:
        d.text((x, y), t, font=font, fill=fill)
        return
    a, b = t.split("₸", 1)
    d.text((x, y), a, font=font, fill=fill)
    x += d.textlength(a, font=font)
    d.text((x, y), "Т", font=font, fill=fill)
    bb = d.textbbox((x, y), "Т", font=font)
    w = max(2, int(font.size * 0.085))
    d.rectangle([bb[0], bb[1] - w * 2.2, bb[2], bb[1] - w * 1.0], fill=fill)
    x += d.textlength("Т", font=font)
    if b:
        d.text((x, y), b, font=font, fill=fill)


def tlen(d, t, font):
    return d.textlength(t.replace("₸", "Т"), font=font)


def card(h, bg=(255, 255, 255)):
    im = Image.new("RGB", (W, h), bg)
    return im, ImageDraw.Draw(im)


def center(d, y, text, font, fill):
    text_m(d, ((W - tlen(d, text, font)) / 2, y), text, font, fill)


def balans(L, name, amount, note):
    im, d = card(560, (244, 246, 250))
    d.rectangle([0, 0, W, 90], fill=(30, 90, 170))
    d.text((32, 24), L["card"], font=f(38, "SemiBold"), fill=(255, 255, 255))
    d.rounded_rectangle([32, 120, W - 32, 330], radius=28, fill=(38, 110, 200))
    d.text((64, 150), L["bal"], font=f(34), fill=(210, 228, 255))
    sz = 84
    while tlen(d, amount, f(sz, "SemiBold")) > W - 140:
        sz -= 4
    text_m(d, (64, 200 + (84 - sz) // 2), amount, f(sz, "SemiBold"), (255, 255, 255))
    for i, b in enumerate(L["btn"]):
        x = 32 + i * 182
        d.rounded_rectangle([x, 360, x + 166, 440], radius=20, fill=(255, 255, 255))
        fs = 28
        while d.textlength(b, font=f(fs)) > 150:
            fs -= 2
        d.text((x + (166 - d.textlength(b, font=f(fs))) / 2, 383 + (28 - fs) // 2), b, font=f(fs), fill=(30, 90, 170))
    center(d, 462, note, f(26), (120, 128, 140))
    im.save(OUT / f"{name}.png")


def kundalik(L, name):
    im, d = card(560)
    d.rectangle([0, 0, W, 90], fill=(46, 140, 90))
    d.text((32, 24), L["diary"], font=f(38, "SemiBold"), fill=(255, 255, 255))
    ok, bad = (46, 140, 90), (215, 50, 50)
    grades = [(g, bad if g in ("2", "F") else ok) for g in L.get("grades", ["5", "4", "2", "5"])]
    for i, (s, (g, c)) in enumerate(zip(L["subj"], grades)):
        y = 120 + i * 104
        d.line([(32, y + 92), (W - 32, y + 92)], fill=(225, 228, 232), width=2)
        d.text((32, y + 22), s, font=f(42), fill=(40, 44, 52))
        d.ellipse([W - 122, y + 8, W - 42, y + 88], outline=c, width=5)
        d.text((W - 82 - d.textlength(g, font=f(52, "SemiBold")) / 2, y + 16), g, font=f(52, "SemiBold"), fill=c)
    im.save(OUT / f"{name}.png")


def ob_havo(L, name):
    im, d = card(560, (70, 120, 180))
    d.text((40, 36), L["city"], font=f(48, "SemiBold"), fill=(255, 255, 255))
    d.text((40, 100), L["snow"], font=f(34), fill=(220, 235, 255))
    d.text((40, 160), L["temp"], font=f(170, "SemiBold"), fill=(255, 255, 255))
    for k in range(18):          # снежинки
        x, y = 380 + (k * 53) % 190, 150 + (k * 37) % 190
        for a, b in (((-12, 0), (12, 0)), ((0, -12), (0, 12)), ((-8, -8), (8, 8)), ((-8, 8), (8, -8))):
            d.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], fill=(255, 255, 255), width=3)
    for i, (dd, t) in enumerate(L["days"]):
        x = 40 + i * 108
        d.text((x, 420), dd, font=f(32), fill=(220, 235, 255))
        d.text((x, 465), t, font=f(36, "SemiBold"), fill=(255, 255, 255))
    im.save(OUT / f"{name}.png")


def chek(L, name):
    im, d = card(700, (252, 252, 248))
    center(d, 30, L["shop"], f(44, "SemiBold"), (40, 40, 40))
    center(d, 86, L["check"], f(30), (110, 110, 110))
    for i, (n, p) in enumerate(L["items"]):
        y = 150 + i * 56
        d.text((40, y), n, font=f(34), fill=(50, 50, 50))
        d.text((W - 40 - d.textlength(p, font=f(34)), y), p, font=f(34), fill=(50, 50, 50))
    y = 150 + len(L["items"]) * 56 + 16
    for x in range(40, W - 40, 16):
        d.line([(x, y), (x + 8, y)], fill=(150, 150, 150), width=2)
    d.text((40, y + 24), L["total"], font=f(44, "SemiBold"), fill=(30, 30, 30))
    t = L["sum_total"]
    text_m(d, (W - 40 - tlen(d, t, f(44, "SemiBold")), y + 24), t, f(44, "SemiBold"), (200, 40, 40))
    im.save(OUT / f"{name}.png")


def taksi(L, name):
    im, d = card(460, (255, 248, 225))
    d.rectangle([0, 0, W, 90], fill=(250, 200, 40))
    d.text((32, 24), L["trip"], font=f(38, "SemiBold"), fill=(40, 40, 40))
    for i, (a, b) in enumerate(L["trip_rows"]):
        y = 130 + i * 96
        d.text((40, y), a, font=f(36), fill=(110, 100, 80))
        fb = f(40, "SemiBold") if i == 2 else f(38)
        text_m(d, (W - 40 - tlen(d, b, fb), y), b, fb, (200, 40, 40) if i == 2 else (40, 40, 40))
    im.save(OUT / f"{name}.png")


def batareya(name):
    im, d = card(420, (24, 24, 28))
    d.rounded_rectangle([130, 110, 430, 260], radius=26, outline=(235, 235, 235), width=8)
    d.rounded_rectangle([430, 158, 458, 212], radius=8, fill=(235, 235, 235))
    d.rounded_rectangle([148, 128, 166, 242], radius=6, fill=(230, 50, 50))
    center(d, 290, "1%", f(70, "SemiBold"), (230, 50, 50))
    im.save(OUT / f"{name}.png")


def qadam(L, name):
    im, d = card(460, (250, 246, 255))
    d.text((36, 30), L["today"], font=f(40, "SemiBold"), fill=(60, 40, 120))
    d.arc([150, 100, 450, 400], 135, 405, fill=(225, 218, 245), width=28)
    d.arc([150, 100, 450, 400], 135, 150, fill=(130, 90, 220), width=28)
    center(d, 180, "312", f(90, "SemiBold"), (60, 40, 120))
    center(d, 285, L["steps"], f(32), (130, 120, 160))
    center(d, 410, L["goal"], f(30), (130, 120, 160))
    im.save(OUT / f"{name}.png")


def make(L, p):
    balans(L, f"{p}_balans_0", L["bal0"], L["bal0_note"])
    balans(L, f"{p}_balans_oylik", L["salary"], L["salary_note"])
    kundalik(L, f"{p}_kundalik_2")
    ob_havo(L, f"{p}_ob_havo")
    chek(L, f"{p}_chek")
    taksi(L, f"{p}_taksi_narx")
    batareya(f"{p}_batareya")
    qadam(L, f"{p}_qadam")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    make(UZ, "uz")
    make(KZ, "kz")
    make(EN, "en")
    print(sorted(p.name for p in OUT.iterdir()))
