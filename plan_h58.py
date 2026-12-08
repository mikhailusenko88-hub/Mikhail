"""H58 (08.12.2026, проверка каналов по просьбе Михаила): формат H56/H57 продолжается на дни 37–66 (11.12.2026 — 09.01.2027).
Михаил 08.12: «проверь… где что ещё не хватает, может дополним… ролики заготовим заранее». Переписки и анекдоты
были расписаны только по 10.12 — с 11.12 канал вернулся бы к одним карточкам.

  09:00 — карточка «5 мыслей» (H35, как стоит)
  11:30 — переписка №2 (новая запись, имя dDD_4C_<ключ>)
  14:00 — анекдот дня (вместо «трёх мыслей», имя dDD_2J_<ключ>)
  19:00 — переписка (вместо карточки, имя dDD_3C_<ключ>)

Новогодние переписки и анекдоты стоят на свои даты (31.12, 1.01 и т. д.). В один день — разные собеседники.
Бот выходит в 4 слота до 09.01.2027 (quotes_bot.SLOTS4_UNTIL).

  python3 plan_h58.py           — правит schedule_30d.json (прежние записи — в поле "was58", вставки — "h58": true)
  python3 plan_h58.py --back    — вернуть как было (потом deploy_quotes.sh)
"""
import json
import sys

from fun_bank import CHATS, JOKES
from plan_h35 import PLAN
import re

from plan_h56 import C_TAGS, CHAT_MUSIC, JOKE_MUSIC, J_TAGS, KEEP, joke_text, snap

# день: (переписка 11:30, анекдот 14:00, переписка 19:00)
DAYS = {
    37: ("c_papa_navigator", "j_parikmaher", "c_wife_spisok"),        # 11.12
    38: ("c_babushka_wifi", "j_apteka", "c_drug_dolg"),
    39: ("c_doch_kot", "j_sto_let", "c_muzh_temperatura"),
    40: ("c_tescha_pelmeni", "j_luzha", "c_mama_shapka"),
    41: ("c_nachalnik_otpusk", "j_lyublyu", "c_syn_ocenki"),
    42: ("c_roditeli_kurtka", "j_sobaka", "c_wife_parking"),
    43: ("c_kollega_pizza", "j_zhenilsya", "c_babushka_video"),
    44: ("c_mama_gde", "j_idealnaya", "c_drug_svadba"),
    45: ("c_papa_emoji", "j_dva_blyuda", "c_svekrov"),
    46: ("c_dom_chat", "j_uroki_papa", "c_podarok"),                 # 20.12
    47: ("c_taksi", "j_kasha", "c_papa_girlyanda"),
    48: ("c_babushka_layki", "j_papa_dm", "c_mama_ng"),
    49: ("c_roditeli_podarok", "j_santehnik", "c_elka"),
    50: ("c_nachalnik_pizhama", "j_konfety", "c_syn_dedmoroz"),
    51: ("c_doch_procenty", "j_dedmoroz_chasy", "c_wife_oboi"),
    52: ("c_rabota_31", "j_kolbasa", "c_sosed_elka"),
    53: ("c_papa_mashina", "j_bessonnica", "c_korporativ"),
    54: ("c_babushka_pirozhki", "j_babushka_otprosilsya", "c_olivie"),
    55: ("c_mama_otkrytki", "j_skolko_stoit", "c_semya_ng"),
    56: ("c_papa_domoy", "j_kalendar", "c_wife_hleb31"),               # 30.12
    57: ("c_babushka_zaranee", "j_bez_podarkov", "c_muzh_salat"),     # 31.12
    58: ("c_semya_kot", "j_plany", "c_mama_1jan"),                     # 01.01
    59: ("c_tescha_salat", "j_pohudet", "c_muzh_druzya"),
    60: ("c_ded_dacha", "j_pyaterka", "c_wife_dieta"),
    61: ("c_drug_zal", "j_trenazher", "c_doch_prava"),
    62: ("c_sosed_signal", "j_afrika", "c_mama_banki"),
    63: ("c_muzh_ryba", "j_tort", "c_vypuskniki"),
    64: ("c_divan", "j_lavochka", "c_wife_vyezzhayu"),                 # 07.01
    65: ("c_syn_diskriminant", "j_kanikuly", "c_wife_spish"),
    66: ("c_muzh_moloko", "j_navigator2", "c_sestra_zaryadka"),       # 09.01
}
SCENES = ["winter_village", "frost_window", "xmas_tree", "bullfinches", "cabin", "street_lamp",
          "frozen_lake", "moon_forest", "candle", "winter"]
