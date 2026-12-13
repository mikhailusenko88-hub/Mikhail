"""H60 (13.12.2026, «2 попробуй» — Михаил): в 09:00 вместо карточки «5 мыслей» — «Если бы классики писали
в мессенджер», дни 40–46 (14–20.12.2026). Карточки досматривали хуже всех роликов канала; классики связывают
переписки (то, что заходит) с тем, с чего начинался канал («Живые строки» — классика).

Номера записей не сдвигаются (бот на сервере идёт по "n"). Прежняя карточка — в поле "was60".
  python3 plan_h60.py           — правит schedule_30d.json
  python3 plan_h60.py --back    — вернуть карточки (потом deploy_quotes.sh на сервере)
Итог недели (~21.12): просмотры, «досмотрели», подписки классиков против карточек 30.11–13.12 и переписок дня.
"""
import json
import sys

from fun_bank import CHATS
from plan_h56 import CHAT_MUSIC, KEEP, snap
from plan_h58 import chat_text

DAYS = {40: "k_tolstoy", 41: "k_pushkin", 42: "k_chekhov", 43: "k_krylov", 44: "k_dostoevsky",
        45: "k_mendeleev", 46: "k_gogol"}
ASK = "Кого из классиков дальше? Пиши в комментариях"
TAGS = "#классики #литература #переписка #юмор #смешнаяпереписка #shorts"


def fields(ch, n, day, slot):
    c = CHATS[ch]
    return dict(kind="chat", chat=ch, music=CHAT_MUSIC[(day + slot) % 3], seed=n + 6600,
                name=f"d{day:02d}_{slot}C_{ch[2:]}", title=f"{c['title']} #shorts"[:100], ask=ASK,
                description=("Если бы классики писали в мессенджер 🙂\n\n" + chat_text(ch)
                             + f"\n\nПо мотивам настоящей истории: {c['fact']}\n\n"
                             "Кого из классиков сделать следующим? Пиши в комментариях 👇\n\n" + TAGS))


def apply(videos):
    n = 0
    for v in videos:
        if v["day"] in DAYS and v["slot"] == 1 and v.get("kind") == "list" and "was60" not in v:
            v["was60"] = snap(v)
            for k in KEEP:
                v.pop(k, None)
            v.update(fields(DAYS[v["day"]], v["n"], v["day"], 1))
            n += 1
    return n


def back(videos):
    n = 0
    for v in videos:
        if "was60" in v:
            w = v.pop("was60")
            for k in KEEP:
                v.pop(k, None)
            v.update(w)
            n += 1
    return n


if __name__ == "__main__":
    assert all(k in CHATS and CHATS[k].get("fact") for k in DAYS.values())
    p = "schedule_30d.json"
    videos = json.load(open(p, encoding="utf-8"))
    n = back(videos) if "--back" in sys.argv else apply(videos)
    json.dump(videos, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(("вернул" if "--back" in sys.argv else "поставил"), n)
