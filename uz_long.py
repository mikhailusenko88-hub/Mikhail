# -*- coding: utf-8 -*-
"""Oila chati — длинная серия-переписка 16:9 (сериал «Katta oila: Toʻy», uz_serial.py).

Как Shorts-переписка (render_fun ветки quotes), но:
  • темп чтения медленнее, без потолка 34 с; растягиваем до ≥ 8:10 (реклама в середине — от 8 мин);
  • в конце карточка «Davomi bor… 2-qism»;
  • готовый вертикальный ролик ставится в центр кадра 1920×1080, слева название серии, справа — кто есть кто.
Запуск локально:  python3 uz_long.py toy_1 /tmp/quotes out.mp4 [--cut 25]  (--cut — первые N сообщений для пробы)
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import uz_chat_bank as bank
import uz_chats
import uz_serial as S

MIN_LEN = 490.0          # секунд до финальной карточки (+ ~8 с карточка) → ролик ≥ 8:10
FPS = 25
ROLES = [("Oyim", "kuyovning onasi"), ("Dadam", "kuyovning otasi"), ("Buvim", "buvisi"),
         ("Ammam", "dadasining opasi"), ("Xolam", "oyisining opasi"), ("Tog'am", "oyisining ukasi"),
         ("Amakim", "dadasining ukasi"), ("Kelinoyim", "akasining xotini"), ("Jasur", "kuyov — men")]
EXTRA_NAMES = {"Ammam": (200, 110, 50), "Tog'am": (40, 130, 160)}
CHAPTERS = [(0, "Muhim xabar"), ("<Oyim> Unda shanba", "Sovchilikka kim boradi?"),
            ("<Xolam> Nima olib", "Nima olib boramiz?"), ("<Ammam> Men gapimni", "Ammamning nutqi"),
            ("<Ammam> Aytgancha", "Dilorom opa kim?"), ("<Amakim> Hammaga", "Amakim yozdi")]


def episode_chat(ep, cut=None):
    e = S.EPISODES[ep]
    lines = [l.strip() for l in e["msgs"].strip().splitlines() if l.strip()]
    if cut:
        lines = lines[:cut]
    out = []
    for line in lines:
        if line.startswith("> "):
            out.append(("me", bank.uz(line[2:])))
        else:
            m = re.match(r"<([^>]+)> (.+)", line)
            assert m, line
            out.append(("them", bank.uz(m.group(2)), bank.uz(m.group(1))))
    pal = dict(bank.NAMES, **{bank.uz(k): v for k, v in EXTRA_NAMES.items()})
    names = {m[2]: pal.get(m[2], (60, 120, 170)) for m in out if len(m) > 2}
    return lines, dict(who=bank.uz(S.GROUP), avatar="O", color=bank.COL["guruh"], msgs=out, names=names,
                       title=bank.uz(e["title"]), status=bank.uz(f"{len(S.MEMBERS) + 1} a'zo"), ru=[])


def render_vertical(ep, out_path, quotes_dir, cut=None, log=print, fmt="v"):
    """Копия render_fun.render_chat с медленным темпом и финальной карточкой; вернёт (длина, времена сообщений)."""
    q = str(Path(quotes_dir).resolve())
    if q not in sys.path:
        sys.path.insert(0, q)
    cwd = os.getcwd()
    os.chdir(q)
    try:
        import fastvid as fv
        import orchestra as orchestra_mod
        import quotecard as qc
        import render_fun as rf
        from PIL import Image, ImageDraw
        import random
        lines, c = episode_chat(ep, cut)
        v = dict(theme="paper", seed=7001, music="cozy_clarinet", **uz_chats.UI)
        fnt = qc.font(rf.F_SANS, 58)
        f_time = qc.font(rf.F_SANS, 30)
        th = rf.theme(v)
        hh, mm = 20, 5
        names = c["names"]
        bubs, y = [], 0
        for k, m in enumerate(c["msgs"]):
            side, text = m[0], m[1]
            who = m[2] if len(m) > 2 else None
            stamp = f"{hh + (mm + k // 3) // 60}:{(mm + k // 3) % 60:02d}"
            sp = rf.SPECIAL.match(text.strip())
            if sp:
                im = rf.special_bubble(sp.group(1), sp.group(2), side, f_time, stamp, th, v.get("labels"),
                                       who, names.get(who, (60, 120, 170)))
            else:
                im = rf.bubble(text, side, fnt, f_time, stamp, who, names.get(who, (60, 120, 170)), th)
            x = rf.CHAT_X1 - im.size[0] + 15 if side == "me" else rf.CHAT_X0 - 15
            prev = c["msgs"][k - 1] if k else None
            same = k > 0 and prev[0] == side and (len(prev) > 2 and prev[2]) == (len(m) > 2 and m[2])
            y += 8 if same else 26
            bubs.append(dict(img=im, x=x, y=y, side=side, who=who,
                             chars=12 if sp else len(rf.TOK.sub("", text))))
            y += im.size[1] - 30
        # темп для длинного ролика: печатает дольше, пауза на чтение длиннее
        INTRO = 5.0 if fmt == "v" else 0.0     # вертикальная серия: в начале карточка «кто есть кто»
        t = 1.2 + INTRO
        for b in bubs:
            if b["side"] == "them":
                b["typing"] = (t, t + min(2.4, max(1.0, 0.6 + 0.05 * b["chars"])))
                t = b["typing"][1]
            else:
                t += 0.5
            b["t"] = t
            t += min(6.5, max(2.2, 1.3 + 0.075 * b["chars"]))
        t_end = t + 0.8
        if not cut and t_end < MIN_LEN:
            f = MIN_LEN / t_end
            for b in bubs:
                b["t"] *= f
                if b.get("typing"):
                    b["typing"] = (b["typing"][0] * f, b["typing"][1] * f)
            t_end = MIN_LEN
        events = [(b["t"], b["side"]) for b in bubs]
        total = t_end + 8.0
        log(f"серия {ep}: {len(bubs)} сообщений, ролик {total:.0f} с ({total / 60:.1f} мин)")
        # fmt «v» (с 2-й серии, Михаил 10.12: «под вертикальное видео») — 1080×1920 на весь экран телефона;
        # fmt «sq» — квадрат 1080×1080 в центр горизонтального кадра 1920×1080
        FH = 1920 if fmt == "v" else 1080
        base = rf.chat_bg(th, v["seed"]).crop((0, 0, qc.W, FH))
        part = re.search(r"(\d+)-qism\s*—\s*([^😂]+)", S.EPISODES[ep]["title"])
        mark_txt = bank.uz(f"KATTA OILA: TOʻY  ·  {part.group(1)}-QISM") if part else v.get("mark")
        rf.mark(base, 92 if fmt == "v" else 28, mark_txt, th["mark"] + (255,))
        online = c["status"]
        hdr_online = rf.chat_header(c, online, online, th)
        hdr_who = {w: rf.chat_header(c, f"{w} {v.get('typing')}", online, th) for w in names}
        cream, gold = (246, 236, 214, 255), (232, 190, 110, 255)
        dy = 400 if fmt == "v" else 0
        end_spr = [(qc.text_sprite(bank.uz("Davomi bor…"), qc.font(rf.F_SANS_B, 80), gold), 300 + dy),
                   (qc.text_sprite(bank.uz(S.EPISODES[ep].get("next", "")), qc.font(rf.F_SANS_B, 66), cream), 410 + dy),
                   (qc.text_sprite(bank.uz("Obuna boʻling"), qc.font(rf.F_SANS_M, 54), gold), 590 + dy),
                   (qc.text_sprite(bank.uz("keyingi qismni oʻtkazib yubormang"), qc.font(rf.F_SANS, 42), cream), 665 + dy)]
        intro = []
        if INTRO:
            pal = dict(bank.NAMES, **{bank.uz(k): x for k, x in EXTRA_NAMES.items()})
            intro = [(qc.text_sprite("KATTA OILA", qc.font(rf.F_SANS_B, 96), cream), 300),
                     (qc.text_sprite(bank.uz("Toʻy"), qc.font(rf.F_SANS_B, 96), gold), 410)]
            if part:
                intro.append((qc.text_sprite(bank.uz(f"{part.group(1)}-qism: {part.group(2).strip()}"),
                                             qc.font(rf.F_SANS_M, 60), cream), 540))
            intro.append((qc.text_sprite(bank.uz("Guruhda kim kim:"), qc.font(rf.F_SANS_M, 50), gold), 720))
            yy = 800
            for n, role in ROLES:
                col = pal.get(bank.uz(n), (90, 170, 120))
                intro.append((qc.text_sprite(bank.uz(f"{n} — {role}"), qc.font(rf.F_SANS, 44), col + (255,)), yy))
                yy += 78
        W, H = qc.W, FH
        AREA_TOP, AREA_BOT = (rf.AREA_TOP, 1840) if fmt == "v" else (300, 1060)
        writer = fv.Writer(out_path, w=W, h=H, fps=FPS)
        area_h = AREA_BOT - AREA_TOP
        scroll = 0.0
        for i in range(int(total * FPS)):
            tt = i / FPS
            img = base.copy()
            vis = [b for b in bubs if tt >= b["t"]]
            typing = next((b for b in bubs if b.get("typing") and b["typing"][0] <= tt < b["typing"][1]), None)
            bottom = vis[-1]["y"] + vis[-1]["img"].size[1] - 30 if vis else 0
            if typing:
                bottom = max(bottom, typing["y"] + 80)
            want = max(0.0, bottom - area_h + 20)
            if i == 0:
                scroll = want
            scroll += (want - scroll) * 0.3
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            for b in vis:
                oy0 = AREA_TOP + b["y"] - scroll
                if oy0 + b["img"].size[1] < AREA_TOP - 40 or oy0 > H:
                    continue
                k = rf.ease((tt - b["t"]) / 0.18)
                im = b["img"]
                if k < 1:
                    s = 0.7 + 0.3 * k
                    im = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.BILINEAR)
                    im.putalpha(im.getchannel("A").point(lambda p, k=k: int(p * min(1, k * 1.5))))
                ox = b["x"] + (b["img"].size[0] - im.size[0]) * (1 if b["side"] == "me" else 0)
                oy = oy0 + (b["img"].size[1] - im.size[1])
                layer.alpha_composite(im, (int(ox), int(oy)))
            if typing:
                tb = rf.typing_bubble((tt - typing["typing"][0]) * 1.6, th)
                layer.alpha_composite(tb, (rf.CHAT_X0 - 15, int(AREA_TOP + typing["y"] - scroll)))
            mask = Image.new("L", (W, H), 255)
            ImageDraw.Draw(mask).rectangle([0, 0, W, AREA_TOP - 30], fill=0)
            img.paste(layer, (0, 0), Image.composite(layer.getchannel("A"), Image.new("L", (W, H), 0), mask))
            hdr = hdr_who.get(typing.get("who"), hdr_online) if typing else hdr_online
            img.alpha_composite(hdr, (0, AREA_TOP - 205))
            if intro and tt < INTRO:
                ki = 1.0 - rf.ease((tt - (INTRO - 0.7)) / 0.7)
                img.alpha_composite(Image.new("RGBA", (W, H), (28, 52, 58, int(245 * ki))))
                for spr, yy in intro:
                    a = spr.copy()
                    a.putalpha(a.getchannel("A").point(lambda p, ki=ki: int(p * ki)))
                    img.alpha_composite(a, (int((W - a.size[0]) / 2), yy))
            k = rf.ease((tt - t_end) / 0.6)
            if k > 0:
                veil = Image.new("RGBA", (W, H), (28, 52, 58, int(240 * k)))
                img.alpha_composite(veil)
                for spr, yy in end_spr:
                    a = spr.copy()
                    a.putalpha(a.getchannel("A").point(lambda p, k=k: int(p * k)))
                    img.alpha_composite(a, (int((W - a.size[0]) / 2), yy))
            writer.add(img.convert("RGB"))
        music = orchestra_mod.make_music(v["music"], total, v["seed"] + 100, [0.3])
        writer.close(rf.mixdown(music, events, total), peak=0.7)
        return total, lines, [b["t"] for b in bubs]
    finally:
        os.chdir(cwd)


def side_panel(ep, png, quotes_dir):
    """Фон 1920×1080: в центре место под переписку 1080 px; слева (420 px) — название серии, справа — кто есть кто."""
    q = str(Path(quotes_dir).resolve())
    if q not in sys.path:
        sys.path.insert(0, q)
    import quotecard as qc
    import render_fun as rf
    from PIL import Image, ImageDraw
    W, H = 1920, 1080
    bg = Image.new("RGB", (W, H), (28, 52, 58))
    d = ImageDraw.Draw(bg)
    for yy in range(H):
        c = int(14 * yy / H)
        d.line([(0, yy), (W, yy)], fill=(28 + c, 52 + c // 2, 58 + c))
    cream, gold, grey = (246, 236, 214), (232, 190, 110), (190, 196, 190)
    F = lambda f, n: qc.font(f, n)
    title = S.EPISODES[ep]["title"]
    part = re.search(r"(\d+)-qism\s*—\s*([^😂]+)", title)
    d.text((40, 330), "KATTA OILA", font=F(rf.F_SANS_B, 58), fill=cream)
    d.text((40, 400), bank.uz("Toʻy"), font=F(rf.F_SANS_B, 58), fill=gold)
    if part:
        d.text((40, 500), f"{part.group(1)}-qism", font=F(rf.F_SANS_M, 40), fill=cream)
        d.text((40, 548), bank.uz(part.group(2).strip()), font=F(rf.F_SANS_M, 40), fill=gold)
    d.text((40, 630), bank.uz("Oilaviy yozishma · serial"), font=F(rf.F_SANS, 26), fill=grey)
    d.text((1530, 170), bank.uz("Guruhda kim kim:"), font=F(rf.F_SANS_M, 32), fill=cream)
    pal = dict(bank.NAMES, **{bank.uz(k): v for k, v in EXTRA_NAMES.items()})
    yy = 235
    for n, role in ROLES:
        col = pal.get(bank.uz(n), (90, 170, 120))
        d.ellipse([1530, yy + 8, 1550, yy + 28], fill=col)
        d.text((1562, yy), bank.uz(n), font=F(rf.F_SANS, 30), fill=cream)
        d.text((1562, yy + 34), bank.uz(role), font=F(rf.F_SANS, 21), fill=grey)
        yy += 70
    bg.save(png)


def compose(vertical, png, out):
    """Переписка 1080×1080 → в центр кадра 1920×1080 поверх фона (без уменьшения)."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", vertical,
                    "-filter_complex", "[0:v][1:v]overlay=420:0:shortest=1[v]",
                    "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-r", str(FPS), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    out], check=True)


