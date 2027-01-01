"""Новые слоты Living Lines (H56, 02.12.2026, просьба Михаила): «анекдот» и «переписка».
python3 render_fun.py <день> [слот]      -> out/<name>.mp4 + .txt   (записи плана "kind": "joke" / "chat")
python3 render_fun.py --sample joke j_fishing out.mp4 [музыка]   — проба без плана
python3 render_fun.py --sample chat c_mama out.mp4 [музыка]

Анекдот: бумага канала, сверху «АНЕКДОТ ДНЯ», строки появляются по очереди, развязка — крупно и цветом,
внизу акварель; звук — лёгкая музыка канала, тихий щелчок на строку, «та-дам» на развязку.
Переписка: экран чата (свой рисунок, без логотипов мессенджеров): шапка с именем, «печатает…», пузыри
слева (собеседник) и справа (я), щелчки при отправке; текст в зоне 60–950 по ширине (правее — кнопки Shorts),
до 1480 по высоте (ниже — подпись ролика в ленте).
"""
import json
import math
import random
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import fastvid as fv
import orchestra as orchestra_mod
import quotecard as qc
from fun_bank import CHATS, JOKES

HERE = Path(__file__).parent
OUT = HERE / "out"
W, H, FPS = qc.W, qc.H, qc.FPS
SR = 44100
F_SANS = f"{qc.FONTS}/FiraSans-Regular.ttf"
F_SANS_M = f"{qc.FONTS}/FiraSans-Medium.ttf"
F_SANS_B = f"{qc.FONTS}/FiraSans-SemiBold.ttf"
F_BOLD = f"{qc.FONTS}/PT_Serif-Web-Bold.ttf"
ACCENT = (120, 82, 50)
INK = (34, 28, 25)
EMO = {p.stem: Image.open(p).convert("RGBA") for p in (HERE / "brand" / "emoji").glob("*.png")}
TOK = re.compile(r"(:[a-z]+:)")
NBSP_NUM = re.compile(r"(?<=\d) (?=\d{3}(?!\d))|(?<=\d) (?=(?:тг|сом|сум|руб|₽|\$)(?!\w))")


