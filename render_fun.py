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


def mark(img, y=150, text=None):
    spr = qc.text_sprite(text or "ЖИВЫЕ СТРОКИ  ·  LIVING LINES", qc.font(qc.F_MARK, 28, 600), (128, 110, 96, 255), spacing=5)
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
            out += [w for w in re.split(r"(\s+)", part) if w]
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


def bubble(text, side, fnt, f_time, stamp, name=None, name_col=(60, 120, 170)):
    """name — подпись отправителя в групповом чате (Oila chati, 06.12.2026)."""
    lines = wrap_runs(text, fnt, BUB_MAX - 56)
    lh = int(fnt.size * 1.28)
    tw = max(w for _, w in lines)
    f_name = qc.font(F_SANS_B, 38) if name else None
    name_h = 48 if name else 0
    if name:
        tw = max(tw, f_name.getlength(name))
    time_w = f_time.getlength(stamp) + (34 if side == "me" else 0)
    last_w = lines[-1][1]
    extra_line = last_w + time_w + 18 > BUB_MAX - 56
    bw = int(max(tw, (last_w + time_w + 18) if not extra_line else tw, time_w) + 56)
    bh = int(lh * len(lines) + 34 + (30 if extra_line else 0)) + name_h
    img = Image.new("RGBA", (bw + 30, bh + 30), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 19, 15 + bw, 19 + bh], radius=34, fill=(0, 0, 0, 38))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img)
    col = ME_COL if side == "me" else THEM_COL
    d.rounded_rectangle([15, 15, 15 + bw, 15 + bh], radius=34, fill=col + (255,))
    # хвостик
    if side == "me":
        d.polygon([(15 + bw - 30, 15 + bh - 26), (15 + bw + 12, 15 + bh + 2), (15 + bw - 4, 15 + bh - 6)], fill=col + (255,))
    else:
        d.polygon([(45, 15 + bh - 26), (15 - 12, 15 + bh + 2), (19, 15 + bh - 6)], fill=col + (255,))
    if name:
        d.text((15 + 28, 15 + 12), name, font=f_name, fill=tuple(name_col) + (255,))
    for i, (toks, _) in enumerate(lines):
        draw_runs(img, (15 + 28, 15 + 14 + name_h + i * lh), toks, fnt, (30, 30, 30, 255))
    tx = 15 + bw - 24 - time_w
    ty = 15 + bh - 40
    d.text((tx, ty), stamp, font=f_time, fill=(140, 140, 140, 255))
    if side == "me":   # две галочки «прочитано»
        cx = tx + f_time.getlength(stamp) + 8
        for k in (0, 10):
            d.line([(cx + k, ty + 18), (cx + k + 6, ty + 25), (cx + k + 17, ty + 10)], fill=(80, 150, 210, 255), width=3)
    return img


