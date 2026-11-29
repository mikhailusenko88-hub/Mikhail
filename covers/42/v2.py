# Обложка 42 (запасная v2), схема «вещь на весь кадр» (29.11.2026): зимняя горка, а небо сверху уже ночное — тёмно-синее, месяц и звёзды,
# внизу у горизонта садится низкое красное солнце. В центре — огромный красный будильник («ещё рано!»), Рон удивлённо показывает
# на него, Барсик рядом. Загадка видна без чтения: часы говорят «рано», а небо — «ночь». Без «?» в кадре (H33).
#   OBLOZHKA=<папка с compose.py> python3 covers/42/v1.py папка_элементов выход.jpg
import sys, os, math, random, glob
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import afisha as A
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
el, out = sys.argv[1], sys.argv[2]; BW, BH, S = A.BW, A.BH, A.S
def bgf(*keys):
    for k in keys:
        f = sorted(glob.glob(os.path.join(el, f'f*_{k}.jpg')))
        if f: return os.path.basename(f[0])
    raise SystemExit('нет фона ' + str(keys))
cv = A.background({"bg": bgf('winter_evening', 'winter_day'), "bg_zoom": [0.5, 0.42, 1.12], "blur": 4, "sat": 1.35, "bri": 1.0}, el)
# сверху ночь уже наступает: тёмно-синий сверху, к горизонту — закат
sky = A.layer(); d = ImageDraw.Draw(sky); HZ = .60
for y in range(0, int(BH * HZ), 4):
    k = y / (BH * HZ)
    col = (int(14 + 70 * k ** 1.6), int(22 + 40 * k ** 1.6), int(78 + 30 * k), int(245 * (1 - k ** 2.2)))
    d.rectangle([0, y, BW, y + 4], fill=col)
cv.alpha_composite(sky.filter(ImageFilter.GaussianBlur(8 * S)))
# низкое солнце у самого горизонта слева: большой красно-оранжевый диск, наполовину за горкой, с тёплым ореолом
sx, sy, sr = BW * .30, BH * .60, BH * .11
G = A.layer(); d = ImageDraw.Draw(G); d.ellipse([sx - sr * 3.2, sy - sr * 2.2, sx + sr * 3.2, sy + sr * 2.2], fill=(255, 140, 60, 150)); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(60 * S)))
L = A.layer(); d = ImageDraw.Draw(L); d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 96, 40, 255)); d.ellipse([sx - sr * .7, sy - sr * .75, sx + sr * .5, sy + sr * .3], fill=(255, 150, 70, 255))
M = Image.new('L', (BW, BH), 0); dm = ImageDraw.Draw(M); dm.rectangle([0, 0, BW, int(sy + sr * .05)], fill=255)   # нижняя половина — «за горкой»
L.putalpha(Image.composite(L.split()[3], Image.new('L', (BW, BH), 0), M.filter(ImageFilter.GaussianBlur(3 * S))))
cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.2 * S)))
# месяц и звёзды справа сверху — ночь уже пришла
def starpoly(cx, cy, R, r, n=5, rot=0):
    return [(cx + (R if i % 2 == 0 else r) * math.cos(-math.pi / 2 + rot + i * math.pi / n), cy + (R if i % 2 == 0 else r) * math.sin(-math.pi / 2 + rot + i * math.pi / n)) for i in range(2 * n)]
rnd = random.Random(42); L = A.layer(); d = ImageDraw.Draw(L)
for i in range(170):
    x = rnd.uniform(.40, 1.0) * BW; y = rnd.uniform(0, .38) * BH * (0.6 + 0.4 * (x / BW))
    r = S * rnd.choice([1.2, 1.6, 2.2, 2.8]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 225, rnd.randint(140, 255)))
cv.alpha_composite(L)
mx, my, mr = BW * .73, BH * .20, BH * .085
G = A.layer(); d = ImageDraw.Draw(G); d.ellipse([mx - mr * 2.4, my - mr * 2.4, mx + mr * 2.4, my + mr * 2.4], fill=(255, 245, 200, 120)); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(26 * S)))
Mo = Image.new('L', (BW, BH), 0); dm = ImageDraw.Draw(Mo); dm.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=255); dm.ellipse([mx - mr * .45, my - mr * 1.05, mx + mr * 1.35, my + mr * .75], fill=0)
moon = Image.new('RGBA', (BW, BH), (255, 236, 150, 0)); moon.putalpha(Mo.filter(ImageFilter.GaussianBlur(1 * S))); cv.alpha_composite(moon)
for (fx, fy, R) in [(.60, .09, 22), (.88, .33, 16), (.53, .25, 13)]:
    cx, cy = BW * fx, BH * fy
    G = A.layer(); d = ImageDraw.Draw(G); d.ellipse([cx - R * 2.4 * S, cy - R * 2.4 * S, cx + R * 2.4 * S, cy + R * 2.4 * S], fill=(255, 236, 150, 130)); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(R * S)))
    L = A.layer(); d = ImageDraw.Draw(L); d.polygon(starpoly(cx, cy, R * S, R * S * .45, 5), fill=(255, 228, 110, 255)); cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(.8 * S)))
def pick(name, *poses):
    for p in poses:
        f = sorted(glob.glob(os.path.join(el, f'g*_{name}_{p}.png')))
        if f: return os.path.basename(f[0])
    raise SystemExit('нет героя ' + name)
clk = sorted(glob.glob(os.path.join(el, 'v_clock*.png'))) or sorted(glob.glob(os.path.join(el, 'v_*GLAVNOE*.png')))
clk = os.path.basename(clk[0])
# сияние за будильником
G = A.layer(); d = ImageDraw.Draw(G); cx, cy, r = BW * .51, BH * .52, BH * .30; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 236, 170, 170)); cv.alpha_composite(G.filter(ImageFilter.GaussianBlur(40 * S)))
for it in [
    {"img": clk, "cx": 0.50, "bottom": 0.97, "h": 0.90, "outline": 6, "glow": [255, 230, 150], "rot": -4},
    {"img": pick('Рон', 'pokaz1', 'pokaz2', 'udiv'), "cx": 0.13, "bottom": 1.04, "h": 0.52, "outline": 7},
    {"img": pick('Барсик', 'rad', 'likuet1', 'vot'), "cx": 0.88, "bottom": 1.04, "h": 0.56, "outline": 7, "flip": True},
]: A.place(cv, it, el)
A.C.logo(cv, .8); A.C.pill(cv, "СЕРИЯ 42"); A.C.PAD = 30; A.C.banner(cv, ["ПОЧЕМУ РАНО ТЕМНЕЕТ?"], 'center', maxw=.52, base=40)
res = cv.convert('RGB').resize((A.W, A.H), Image.LANCZOS); res = ImageEnhance.Contrast(res).enhance(1.03); res.save(out, quality=93, optimize=True); res.resize((320, 180), Image.LANCZOS).save(out.replace('.jpg', '_mini.jpg'), quality=88); print(out)
