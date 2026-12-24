# Ролик-шпаргалка «Угол потолочного плинтуса» (24.12.2026): схемы по статье nashdekor.ru/stati/kak-otrezat-ugol-potolochnogo-plintusa/
# Два формата из одной панели-схемы: 1920x1080 (VK Видео, Дзен, вставка в статью) и 1080x1920 (клипы, Ритм).
import sys, math, subprocess, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
MODE = sys.argv[2] if len(sys.argv) > 2 else 'full'      # full | stills
FPS = 30; SS = 2; PU = 1000                               # панель 1000x1000 «единиц», рисуется в SS раз крупнее
F = '/usr/share/fonts/opentype/inter/'
def font(n, s): return ImageFont.truetype(F + n, s)
BG = (38, 41, 46); PANEL = (46, 50, 57); WALL = (88, 94, 103); ROOM = (52, 57, 64)
WHITE = (245, 244, 240); GREY = (195, 202, 210); BLUE = (126, 151, 173); AMBER = (236, 178, 86); PEN = (240, 150, 110)
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, k): return a + (b - a) * k
def mix(c1, c2, k): return tuple(int(lerp(a, b, k)) for a, b in zip(c1, c2))

SCENES = [  # (длительность, заголовок, текст)
    (3.5, 'Угол потолочного плинтуса', 'Какая кромка длиннее и как положить плинтус в стусло'),
    (5.5, 'Две кромки', 'Верхняя кромка идёт по потолку, нижняя — по стене. От них зависит, как резать угол.'),
    (8.0, 'Внутренний угол', 'Длиннее остаётся нижняя кромка — та, что у стены. Верхняя короче.'),
    (8.0, 'Внешний угол', 'Наоборот: длиннее верхняя кромка, по потолку. Режьте с запасом 1–2 см и подгоняйте по месту.'),
    (6.5, 'В стусле — вверх ногами', 'Полка, которая будет у потолка, — на дно стусла, полка к стене — к борту. Пила режет профиль так, как он висит.'),
    (8.0, 'Угол не 90°', 'Стусло на 45° даст щель. Проведите по потолку линии вдоль плинтусов: точка пересечения — верх среза, угол стены — низ.'),
    (7.5, 'Стык без щели', 'Сначала примерьте насухо. Щель до 1–2 мм закроет акриловая шпаклёвка, потом покраска вместе с плинтусом.'),
]
T0 = np.cumsum([0] + [s[0] for s in SCENES]); DUR = float(T0[-1]); END = DUR - 3.0   # последние 3 с — финальная карточка

class P:  # рисование в единицах панели
    def __init__(s):
        s.im = Image.new('RGB', (PU * SS, PU * SS), PANEL); s.d = ImageDraw.Draw(s.im)
    def xy(s, pts): return [(x * SS, y * SS) for x, y in pts]
    def poly(s, pts, fill, outline=None, w=0): s.d.polygon(s.xy(pts), fill=fill, outline=outline, width=int(w * SS))
    def line(s, pts, col, w): s.d.line(s.xy(pts), fill=col, width=max(1, int(w * SS)), joint='curve')
    def dash(s, a, b, col, w, on=14, off=10):
        L = math.dist(a, b)
        if L < 1: return
        n = int(L / (on + off)) + 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        for i in range(n):
            s0 = i * (on + off); s1 = min(L, s0 + on)
            if s0 < L: s.line([(a[0] + ux * s0, a[1] + uy * s0), (a[0] + ux * s1, a[1] + uy * s1)], col, w)
    def dot(s, c, r, col): s.d.ellipse([(c[0] - r) * SS, (c[1] - r) * SS, (c[0] + r) * SS, (c[1] + r) * SS], fill=col)
    def text(s, xy, txt, size, col, anchor='la', bold=False):
        s.d.text((xy[0] * SS, xy[1] * SS), txt, font=font('Inter-SemiBold.otf' if bold else 'Inter-Regular.otf', size * SS), fill=col, anchor=anchor)
    def fin(s): return s.im.reduce(SS)

def V(a, b, k=1): return (a[0] + b[0] * k, a[1] + b[1] * k)
def solve(k, n, u, w):  # k*n + s*u = t*w -> s
    a, b, c, d = u[0], -w[0], u[1], -w[1]; det = a * d - b * c
    rx, ry = -k * n[0], -k * n[1]
    return (rx * d - b * ry) / det

