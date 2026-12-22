"""H61 (22.12.2026, Михаил: «проверь темы по каналам, доделай, если где меньше чем на месяц»): переписки стояли
до 09.01.2027 (день 66). Дни 67–78 (10–21.01.2027): 14:00 и 19:00 — переписки вместо карточек (новые 24 из fun_bank,
блок H61). 09:00 — как стоит. В один день — разные собеседники. Номера записей "n" не меняются.
  python3 plan_h61.py         — правит schedule_30d.json
  python3 plan_h61.py --back  — вернуть карточки (потом deploy_quotes.sh на сервере)
"""
import json
import sys
from pathlib import Path

from fun_bank import CHATS
from plan_h56 import KEEP, snap
from plan_h58 import chat_fields

PLAN = Path(__file__).with_name("schedule_30d.json")
DAYS = {
    67: ("c_wife_yolka_ubrat", "c_mama_salaty_10"), 68: ("c_nachalnik_posle_prazdnikov", "c_doch_shkola"),
    69: ("c_muzh_vesy", "c_babushka_staryy_ng"), 70: ("c_sestra_dieta_janv", "c_tescha_podarki"),
    71: ("c_drug_sneg", "c_mama_zvonok"), 72: ("c_wife_kartochka", "c_papa_sneg"),
    73: ("c_syn_kanikuly", "c_kollega_obed"), 74: ("c_babushka_subtitry", "c_muzh_spisok_magazin"),
    75: ("c_doch_prazdnik_konchilsya", "c_sosed_remont_janv"), 76: ("c_tescha_vnuki", "c_wife_zarplata_janv"),
    77: ("c_ded_planshet_janv", "c_mama_retsept"), 78: ("c_brat_mashina_janv", "c_nachalnik_pyatnitsa"),
}


def check(videos):
    used = {v["chat"] for v in videos if v.get("kind") == "chat" and "was61" not in v}
    keys = [k for p in DAYS.values() for k in p]
    assert len(set(keys)) == len(keys), "переписка повторяется"
    for d, (a, b) in DAYS.items():
        assert a in CHATS and b in CHATS, (a, b)
        assert a not in used and b not in used, (a, b)
        assert CHATS[a]["who"] != CHATS[b]["who"], f"день {d}: собеседник повторяется"


def apply(videos):
    n = 0
    for v in videos:
        if v["day"] in DAYS and v["slot"] in (2, 3) and v.get("kind") != "chat" and "was61" not in v:
            v["was61"] = snap(v)
            for k in KEEP:
                v.pop(k, None)
            v.update(chat_fields(DAYS[v["day"]][v["slot"] - 2], v["n"], v["day"], v["slot"]))
            n += 1
    return n


def back(videos):
    n = 0
    for v in videos:
        if "was61" in v:
            w = v.pop("was61")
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
