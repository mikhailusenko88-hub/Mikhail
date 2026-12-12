"""Сборник переписок Oila chati (12.12.2026, Михаил: «сборник на 3 или на 5 минут… начнём с 3»).

Склеивает уже вышедшие переписки (те же ролики, что в Shorts) в одно видео: заставка + 8 переписок подряд.
Видео вертикальное и длиннее 3:00 — так YouTube считает его обычным видео, а не Shorts
(вертикальное до 3:00 включительно — Shorts).

  python3 uz_sbornik.py <папка quotes> top_1 out.mp4      # собрать локально
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import uz_chats
import uz_chat_bank as bank

SBORNIKI = {
    "top_1": dict(
        title="Eng kulgili oilaviy yozishmalar — TOP 9 😂 | Oila chati",
        card=["ENG KULGILI", "OILAVIY YOZISHMALAR", "TOP 9 😂"],
        keys=["uz_dada_pul", "uz_xotin", "uz_buvi_ok", "uz_qaynona",
              "uz_oyi_direktor", "uz_xotin_kun", "uz_oyi_seul", "uz_xotin_onam", "uz_oyi_kuryer"],
        extra=["uz_kelin_eshik"],     # если вышло короче 3:05 — добавить
    ),
}
MIN_LEN = 185.0          # > 3:00 с запасом: иначе станет Shorts


def _dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).decode().strip())


def _card(lines, out, secs=3.0):
    """Заставка: тёмный фон, три строки по центру, тишина."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), (22, 34, 52))
    d = ImageDraw.Draw(im)
    fonts = [p for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                         "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf") if Path(p).exists()]
    y = 760
    for i, t in enumerate(lines):
        t = t.replace("😂", "").strip()
        sz = 96 if i < 2 else 120
        f = ImageFont.truetype(fonts[0], sz) if fonts else ImageFont.load_default()
        while fonts and d.textlength(t, font=f) > W - 120 and sz > 40:      # длинная строка — мельче, чтобы влезла
            sz -= 4
            f = ImageFont.truetype(fonts[0], sz)
        w = d.textlength(t, font=f)
        d.text(((W - w) / 2, y), t, font=f, fill=(245, 214, 120) if i == 2 else (250, 246, 238))
        y += 150 if i < 2 else 170
    png = Path(out).with_suffix(".png")
    im.save(png)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-f", "lavfi", "-i",
                    "anullsrc=r=44100:cl=stereo", "-t", str(secs), "-r", "30", "-c:v", "libx264", "-pix_fmt",
                    "yuv420p", "-preset", "veryfast", "-c:a", "aac", "-shortest", str(out)], check=True)


def build(name, out, quotes_dir=None, log=print):
    s = SBORNIKI[name]
    tmp = Path(tempfile.mkdtemp(prefix="sbornik_"))
    parts, chapters, t = [], [("0:00", "Kirish")], 3.0
    _card(s["card"], tmp / "00_card.mp4")
    parts.append(tmp / "00_card.mp4")
    keys = list(s["keys"])
    extra = list(s.get("extra", []))
    i = 0
    while i < len(keys):
        k = keys[i]
        p = tmp / f"{i + 1:02d}_{k}.mp4"
        uz_chats.render_one(k, p, quotes_dir, log=log)
        d = _dur(p)
        title = uz_chats.CHATS[k]["title"].split(" Yozishma")[0].replace("😂", "").replace("❤️", "").strip()
        chapters.append((f"{int(t // 60)}:{int(t % 60):02d}", title))
        parts.append(p)
        t += d
        i += 1
        if i == len(keys) and t < MIN_LEN and extra:
            keys.append(extra.pop(0))
    # склейка с перекодированием (у кусков разная музыка/параметры звука)
    inp, flt = [], []
    for n, p in enumerate(parts):
        inp += ["-i", str(p)]
        flt.append(f"[{n}:v]scale=1080:1920,setsar=1,fps=30[v{n}];[{n}:a]aresample=44100,"
                   f"aformat=channel_layouts=stereo[a{n}]")
    cat = "".join(f"[v{n}][a{n}]" for n in range(len(parts)))
    flt.append(f"{cat}concat=n={len(parts)}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(flt), "-map", "[v]",
                    "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)], check=True)
    total = _dur(out)
    log(f"сборник {name}: {len(parts) - 1} переписок, {total:.1f} с")
    return total, meta(name, chapters)


def meta(name, chapters):
    s = SBORNIKI[name]
    ch = "\n".join(f"{a} {b}" for a, b in chapters)
    desc = (f"{s['title']}\n\nEng koʻp koʻrilgan oilaviy yozishmalar bitta videoda: dadam, xotinim, buvijon, "
            f"qaynonam, oyijon…\n\n{ch}\n\nQaysi biri sizga koʻproq yoqdi? Izohlarda yozing 👇\n"
            f"Obuna boʻling — har kuni yangi yozishmalar.\n\n"
            "Самые смешные семейные переписки на узбекском — сборник.\n\n"
            "#yozishma #yozishmalar #oila #kulgu #ozbekcha")
    tags = ["yozishma", "yozishmalar", "oilaviy yozishmalar", "eng kulgili", "kulgu", "hazil", "oila",
            "dadam", "xotinim", "qaynonam", "buvijon", "oyijon", "ozbekcha", "uzbekistan", "Oila chati",
            "переписки", "узбекские переписки"]
    return {"title": s["title"][:100], "description": desc, "tags": tags}


if __name__ == "__main__":
    total, m = build(sys.argv[2], sys.argv[3], sys.argv[1])
    print(json.dumps(m, ensure_ascii=False, indent=1))