# ---------- общее ----------
def paper(scene=None, seed=1, box=None):
    canvas = qc.PAPER.copy()
    if scene:
        px0, px1, py0, py1 = box
        fn, hor = qc.SCENES[scene]
        ops, _, _ = fn((px0, px1, py0, py1), int(py0 + hor * (py1 - py0)), seed=seed)
        for op in ops:
            t = op.t1 + 0.1
            col = op.colour(t) if isinstance(op, qc.Dots) and op.multi else op.col
            qc.apply(canvas, op.alpha(t), col, op.box, op.kind)
    return Image.fromarray((np.clip(canvas * qc.FACT, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


def mark(img, y=150, text=None, col=(128, 110, 96, 255)):
    spr = qc.text_sprite(text or "ЖИВЫЕ СТРОКИ  ·  LIVING LINES", qc.font(qc.F_MARK, 28, 600), col, spacing=5)
    img.alpha_composite(spr, (int((W - spr.size[0]) / 2), y))


def runs(text):
    """Текст -> [(слово или ':emoji:', пробел после)]"""
    out = []
    for part in TOK.split(text):
        if not part:
            continue
        if TOK.fullmatch(part) and part[1:-1] in EMO:
            out.append(part)
        else:
            # 22.12.2026: «25 000 тг» не рвём по строкам — пробел внутри числа и перед валютой неразрывный
            part = NBSP_NUM.sub("\u00a0", part)
            out += [w for w in re.split(r"([ \t\n]+)", part) if w]
    return out


def wrap_runs(text, fnt, max_w):
    """Перенос по словам с эмодзи (эмодзи = квадрат высотой в строку)."""
    em = int(fnt.size * 1.08)
    lines, cur, cw = [], [], 0.0
    for tok in runs(text):
        if tok.isspace():
            if cur:
                cur.append(" ")
                cw += fnt.getlength(" ")
            continue
        w = em if TOK.fullmatch(tok) else fnt.getlength(tok)
        if cur and cw + w > max_w:
            while cur and cur[-1] == " ":
                cw -= fnt.getlength(" ")
                cur.pop()
            lines.append((cur, cw))
            cur, cw = [], 0.0
        cur.append(tok)
        cw += w
    while cur and cur[-1] == " ":
        cw -= fnt.getlength(" ")
        cur.pop()
    if cur:
        lines.append((cur, cw))
    return lines


def draw_runs(img, xy, toks, fnt, fill):
    d = ImageDraw.Draw(img)
    x, y = xy
    em = int(fnt.size * 1.08)
    asc, dsc = fnt.getmetrics()
    for tok in toks:
        if TOK.fullmatch(tok):
            e = EMO[tok[1:-1]]
            e = e.resize((em, int(em * e.size[1] / e.size[0])), Image.LANCZOS)
            img.alpha_composite(e, (int(x), int(y + (asc + dsc - e.size[1]) / 2)))
            x += em
        else:
            d.text((x, y), tok, font=fnt, fill=fill)
            x += fnt.getlength(tok)


def tone(f, dur, decay, vol=0.3):
    t = np.arange(int(dur * SR)) / SR
    return vol * np.sin(2 * math.pi * f * t) * np.exp(-t / decay)


def sfx_pop(kind):
    """Звук сообщения: «отправил» — короткий высокий щелчок, «пришло» — мягкий двойной звон."""
    if kind == "me":
        s = tone(1320, 0.09, 0.025, 0.35) + tone(990, 0.09, 0.03, 0.2)
    elif kind == "them":
        s = tone(880, 0.25, 0.07, 0.3)
        s[int(0.07 * SR):] += tone(1175, 0.18, 0.06, 0.26)[:len(s) - int(0.07 * SR)]
    elif kind == "tada":
        s = np.zeros(int(0.7 * SR))
        for k, f in enumerate((784, 988, 1175, 1568)):
            a = int(k * 0.07 * SR)
            s[a:] += tone(f, 0.7, 0.18, 0.22)[:len(s) - a]
    else:   # click — тихий щелчок появления строки
        rng = np.random.default_rng(3)
        s = rng.normal(0, 0.25, int(0.03 * SR)) * np.exp(-np.arange(int(0.03 * SR)) / (0.006 * SR))
    return s


def mixdown(music, events, total):
    n = int(total * SR)
    a = np.zeros(n)
    m = music[:n] / (np.abs(music).max() + 1e-9) * 0.32
    a[:len(m)] += m
    for t, kind in events:
        s = sfx_pop(kind)
        i = int(t * SR)
        if i < n:
            a[i:i + len(s)] += s[:n - i]
    return a


def ease(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


# ---------- анекдот ----------
def render_joke(v, out_path, log=print):
    j = JOKES[v["joke"]]
    f_l = qc.font(qc.F_SMALL, 62)
    f_p = qc.font(F_BOLD, 68)
    X0, XW = 80, 880
    blocks, y = [], 420
    greedy = lambda s, f: ["".join(t) for t, _ in wrap_runs(s, f, XW)]     # жадный перенос (qc.wrap_text выравнивает строки — выходит узко)
    for s in j["lines"]:
        ls = greedy(s, f_l)
        blocks.append(dict(lines=ls, f=f_l, y=y, col=INK + (255,), lh=84, chars=len(s)))
        y += 84 * len(ls) + 30
    y += 18
    lp = greedy(j["punch"], f_p)
    blocks.append(dict(lines=lp, f=f_p, y=y, col=(150, 60, 40, 255), lh=92, chars=len(j["punch"]), punch=True))
    y_end = y + 92 * len(lp)
    base = paper(v.get("scenes", ["winter"])[0], v["seed"], (70, 1010, max(y_end + 330, 1380), 1830))
    mark(base)
    hdr = qc.text_sprite("АНЕКДОТ ДНЯ", qc.font(qc.F_RU, 64), ACCENT + (255,))
    base.alpha_composite(hdr, (int((W - hdr.size[0]) / 2), 212))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([W / 2 - 90, 318, W / 2 + 90, 322], radius=2, fill=(176, 146, 96, 220))
    # расписание: строка появляется, читается, следующая; развязка — после паузы
    t, times, events = 0.5, [], []
    for b in blocks:
        if b.get("punch"):
            t += 0.6
        times.append(t)
        events.append((t, "tada" if b.get("punch") else "click"))
        t += min(3.2, max(1.3, 0.55 + 0.055 * b["chars"]))
    ask_t = t + 0.3
    total = float(min(30.0, ask_t + 3.2))
    log(f"  анекдот {v['joke']}: {len(blocks)} блоков, ролик {total:.1f} с")
    sprites = [[qc.text_sprite(s, b["f"], b["col"]) for s in b["lines"]] for b in blocks]
    ask1 = qc.text_sprite("Улыбнулся? Ставь лайк", qc.font(F_SANS_M, 46), (110, 84, 62, 255))
    ask2 = qc.text_sprite("Знаешь смешнее — пиши в комментариях", qc.font(F_SANS, 40), (110, 84, 62, 255))
    writer = fv.Writer(out_path, fps=FPS)
    grain = fv.GrainPool(sigma=1.4)
    for i in range(int(total * FPS)):
        tt = i / FPS
        img = base.copy()
        for b, spr, t0 in zip(blocks, sprites, times):
            k = ease((tt - t0) / (0.35 if not b.get("punch") else 0.25))
            if k <= 0:
                continue
            for li, s in enumerate(spr):
                a = s.copy()
                a.putalpha(a.getchannel("A").point(lambda p, k=k: int(p * k)))
                dy = int((1 - k) * 24)
                sc = 1.0
                if b.get("punch"):
                    sc = 1.0 + 0.08 * math.sin(min(1.0, (tt - t0) / 0.35) * math.pi)
                    if abs(sc - 1) > 1e-3:
                        a = a.resize((int(a.size[0] * sc), int(a.size[1] * sc)), Image.BILINEAR)
                img.alpha_composite(a, (int(X0 - 10 - (a.size[0] - s.size[0]) / 2 * 0), b["y"] + li * b["lh"] + dy))
        k = ease((tt - ask_t) / 0.4)
        if k > 0:
            for spr, yy in ((ask1, y_end + 50), (ask2, y_end + 118)):
                a = spr.copy()
                a.putalpha(a.getchannel("A").point(lambda p, k=k: int(p * k)))
                img.alpha_composite(a, (int((W - a.size[0]) / 2), yy))
        writer.add(grain.apply(img.convert("RGB"), i))
    music = orchestra_mod.make_music(v["music"], total, v["seed"] + 100, [0.3])
    writer.close(mixdown(music, events, total), peak=0.7)
    return total


# ---------- переписка ----------
CHAT_X0, CHAT_X1 = 60, 950            # правее 960 — кнопки Shorts
AREA_TOP, AREA_BOT = 360, 1480
BUB_MAX = 760
BG = (236, 229, 216)                  # фон чата — тёплая бумага
ME_COL, THEM_COL = (252, 236, 200), (255, 255, 255)

# Оформления переписок (08.12.2026, Михаил: «якобы разное оформление, фон, цвет», чтобы канал не выглядел шаблонным).
# Без логотипов и названий настоящих мессенджеров. «paper» — как было, по умолчанию у всех каналов.
THEMES = {
    "paper": dict(bg=BG, paper=0.35, pattern=None, me=ME_COL, them=THEM_COL, me_txt=(30, 30, 30), them_txt=(30, 30, 30),
                  time=(140, 140, 140), me_time=(140, 140, 140), tick=(80, 150, 210), hdr=(250, 246, 238, 245),
                  hdr_line=(205, 195, 180), name=(35, 35, 35), status=(130, 130, 130), typing_col=(80, 150, 90),
                  back=ACCENT, mark=(128, 110, 96), ask=(110, 84, 62), dots=150),
    "night": dict(bg=(22, 26, 36), paper=0.0, pattern="stars", pat_col=(255, 255, 255, 22), me=(98, 78, 200),
                  them=(46, 52, 68), me_txt=(255, 255, 255), them_txt=(236, 238, 245), time=(160, 166, 184),
                  me_time=(205, 198, 245), tick=(170, 215, 255), hdr=(30, 34, 46, 250), hdr_line=(52, 58, 76),
                  name=(240, 242, 248), status=(150, 156, 175), typing_col=(130, 200, 150), back=(150, 140, 230),
                  mark=(140, 146, 170), ask=(200, 195, 240), dots=200),
    "light": dict(bg=(255, 255, 255), paper=0.0, pattern=None, me=(10, 122, 245), them=(233, 233, 237),
                  me_txt=(255, 255, 255), them_txt=(20, 20, 22), time=(140, 140, 146), me_time=(205, 228, 255),
                  tick=(230, 242, 255), hdr=(247, 247, 249, 252), hdr_line=(218, 218, 222), name=(20, 20, 22),
                  status=(140, 140, 146), typing_col=(10, 122, 245), back=(10, 122, 245), mark=(150, 150, 158),
                  ask=(10, 100, 210), dots=170),
    "mint": dict(bg=(220, 232, 224), paper=0.0, pattern="doodles", pat_col=(60, 110, 80, 26), me=(212, 246, 196),
                 them=(255, 255, 255), me_txt=(25, 35, 28), them_txt=(25, 35, 28), time=(130, 145, 135),
                 me_time=(110, 140, 110), tick=(60, 160, 210), hdr=(32, 118, 92, 252), hdr_line=(26, 96, 75),
                 name=(255, 255, 255), status=(205, 235, 222), typing_col=(215, 255, 225), back=(255, 255, 255),
                 mark=(70, 110, 88), ask=(32, 110, 86), dots=150),
    "ornament": dict(bg=(214, 232, 238), paper=0.0, pattern="girih", pat_col=(25, 95, 140, 34), me=(250, 234, 194),
                     them=(255, 255, 255), me_txt=(40, 32, 24), them_txt=(30, 32, 40), time=(140, 140, 140),
                     me_time=(150, 130, 100), tick=(25, 120, 190), hdr=(20, 72, 120, 252), hdr_line=(14, 56, 96),
                     name=(255, 255, 255), status=(190, 215, 240), typing_col=(250, 220, 150), back=(250, 220, 150),
                     mark=(30, 90, 130), ask=(20, 80, 130), dots=150),
    # H70 (22.12.2026, Yaari Chat, Михаил «делай»): как у индийских лидеров (Chat Wala, TYPOCRAZE, Typing Tales) —
    # чёрная рамка, сверху крупный белый крючок, посередине тёмный WhatsApp (шапка с иконками), окно растёт
    # вместе с перепиской. frame=True включает раскладку «окно в рамке» в render_chat.
    "wadark": dict(bg=(0, 0, 0), paper=0.0, pattern=None, frame=True, panel=(11, 20, 26),
                   panel_pat=(255, 255, 255, 10), radius=22, icons=True, me=(0, 92, 75), them=(32, 44, 51),
                   me_txt=(233, 237, 239), them_txt=(233, 237, 239), time=(134, 150, 160), me_time=(150, 190, 180),
                   tick=(83, 189, 235), hdr=(31, 44, 52, 255), hdr_line=(31, 44, 52), name=(233, 237, 239),
                   status=(134, 150, 160), typing_col=(0, 168, 132), back=(233, 237, 239), mark=(105, 105, 110),
                   ask=(255, 255, 255), hook=(255, 255, 255), dots=140),
    # H71 (23.12.2026, Plot Twist Texts, Михаил «давай»): как у Harry (@Harrytxt, 4 млн) — тёмный iMessage
    # (синие пузыри, без времени и галочек, шапка с аватаром по центру) в верхней половине; низ кадра — под
    # «залипательное» видео (накладывается отдельно, см. flagball/en_split.py). Раскладку задают frame_top,
    # area_bot, hook_y, hook_size в задании ролика.
    "imsg": dict(bg=(0, 0, 0), paper=0.0, pattern=None, frame=True, panel=(0, 0, 0), panel_pat=None, radius=40,
                 ios=True, no_stamp=True, me=(10, 132, 255), them=(38, 38, 41), me_txt=(255, 255, 255),
                 them_txt=(255, 255, 255), time=(142, 142, 147), me_time=(142, 142, 147), tick=(142, 142, 147),
                 hdr=(28, 28, 30, 255), hdr_line=(48, 48, 50), name=(255, 255, 255), status=(142, 142, 147),
                 typing_col=(142, 142, 147), back=(10, 132, 255), mark=(120, 120, 126), ask=(255, 255, 255),
                 hook=(255, 255, 255), dots=150),
}


def theme(v):
    return THEMES.get((v or {}).get("theme") or "paper", THEMES["paper"])


def chat_bg(th, seed):
    """Фон переписки по теме: цвет + узор (звёзды, каракули, восьмиконечные звёзды-гирих)."""
    base = Image.new("RGBA", (W, H), th["bg"] + (255,))
    if th["paper"]:
        base = Image.blend(base, paper(None, seed), th["paper"])
    pat = th.get("pattern")
    if not pat:
        return base
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    col = th["pat_col"]
    rnd = random.Random(seed * 7 + 3)
    if pat == "stars":
        for _ in range(260):
            x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.choice([1.5, 2, 2.5, 3.5])
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    elif pat == "doodles":
        step = 150
        for gy in range(-step, H + step, step):
            for gx in range(-step, W + step, step):
                x, y = gx + (gy // step % 2) * step / 2 + rnd.uniform(-20, 20), gy + rnd.uniform(-20, 20)
                k = rnd.randrange(4)
                if k == 0:      # сердечко
                    d.ellipse([x - 16, y - 12, x, y + 4], outline=col, width=4)
                    d.ellipse([x, y - 12, x + 16, y + 4], outline=col, width=4)
                    d.line([(x - 15, y), (x, y + 18), (x + 15, y)], fill=col, width=4)
                elif k == 1:    # кружок
                    d.ellipse([x - 14, y - 14, x + 14, y + 14], outline=col, width=4)
                elif k == 2:    # листик
                    d.arc([x - 20, y - 10, x + 20, y + 30], 200, 340, fill=col, width=4)
                    d.arc([x - 20, y - 30, x + 20, y + 10], 20, 160, fill=col, width=4)
                else:           # звёздочка
                    for a in range(0, 180, 45):
                        dx, dy = 15 * math.cos(math.radians(a)), 15 * math.sin(math.radians(a))
                        d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=col, width=4)
    elif pat == "girih":       # восьмиконечные звёзды — мотив узбекских изразцов
        step = 180
        for gy in range(0, H + step, step):
            for gx in range(0, W + step, step):
                for (cx, cy, R) in ((gx, gy, 62), (gx + step / 2, gy + step / 2, 30)):
                    for rot in (0, 45):
                        pts = [(cx + R * math.cos(math.radians(rot + a)), cy + R * math.sin(math.radians(rot + a)))
                               for a in range(0, 360, 90)]
                        d.polygon(pts, outline=col, width=4)
                    d.ellipse([cx - R * 0.32, cy - R * 0.32, cx + R * 0.32, cy + R * 0.32], outline=col, width=3)
    base.alpha_composite(lay)
    return base


def bubble(text, side, fnt, f_time, stamp, name=None, name_col=(60, 120, 170), th=None):
    """name — подпись отправителя в групповом чате (Oila chati, 06.12.2026)."""
    th = th or THEMES["paper"]
    lines = wrap_runs(text, fnt, BUB_MAX - 56)
    lh = int(fnt.size * 1.28)
    tw = max(w for _, w in lines)
    f_name = qc.font(F_SANS_B, 38) if name else None
    name_h = 48 if name else 0
    if name:
        tw = max(tw, f_name.getlength(name))
    no_st = bool(th.get("no_stamp"))         # H71: iMessage — без времени и галочек в пузыре
    time_w = 0 if no_st else f_time.getlength(stamp) + (34 if side == "me" else 0)
    last_w = lines[-1][1]
    extra_line = (not no_st) and last_w + time_w + 18 > BUB_MAX - 56
    bw = int(max(tw, (last_w + time_w + 18) if not extra_line else tw, time_w) + 56) if not no_st else int(tw + 56)
    bh = int(lh * len(lines) + (22 if no_st else 34) + (30 if extra_line else 0)) + name_h
    img = Image.new("RGBA", (bw + 30, bh + 30), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    rad = th.get("radius", 34)
    ImageDraw.Draw(sh).rounded_rectangle([15, 19, 15 + bw, 19 + bh], radius=rad, fill=(0, 0, 0, 38))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img)
    col = th["me"] if side == "me" else th["them"]
    d.rounded_rectangle([15, 15, 15 + bw, 15 + bh], radius=rad, fill=col + (255,))
    # хвостик
    if side == "me":
        d.polygon([(15 + bw - 30, 15 + bh - 26), (15 + bw + 12, 15 + bh + 2), (15 + bw - 4, 15 + bh - 6)], fill=col + (255,))
    else:
        d.polygon([(45, 15 + bh - 26), (15 - 12, 15 + bh + 2), (19, 15 + bh - 6)], fill=col + (255,))
    if name:
        d.text((15 + 28, 15 + 12), name, font=f_name, fill=tuple(name_col) + (255,))
    for i, (toks, _) in enumerate(lines):
        draw_runs(img, (15 + 28, 15 + (8 if no_st else 14) + name_h + i * lh), toks, fnt, (th["me_txt"] if side == "me" else th["them_txt"]) + (255,))
    if no_st:
        return img
    tx = 15 + bw - 24 - time_w
    ty = 15 + bh - 40
    d.text((tx, ty), stamp, font=f_time, fill=(th["me_time"] if side == "me" else th["time"]) + (255,))
    if side == "me":   # две галочки «прочитано»
        cx = tx + f_time.getlength(stamp) + 8
        for k in (0, 10):
            d.line([(cx + k, ty + 18), (cx + k + 6, ty + 25), (cx + k + 17, ty + 10)], fill=th["tick"] + (255,), width=3)
    return img


SPECIAL = re.compile(r"^\[(voice|call|deleted|sticker|photo)(?:[: ]\s*([^\]]*))?\]$")
PHOTOS = HERE / "brand" / "photos"
LABELS = {"call": "Пропущенный звонок", "deleted": "Сообщение удалено"}


def special_bubble(kind, arg, side, f_time, stamp, th=None, labels=None, name=None, name_col=(60, 120, 170)):
    """08.12.2026 — разнообразие переписок: голосовое [voice 0:42], пропущенный звонок [call],
    удалённое [deleted], стикер [sticker:laugh]. Подписи — на языке канала (labels)."""
    th = th or THEMES["paper"]
    lab = dict(LABELS, **(labels or {}))
    nh = 48 if name else 0                      # групповой чат: имя отправителя над содержимым
    f_name = qc.font(F_SANS_B, 38)
    txt = (th["me_txt"] if side == "me" else th["them_txt"]) + (255,)
    tcol = (th["me_time"] if side == "me" else th["time"]) + (255,)
    if kind == "photo":            # [photo:имя] — картинка из brand/photos (предметы, еда, «скриншоты»; без людей)
        pn = (arg or "").strip()       # имя картинки (не путать с name — отправитель в групповом чате)
        src = next((PHOTOS / f"{pn}{ext}" for ext in (".jpg", ".png") if (PHOTOS / f"{pn}{ext}").exists()), None)
        if src is None:
            return bubble(":photo:", side, qc.font(F_SANS, 58), f_time, stamp, th=th)
        ph = Image.open(src).convert("RGBA")
        pw = 600
        ph = ph.resize((pw, max(1, int(pw * ph.size[1] / ph.size[0]))), Image.LANCZOS)
        ph = ph.crop((0, 0, pw, min(ph.size[1], 760)))
        bw, bh = pw + 16, ph.size[1] + 16 + nh
        img = Image.new("RGBA", (bw + 30, bh + 30), (0, 0, 0, 0))
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([15, 19, 15 + bw, 19 + bh], radius=30, fill=(0, 0, 0, 45))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
        col = th["me"] if side == "me" else th["them"]
        ImageDraw.Draw(img).rounded_rectangle([15, 15, 15 + bw, 15 + bh], radius=30, fill=col + (255,))
        m = Image.new("L", ph.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, ph.size[0] - 1, ph.size[1] - 1], radius=24, fill=255)
        ph.putalpha(m)
        img.alpha_composite(ph, (23, 23 + nh))
        d = ImageDraw.Draw(img)
        if name:
            d.text((15 + 22, 15 + 8), name, font=f_name, fill=tuple(name_col) + (255,))
        tw = int(f_time.getlength(stamp)) + 26
        x0, y0 = 15 + bw - 14 - tw, 15 + bh - 56
        d.rounded_rectangle([x0, y0, x0 + tw, y0 + 42], radius=20, fill=(0, 0, 0, 110))
        d.text((x0 + 13, y0 + 4), stamp, font=f_time, fill=(255, 255, 255, 255))
        return img
    if kind == "sticker":
        e = EMO.get((arg or "laugh").strip(), EMO["laugh"])
        sz = 250
        e = e.resize((sz, int(sz * e.size[1] / e.size[0])), Image.LANCZOS)
        tw = int(f_time.getlength(stamp)) + 28
        img = Image.new("RGBA", (max(sz + 30, int(f_name.getlength(name or "")) + 30), e.size[1] + 70 + nh), (0, 0, 0, 0))
        img.alpha_composite(e, (15, 15 + nh))
        d = ImageDraw.Draw(img)
        if name:
            d.text((15, 10), name, font=f_name, fill=tuple(name_col) + (255,))
        x0 = sz + 15 - tw if side == "me" else 15
        d.rounded_rectangle([x0, e.size[1] + 20 + nh, x0 + tw, e.size[1] + 62 + nh], radius=20, fill=(0, 0, 0, 90))
        d.text((x0 + 14, e.size[1] + 24 + nh), stamp, font=f_time, fill=(255, 255, 255, 255))
        return img
    fl = qc.font(F_SANS, 46)
    if kind == "voice":
        bw, bh = 600, 132 + nh
    else:
        label = lab["call" if kind == "call" else "deleted"]
        bw, bh = int(110 + fl.getlength(label) + 40 + f_time.getlength(stamp) + 30), 112 + nh
    if name:
        bw = max(bw, int(f_name.getlength(name)) + 60)
    img = Image.new("RGBA", (bw + 30, bh + 30), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 19, 15 + bw, 19 + bh], radius=34, fill=(0, 0, 0, 38))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img)
    col = th["me"] if side == "me" else th["them"]
    d.rounded_rectangle([15, 15, 15 + bw, 15 + bh], radius=34, fill=col + (255,))
    if side == "me":
        d.polygon([(15 + bw - 30, 15 + bh - 26), (15 + bw + 12, 15 + bh + 2), (15 + bw - 4, 15 + bh - 6)], fill=col + (255,))
    else:
        d.polygon([(45, 15 + bh - 26), (15 - 12, 15 + bh + 2), (19, 15 + bh - 6)], fill=col + (255,))
    cy = 15 + nh + (bh - nh) // 2
    if name:
        d.text((15 + 28, 15 + 12), name, font=f_name, fill=tuple(name_col) + (255,))
    if kind == "voice":
        cx, r = 15 + 70, 40
        d.ellipse([cx - r, cy - r - 8, cx + r, cy + r - 8], fill=txt)
        d.polygon([(cx - 12, cy - 26), (cx - 12, cy + 10), (cx + 20, cy - 8)], fill=col + (255,))
        rnd = random.Random(hash(arg or "") & 0xFFFF)
        for k in range(28):
            x = 15 + 135 + k * 14
            hgt = 10 + rnd.random() * 46 * (0.5 + 0.5 * math.sin(k * 0.45))
            d.rounded_rectangle([x, cy - 8 - hgt / 2, x + 7, cy - 8 + hgt / 2], radius=3,
                                fill=txt[:3] + (190,))
        d.text((15 + 135, 15 + bh - 44), (arg or "0:12").strip(), font=f_time, fill=tcol)
    elif kind == "call":
        cx, r = 15 + 62, 34
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(226, 72, 72, 255))
        d.line([(cx + 14, cy - 14), (cx - 12, cy + 12)], fill=(255, 255, 255, 255), width=6)
        d.line([(cx - 12, cy + 12), (cx - 12, cy - 4)], fill=(255, 255, 255, 255), width=6)
        d.line([(cx - 12, cy + 12), (cx + 4, cy + 12)], fill=(255, 255, 255, 255), width=6)
        d.text((15 + 115, cy - 30), label, font=fl, fill=txt)
    else:  # deleted
        cx, r = 15 + 58, 24
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=tcol, width=5)
        d.line([(cx - 17, cy + 17), (cx + 17, cy - 17)], fill=tcol, width=5)
        d.text((15 + 100, cy - 30), label, font=fl, fill=tcol)
    tx = 15 + bw - 24 - f_time.getlength(stamp)
    d.text((tx, 15 + bh - 40), stamp, font=f_time, fill=tcol)
    return img