def fmt(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


def meta(ep, lines, times):
    e = S.EPISODES[ep]
    ch = []
    for key, name in CHAPTERS:
        if key == 0:
            ch.append(("0:00", name))
            continue
        k = next((i for i, l in enumerate(lines) if l.startswith(key)), None)
        if k is not None:
            ch.append((fmt(max(0, times[k] - 2)), name))
    desc = bank.uz(
        "Katta oila: Toʻy — oilaviy guruhdagi yozishmalar serial. Jasur uylanmoqchi, butun oila sovchilikka "
        "tayyorlanmoqda: kim boradi, nima olib boriladi, kim gapni boshlaydi… 😂\n\n"
        "«Большая семья: Свадьба» — сериал в семейном чате. Жасур решил жениться, и вся родня готовится к сватовству.\n\n"
        + "\n".join(f"{a} {b}" for a, b in ch) + "\n\n"
        "Guruhda: Oyim, Dadam, Buvim, Ammam, Xolam, Togʻam, Amakim, Kelinoyim va kuyov Jasur.\n"
        f"Davomi bor: {e.get('next', '')} · Obuna boʻling 🔔\n\n"
        "#yozishma #oila #toy #sovchilik #kulgu #hazil #ozbekcha #serial")
    tags = ["yozishma", "yozishmalar", "oila", "toy", "sovchilik", "kulgu", "hazil", "ozbekcha", "serial",
            "kelin", "qaynona", "uzbekistan", "переписка"]
    return {"title": e["title"][:100], "description": desc, "tags": tags}


def build(ep, quotes_dir, out, cut=None, log=print):
    out = str(Path(out).resolve())          # render_vertical меняет папку — пути только абсолютные
    fmt = S.EPISODES[ep].get("format", "v")
    if fmt == "v":                          # вертикальная серия — готовый ролик сразу
        total, lines, times = render_vertical(ep, out, quotes_dir, cut, log, "v")
        return total, meta(ep, lines, times)
    vert = out + ".vert.mp4"
    total, lines, times = render_vertical(ep, vert, quotes_dir, cut, log, "sq")
    png = str(out) + ".bg.png"
    side_panel(ep, png, quotes_dir)
    compose(vert, png, str(out))
    os.remove(vert)
    return total, meta(ep, lines, times)


if __name__ == "__main__":
    ep, qd, out = sys.argv[1], sys.argv[2], sys.argv[3]
    cut = int(sys.argv[sys.argv.index("--cut") + 1]) if "--cut" in sys.argv else None
    total, m = build(ep, qd, out, cut)
    print(m["title"])
    print(m["description"])
