"""Flagball Arena → английские переписки-истории (H62, 06.12.2026). Тексты — en_chat_bank.py.
Ролик рендерится при выкладке рендером переписок Living Lines (ветка quotes, render_fun.render_chat) — ветка quotes
берётся частично (*.py, fonts/, brand/emoji/, brand/photos/) в /tmp/quotes. Ролики в ветке не храним.
Собрать локально: python3 en_chats.py <путь к quotes> [ключ…]
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import en_chat_bank as bank

BASE = Path(__file__).resolve().parent
UI = {"mark": "TEXT STORIES", "online": "online", "typing": "typing…",
      "ask": "Saw that coming? Tell us in the comments",
      "labels": {"call": "Missed call", "deleted": "This message was deleted"}}
# 08.12.2026 (Михаил: «американский давай попробуем»): 5 оформлений по кругу (render_fun.THEMES) — чтобы ролики
# не были однотипными; в историях — голосовые, пропущенные, удалённые, стикеры и картинки [photo:en_…].
THEMES = ["paper", "night", "light", "mint", "ornament"]
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]
TAGS = ["text story", "funny texts", "texting story", "family group chat", "plot twist", "mom texts",
        "funny text messages", "texts", "chat story", "shorts"]
HASH = "#texts #textstory #funnytexts #plottwist #familychat #shorts"
REPO = "https://github.com/mikhailusenko88-hub/mikhail"
CHATS, ORDER = bank.CHATS, bank.ORDER
EMO = {":smile:": "🙂", ":eyes:": "👀", ":love:": "😍", ":sweat:": "😅", ":heart:": "❤️", ":rofl:": "🤣",
       ":photo:": "📷", ":angry:": "😠", ":think:": "🤔", ":pray:": "🙏", ":cake:": "🎂", ":tree:": "🌲",
       ":money:": "💰", ":ok:": "👌", ":laugh:": "😂"}


SPEC = re.compile(r"^\[(voice|call|deleted|sticker|photo)(?:[: ]\s*([^\]]*))?\]$")
SPEC_TXT = {"voice": "🎤 Voice message {}", "call": "📞 Missed call", "deleted": "🚫 This message was deleted",
            "photo": "📷 Photo", "sticker": "{}"}
STICK = {"laugh": "😂", "think": "🤔", "love": "😍", "angry": "😠", "ok": "👌", "heart": "❤️", "eyes": "👀",
         "sweat": "😅", "smile": "🙂", "rofl": "🤣", "pray": "🙏"}


def _plain(t):
    m = SPEC.match(t.strip())
    if m:                     # голосовое, звонок, картинка — в описании словами, не «[voice 0:42]»
        a = (m.group(2) or "").strip()
        return SPEC_TXT[m.group(1)].format(STICK.get(a, "😂") if m.group(1) == "sticker" else a).strip()
    for k, e in EMO.items():
        t = t.replace(k, e)
    return t


def meta(key):
    c = CHATS[key]
    if c.get("names"):
        body = "\n".join((f"{m[2]}: " if len(m) > 2 else "Me: ") + _plain(m[1]) for m in c["msgs"])
    else:
        body = "\n".join(("Me: " if m[0] == "me" else f"{c['who']}: ") + _plain(m[1]) for m in c["msgs"])
    desc = (f"{c['title']}\n\n{body}\n\n"
            "Saw that coming? Tell us in the comments 👇\nNew text stories every day — subscribe!\n\n" + HASH)
    return {"title": (c["title"] + " #shorts")[:100], "description": desc, "tags": TAGS, "category": "23"}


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
        # 18.12.2026: первое сообщение с первого кадра (fast) и крючок крупно над чатом (hook; нет своего — название
        # без эмодзи) — у Ghar Ki Chat и «Чата с продавцом» так зрители уходят реже (render_fun H67).
        hook = CHATS[key].get("hook") or re.sub(r"[^\w\s'\"?!.,:$%…—-]+", "", CHATS[key]["title"]).strip()
        v = dict(chat=key, chat_data=CHATS[key], seed=5100 + k, music=MUSIC[k % len(MUSIC)], theme=th,
                 fast=True, hook=hook, **UI)
        return render_fun.render_chat(v, str(dest), log)
    finally:
        os.chdir(cwd)


if __name__ == "__main__":
    qd = Path(sys.argv[1]).resolve()
    for key in sys.argv[2:] or ORDER:
        render_one(key, BASE / "out_chat" / f"{key}.mp4", qd)