def strip(p, O, u, n, w, d, L, shift=0, alpha=1.0, edges=None):
    """Плинтус на виде снизу: O — угол на линии стены, u — вдоль стены от угла, n — в комнату, w — направление линии запила."""
    def ln(k):
        s0 = solve(k, n, u, w) + shift; s1 = L + shift
        return V(V(O, n, k), u, s0), V(V(O, n, k), u, s1)
    a0, a1 = ln(0); b0, b1 = ln(d)
    p.poly([a0, a1, b1, b0], mix(PANEL, WHITE, alpha))
    for k in (0.28 * d, 0.55 * d, 0.78 * d):
        c0, c1 = ln(k); p.line([c0, c1], mix(PANEL, (200, 200, 196), alpha), 1.6)
    p.line([a0, b0], mix(PANEL, (150, 150, 146), alpha), 2)
    return (a0, a1), (b0, b1)

def edge(p, e, col, w, k):  # подсветка кромки от дальнего конца к углу, k 0..1
    (a0, a1) = e
    if k <= 0: return
    p.line([a1, (lerp(a1[0], a0[0], k), lerp(a1[1], a0[1], k))], col, w)

def profile(a=230, ins=14):
    c = a * 0.95; p1 = (a - 10, ins); R = math.dist(p1, (c, c))
    t1 = math.atan2(p1[1] - c, p1[0] - c); t2 = math.atan2(a - 10 - c, ins - c)
    if t2 > t1: t2 -= 2 * math.pi   # короткая дуга — вогнутая сторона к углу
    arc = [(c + R * math.cos(lerp(t1, t2, i / 40)), c + R * math.sin(lerp(t1, t2, i / 40))) for i in range(41)]
    return [(0, 0), (a, 0), (a, ins)] + arc + [(ins, a), (0, a)]
PROF = profile()
def place(pts, O, ang, sc=1):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(O[0] + sc * (x * ca - y * sa), O[1] + sc * (x * sa + y * ca)) for x, y in pts]

def tag(p, txt): p.text((40, 34), txt, 26, (150, 158, 168))