def typing_bubble(phase):
    img = Image.new("RGBA", (190, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([15, 15, 175, 105], radius=38, fill=THEM_COL + (255,))
    for k in range(3):
        a = 0.5 + 0.5 * math.sin(phase * 2 * math.pi - k * 0.9)
        c = int(150 + 80 * (1 - a))
        d.ellipse([55 + k * 34 - 10, 60 - 10 - 7 * a, 55 + k * 34 + 10, 60 + 10 - 7 * a], fill=(c, c, c, 255))
    return img


def chat_header(c, status, online="в сети"):
    img = Image.new("RGBA", (W, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 170], fill=(250, 246, 238, 245))
    d.line([(0, 169), (W, 169)], fill=(205, 195, 180, 255), width=2)
    d.line([(70, 85), (92, 62)], fill=ACCENT + (255,), width=6)       # «назад»
    d.line([(70, 85), (92, 108)], fill=ACCENT + (255,), width=6)
    cx, cy, r = 175, 85, 52
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=tuple(c["color"]) + (255,))
    fa = qc.font(F_SANS_B, 52)
    tw = fa.getlength(c["avatar"])
    asc, dsc = fa.getmetrics()
    d.text((cx - tw / 2, cy - (asc + dsc) / 2 + 2), c["avatar"], font=fa, fill=(255, 255, 255, 255))
    d.text((250, 34), c["who"], font=qc.font(F_SANS_B, 50), fill=(35, 35, 35, 255))
    d.text((252, 98), status, font=qc.font(F_SANS, 34),
           fill=(80, 150, 90, 255) if status != online else (130, 130, 130, 255))
    return img


def render_chat(v, out_path, log=print):
    c = v.get("chat_data") or CHATS[v["chat"]]          # chat_data — переписка не из fun_bank (Kim yutadi?, 05.12.2026)
    fnt = qc.font(F_SANS, 58)
    f_time = qc.font(F_SANS, 30)
    rnd = random.Random(v["seed"])
    hh, mm = rnd.choice([18, 19, 20, 21]), rnd.randrange(0, 50)
    if c.get("at"):                      # H57: время в чате важно для шутки (родительский чат в 23:15)
        hh, mm = c["at"]
    bubs, y = [], 0
    names = c.get("names", {})          # групповой чат: {"Dadam": (r, g, b), ...}
    for k, m in enumerate(c["msgs"]):
        side, text = m[0], m[1]
        who = m[2] if len(m) > 2 and side == "them" else None
        stamp = f"{hh}:{(mm + k // 2) % 60:02d}"
        im = bubble(text, side, fnt, f_time, stamp, who, names.get(who, (60, 120, 170)))
        x = CHAT_X1 - im.size[0] + 15 if side == "me" else CHAT_X0 - 15
        prev = c["msgs"][k - 1] if k else None
        same = k > 0 and prev[0] == side and (len(prev) > 2 and prev[2]) == (len(m) > 2 and m[2])
        y += 8 if same else 26
        bubs.append(dict(img=im, x=x, y=y, side=side, chars=len(TOK.sub("", text)), who=who))
        y += im.size[1] - 30
    # расписание
    t, events = 0.6, []
    for k, b in enumerate(bubs):
        if b["side"] == "them":
            b["typing"] = (t, t + min(1.3, max(0.55, 0.3 + 0.025 * b["chars"])))
            t = b["typing"][1]
        else:
            t += 0.25
        b["t"] = t
        events.append((t, b["side"]))
        t += min(2.6, max(0.85, 0.5 + 0.05 * b["chars"]))
    t_end = t + 0.6
    total = float(min(34.0, t_end + 2.6))
    log(f"  переписка {v['chat']}: {len(bubs)} сообщений, ролик {total:.1f} с")
    base = Image.new("RGBA", (W, H), BG + (255,))
    # лёгкая «бумага» канала по фону
    pap = paper(None, v["seed"])
    base = Image.blend(base, pap, 0.35)
    mark(base, 92, v.get("mark"))
    online = c.get("status") or v.get("online", "в сети")
    hdr_online = chat_header(c, online, online)
    hdr_typing = chat_header(c, v.get("typing", "печатает…"), online)
    hdr_who = {w: chat_header(c, f"{w} {v.get('typing', 'печатает…')}", online) for w in names}
    f_ask = qc.font(F_SANS_M, 40)
    ask = qc.text_sprite(v.get("ask", "Узнал себя? Напиши в комментариях"), f_ask, (110, 84, 62, 255))
    writer = fv.Writer(out_path, fps=FPS)
    area_h = AREA_BOT - AREA_TOP
    for i in range(int(total * FPS)):
        tt = i / FPS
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
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for b in vis:
            k = ease((tt - b["t"]) / 0.18)
            im = b["img"]
            if k < 1:
                s = 0.7 + 0.3 * k
                im = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.BILINEAR)
                im.putalpha(im.getchannel("A").point(lambda p, k=k: int(p * min(1, k * 1.5))))
            ox = b["x"] + (b["img"].size[0] - im.size[0]) * (1 if b["side"] == "me" else 0)
            oy = AREA_TOP + b["y"] - scroll + (b["img"].size[1] - im.size[1])
            if oy + im.size[1] < AREA_TOP - 40:
                continue
            layer.alpha_composite(im, (int(ox), int(oy)))
        if typing:
            tb = typing_bubble((tt - typing["typing"][0]) * 1.6)
            layer.alpha_composite(tb, (CHAT_X0 - 15, int(AREA_TOP + typing["y"] - scroll)))
        # сообщения уходят под шапку
        mask = Image.new("L", (W, H), 255)
        ImageDraw.Draw(mask).rectangle([0, 0, W, AREA_TOP - 30], fill=0)
        img.paste(layer, (0, 0), Image.composite(layer.getchannel("A"), Image.new("L", (W, H), 0), mask))
        hdr = hdr_online
        if typing:
            hdr = hdr_who.get(typing.get("who"), hdr_typing)
        img.alpha_composite(hdr, (0, AREA_TOP - 205))
        k = ease((tt - t_end) / 0.4)
        if k > 0:
            a = ask.copy()
            a.putalpha(a.getchannel("A").point(lambda p, k=k: int(p * k)))
            img.alpha_composite(a, (int((W - a.size[0]) / 2), AREA_BOT + 28))
        writer.add(img.convert("RGB"))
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