TIME4, SLOT4 = "11:30", 4
ASK = "Узнал себя? Напиши в комментариях"


def chat_text(key):
    """Текст переписки для описания; в групповом чате у чужих сообщений — имя отправителя."""
    c = CHATS[key]
    out = []
    for m in c["msgs"]:
        t = re.sub(r"\s*:[a-z]+:", "", m[1]).strip()
        out.append(f"{'Я' if m[0] == 'me' else (m[2] if len(m) > 2 else c['who'])}: {t}")
    return "\n".join(out)


def chat_fields(ch, n, day, slot):
    return dict(kind="chat", chat=ch, music=CHAT_MUSIC[(day + slot) % 3], seed=n + 5800,
                name=f"d{day:02d}_{slot}C_{ch[2:]}", title=f"{CHATS[ch]['title']} #shorts"[:100], ask=ASK,
                description=("Переписка, в которой многие узнают себя 🙂\n\n" + chat_text(ch)
                             + "\n\nУзнал себя? Напиши в комментариях 👇\n\n" + C_TAGS))


def check():
    used_c = [c for a, _, b in DAYS.values() for c in (a, b)]
    used_j = [j for _, j, _ in DAYS.values()]
    assert len(set(used_c)) == len(used_c), "переписка повторяется"
    assert len(set(used_j)) == len(used_j), "анекдот повторяется"
    for d, (a, j, b) in DAYS.items():
        assert a in CHATS and b in CHATS and j in JOKES, d
        assert CHATS[a]["who"] != CHATS[b]["who"], f"день {d}: один собеседник дважды"


def apply(videos):
    if any(v.get("h58") for v in videos):
        return 0
    videos.sort(key=lambda v: v["n"])
    out, shift = [], 0
    for v in videos:
        v["n"] += shift
        d = v["day"]
        if d in DAYS and v["slot"] in (2, 3):
            a, jk, b = DAYS[d]
            v["was58"] = snap(v)
            for k in KEEP:
                v.pop(k, None)
            if v["slot"] == 2:
                v.update(kind="joke", joke=jk, scenes=[SCENES[d % len(SCENES)]], music=JOKE_MUSIC[d % 3],
                         seed=v["n"] + 5800, name=f"d{d:02d}_2J_{jk[2:]}", title=f"{JOKES[jk]['title']} #shorts"[:100],
                         description=("Анекдот дня от «Живых строк» — улыбнись!\n\n" + joke_text(jk)
                                      + "\n\nЗнаешь смешнее? Пиши в комментариях 👇\n\n" + J_TAGS))
            else:
                v.update(chat_fields(b, v["n"], d, 3))
        out.append(v)
        if d in DAYS and v["slot"] == 1:
            shift += 1
            n = v["n"] + 1
            e = dict(n=n, day=d, slot=SLOT4, date=v["date"], time=TIME4, h58=True)
            e.update(chat_fields(DAYS[d][0], n, d, 4))
            out.append(e)
    videos[:] = out
    return shift


def back(videos):
    ins = sorted(v["n"] for v in videos if v.get("h58"))
    keep = [v for v in videos if not v.get("h58")]
    for v in keep:
        if "was58" in v:
            w = v.pop("was58")
            for k in KEEP:
                v.pop(k, None)
            v.update(w)
        v["n"] -= sum(1 for x in ins if x < v["n"])
    videos[:] = sorted(keep, key=lambda v: v["n"])
    return len(ins)


if __name__ == "__main__":
    check()
    videos = json.loads(PLAN.read_text(encoding="utf-8"))
    if "--back" in sys.argv:
        n = back(videos)
        PLAN.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
        sys.exit(print(f"вернул как было, убрал вставок: {n}"))
    n = apply(videos)
    PLAN.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"вставил переписок 11:30: {n}")
    for v in videos:
        if v["day"] in (37, 57, 58, 66, 67):
            print(v["n"], v["date"], v["time"], v.get("kind", "три мысли"), v["name"], "|", v["title"])
