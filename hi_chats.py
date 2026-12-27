"""«Ghar Ki Chat» (@gharkichathindi) — семейные переписки на хинглише (08.12.2026). Тексты — hi_chat_bank.py.
Ролик рендерится при выкладке рендером переписок Living Lines (ветка quotes, render_fun.render_chat) — ветка quotes
берётся частично (*.py, fonts/, brand/emoji/, brand/photos/) в /tmp/quotes. Ролики в ветке не храним.
Собрать локально: python3 hi_chats.py <путь к quotes> [ключ…]
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import hi_chat_bank as bank

BASE = Path(__file__).resolve().parent
UI = {"mark": "YAARI CHAT", "online": "online", "typing": "typing…",
      "ask": "Apne us dost ko tag karo! Comment karo",
      "labels": {"call": "Missed call", "deleted": "This message was deleted"},
      # H67 (15.12.2026, Михаил: «чтобы чат начинался быстрее»): первое сообщение с первого кадра, крупнее шрифт,
      # сверху строка-крючок (часть названия до « | »). Откат — убрать эти три ключа и hook в render_one.
      "fast": True, "font_size": 62}
# 5 оформлений по кругу (render_fun.THEMES) — чтобы ролики не были однотипными; в историях — голосовые,
# пропущенные, удалённые, стикеры (картинки на хинди-канале пока не ставим — проверяем их на казахском и английском).
THEMES = ["paper", "night", "light", "mint", "ornament"]
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]
TAGS = ["funny whatsapp chat", "whatsapp chat story", "family chat", "mummy chat", "saas bahu", "hindi comedy",
        "desi family", "indian mom", "family group chat", "hinglish", "chat story", "shorts"]
HASH = "#desifamily #hindicomedy #indianfamily #saasbahu #indianmom #hindi #हिंदी #shorts"
# 20.12.2026: канал «Yaari Chat» — молодёжные переписки (ключи hi_y_*): свои хэштеги, теги, призыв, строка на хинди
HASH_Y = "#funnychat #whatsappchat #hindichat #dosti #crush #comedy #hindi #shorts"
TAGS_Y = ["funny whatsapp chat", "funny chat", "hindi chat", "whatsapp chat story", "dosti", "best friend",
          "crush", "college life", "hostel life", "exam", "hinglish", "hindi comedy", "shorts"]
DEV_Y = " | मज़ेदार चैट"
HASH_SW = "#funnychat #whatsappchat #hindichat #funnyquestions #dosti #comedy #hindi #shorts"
TAGS_SW = TAGS_Y[:-1] + ["funny questions", "funny answers", "aisa sawal kabhi suna hai", "shorts"]
DEV_LINE_Y = "दोस्ती, प्यार और पढ़ाई की मज़ेदार चैट 😂 रोज़ नई चैट — सब्सक्राइब करें!"
# 15.12.2026 (Михаил: «чтобы Индию контент цеплял, а не другие страны»): почти половина просмотров шла не из Индии.
# Язык ролика YouTube узнаёт по названию, описанию и субтитрам — хинглиш латиницей похож на английский, поэтому
# в название и описание добавлена строка на деванагари (хинди), а у ролика — язык и язык звука «hi».
DEV = {"pati patni": " | देसी पति पत्नी चैट", "group": " | देसी फैमिली ग्रुप चैट"}
DEV_LINE = "हर घर की फैमिली चैट 😂 रोज़ नई चैट — सब्सक्राइब करें! 🙏"
HOOK_EMO = {"😂": ":laugh:", "🤣": ":rofl:", "❤️": ":heart:", "😍": ":love:", "😅": ":sweat:", "🙂": ":smile:",
            "👀": ":eyes:", "😠": ":angry:", "🤔": ":think:", "😳": ":eyes:", "🙏": ":pray:", "💰": ":money:"}
REPO = "https://github.com/mikhailusenko88-hub/mikhail"
CHATS, ORDER = bank.CHATS, bank.ORDER
# H70 (22.12.2026, Михаил «делай»): Yaari не растёт — ролики застревают на первой партии показов, листают чаще, чем на других каналах.
# У лидеров ниши (Chat Wala 318 тыс., TYPOCRAZE 311 тыс.) — чёрная рамка, крупный белый крючок, тёмный WhatsApp,
# быстрее темп, название — фраза/вопрос зрителю. Тест на половине роликов, через один (слоты чередуются):
# тема "wadark" рендера quotes, свой крючок и название. Цифры — в документе проекта. Откат — убрать WA_TEST.
WA_TEST = {
    "hi_y_project": ("Har group mein ek aisa banda hota hai :laugh:",
                     "Har group mein ek aisa banda hota hai 😂 | Funny WhatsApp Chat"),
    "hi_y_kuchnahi": ("Ladkiyon ka 'kuch nahi hua' kisi ko samajh aaya? :think:",
                      "Ladkiyon ka «kuch nahi hua» kisi ko samajh aaya? 🤔 | Funny WhatsApp Chat"),
    "hi_y_mess": ("Hostel wale hi samjhenge :laugh:", "Hostel wale hi samjhenge 😂 | Funny WhatsApp Chat"),
    "hi_y_sir": ("Test ke din ka sabse purana bahana :laugh:",
                 "Test ke din ka sabse purana bahana 😂 | Funny WhatsApp Chat"),
    "hi_y_gym": ("Aisa dost sabke paas hota hai :rofl:", "Aisa dost sabke paas hota hai 🤣 | Funny WhatsApp Chat"),
    "hi_y_hotspot": ("Hotspot maangne wale dost ko tag karo :laugh:",
                     "Hotspot maangne wale dost ko tag karo 😂 | Funny WhatsApp Chat"),
}
for _k, (_hook, _title) in WA_TEST.items():
    if _k in CHATS:
        CHATS[_k].update(theme="wadark", hook=_hook, title=_title, pace=0.85)
# H72 (24.12.2026, Михаил «делай сейчас всё»): `wadark` — всем роликам (тест H70: досматривают лучше прежнего вида)
for _c in CHATS.values():
    _c.setdefault("theme", "wadark")
    _c.setdefault("pace", 0.85)
HASH_PZ = "#paheli #hindipaheli #riddles #funnychat #whatsappchat #comedy #hindi #shorts"
TAGS_PZ = ["paheli", "hindi paheli", "paheliyan", "riddles in hindi", "funny whatsapp chat", "whatsapp chat story",
           "dimag wali paheli", "only 1% pass", "hindi riddles", "funny chat"]
DEV_PZ = " | दिमागी पहेली"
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
        body = "\n".join((f"{m[2]}: " if len(m) > 2 else "Main: ") + _plain(m[1]) for m in c["msgs"])
    else:
        body = "\n".join(("Main: " if m[0] == "me" else f"{c['who']}: ") + _plain(m[1]) for m in c["msgs"])
    if c.get("ans"):                        # H72: пахели — правильный ответ внизу описания
        desc = (f"{c['title']}\nदिमाग वाली पहेली 🧠 जवाब कमेंट में लिखो!\n\n{body}\n\n"
                "Jawab comment mein likho 👇 Sirf 1% sahi batate hain 🧠\n\n\n\n"
                f"Sahi jawab: {c['ans']}\n\nRoz nayi paheli — subscribe karo! 🔔\n\n" + HASH_PZ)
        return {"title": title_of(c, dev=DEV_PZ), "description": desc, "tags": TAGS_PZ, "category": "23"}
    if c.get("line") == "sw":               # 27.12: цепочка «глупый вопрос — глупый ответ»
        desc = (f"{c['title']}\n{DEV_LINE_Y}\n\n{body}\n\n"
                "Kaunsa jawab sabse best laga? Comment karo 👇\nAise dost ko tag karo 😂\n"
                "Roz nayi chat — subscribe karo! 🔔\n\n" + HASH_SW)
        return {"title": title_of(c, young=True), "description": desc, "tags": TAGS_SW, "category": "23"}
    if key.startswith("hi_y_") or c.get("line") == "fun":
        desc = (f"{c['title']}\n{DEV_LINE_Y}\n\n{body}\n\n"
                "Apne us dost ko tag karo 😂 Comment karo 👇\nRoz nayi chat — subscribe karo! 🔔\n\n" + HASH_Y)
        return {"title": title_of(c, young=True), "description": desc, "tags": TAGS_Y, "category": "23"}
    desc = (f"{c['title']}\n{DEV_LINE}\n\n{body}\n\n"
            "Aapke ghar mein bhi aisa hota hai? Comment karo 👇\nRoz nayi family chat — subscribe karo! 🙏\n\n" + HASH)
    return {"title": title_of(c), "description": desc, "tags": TAGS, "category": "23"}


def title_of(c, young=False, dev=None):
    """Название + строка на деванагари (если влезает в 100 знаков) + #shorts."""
    low = c["title"].lower()
    dev = dev or (DEV_Y if young else next((v for k, v in DEV.items() if k in low), " | देसी फैमिली चैट"))
    t = c["title"] + dev + " #shorts"
    return t if len(t) <= 100 else (c["title"] + " #shorts")[:100]


def hook_of(c):
    """Крючок на экране — часть названия до « | », эмодзи — картинками рендера (неизвестные убираем)."""
    h = c.get("hook") or c["title"].split(" | ")[0]
    for e, tok in HOOK_EMO.items():
        h = h.replace(e, tok)
    h = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", "", h)
    return re.sub(r"\s+", " ", h).strip()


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
        v = dict(UI, chat=key, chat_data=CHATS[key], seed=7300 + k, music=MUSIC[k % len(MUSIC)], theme=th,
                 hook=hook_of(CHATS[key]))
        if CHATS[key].get("ask"):          # 18.12.2026: у роликов с Dadi в конце «Dadi kal phir aayengi»
            v["ask"] = CHATS[key]["ask"]
        if CHATS[key].get("pace"):         # H70: темп быстрее у теста «wadark»
            v["pace"] = CHATS[key]["pace"]
        return render_fun.render_chat(v, str(dest), log)
    finally:
        os.chdir(cwd)


if __name__ == "__main__":
    qd = Path(sys.argv[1]).resolve()
    for key in sys.argv[2:] or ORDER:
        render_one(key, BASE / "out_chat" / f"{key}.mp4", qd)