def scene(i, t, dur):
    p = P(); k = t / dur
    if i in (0, 1):  # разрез: стена слева, потолок сверху
        tag(p, 'разрез: потолок и стена')
        p.poly([(0, 0), (PU, 0), (PU, 200), (0, 200)], WALL); p.poly([(0, 0), (200, 0), (200, PU), (0, PU)], WALL)
        p.text((600, 100), 'потолок', 34, GREY, 'mm'); p.text((100, 640), 'стена', 34, GREY, 'mm')
        al = seg(t, 0.2, 1.2) if i == 0 else 1
        sc = 1.9
        pts = place(PROF, (200, 200), 0, sc); p.poly(pts, mix(PANEL, WHITE, al))
        if i == 1:
            top = (200 + 230 * sc, 200); bot = (200, 200 + 230 * sc)
            k1 = seg(t, 0.4, 1.4); k2 = seg(t, 2.2, 3.2)
            if k1: p.dot(top, 16 * k1, AMBER); p.line([top, (top[0] + 40, top[1] + 120 * k1)], AMBER, 3)
            if k1 > .9: p.text((top[0] - 40, top[1] + 150), 'верхняя кромка', 34, AMBER, 'lm', True); p.text((top[0] - 40, top[1] + 195), 'по потолку', 30, GREY, 'lm')
            if k2: p.dot(bot, 16 * k2, BLUE); p.line([bot, (bot[0] + 140 * k2, bot[1] + 40)], BLUE, 3)
            if k2 > .9: p.text((bot[0] + 160, bot[1] + 40), 'нижняя кромка', 34, BLUE, 'lm', True); p.text((bot[0] + 160, bot[1] + 85), 'по стене', 30, GREY, 'lm')
    elif i == 2:  # внутренний угол, вид снизу
        tag(p, 'вид на потолок снизу')
        O = (260, 260); d = 120
        p.poly([(0, 150), (PU, 150), (PU, 260), (260, 260), (260, PU), (0, PU)], ROOM)
        p.poly([(0, 150), (PU, 150), (PU, 260), (260, 260), (260, PU), (150, PU), (150, 150)], WALL)
        p.poly([(0, 0), (PU, 0), (PU, 150), (0, 150)], PANEL)
        w = (1 / math.sqrt(2), 1 / math.sqrt(2)); sl = 700 * (1 - seg(t, 0.3, 2.0))
        A = strip(p, O, (1, 0), (0, 1), w, d, 800, sl); B = strip(p, O, (0, 1), (1, 0), w, d, 800, sl)
        kw = seg(t, 2.4, 3.8); kc = seg(t, 4.2, 5.4)
        for E in (A, B): edge(p, E[0], AMBER, 9, kw); edge(p, E[1], BLUE, 6, kc)
        if kw > .95: p.text((560, 215), 'нижняя кромка — длиннее', 32, AMBER, 'mm', True)
        if kc > .95: p.text((680, 425), 'верхняя — короче', 32, BLUE, 'mm', True)
        if t > 5.8:
            q = seg(t, 5.8, 6.6); p.dash(O, V(O, w, d * math.sqrt(2) + 60 * q), WHITE, 3)
            p.text((440, 500), 'запил', 28, GREY, 'lm')
    elif i == 3:  # внешний угол (короб, колонна)
        tag(p, 'вид на потолок снизу')
        O = (430, 430); d = 120
        p.poly([(0, 0), (PU, 0), (PU, PU), (0, PU)], ROOM)
        p.poly([(0, 0), (430, 0), (430, 430), (0, 430)], WALL); p.text((215, 215), 'короб', 34, GREY, 'mm')
        w = (1 / math.sqrt(2), 1 / math.sqrt(2)); sl = 600 * (1 - seg(t, 0.3, 2.0))
        A = strip(p, O, (-1, 0), (0, 1), w, d, 600, sl); B = strip(p, O, (0, -1), (1, 0), w, d, 600, sl)
        kc = seg(t, 2.4, 3.8); kw = seg(t, 4.2, 5.4)
        for E in (A, B): edge(p, E[1], AMBER, 9, kc); edge(p, E[0], BLUE, 6, kw)
        if kc > .95: p.text((260, 650), 'верхняя кромка — длиннее', 32, AMBER, 'mm', True)
        if kw > .95: p.text((760, 270), 'нижняя — короче', 32, BLUE, 'mm', True)
        if t > 5.8:
            q = seg(t, 5.8, 6.6); p.dash(O, V(O, w, d * math.sqrt(2) + 60 * q), WHITE, 3)
    elif i == 4:  # переворот в стусло
        tag(p, 'разрез')
        q = seg(t, 1.0, 3.6); fade = 1 - seg(t, 0.4, 1.4)
        if fade > 0:
            p.poly([(0, 0), (PU, 0), (PU, 110), (0, 110)], mix(PANEL, WALL, fade)); p.poly([(0, 0), (110, 0), (110, PU), (0, PU)], mix(PANEL, WALL, fade))
        bx = seg(t, 0.8, 1.8)
        if bx:
            c = mix(PANEL, (150, 120, 90), bx)
            p.poly([(170, 560), (200, 560), (200, 800), (800, 800), (800, 560), (830, 560), (830, 830), (170, 830)], c)
            p.text((185, 530), 'стусло', 32, mix(PANEL, GREY, bx), 'lm')
        O = (lerp(110, 800, q), lerp(110, 800, q)); ang = math.pi * q
        p.poly(place(PROF, O, ang, 1.0), WHITE)
        if t > 3.9:
            a = seg(t, 3.9, 4.6)
            p.text((500, 880), 'полка к потолку — на дно', 30, mix(PANEL, AMBER, a), 'mm', True)
            p.text((830, 450), 'полка к стене —', 30, mix(PANEL, BLUE, a), 'rm', True)
            p.text((830, 492), 'к борту', 30, mix(PANEL, BLUE, a), 'rm', True)
    elif i == 5:  # угол не 90°
        tag(p, 'вид на потолок снизу')
        O = (300, 330); d = 110; a1 = math.radians(-4); a2 = a1 + math.radians(98)
        u1 = (math.cos(a1), math.sin(a1)); u2 = (math.cos(a2), math.sin(a2))
        n1 = (-u1[1], u1[0]); n2 = (u2[1], -u2[0])
        if n1[0] * u2[0] + n1[1] * u2[1] < 0: n1 = (-n1[0], -n1[1])
        if n2[0] * u1[0] + n2[1] * u1[1] < 0: n2 = (-n2[0], -n2[1])
        Wd = 110
        far1 = V(O, u1, 900); far2 = V(O, u2, 900)
        Q1 = V(O, n1, -Wd); Q2 = V(O, n2, -Wd); dq = u1[0] * (-u2[1]) - (-u2[0]) * u1[1]; qx, qy = Q2[0] - Q1[0], Q2[1] - Q1[1]
        Qo = V(Q1, u1, (qx * (-u2[1]) - (-u2[0]) * qy) / dq)   # внешний угол стен
        p.poly([far1, O, far2, V(far2, n2, -Wd), Qo, V(far1, n1, -Wd)], WALL)
        # точка пересечения линий по потолку
        A0 = V(O, n1, d); B0 = V(O, n2, d)
        det = u1[0] * (-u2[1]) - (-u2[0]) * u1[1]; rx, ry = B0[0] - A0[0], B0[1] - A0[1]
        sA = (rx * (-u2[1]) - (-u2[0]) * ry) / det; Pp = V(A0, u1, sA)
        wv = ((Pp[0] - O[0]), (Pp[1] - O[1])); wl = math.hypot(*wv); wv = (wv[0] / wl, wv[1] / wl)
        p.text((O[0] + 70, O[1] + 40), '98°', 30, GREY, 'lm')
        kA = seg(t, 0.3, 1.0) * (1 - seg(t, 2.6, 3.0)); kB = seg(t, 3.0, 3.6) * (1 - seg(t, 5.0, 5.4))
        if kA: strip(p, O, u1, n1, u2, d, 800, 0, kA)
        if seg(t, 1.1, 2.3):
            q = seg(t, 1.1, 2.3); p.dash(V(A0, u1, 800), V(A0, u1, lerp(800, -160, q)), PEN, 4)
        if kB: strip(p, O, u2, n2, u1, d, 800, 0, kB)
        if t > 3.0:
            if t > 3.7: p.dash(V(A0, u1, 800), V(A0, u1, -160), PEN, 4)
            q = seg(t, 3.7, 4.9); p.dash(V(B0, u2, 800), V(B0, u2, lerp(800, -160, q)), PEN, 4)
        if t > 5.0:
            p.dash(V(B0, u2, 800), V(B0, u2, -160), PEN, 4)
            q = seg(t, 5.0, 5.6); strip(p, O, u1, n1, wv, d, 800, 0, q); strip(p, O, u2, n2, wv, d, 800, 0, q)
            if q > .5: p.line([O, Pp], AMBER, 6)
        if t > 4.9:
            p.dot(Pp, 14, PEN); p.text((Pp[0] + 30, Pp[1] + 10), 'верх среза', 30, PEN, 'lm', True)
            p.dot(O, 10, AMBER); p.text((O[0] - 20, O[1] - 30), 'низ — угол стены', 28, AMBER, 'rm', True)
    elif i == 6:  # готовый угол: шпаклёвка
        tag(p, 'вид на потолок снизу')
        O = (260, 260); d = 120
        p.poly([(0, 150), (PU, 150), (PU, 260), (260, 260), (260, PU), (0, PU)], ROOM)
        p.poly([(0, 150), (PU, 150), (PU, 260), (260, 260), (260, PU), (150, PU), (150, 150)], WALL)
        p.poly([(0, 0), (PU, 0), (PU, 150), (0, 150)], PANEL)
        w = (1 / math.sqrt(2), 1 / math.sqrt(2)); g = 1 - seg(t, 0.9, 2.0); gap = 16 * g
        strip(p, O, (1, 0), (0, 1), w, d, 800, gap); strip(p, O, (0, 1), (1, 0), w, d, 800, gap)
        if g > 0: p.line([V(O, w, 4), V(O, w, d * math.sqrt(2) + 14)], mix(PANEL, AMBER, g), 6)
        if t < 2.1: p.text((630, 580), 'щель до 1–2 мм', 32, AMBER, 'mm', True)
        else: p.text((640, 570), 'шпаклёвка и покраска —', 32, GREY, 'mm', True); p.text((640, 615), 'угол цельный', 32, GREY, 'mm', True)
    return p.fin()

