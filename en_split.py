"""H71 (23.12.2026, Михаил «давай»): тест формата Harry (@Harrytxt, ролики на 4 млн, 624 тыс., 315 тыс.) —
одна история в ролике, тёмный iMessage сверху, снизу на весь кадр наши шарики из Beautiful Shorts
(brand/bg_balls.mp4 — склейка роликов ветки shorts-3d, наши рендеры, сдвинуты вниз на 220 px: счётчик и ведро уходят
под окно чата). Название «Bro … 💀😂 | Funniest Texting Fails».
Тексты — старые истории en_chat_bank.py (ключи те же: выложенная здесь в en_chats второй раз не выйдет).
Выходит один ролик в день, слот меняется по дням (PLAN) — остальные слоты как были (подборки en_fails).
Интерфейс как у en_chats: ORDER, meta(key), render_one(key, dest, quotes_dir=None, log=print).
Проверить: python3 en_split.py <путь к quotes> [ключ…]
"""
import datetime as dt
import os
import re
import sys
from pathlib import Path

import en_chat_bank as bank
import en_chats

BASE = Path(__file__).resolve().parent
BG = BASE / "brand" / "bg_balls.mp4"

# ключ истории: (название без «| Funniest Texting Fails», крючок над чатом)
STORIES = {
    "en_p_curfew": ("Bro Said He Was At The Door… Mom Was Standing At It 💀😂",
                    "I promised Mom I'd be home by 11…"),
    "en_p_sneakers": ("Bro Said A Friend Gave Him $200 Sneakers… The Friend Was Visa 💀😂",
                      "Mom saw my new sneakers…"),
    "en_p_test_95": ("Bro Got 98 On His Test… Then Mom Flipped The Photo 💀😂",
                     "I got my test back…"),
    "en_dad_venmo": ("Dad Sent Bro $50 For Lunch… Or Did He? 💀😂",
                     "Dad sent me money for lunch…"),
    "en_p_emma": ("Bro Was \u201cStudying At Emma's\u201d… Then Emma Posted A Photo 💀😂",
                  "I told Mom I'm studying at Emma's…"),
    "en_p_sick_day": ("Bro Was Too Sick For School… Until Mom Said THIS 😂",
                      "I told Mom I'm too sick for school…"),
}
# 24.12.2026 вечером (Михаил: «делай с американским, как ты сделал — один хорошо досмотрят, остальные нет»):
# первый ролик нового вида пересматривают, подборки — нет → новый вид на все три слота,
# по порядку: STORIES, потом остальные истории en_chat_bank (название из банка + «| Funniest Texting Fails»).
ORDER = list(STORIES) + [k for k in bank.ORDER if k not in STORIES]
FULL_FROM = dt.date(2026, 12, 24)

# день → слот (1 — ~04:30, 2 — ~14:00, 3 — ~00:30 МСК); слот меняется, чтобы не сравнивать время выхода
PLAN = {dt.date(2026, 12, 24): 1, dt.date(2026, 12, 25): 2, dt.date(2026, 12, 26): 3,
        dt.date(2026, 12, 27): 1, dt.date(2026, 12, 28): 2, dt.date(2026, 12, 29): 3}

ASK = "Saw that coming?"
TAGS = ["texting fails", "funny texts", "funniest texts", "text messages", "texting story", "text stories",
        "funny text messages", "mom texts", "dad texts", "shorts"]
HASH = "#textingstory #textstories #funnytexts #textingfails #shorts"
LAYOUT = dict(hook_y=150, hook_size=56, hook_shade=268, mark_y=26, frame_top=470, area_bot=1180)


def due(d, slot):
    return d >= FULL_FROM or PLAN.get(d) == slot


def _title(key):
    if key in STORIES:
        return STORIES[key][0]
    return bank.CHATS[key]["title"].replace("#shorts", "").strip()


def _hook(key):
    if key in STORIES:
        return STORIES[key][1]
    c = bank.CHATS[key]
    if c.get("hook"):
        return c["hook"]
    t = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\"“”]", "", _title(key))
    t = re.sub(r"(^|\s)'|'(?=\s|$|[,.?!:])", r"\1", t).strip()
    m = re.match(r"(.+?)(…|—| - |\?)", t)
    if not m:
        return t
    return m.group(1).strip() + ("?" if m.group(2) == "?" else "…")


def meta(key):
    c = bank.CHATS[key]
    title = f"{_title(key)} | Funniest Texting Fails"
    body = "\n".join(("Me: " if m[0] == "me" else f"{c['who']}: ") + en_chats._plain(m[1]) for m in c["msgs"])
    desc = (f"{title}\n\n{body}\n\nSaw that coming? Tell us in the comments 👇\n"
            "New texting fails every day — subscribe!\n\n" + HASH)
    return {"title": (title + " #shorts")[:100], "description": desc, "tags": TAGS, "category": "23"}


def render_one(key, dest, quotes_dir=None, log=print):
    q = Path(quotes_dir or en_chats.ensure_quotes()).resolve()
    dest = Path(dest).resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if str(q) not in sys.path:
        sys.path.insert(0, str(q))
    cwd = os.getcwd()
    os.chdir(q)
    try:
        import render_fun
        k = ORDER.index(key) if key in ORDER else 0
        v = dict(chat=key, chat_data=bank.CHATS[key], seed=7700 + k, music=en_chats.MUSIC[k % len(en_chats.MUSIC)],
                 theme="imsg", fast=True, hook=_hook(key), mark="TEXTING FAILS", font_size=60,
                 online="", typing="", ask=ASK, labels=en_chats.UI["labels"],
                 bg_video=str(BG), bg_ss=(k * 5.3) % 30, **LAYOUT)
        return render_fun.render_chat(v, str(dest), log)
    finally:
        os.chdir(cwd)


if __name__ == "__main__":
    qd = Path(sys.argv[1]).resolve()
    for key in sys.argv[2:] or ORDER[:1]:
        render_one(key, BASE / "out_chat" / f"split_{key}.mp4", qd)
