"""«Bizim Aile Grubu» (@bizimailegrubu) — семейные переписки на турецком (20.12.2026). Тексты — tr_chat_bank.py.
Ролик рендерится при выкладке рендером переписок Living Lines (ветка quotes, render_fun.render_chat) — ветка quotes
берётся частично (*.py, fonts/, brand/emoji/, brand/photos/) в /tmp/quotes. Ролики в ветке не храним.
Шрифт Fira Sans знает ş ğ ı İ ç ö ü. В описании — только турецкий (перевод на русский — в банке, для Михаила).
Собрать локально: python3 tr_chats.py <путь к quotes> [ключ…]
"""
import os
import re
import subprocess
import sys
import zlib
from pathlib import Path

import tr_chat_bank as bank

BASE = Path(__file__).resolve().parent
UI = {"mark": "BİZİM AİLE GRUBU", "online": "çevrimiçi", "typing": "yazıyor…",
      "ask": "Kendinizi tanıdınız mı? Yorumlara yazın",
      "labels": {"call": "Cevapsız arama", "deleted": "Bu mesaj silindi"}}
# 5 оформлений по кругу (render_fun.THEMES) — чтобы ролики не были однотипными
THEMES = ["paper", "night", "light", "mint", "ornament"]
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]
# призыв в конце ролика и в описании — по-разному от ролика к ролику (урок Oila chati 13.12: не один шаблон)
ASKS = [("Kendinizi tanıdınız mı? Yorumlara yazın", "Узнали себя? Пишите в комментариях"),
        ("Sizin evde de böyle mi? Yorumlara yazın", "У вас дома тоже так? Пишите"),
        ("Kimi hatırladınız? Yorumlara yazın", "Кого вспомнили? Пишите"),
        ("Ailenizde böyle biri var mı? Yorumlara yazın", "Есть такой в вашей семье? Пишите"),
        ("Kim güldü? Yorumlara yazın", "Кто засмеялся? Пишите")]
# в призыве на видео эмодзи нет: шрифт рендера рисует их квадратиком (проба 20.12, Чати оилавӣ)
SUBS = ["Her gün yeni mesajlaşma — abone olun! 🔔", "Kanala abone olun — yarın yine gülelim! 😄"]
HASH = "#komik #mesajlaşma #ailegrubu #whatsapp #komedi #mizah #aile #komikmesajlar #shorts"
TAGS = ["komik", "mesajlaşma", "aile grubu", "whatsapp", "komedi", "mizah", "komik mesajlar", "aile",
        "anne", "baba", "kayınvalide", "gelin", "shorts"]
REPO = "https://github.com/mikhailusenko88-hub/mikhail"
CHATS, ORDER = bank.CHATS, bank.ORDER
EMO = {":smile:": "🙂", ":eyes:": "👀", ":love:": "😍", ":sweat:": "😅", ":heart:": "❤️", ":rofl:": "🤣",
       ":photo:": "📷", ":angry:": "😠", ":think:": "🤔", ":pray:": "🙏", ":cake:": "🎂", ":tree:": "🌲",
       ":money:": "💰", ":ok:": "👌", ":laugh:": "😂"}

SPEC = re.compile(r"^\[(voice|call|deleted|sticker|photo)(?:[: ]\s*([^\]]*))?\]$")
SPEC_TXT = {"voice": "🎤 Sesli mesaj {}", "call": "📞 Cevapsız arama", "deleted": "🚫 Bu mesaj silindi",
            "photo": "📷 Fotoğraf", "sticker": "{}"}
STICK = {"laugh": "😂", "think": "🤔", "love": "😍", "angry": "😠", "ok": "👌", "heart": "❤️", "eyes": "👀",
         "sweat": "😅", "smile": "🙂", "rofl": "🤣", "pray": "🙏"}


def _h(key, salt=""):
    return zlib.crc32(f"{salt}|{key}".encode())


def ask_for(key):
    return ASKS[_h(key, "ask") % len(ASKS)]


def _plain(t):
    m = SPEC.match(t.strip())
    if m:                     # голосовое, звонок — в описании словами, не «[voice 0:42]»
        a = (m.group(2) or "").strip()
        return SPEC_TXT[m.group(1)].format(STICK.get(a, "😂") if m.group(1) == "sticker" else a).strip()
    for k, e in EMO.items():
        t = t.replace(k, e)
    return t


def meta(key):
    c = CHATS[key]
    if c.get("names"):
        kg = "\n".join((f"{m[2]}: " if len(m) > 2 else "Ben: ") + _plain(m[1]) for m in c["msgs"])
        head = f"{c['who']} 🙂"
    else:
        kg = "\n".join("— " + _plain(m[1]) for m in c["msgs"])
        head = f"{c['who']} ile mesajlaşma 🙂"
    a = ask_for(key)
    desc = (f"{head}\n\n{kg}\n\n"
            f"{a[0]} 👇\n{SUBS[_h(key, 'sub') % len(SUBS)]}\n\n" + HASH)
    return {"title": (c["title"] + " #shorts")[:100], "description": desc, "tags": TAGS}


def ensure_quotes(dest="/tmp/quotes"):
    d = Path(dest)
    if not (d / "render_fun.py").exists():
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", "-b", "quotes",
                        "--single-branch", REPO, str(d)], check=True, stdin=subprocess.DEVNULL)
        subprocess.run(["git", "-C", str(d), "sparse-checkout", "set", "--no-cone", "/*.py", "/fonts/",
                        "/brand/emoji/", "/brand/photos/"], check=True, stdin=subprocess.DEVNULL)
    return d


def render_one(key, dest, quotes_dir=None, log=print):
    q = Path(quotes_dir or ensure_quotes()).resolve()
    dest = Path(dest).resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if str(q) not in sys.path:
        sys.path.insert(0, str(q))
    cwd = os.getcwd()
    os.chdir(q)
    try:
        import render_fun
        k = ORDER.index(key) if key in ORDER else 0
        th = CHATS[key].get("theme") or THEMES[k % len(THEMES)]
        ui = {**UI, "ask": ask_for(key)[0]}
        v = dict(chat=key, chat_data=CHATS[key], seed=9500 + k, music=MUSIC[k % len(MUSIC)], theme=th, **ui)
        return render_fun.render_chat(v, str(dest), log)
    finally:
        os.chdir(cwd)


if __name__ == "__main__":
    qd = Path(sys.argv[1]).resolve()
    for key in sys.argv[2:] or ORDER:
        render_one(key, BASE / "out_chat" / f"{key}.mp4", qd)