# ---------- компоновка кадров ----------
LOGO = Image.open(OUT + '/logo.png').convert('RGBA')
def logo(w): return LOGO.resize((w, int(w * LOGO.height / LOGO.width)), Image.LANCZOS)
def wrap(d, txt, ft, width):
    out, cur = [], ''
    for wd in txt.split():
        t = (cur + ' ' + wd).strip()
        if d.textlength(t, font=ft) <= width: cur = t
        else: out.append(cur); cur = wd
    return out + [cur]
def caption(i, W, Hc, tsz, bsz, width):
    im = Image.new('RGB', (W, Hc), BG); d = ImageDraw.Draw(im)
    _, ti, bo = SCENES[i]; ft = font('Inter-SemiBold.otf', tsz); fb = font('Inter-Regular.otf', bsz)
    y = 0
    for l in wrap(d, ti, ft, width): d.text((0, y), l, font=ft, fill=WHITE); y += int(tsz * 1.25)
    y += int(bsz * 0.6)
    for l in wrap(d, bo, fb, width): d.text((0, y), l, font=fb, fill=GREY); y += int(bsz * 1.4)
    return np.asarray(im, float)
def dots(i, n, W, H, r=9, gap=32):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    for j in range(1, n):
        cx = r + (j - 1) * gap; c = WHITE if j == i else (85, 92, 102); d.ellipse((cx - r, H // 2 - r, cx + r, H // 2 + r), fill=c)
    return np.asarray(im, float)
def endcard(W, H, vertical):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    lg = logo(560 if not vertical else 640); im.paste(lg, ((W - lg.width) // 2, int(H * (0.30 if not vertical else 0.33))), lg)
    y = int(H * (0.30 if not vertical else 0.33)) + lg.height + 70
    for txt, sz, col, b in (('Подробно, со схемой и шпаргалкой —', 44, WHITE, False), ('статья на nashdekor.ru', 44, WHITE, True), ('Потолочные плинтусы из дюрополимера под покраску', 34, GREY, False)):
        ft = font('Inter-SemiBold.otf' if b else 'Inter-Regular.otf', sz)
        for l in wrap(d, txt, ft, W - 160): d.text((W / 2, y), l, font=ft, fill=col, anchor='ma'); y += int(sz * 1.45)
        y += 10
    return np.asarray(im, float)

def layouts():
    L = {}
    # горизонтальный 1920x1080: подпись слева, панель справа
    W, H = 1920, 1080; base = Image.new('RGB', (W, H), BG); lg = logo(300); base.paste(lg, (96, 84), lg)
    ImageDraw.Draw(base).text((96, H - 70), 'nashdekor.ru · Санкт-Петербург', font=font('Inter-Regular.otf', 28), fill=(150, 158, 168))
    L['h'] = dict(W=W, H=H, base=np.asarray(base, float), panel=(900, 70, 940), cap=(96, 300, 740, 520), capargs=(56, 38, 740), dots=(96, 860, 400, 40), end=endcard(W, H, False))
    W, H = 1080, 1920; base = Image.new('RGB', (W, H), BG); lg = logo(320); base.paste(lg, ((W - 320) // 2, 90), lg)
    ImageDraw.Draw(base).text((W / 2, H - 90), 'nashdekor.ru · Санкт-Петербург', font=font('Inter-Regular.otf', 30), fill=(150, 158, 168), anchor='mm')
    L['v'] = dict(W=W, H=H, base=np.asarray(base, float), panel=(40, 620, 1000), cap=(70, 250, 940, 340), capargs=(62, 42, 940), dots=(70, 1680, 400, 40), end=endcard(W, H, True))
    for k, l in L.items():
        x, y, w, h = l['cap']; l['caps'] = [caption(i, w, h, *l['capargs']) for i in range(len(SCENES))]
        x, y, w, h = l['dots']; l['dotim'] = [dots(i, len(SCENES), w, h) for i in range(len(SCENES))]
    return L

def frame(l, t, pan):
    fr = l['base'].copy(); i = int(np.searchsorted(T0, t, side='right') - 1); i = min(i, len(SCENES) - 1)
    x, y, s = l['panel']; pa = np.asarray(pan.resize((s, s), Image.LANCZOS) if pan.size[0] != s else pan, float)
    tl = t - T0[i]; fi = min(1, tl / .35) if i else 1
    if i and fi < 1: pa = pa * fi + np.array(PANEL) * (1 - fi)
    fr[y:y + s, x:x + s] = pa
    cx, cy, cw, ch = l['cap']; c = l['caps'][i]
    if i and fi < 1: c = l['caps'][i - 1] * (1 - fi) + c * fi
    fr[cy:cy + ch, cx:cx + cw] = c
    dx, dy, dw, dh = l['dots']
    if i: fr[dy:dy + dh, dx:dx + dw] = l['dotim'][i]
    if t >= END:
        q = ease((t - END) / .6); fr = fr * (1 - q) + l['end'] * q
    return np.clip(fr, 0, 255).astype('uint8')

def sound(path, sr=48000):
    rng = np.random.default_rng(11); n = int((DUR + .1) * sr); y = np.zeros(n); tt = np.arange(n) / sr
    def add(t0, s, g=1):
        i = int(t0 * sr); e = min(n, i + len(s))
        if i < n: y[i:e] += s[:e - i] * g
    def bar(f0, dec=.6):
        t = np.arange(int(1.8 * sr)) / sr; a = np.minimum(1, t / .004)
        return a * (np.sin(2 * np.pi * f0 * t) * np.exp(-t / dec) + .2 * np.sin(2 * np.pi * f0 * 4 * t) * np.exp(-t / (dec * .25)))
    chords = [(130.81, 196.0, 329.63), (146.83, 220.0, 349.23), (130.81, 196.0, 329.63), (110.0, 164.81, 261.63)]
    seglen = DUR / len(chords)
    for j, ch in enumerate(chords):
        t0, t1 = j * seglen, (j + 1) * seglen; m = (tt >= t0) & (tt < t1 + .5); x = tt[m] - t0; L = t1 - t0 + .5
        env = np.clip(x / .6, 0, 1) * np.clip((L - x) / .6, 0, 1)
        for f0 in ch: y[m] += .03 * env * (np.sin(2 * np.pi * f0 * x) + .3 * np.sin(2 * np.pi * f0 * 2.003 * x))
    notes = [392.0, 440.0, 523.25, 587.33, 523.25, 659.25, 587.33, 523.25]
    for j, t0 in enumerate(T0[:-1]): add(t0 + .05, bar(notes[j % len(notes)]), .2)
    add(END + .1, bar(523.25), .18); add(END + .25, bar(783.99), .14)
    y *= np.clip((DUR - tt) / .5, 0, 1); y = np.tanh(y * 1.1); y *= .6 / np.abs(y).max()
    r = np.concatenate([np.zeros(int(.012 * sr)), y])[:n] * .35 + y * .65; st = np.stack([y, r], 1)
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    L = layouts()
    if MODE == 'stills':
        for t in [float(x) for x in sys.argv[3:]]:
            i = min(int(np.searchsorted(T0, t, side='right') - 1), len(SCENES) - 1); pan = scene(i, t - T0[i], SCENES[i][0])
            for k in ('h', 'v'): Image.fromarray(frame(L[k], t, pan)).save(f'{OUT}/st_{k}_{t:05.1f}.jpg', quality=85)
        sys.exit()
    sound(OUT + '/ugol.wav'); N = int(DUR * FPS)
    enc = {}
    for k in ('h', 'v'):
        l = L[k]
        enc[k] = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f"{l['W']}x{l['H']}", '-r', str(FPS), '-i', '-',
                                   '-i', OUT + '/ugol.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                                   '-shortest', '-movflags', '+faststart', f"{OUT}/ugol-{'1920x1080' if k == 'h' else '1080x1920'}.mp4"], stdin=subprocess.PIPE)
    for f in range(N):
        t = f / FPS; i = min(int(np.searchsorted(T0, t, side='right') - 1), len(SCENES) - 1)
        pan = scene(i, t - T0[i], SCENES[i][0]) if t < END + .7 else None
        for k in ('h', 'v'):
            l = L[k]
            fr = frame(l, t, pan) if pan is not None else l['end'].astype('uint8')
            enc[k].stdin.write(fr.tobytes())
    for k in enc: enc[k].stdin.close(); enc[k].wait()
    print('готово', round(DUR, 1), 'с')
