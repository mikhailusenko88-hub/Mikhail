"""Plot Twist Texts → подборки «Funniest Texting Fails» (20.12.2026). Тексты — en_fails_bank.py.
Ролик = 4 мини-переписки подряд: каждая рендерится рендером переписок (ветка quotes, render_fun.render_chat, fast),
своё оформление, сверху «Texting Fails #N», хвост с вопросом только у последней; части склеиваются ffmpeg.
Интерфейс как у en_chats: ORDER (ключи подборок), meta(key), render_one(key, dest, quotes_dir=None, log=print).
Проверить: python3 en_fails.py <путь к quotes> [ключ подборки…]
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import en_fails_bank as bank
import en_chats

BASE = Path(__file__).resolve().parent
PER = 4
THEMES = ["night", "light", "paper", "mint", "ornament"]
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]
ASK = "Which one got you — 1, 2, 3 or 4?"
TAGS = ["texting fails", "funny texts", "funniest texts", "text messages", "texting story", "funny text messages",
        "parents texting", "mom texts", "dad texts", "shorts"]
HASH = "#textingfails #funnytexts #texts #textingstory #momtexts #dadjokes #shorts"

COMPS = {}
for i in range(0, len(bank.ORDER), PER):
    keys = bank.ORDER[i:i + PER]
    COMPS[f"fails_{i // PER + 1:02d}"] = keys
ORDER = list(COMPS)


def _title(key):
    q = bank.FAILS[COMPS[key][0]].get("quote") or "Funniest texts"
    return f"\u201c{q}\u201d \U0001F480\U0001F602 | Funniest Texting Fails"


def meta(key):
    parts = []
    for n, k in enumerate(COMPS[key], 1):
        c = bank.FAILS[k]
        body = "\n".join((f"{m[2]}: " if len(m) > 2 else ("Me: " if m[0] == "me" else f"{c['who']}: "))
                         + en_chats._plain(m[1]) for m in c["msgs"])
        parts.append(f"#{n} — {c['who']}\n{body}")
    title = _title(key)
    desc = (f"{title}\n\n" + "\n\n".join(parts) +
            f"\n\n{ASK} Tell us in the comments 👇\nNew texting fails every day — subscribe!\n\n" + HASH)
    return {"title": (title + " #shorts")[:100], "description": desc, "tags": TAGS, "category": "23"}


def _dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def render_one(key, dest, quotes_dir=None, log=print):
    q = Path(quotes_dir or en_chats.ensure_quotes()).resolve()
    dest = Path(dest).resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if str(q) not in sys.path:
        sys.path.insert(0, str(q))
    k0 = ORDER.index(key) if key in ORDER else 0
    tmp = Path(tempfile.mkdtemp(prefix="fails_"))
    cwd = os.getcwd()
    os.chdir(q)
    try:
        import render_fun
        parts = []
        keys = COMPS[key]
        for n, k in enumerate(keys, 1):
            c = bank.FAILS[k]
            last = n == len(keys)
            v = dict(chat=k, chat_data=c, seed=7300 + k0 * 10 + n, music=MUSIC[(k0 + n) % len(MUSIC)],
                     theme=THEMES[(k0 + n) % len(THEMES)], fast=True, hook=f"Texting Fails #{n}", font_size=74,
                     mark="TEXTING FAILS", online="online", typing="typing…",
                     ask=ASK if last else " ", labels={"call": "Missed call", "deleted": "This message was deleted"})
            f = tmp / f"p{n}.mp4"
            render_fun.render_chat(v, str(f), log=lambda *a: None)
            d = _dur(f)
            # хвост render_chat = 0,6 с после последнего сообщения + 2,6 с с вопросом; у промежуточных оставляем ~1,8 с
            # после концовки — чтобы успели прочитать (проба 20.12: при 0,9 с концовку не видно)
            cut = d if last else max(1.5, d - 1.4)
            g = tmp / f"c{n}.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-t", f"{cut:.2f}",
                            "-af", f"afade=t=out:st={max(0, cut - 0.25):.2f}:d=0.25",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-r", "30", "-c:a", "aac", "-ar", "44100", "-ac", "2", str(g)], check=True)
            parts.append(g)
            log(f"часть {n}/{len(keys)}: {k} — {cut:.1f} с")
        lst = tmp / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-c", "copy", "-movflags", "+faststart", str(dest)], check=True)
        log(f"подборка {key}: {_dur(dest):.1f} с")
        return str(dest)
    finally:
        os.chdir(cwd)


if __name__ == "__main__":
    qd = Path(sys.argv[1]).resolve()
    for key in sys.argv[2:] or ORDER[:1]:
        render_one(key, BASE / "out_chat" / f"{key}.mp4", qd)
