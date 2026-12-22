"""Автомат «Размеры» для «Почему так?» (19.12.2026, Михаил: «Почему так делай что нужно… чтобы бот на автомате делал»).

Каждую ночь workflow pochemu-razmer (ветка main) спрашивает этот скрипт, какие ролики нарисовать:
  python3 razmer_auto.py plan plan.json      → JSON {assign: [...], segments: [...], left: N}
слоты SLOTS на ближайшие DAYS дней, которых ещё нет в plan.json, получают следующие темы из razmer_bank.ORDER.
После сборки роликов:
  python3 razmer_auto.py apply plan.json '<assign JSON>' <папка с A_*.mp4>
дописывает в plan.json записи для собранных роликов и пишет bank_left.txt (сколько тем осталось).
Бот на сервере (fmt_override.py, ветка kz-bot) в 11:00/15:00/19:00 МСК берёт запись своего слота и выкладывает ролик.
"""
import datetime as dt
import json
import os
import sys
from pathlib import Path

import razmer_bank as B

MSK = dt.timezone(dt.timedelta(hours=3))
SLOTS = ["15:00", "19:00"]          # 11:00 — обычные факты бота (для сравнения)
DAYS = 3                            # рисуем на 3 дня вперёд
MAX_PER_RUN = int(os.environ.get("RAZMER_MAX") or 4)   # не больше 4 роликов за запуск (≈20 машин)
LEAD = dt.timedelta(hours=3)        # слот ближе 3 ч не берём — не успеет нарисоваться
SEG = 60                            # кадров на машину (22.12: было 120 — korabli/heops не укладывались в 2 ч 30 мин)


def used_topics(plan):
    return {e["key"][2:] for e in plan if e["key"].startswith("A_")}


def plan_cmd(plan_path, now=None):
    plan = json.loads(Path(plan_path).read_text(encoding="utf-8")) if Path(plan_path).exists() else []
    now = now or dt.datetime.now(MSK)
    taken = {(e["date"], e["time"]) for e in plan}
    free = [t for t in B.ORDER if t not in used_topics(plan)]
    assign = []
    for d in range(DAYS + 1):
        day = (now + dt.timedelta(days=d)).date()
        for s in SLOTS:
            h, m = map(int, s.split(":"))
            at = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=MSK)
            if at < now + LEAD or (day.isoformat(), s) in taken or not free or len(assign) >= MAX_PER_RUN:
                continue
            t = free.pop(0)
            assign.append(dict(topic=t, key=f"A_{t}", date=day.isoformat(), time=s))
    segs = []
    for a in assign:
        n = int(B.layout(a["topic"])["t_end"] * 30)
        for s in range(1, n + 1, SEG):
            segs.append(dict(name=f"{a['key']}__{s:04d}", topic=a["key"], range=f"{s}-{min(n, s + SEG - 1)}"))
    return dict(assign=assign, segments=segs, left=len(free))


def apply_cmd(plan_path, assign, folder):
    p = Path(plan_path)
    plan = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    have = {(e["date"], e["time"]) for e in plan}
    added = []
    for a in assign:
        mp4 = Path(folder) / f"{a['key']}.mp4"
        if not mp4.exists() or mp4.stat().st_size < 300_000 or (a["date"], a["time"]) in have:
            continue
        plan.append(dict(date=a["date"], time=a["time"], key=a["key"], auto=True, **B.meta(a["topic"])))
        added.append(a["key"])
    plan.sort(key=lambda e: (e["date"], e["time"]))
    p.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    left = [t for t in B.ORDER if t not in used_topics(plan)]
    days = len(left) / len(SLOTS)
    Path(folder, "bank_left.txt").write_text(
        f"Тем «Размеров» в запасе: {len(left)} (≈{days:.0f} дн. при {len(SLOTS)} в день)\n"
        f"Последний ролик в плане: {plan[-1]['date'] if plan else '—'}\n" + "\n".join(left) + "\n", encoding="utf-8")
    return added, len(left)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "plan":
        print(json.dumps(plan_cmd(sys.argv[2]), ensure_ascii=False))
    elif cmd == "apply":
        added, left = apply_cmd(sys.argv[2], json.loads(sys.argv[3]), sys.argv[4])
        print("добавлено:", ", ".join(added) or "—", "| тем в запасе:", left)
