"""H57 (04.12.2026, просьба Михаила): вторая «переписка» в день — дни 31–36 (05.12 — 10.12.2026).
Михаил: «давай сделаем две переписки, интересный формат подбирай, они, видишь, как заходят… или сделаем 4 публикации в день».
Сделано 4 в день — ничего не убираем: карточка, анекдот и вечерняя переписка остаются как в H56.

  09:00 — карточка (H54)
  11:30 — переписка №2 (новая, имя dDD_4C_<ключ>)
  14:00 — анекдот дня
  19:00 — переписка (H56)

Основание — снимок Studio 4.12 (цифры только в документе проекта): переписки смотрят и досматривают лучше
всех форматов канала, анекдот — второй, карточки — слабее. Частота выкладки на первую партию показов не влияет,
если ролики не идут пачкой (промежутки здесь 2,5 ч и больше). Бот выходит в 4 слота только 05–10.12 (quotes_bot.SLOTS4_FROM/UNTIL), потом снова 3.

  python3 plan_h57.py           — вставляет записи 11:30 в дни 31–36 schedule_30d.json, номера n дальше сдвигаются
  python3 plan_h57.py --back    — убрать вставленные записи и вернуть номера (потом deploy_quotes.sh)
"""
import json
import sys

from fun_bank import CHATS
from plan_h35 import PLAN
from plan_h56 import C_TAGS, CHAT_MUSIC, chat_text

TIME = "11:30"
SLOT = 4
# день: переписка в 11:30 (вечерняя 19:00 — в plan_h56.WEEK; в один день не ставим две переписки с одним собеседником)
SECOND = {31: "c_mama_holodec", 32: "c_roditeli", 33: "c_godovshina", 34: "c_tescha", 35: "c_sosed", 36: "c_muzh"}


def apply(videos):
    if any(v.get("h57") for v in videos):
        return 0
    videos.sort(key=lambda v: v["n"])
    out, shift = [], 0
    for v in videos:
        v["n"] += shift
        out.append(v)
        if v["day"] in SECOND and v["slot"] == 1:
            ch = SECOND[v["day"]]
            n = v["n"] + 1
            shift += 1
            out.append(dict(n=n, day=v["day"], slot=SLOT, date=v["date"], time=TIME, h57=True,
                            kind="chat", chat=ch, music=CHAT_MUSIC[(v["day"] + 1) % 3], seed=n + 5700,
                            name=f"d{v['day']:02d}_4C_{ch[2:]}", title=f"{CHATS[ch]['title']} #shorts"[:100],
                            ask="Узнал себя? Напиши в комментариях",
                            description=("Переписка, в которой многие узнают себя 🙂\n\n" + chat_text(ch)
                                         + "\n\nУзнал себя? Напиши в комментариях 👇\n\n" + C_TAGS)))
    videos[:] = out
    return shift


def back(videos):
    keep = sorted((v for v in videos if not v.get("h57")), key=lambda v: v["n"])
    removed = len(videos) - len(keep)
    first = min((v["n"] for v in videos if v.get("h57")), default=None)
    if first is None:
        return 0
    for v in keep:
        if v["n"] > first:
            v["n"] -= sum(1 for w in videos if w.get("h57") and w["n"] < v["n"])
    videos[:] = keep
    return removed


if __name__ == "__main__":
    videos = json.loads(PLAN.read_text(encoding="utf-8"))
    if "--back" in sys.argv:
        n = back(videos)
        PLAN.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
        sys.exit(print(f"убрал вставленные переписки 11:30: {n}"))
    n = apply(videos)
    PLAN.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"вставил переписок 11:30: {n}")
    for v in videos:
        if v["day"] in SECOND:
            print(v["n"], v["date"], v["time"], v.get("kind", "три мысли"), v["name"], "|", v["title"])