def typing_bubble(phase, th=None):
    th = th or THEMES["paper"]
    img = Image.new("RGBA", (190, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([15, 15, 175, 105], radius=38, fill=th["them"] + (255,))
    for k in range(3):
        a = 0.5 + 0.5 * math.sin(phase * 2 * math.pi - k * 0.9)
        c = int(th["dots"] + 80 * (1 - a)) if th["dots"] < 175 else int(th["dots"] - 90 * (1 - a))
        d.ellipse([55 + k * 34 - 10, 60 - 10 - 7 * a, 55 + k * 34 + 10, 60 + 10 - 7 * a], fill=(c, c, c, 255))
    return img


def ios_header(c, th):
    """H71: шапка iMessage — синяя «назад» слева, аватар по центру, имя под ним, камера справа. Рисуется в 3×."""
    S = 3
    img = Image.new("RGBA", (W * S, 170 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W * S, 170 * S], fill=th["hdr"])
    d.line([(0, 168 * S), (W * S, 168 * S)], fill=th["hdr_line"] + (255,), width=2 * S)
    b = th["back"] + (255,)
    d.line([(64 * S, 62 * S), (40 * S, 86 * S), (64 * S, 110 * S)], fill=b, width=7 * S, joint="curve")
    cx, cy, r = W / 2 * S, 66 * S, 44 * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(c["color"]) + (255,))
    fa = qc.font(F_SANS_B, 44 * S)
    tw = fa.getlength(c["avatar"])
    asc, dsc = fa.getmetrics()
    d.text((cx - tw / 2, cy - (asc + dsc) / 2 + 2 * S), c["avatar"], font=fa, fill=(255, 255, 255, 255))
    fn = qc.font(F_SANS, 32 * S)
    nm = c["who"] + "  ›"
    d.text((cx - fn.getlength(nm) / 2, 120 * S), nm, font=fn, fill=th["name"] + (255,))
    x0, y0 = (W - 118) * S, 66 * S              # камера FaceTime
    d.rounded_rectangle([x0, y0 - 17 * S, x0 + 44 * S, y0 + 17 * S], radius=8 * S, outline=b, width=5 * S)
    d.polygon([(x0 + 47 * S, y0 - 4 * S), (x0 + 66 * S, y0 - 15 * S), (x0 + 66 * S, y0 + 15 * S),
               (x0 + 47 * S, y0 + 4 * S)], fill=b)
    return img.resize((W, 170), Image.LANCZOS)


def chat_header(c, status, online="в сети", th=None):
    th = th or THEMES["paper"]
    if th.get("ios"):
        return ios_header(c, th)
    img = Image.new("RGBA", (W, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 170], fill=th["hdr"])
    d.line([(0, 169), (W, 169)], fill=th["hdr_line"] + (255,), width=2)
    d.line([(70, 85), (92, 62)], fill=th["back"] + (255,), width=6)       # «назад»
    d.line([(70, 85), (92, 108)], fill=th["back"] + (255,), width=6)
    cx, cy, r = 175, 85, 52
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(c["color"]) + (255,))
    fa = qc.font(F_SANS_B, 52)
    tw = fa.getlength(c["avatar"])
    asc, dsc = fa.getmetrics()
    d.text((cx - tw / 2, cy - (asc + dsc) / 2 + 2), c["avatar"], font=fa, fill=(255, 255, 255, 255))
    d.text((250, 34), c["who"], font=qc.font(F_SANS_B, 50), fill=th["name"] + (255,))
    d.text((252, 98), status, font=qc.font(F_SANS, 34),
           fill=(th["typing_col"] if status != online else th["status"]) + (255,))
    if th.get("icons"):
        img.alpha_composite(hdr_icons(th["name"]), (W - 330, 50))
    return img


