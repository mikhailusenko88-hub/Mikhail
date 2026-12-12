"""H59 (12.12.2026, «да» Михаила): в 14:00 вместо анекдота — третья переписка, дни 39–66 (13.12.2026 — 09.01.2027).
Анекдот 14:00 досматривали хуже всех роликов канала, переписки — заметно лучше.

  09:00 — карточка «5 мыслей» (как стоит)
  11:30 — переписка (H58)
  14:00 — переписка (новая, имя dDD_2C_<ключ>; прежний анекдот — в поле "was59")
  19:00 — переписка (H58)

В один день — три разных собеседника. Номера записей не сдвигаются (бот на сервере идёт по "n").
  python3 plan_h59.py           — правит schedule_30d.json
  python3 plan_h59.py --back    — вернуть анекдоты (потом deploy_quotes.sh на сервере)
"""
import json
import sys

from fun_bank import CHATS
from plan_h35 import PLAN
from plan_h56 import KEEP, snap
from plan_h58 import DAYS as D58, chat_fields

DAYS = {
    39: "c_kurier", 40: "c_brat_pristavka", 41: "c_tetya_nevesta", 42: "c_ded_caps", 43: "c_muzh_stirka",
    44: "c_doch_soskuchilas", 45: "c_kollega_subbota", 46: "c_mama_telefon", 47: "c_babushka_foto",
    48: "c_drug_pereezd", 49: "c_wife_kofemashina", 50: "c_sosedka_sol", 51: "c_muzh_mandariny",
    52: "c_babushka_sviter", 53: "c_tescha_banki_vezet", 54: "c_syn_spisok", 55: "c_muzh_okna",
    56: "c_sestra_plate", 57: "c_nachalnik_31", 58: "c_drug_divan", 59: "c_doch_sobaka", 60: "c_papa_video",
    61: "c_mama_ochki", 62: "c_wife_shuba", 63: "c_babushka_poel", 64: "c_muzh_uzhin", 65: "c_drug_bystro",
    66: "c_tescha_banki_vernut",
}


def check(videos):
    used = {v["chat"] for v in videos if v.get("kind") == "chat"}
    keys = list(DAYS.values())
    assert len(set(keys)) == len(keys), "переписка повторяется"
    for d, k in DAYS.items():
        assert k in CHATS, k
        assert k not in used, f"{k} уже в плане"
        a, _, b = D58[d]
        assert CHATS[k]["who"] not in (CHATS[a]["who"], CHATS[b]["who"]), f"день {d}: собеседник повторяется"


def apply(videos):
    n = 0
    for v in videos:
        if v["day"] in DAYS and v["slot"] == 2 and v.get("kind") == "joke" and "was59" not in v:
            v["was59"] = snap(v)
            for k in KEEP:
                v.pop(k, None)
            v.update(chat_fields(DAYS[v["day"]], v["n"], v["day"], 2))
            n += 1
    return n


def back(videos):
    n = 0
    for v in videos:
        if "was59" in v:
            w = v.pop("was59")
            for k in KEEP:
                v.pop(k, None)
            v.update(w)
            n += 1
    return n


if __name__ == "__main__":
    videos = json.loads(PLAN.read_text(encoding="utf-8"))
    if "--back" in sys.argv:
        n = back(videos)
    else:
        check(videos)
        n = apply(videos)
    PLAN.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
    print("вернул анекдотов:" if "--back" in sys.argv else "поставил переписок в 14:00:", n)
