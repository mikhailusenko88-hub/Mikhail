"""«Чати оилавӣ» (@chatioilavi) — семейные переписки на таджикском (20.12.2026). Тексты — tj_chat_bank.py.
Ролик рендерится при выкладке рендером переписок Living Lines (ветка quotes, render_fun.render_chat) — ветка quotes
берётся частично (*.py, fonts/, brand/emoji/, brand/photos/) в /tmp/quotes. Ролики в ветке не храним.
Шрифт Fira Sans рендера переписок знает ғ ӣ қ ӯ ҳ ҷ (проверено 20.12).
Собрать локально: python3 tj_chats.py <путь к quotes> [ключ…]
"""
import os
import re
import subprocess
import sys
import zlib
from pathlib import Path

import tj_chat_bank as bank

BASE = Path(__file__).resolve().parent
UI = {"mark": "ЧАТИ ОИЛАВӢ", "online": "онлайн", "typing": "менависад…",
      "ask": "Худатонро шинохтед? Дар коммент нависед",
      "labels": {"call": "Занги ҷавобнагирифта", "deleted": "Ин паём нест карда шуд"}}
# 5 оформлений по кругу (render_fun.THEMES) — чтобы ролики не были однотипными
THEMES = ["paper", "night", "light", "mint", "ornament"]
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]
# призыв в конце ролика и в описании — по-разному от ролика к ролику (урок Oila chati 13.12: не один шаблон)
ASKS = [("Худатонро шинохтед? Дар коммент нависед", "Узнали себя? Пишите в комментариях"),
        ("Дар оилаи шумо ҳам ҳамин хел мешавад? Нависед", "У вас в семье тоже так бывает? Пишите"),
        ("Киро ба ёд овардед? Дар коммент нависед", "Кого вспомнили? Пишите в комментариях"),
        ("Дар оилаи шумо кӣ ҳамин хел аст? Нависед", "Кто у вас в семье такой? Пишите"),
        ("Кӣ хандид? Дар коммент нависед", "Кто засмеялся? Пишите в комментариях")]
# в призыве на видео эмодзи нет: шрифт рендера рисует их квадратиком (проба 20.12)
SUBS = ["Ҳар рӯз чати нав — обуна шавед! 🔔", "Ба канал обуна шавед — пагоҳ боз механдем! 😄"]
# 24.12.2026 (Михаил «да»): только таджикский в названии и описании — без «· Переписка с …», русского перевода
# и русских хэштегов: показы уходили соседям (Кыргызстан, Узбекистан), которые не понимают и листают, а таджики
# досматривают хорошо. Русская часть делала ролик «русским» для YouTube. Речь в переписках не трогаем.
HASH = "#тоҷикӣ #тоҷикистон #точикистон #душанбе #хуҷанд #чат #шӯхӣ #оила #хандаовар #shorts"
TAGS = ["тоҷикӣ", "тоҷикистон", "точикистон", "душанбе", "хуҷанд", "чат", "шӯхӣ", "хандаовар", "оила",
        "хушдоман ва келин", "чати оилавӣ", "tajikistan", "shorts"]
TAIL = "Чатҳои хандаовари оилаи тоҷик — Душанбе, Хуҷанд, Бохтар, Кӯлоб ва тамоми Тоҷикистон 🇹🇯"
REPO = "https://github.com/mikhailusenko88-hub/mikhail"
CHATS, ORDER = bank.CHATS, bank.ORDER
EMO = {":smile:": "🙂", ":eyes:": "👀", ":love:": "😍", ":sweat:": "😅", ":heart:": "❤️", ":rofl:": "🤣",
       ":photo:": "📷", ":angry:": "😠", ":think:": "🤔", ":pray:": "🙏", ":cake:": "🎂", ":tree:": "🌲",
       ":money:": "💰", ":ok:": "👌", ":laugh:": "😂"}

SPEC = re.compile(r"^\[(voice|call|deleted|sticker|photo)(?:[: ]\s*([^\]]*))?\]$")
SPEC_TXT = {"voice": "🎤 Паёми овозӣ {}", "call": "📞 Занги ҷавобнагирифта", "deleted": "🚫 Ин паём нест карда шуд",
            "photo": "📷 Сурат", "sticker": "{}"}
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


def title_tj(c):
    """Название без русской части: «Очаҷон: «…» 😂 Чат бо модар»."""
    return re.sub(r"\s*·\s*Переписка.*$", "", c["title"]).strip()


def meta(key):
    c = CHATS[key]
    if c.get("names"):
        kg = "\n".join((f"{m[2]}: " if len(m) > 2 else "Ман: ") + _plain(m[1]) for m in c["msgs"])
        head = f"{c['who']} 🙂"
    else:
        kg = "\n".join("— " + _plain(m[1]) for m in c["msgs"])
        head = f"Чат бо {c['who']} 🙂"
    a = ask_for(key)
    desc = (f"{head}\n\n{kg}\n\n"
            f"{a[0]} 👇\n{SUBS[_h(key, 'sub') % len(SUBS)]}\n\n{TAIL}\n\n" + HASH)
    return {"title": (title_tj(c) + " #shorts")[:100], "description": desc, "tags": TAGS, "defaultLanguage": "tg"}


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
        v = dict(chat=key, chat_data=CHATS[key], seed=9100 + k, music=MUSIC[k % len(MUSIC)], theme=th, **ui)
        return render_fun.render_chat(v, str(dest), log)
    finally:
        os.chdir(cwd)


if __name__ == "__main__":
    qd = Path(sys.argv[1]).resolve()
    for key in sys.argv[2:] or ORDER:
        render_one(key, BASE / "out_chat" / f"{key}.mp4", qd)