def hdr_icons(col):
    """Видео, звонок, три точки — как в шапке мессенджера (H70). Рисуется в 4× и уменьшается — без лесенки."""
    S = 4
    im = Image.new("RGBA", (300 * S, 70 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = col + (255,)
    # камера
    d.rounded_rectangle([10 * S, 17 * S, 48 * S, 53 * S], radius=7 * S, outline=c, width=5 * S)
    d.polygon([(50 * S, 31 * S), (66 * S, 21 * S), (66 * S, 49 * S), (50 * S, 39 * S)], outline=c, width=5 * S)
    # трубка: дуга (изгиб внизу слева) + наушник и микрофон — утолщения поперёк дуги
    cx, cy, r = 160 * S, 18 * S, 38 * S
    d.arc([cx - r, cy - r, cx + r, cy + r], 92, 178, fill=c, width=10 * S)
    for a in (92, 178):
        x = cx + r * math.cos(math.radians(a)); y = cy + r * math.sin(math.radians(a))
        dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
        L, T = 9 * S, 11 * S          # вдоль радиуса — длиннее, поперёк — как толщина дуги
        px, py = -dy, dx
        d.polygon([(x - dx * L - px * T, y - dy * L - py * T), (x + dx * L - px * T, y + dy * L - py * T),
                   (x + dx * L + px * T, y + dy * L + py * T), (x - dx * L + px * T, y - dy * L + py * T)], fill=c)
    # три точки
    for k in range(3):
        y = (16 + k * 19) * S
        d.ellipse([268 * S, y - 4 * S, 276 * S, y + 4 * S], fill=c)
    return im.resize((300, 70), Image.LANCZOS)


def day_pill(label, f_time, th):
    """Плашка даты по центру ленты («Ertasi kuni», «Keyingi hafta»…), как в мессенджерах."""
    tw = int(f_time.getlength(label))
    w, h = tw + 56, 58
    im = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([15, 15, 15 + w, 15 + h], radius=29, fill=th["them"] + (215,))
    d.text((15 + 28, 15 + 11), label, font=f_time, fill=th["time"] + (255,))
    return im


QMARK = re.compile(r"[?？؟]")


# 31.12.2026 (разбор комментариев: KG «Кутмандуу таң!» в 18:16, TR «дед звонит в 6 утра» — на экране 21:41,
# Oila «18:00 da kim ham uxlirdi»): чат по умолчанию начинается в 18–21 ч; если в тексте утреннее приветствие или
# «проснулся» (01.01: и просто «утро» — зритель LL «Утро в 19?») — начинаем утром (6–8 ч), если «спокойной ночи», «не спишь?» — в 23 ч. Явное время в банке (at=) главнее.
TOD_MORNING = re.compile(
    r"доброе утро|доброго утра|с добрым утром|\bутро\b|проснул|xayrli tong|хайрли тонг|turdingmi|турдингми|uygʻon|uyg'on|"
    r"кутмандуу таң|кутман таң|қайырлы таң|субҳ ба хайр|субҳатон|günaydın|gunaydin|sabah [5-8]|sabahın|"
    r"good morning|woke up|suprabhat|subah [5-8]", re.I)
TOD_NIGHT = re.compile(
    r"спокойной ночи|доброй ночи|не спишь|xayrli tun|хайрли тун|uxlamayapsan|ухламаяпсан|жакшы түн|уктабай|"
    r"шаб ба хайр|хоб намекунӣ|iyi geceler|uyumuyor musun|good night|still awake|why are you up|so jao|jag rahe", re.I)
TOD_SIX = re.compile(r"(^|\D)6(\D|$)")


def tod_text(c):
    return " ".join([c.get("title") or ""] + [TOK.sub("", m[1]) for m in c["msgs"]])


def time_of_day(c):
    t = tod_text(c)
    if TOD_MORNING.search(t):
        return "morning"
    if TOD_NIGHT.search(t):
        return "night"
    return None


def chat_clock(msgs, jumps, seed):
    """21.12.2026 (зритель Oila chati: «каждое сообщение — 1 daqiqa»; Михаил: «чтобы по смыслу: раз вопрос —
    задумались, через 2–5 минут ответили, или в 1 минуту, потом в следующую»). Раньше время шло ровно +1 минута
    на каждые 2 сообщения. Теперь — минуты от начала чата для каждого сообщения, как в живом чате:
    подряд от того же человека — та же минута; короткая реакция — та же или следующая; обычный ответ — 0–2 мин;
    1–2 паузы «задумался» по 2–5 мин — на ответ после вопроса (ближе к развязке) или после длинного сообщения.
    Где в банке задан скачок по сюжету (jumps), своя пауза не добавляется. Случайность — от seed ролика."""
    rnd = random.Random(f"{seed}-clock")
    n = len(msgs)
    who = lambda m: (m[0], m[2] if len(m) > 2 and m[0] == "them" else None)
    plain = [TOK.sub("", m[1]).strip() for m in msgs]
    turn = [k for k in range(1, n) if who(msgs[k]) != who(msgs[k - 1])
            and jumps.get(k, jumps.get(str(k))) is None]
    asked = [k for k in turn if QMARK.search(plain[k - 1]) and len(plain[k]) >= 4]
    pool = asked or [k for k in turn if len(plain[k - 1]) >= 45]
    think = set()
    if pool and (asked or rnd.random() < 0.5):
        want = 1 if n <= 8 else 2
        cand = list(pool)
        while cand and len(think) < want:
            k = rnd.choices(cand, weights=[c + 1 for c in cand])[0]     # ближе к развязке — чаще
            think.add(k)
            cand.remove(k)
    mins, cur = [0] * n, 0
    for k in range(1, n):
        if jumps.get(k, jumps.get(str(k))) is not None:
            gap = 0
        elif k in think:
            gap = rnd.randint(2, 5)
        elif who(msgs[k]) == who(msgs[k - 1]):
            gap = 0 if rnd.random() < 0.85 else 1
        elif len(plain[k]) < 6:
            gap = 0 if rnd.random() < 0.6 else 1
        else:
            gap = rnd.choices([0, 1, 2], weights=[35, 50, 15])[0]
        cur += gap
        mins[k] = cur
    return mins


def render_chat(v, out_path, log=print):
    c = v.get("chat_data") or CHATS[v["chat"]]          # chat_data — переписка не из fun_bank (Kim yutadi?, 05.12.2026)
    fnt = qc.font(F_SANS, int(v.get("font_size", 58)))
    f_time = qc.font(F_SANS, 30)
    rnd = random.Random(v["seed"])
    # H67 (15.12.2026, Ghar Ki Chat и Отбасы чаты, Михаил: «чтобы чат начинался быстрее»): fast — первое сообщение
    # видно с первого кадра, без пустого чата и «печатает…»; hook — крупная строка-крючок над чатом.
    # Оба по умолчанию выключены — Oila chati и Living Lines рисуются как раньше.
    fast = bool(v.get("fast"))
    th = theme(v)
    hh, mm = rnd.choice([18, 19, 20, 21]), rnd.randrange(0, 50)
    tod = time_of_day(c)                 # 31.12.2026: утро/ночь по тексту — зрители: «доброе утро» в 18:16, «в 6 утра» в 21:41
    if tod == "morning":
        hh, mm = (6 if TOD_SIX.search(tod_text(c)) else rnd.choice([7, 8])), rnd.randrange(0, 40)
    elif tod == "night":
        hh, mm = 23, rnd.randrange(10, 45)
    if c.get("at"):                      # H57: время в чате важно для шутки (родительский чат в 23:15)
        hh, mm = c["at"]
    bubs, y = [], 0
    names = c.get("names", {})          # групповой чат: {"Dadam": (r, g, b), ...}
    jumps, extra = c.get("jumps") or {}, 0   # 11.12.2026: время по сюжету — {№ сообщения: минуты или (минуты, «плашка дня»)}
    # 21.12.2026: живое время (chat_clock); откат на старое «+1 минута на 2 сообщения» — "old_clock" в задании ролика
    clock = ([k // 2 for k in range(len(c["msgs"]))] if v.get("old_clock")
             else chat_clock(c["msgs"], jumps, v["seed"]))
    for k, m in enumerate(c["msgs"]):
        side, text = m[0], m[1]
        who = m[2] if len(m) > 2 and side == "them" else None
        jp = jumps.get(k, jumps.get(str(k)))
        if jp:
            mins, label = (jp, None) if isinstance(jp, (int, float)) else (jp[0], jp[1])
            extra += int(mins)
            if label and int(mins) >= 1440:   # 31.12.2026 (зритель Oila: «ertasiga ham huddi o'sha vaqtda yozarkan»):
                cur = (hh * 60 + mm + clock[k] + extra) % 1440           # «на следующий день» — другое время дня,
                extra += random.Random(f"{v.get('seed')}-day{k}").randint(9 * 60, 21 * 60) - cur   # а не та же минута
            if label:
                sep = day_pill(label, f_time, th)
                y += 26
                bubs.append(dict(img=sep, x=int((CHAT_X0 + CHAT_X1) / 2 - sep.size[0] / 2), y=y, side="sep",
                                 chars=0, who=None))
                y += sep.size[1] - 30
        tot = hh * 60 + mm + clock[k] + extra
        stamp = f"{(tot // 60) % 24}:{tot % 60:02d}"
        sp = SPECIAL.match(text.strip())
        if sp:
            im = special_bubble(sp.group(1), sp.group(2), side, f_time, stamp, th, v.get("labels"),
                                who, names.get(who, (60, 120, 170)))
        else:
            im = bubble(text, side, fnt, f_time, stamp, who, names.get(who, (60, 120, 170)), th)
        x = CHAT_X1 - im.size[0] + 15 if side == "me" else CHAT_X0 - 15
        prev = c["msgs"][k - 1] if k else None
        same = k > 0 and prev[0] == side and (len(prev) > 2 and prev[2]) == (len(m) > 2 and m[2])
        y += 8 if same else 26
        bubs.append(dict(img=im, x=x, y=y, side=side, chars=(22 if sp.group(1) == "photo" else 12) if sp else len(TOK.sub("", text)), who=who,
                         kind=sp.group(1) if sp else None))
        y += im.size[1] - 30
    # расписание
    t, events = (0.0 if fast else 0.6), []
    first = True
    for k, b in enumerate(bubs):
        if b["side"] == "sep":                  # плашка дня — сразу, без звука
            b["t"] = t + 0.2
            t += 0.55
            continue
        if fast and first:                      # H67: первое сообщение уже на экране в кадре 0
            first = False
            b["t"] = -1.0
            events.append((0.05, b["side"]))
            t = 0.0 + min(2.6, max(0.85, 0.5 + 0.05 * b["chars"]))
            continue
        first = False
        pace = float(v.get("pace", 1.0))
        if b["side"] == "them" and b.get("kind"):
            # 24.12.2026 (зритель Oila: «пишет „печатает…“, а потом пропущенный звонок»): перед звонком, голосовым,
            # фото, стикером и удалённым «печатает…» не показываем — короткая пауза
            t += 0.4 * pace
        elif b["side"] == "them":
            dur = min(1.3, max(0.55, 0.3 + 0.025 * b["chars"])) * pace
            b["typing"] = (t, t + (min(dur, 0.8) if fast else dur))
            t = b["typing"][1]
        else:
            t += 0.25
        b["t"] = t
        events.append((t, b["side"]))
        t += min(2.6, max(0.85, 0.5 + 0.05 * b["chars"])) * pace
    t_end = t + 0.6
    total = float(min(34.0, t_end + 2.6))
    log(f"  переписка {v['chat']}: {len(bubs)} сообщений, ролик {total:.1f} с")
    AREA_BOT = int(v.get("area_bot", globals()["AREA_BOT"]))     # H71: низ окна чата (ниже — своё видео)
    base = chat_bg(th, v["seed"])           # фон по теме («paper» — как было: бумага поверх BG)
    bgv = v.get("bg_video")                 # H71: под чатом — своё «залипательное» видео на весь кадр
    if bgv:
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gr = np.zeros((H, W, 4), np.uint8)
        hg = int(v.get("hook_shade", 330))  # затемнение сверху — под крючок
        gr[:hg, :, 3] = 255                 # сплошное чёрное до шапки чата, ниже — короткий переход
        gr[hg:hg + 40, :, 3] = np.linspace(255, 0, 40)[:, None].astype(np.uint8)
        base.alpha_composite(Image.fromarray(gr, "RGBA"))
        bg_p = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-ss", f"{float(v.get('bg_ss', 0)):.2f}",
                                 "-i", str(bgv), "-vf", f"scale={W}:{H},fps={FPS}", "-f", "rawvideo",
                                 "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    top = AREA_TOP
    frame = bool(th.get("frame"))
    if frame:                               # H70: чёрная рамка, крючок по центру верхней части, окно чата ниже
        panel_bg = chat_bg(dict(th, bg=th["panel"], pattern="doodles" if th.get("panel_pat") else None,
                                pat_col=th.get("panel_pat")), v["seed"])
        mark(base, int(v.get("mark_y", 120)), v.get("mark"), th["mark"] + (255,))
        if v.get("hook"):
            hs = int(v.get("hook_size", 84))
            f_hook = qc.font(F_SANS_B, hs)
            lines = wrap_runs(v["hook"], f_hook, 980)
            if len(lines) > 2:
                f_hook = qc.font(F_SANS_B, 70 if hs == 84 else int(hs * 0.83))
                lines = wrap_runs(v["hook"], f_hook, 980)[:3]
            lh = int(f_hook.size * 1.2)
            hy = int(v.get("hook_y", 335) - len(lines) * lh / 2)
            for toks, w_ in lines:
                draw_runs(base, (int((W - w_) / 2), hy), toks, f_hook, tuple(th["hook"]) + (255,))
                hy += lh
        top = int(v.get("frame_top", 520 + 205))
    elif v.get("hook"):                     # H67: крючок крупно над шапкой, чат сдвигается ниже
        mark(base, 34, v.get("mark"), th["mark"] + (255,))
        f_hook = qc.font(F_SANS_B, 76)
        lines = wrap_runs(v["hook"], f_hook, 940)
        if len(lines) > 2:
            f_hook = qc.font(F_SANS_B, 62)
            lines = wrap_runs(v["hook"], f_hook, 940)[:3]
        lh = int(f_hook.size * 1.22)
        hy = 96
        for toks, w_ in lines:
            draw_runs(base, (int((W - w_) / 2), hy), toks, f_hook, tuple(th.get("hook", th["ask"])) + (255,))
            hy += lh
        top = max(AREA_TOP, hy + 24 + 205)
    elif not frame:
        mark(base, 92, v.get("mark"), th["mark"] + (255,))
    online = c.get("status") or v.get("online", "в сети")
    hdr_online = chat_header(c, online, online, th)
    hdr_typing = chat_header(c, v.get("typing", "печатает…"), online, th)
    hdr_who = {w: chat_header(c, f"{w} {v.get('typing', 'печатает…')}", online, th) for w in names}
    f_ask = qc.font(F_SANS_M, 40)
    ask = qc.text_sprite(v.get("ask", "Узнал себя? Напиши в комментариях"), f_ask, th["ask"] + (255,))
    writer = fv.Writer(out_path, fps=FPS)
    area_h = AREA_BOT - top
    for i in range(int(total * FPS)):
        tt = i / FPS
        if bgv:
            img = Image.frombytes("RGB", (W, H), bg_p.stdout.read(W * H * 3)).convert("RGBA")
            img.alpha_composite(base)
        else:
            img = base.copy()
        # что уже видно и сколько прокрутить
        vis = [b for b in bubs if tt >= b["t"]]
        typing = next((b for b in bubs if b.get("typing") and b["typing"][0] <= tt < b["typing"][1]), None)
        bottom = vis[-1]["y"] + vis[-1]["img"].size[1] - 30 if vis else 0
        if typing:
            bottom = max(bottom, typing["y"] + 80)
        want = max(0.0, bottom - area_h + 20)
        # плавная прокрутка: догоняет «want» за ~0,25 с
        if i == 0:
            scroll = want
        scroll += (want - scroll) * 0.35
        if frame:                           # H70: окно растёт вместе с перепиской (плавно), ниже — чёрное
            pb_want = min(AREA_BOT + 12, top + bottom - scroll + 34) if vis or typing else top + 40
            pb = pb_want if i == 0 else pb + (pb_want - pb) * 0.35
            img.alpha_composite(panel_bg.crop((0, top - 40, W, int(pb))), (0, top - 40))
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for b in vis:
            k = ease((tt - b["t"]) / 0.18)
            im = b["img"]
            if k < 1:
                s = 0.7 + 0.3 * k
                im = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.BILINEAR)
                im.putalpha(im.getchannel("A").point(lambda p, k=k: int(p * min(1, k * 1.5))))
            ox = b["x"] + (b["img"].size[0] - im.size[0]) * (1 if b["side"] == "me" else 0)
            oy = top + b["y"] - scroll + (b["img"].size[1] - im.size[1])
            if oy + im.size[1] < top - 40:
                continue
            layer.alpha_composite(im, (int(ox), int(oy)))
        if typing:
            tb = typing_bubble((tt - typing["typing"][0]) * 1.6, th)
            layer.alpha_composite(tb, (CHAT_X0 - 15, int(top + typing["y"] - scroll)))
        # сообщения уходят под шапку
        mask = Image.new("L", (W, H), 255)
        ImageDraw.Draw(mask).rectangle([0, 0, W, top - 30], fill=0)
        if frame:
            ImageDraw.Draw(mask).rectangle([0, int(pb), W, H], fill=0)
        img.paste(layer, (0, 0), Image.composite(layer.getchannel("A"), Image.new("L", (W, H), 0), mask))
        hdr = hdr_online
        if typing:
            hdr = hdr_who.get(typing.get("who"), hdr_typing)
        img.alpha_composite(hdr, (0, top - 205))
        k = ease((tt - t_end) / 0.4)
        if k > 0:
            a = ask.copy()
            a.putalpha(a.getchannel("A").point(lambda p, k=k: int(p * k)))
            ay = int(min(AREA_BOT + 28, pb + 40)) if frame else AREA_BOT + 28
            if bgv:                         # H71: на видео — вопрос на тёмной плашке
                pill = Image.new("RGBA", (a.size[0] + 60, a.size[1] + 30), (0, 0, 0, 0))
                ImageDraw.Draw(pill).rounded_rectangle([0, 0, pill.size[0] - 1, pill.size[1] - 1],
                                                       radius=pill.size[1] // 2, fill=(0, 0, 0, int(190 * k)))
                img.alpha_composite(pill, (int((W - pill.size[0]) / 2), ay - 15))
            img.alpha_composite(a, (int((W - a.size[0]) / 2), ay))
        writer.add(img.convert("RGB"))
    if bgv:
        bg_p.kill()
    music = orchestra_mod.make_music(v["music"], total, v["seed"] + 100, [0.3])
    writer.close(mixdown(music, events, total), peak=0.7)
    return total


def render(v, out_path, log=print):
    return render_chat(v, out_path, log) if v.get("kind") == "chat" else render_joke(v, out_path, log)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    if sys.argv[1] == "--sample":
        kind, key, out = sys.argv[2], sys.argv[3], sys.argv[4]
        mus = sys.argv[5] if len(sys.argv) > 5 else "cozy_clarinet"
        v = dict(kind=kind, music=mus, seed=7, scenes=[sys.argv[6] if len(sys.argv) > 6 else "dunes"])
        v["joke" if kind == "joke" else "chat"] = key
        print(render(v, out))
        sys.exit(0)
    day = int(sys.argv[1])
    slot = int(sys.argv[2]) if len(sys.argv) > 2 else None
    for v in json.loads((HERE / "schedule_30d.json").read_text(encoding="utf-8")):
        if v["day"] != day or v.get("kind") not in ("joke", "chat") or (slot and v["slot"] != slot):
            continue
        print(f"== {v['name']} {v['date']} {v['time']} | {v['kind']} | {v.get('joke') or v.get('chat')}", flush=True)
        render(v, str(OUT / f"{v['name']}.mp4"))
        (OUT / f"{v['name']}.txt").write_text(v["title"] + "\n\n" + v["description"] + "\n", encoding="utf-8")
