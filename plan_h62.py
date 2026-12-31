"""H62 (31.12.2026, Михаил: «пополни весь банк… ещё на 30 дней»): дни 79–90 (22.01–02.02.2027): 14:00 и 19:00 —
переписки вместо карточек (новые из fun_bank, блок «c3_»). Карточки набирают в десятки раз меньше переписок.
09:00 — как стоит. В один день — разные собеседники. Номера записей "n" не меняются.
  python3 plan_h62.py         — правит schedule_30d.json
  python3 plan_h62.py --back  — вернуть карточки (потом deploy_quotes.sh на сервере)
"""
import json
import sys
from pathlib import Path

from fun_bank import CHATS
from plan_h56 import KEEP, snap
from plan_h58 import chat_fields

PLAN = Path(__file__).with_name("schedule_30d.json")
DAYS = {
    79: ("c3_papa_smajliki2", "c3_sosedka_sahar"), 80: ("c3_babushka_gde_vnuk", "c3_zhena_k_chayu"),
    81: ("c3_mama_novyj_telefon", "c3_doch_soskuchilas"), 82: ("c3_roditelskij_chat_utrom", "c3_muzh_mandariny2"),
    83: ("c3_mama_44", "c3_seryoga_rybalka"), 84: ("c3_babushka_lajk", "c3_muzh_stirka"),
    85: ("c3_mama_gde_ty", "c3_tescha_pelmeni"), 86: ("c3_papa_golosovoe", "c3_zhena_den"),
    87: ("c3_doch_dnevnik", "c3_ded_tv"), 88: ("c3_sosedka_kot", "c3_babushka_internet2"),
    89: ("c3_mama_zvonok_noch", "c3_muzh_remont"), 90: ("c3_tetya_kogda_svadba", "c3_papa_navigator"),
}


def check(videos):
    used = {v["chat"] for v in videos if v.get("kind") == "chat" and "was62" not in v}
    keys = [k for p in DAYS.values() for k in p]
    assert len(set(keys)) == len(keys), "переписка повторяется"
    for d, (a, b) in DAYS.items():
        assert a in CHATS and b in CHATS, (a, b)
        assert a not in used and b not in used, (a, b)
        assert CHATS[a]["who"] != CHATS[b]["who"], f"день {d}: собеседник повторяется"


def apply(videos):
    n = 0
    for v in videos:
        if v["day"] in DAYS and v["slot"] in (2, 3) and v.get("kind") != "chat" and "was62" not in v:
            v["was62"] = snap(v)
            for k in KEEP:
                v.pop(k, None)
            v.update(chat_fields(DAYS[v["day"]][v["slot"] - 2], v["n"], v["day"], v["slot"]))
            n += 1
    return n


def back(videos):
    n = 0
    for v in videos:
        if "was62" in v:
            w = v.pop("was62")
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
    print("вернул карточек:" if "--back" in sys.argv else "поставил переписок:", n)
