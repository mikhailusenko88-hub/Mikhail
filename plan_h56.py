"""H56 (02.12.2026, просьба Михаила): три разных формата в день — дни 30–36 (04.12 — 10.12.2026).
Михаил: «одну в день как есть формат, второе — юмористические шутки, третье — как будто сообщения пишут друг другу».

  09:00 — карточка (как сейчас): на эту неделю — «5 привычек / правил» H54 (раньше стояли в 19:00; тот же ролик dDD_3L)
  14:00 — «анекдот дня» (render_fun.py, "kind": "joke", имя dDD_2J) — вместо старого вида «три мысли», самого слабого слота
  19:00 — «переписка» (render_fun.py, "kind": "chat", имя dDD_3C) — вечерний пик зрителей (Studio, 17–21 МСК)

Мерка (итог 11.12): просмотры за 24 ч и «просмотрено» новых форматов против прошлой недели в тех же слотах
(14:00 — старый вид, 19:00 — карточки H47).

  python3 plan_h56.py            — переписывает записи дней 30–36 в schedule_30d.json (прежняя запись — в поле "was56")
  python3 plan_h56.py --back N   — откат с дня N; потом обновить план на сервере (deploy_quotes.sh)
"""
import json
import sys

from fun_bank import CHATS, JOKES
from plan_h35 import PLAN

DAYS = range(30, 37)
# день: (анекдот, акварель под ним, переписка)
WEEK = {30: ("j_fishing", "sunrise", "c_mama"), 31: ("j_drill", "dunes", "c_wife"),
        32: ("j_compromise", "lavender", "c_papa"), 33: ("j_camera", "rain_window", "c_babushka"),
        34: ("j_alarm", "night", "c_boss"), 35: ("j_mother_in_law", "sunrise", "c_friend"),
        36: ("j_phone", "dunes", "c_daughter")}
JOKE_MUSIC = ["cozy_clarinet", "orch_lullaby", "orch_lydian"]
CHAT_MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]
J_TAGS = "#анекдот #юмор #смешно #жиза #анекдотдня #шутки #shorts"
C_TAGS = "#переписка #юмор #жиза #семья #смешно #приколы #shorts"
KEEP = ("kind", "quotes", "items", "header", "ask", "scenes", "music", "music_was", "seed", "title", "description",
        "name", "was", "joke", "chat")


def snap(v):
    return {k: v[k] for k in KEEP if k in v}


def joke_text(key):
    j = JOKES[key]
    return "\n".join(j["lines"] + [j["punch"]])


def chat_text(key):
    c = CHATS[key]
    me = "Я"
    out = []
    for side, t in c["msgs"]:
        t = t
        for e in (":heart:", ":angry:", ":think:", ":tree:", ":love:", ":smile:", ":ok:"):
            t = t.replace(e, "").strip()
        out.append(f"{me if side == 'me' else c['who']}: {t}")
    return "\n".join(out)


def apply(videos):
    by = {(v["day"], v["slot"]): v for v in videos}
    for d in DAYS:
        s1, s2, s3 = by[(d, 1)], by[(d, 2)], by[(d, 3)]
        if "was56" in s1:
            continue
        card = snap(s3)                     # карточка H54 (dDD_3L) — в 09:00
        assert card.get("kind") == "list" and card.get("items"), f"день {d}: в 19:00 нет карточки H54"
        jk, scene, ch = WEEK[d]
        for v in (s1, s2, s3):
            v["was56"] = snap(v)
            for k in KEEP:
                v.pop(k, None)
        s1.update(card)
        s2.update(kind="joke", joke=jk, scenes=[scene], music=JOKE_MUSIC[d % 3], seed=s2["n"] + 5600,
                  name=f"d{d:02d}_2J", title=f"{JOKES[jk]['title']} #shorts"[:100],
                  description=("Анекдот дня от «Живых строк» — улыбнись!\n\n" + joke_text(jk)
                               + "\n\nЗнаешь смешнее? Пиши в комментариях 👇\n\n" + J_TAGS))
        s3.update(kind="chat", chat=ch, music=CHAT_MUSIC[d % 3], seed=s3["n"] + 5600,
                  name=f"d{d:02d}_3C", title=f"{CHATS[ch]['title']} #shorts"[:100],
                  ask="Узнал себя? Напиши в комментариях",
                  description=("Переписка, в которой многие узнают себя 🙂\n\n" + chat_text(ch)
                               + "\n\nУзнал себя? Напиши в комментариях 👇\n\n" + C_TAGS))
    return videos


def back(videos, frm):
    n = 0
    for v in videos:
        if v["day"] >= frm and "was56" in v:
            w = v.pop("was56")
            for k in KEEP:
                v.pop(k, None)
            v.update(w)
            n += 1
    return n


if __name__ == "__main__":
    videos = json.loads(PLAN.read_text(encoding="utf-8"))
    if "--back" in sys.argv:
        frm = int(sys.argv[sys.argv.index("--back") + 1])
        n = back(videos, frm)
        PLAN.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
        sys.exit(print(f"вернул прежние ролики: {n} записей с дня {frm}"))
    apply(videos)
    PLAN.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
    for v in videos:
        if v["day"] in DAYS:
            print(v["date"], v["time"], v.get("kind", "три мысли"), v["name"], "|", v["title"])
