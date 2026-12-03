"""Во сколько выходят детские каналы и какой час выхода им лучше заходит (данные history/kids-*.csv).

  python3 tools/kids_time.py            — отчёт в консоль
  python3 tools/kids_time.py --write    — и в status/kids_report.md
  python3 tools/kids_time.py --days 45  — окно по дате выхода (по умолчанию 30 дней)

1) По каждому каналу: сколько серий (V) и Shorts (S) за окно, главные слоты выхода по МСК и по местному
   времени рынка, дни недели. 2) Сводка: на какие часы МСК приходятся выходы по рынкам.
3) «Индекс часа» — когда у канала накопятся снимки: просмотры ролика через ~24 и ~48 ч, делённые на медиану
   своего канала того же вида (V/S), сгруппированные по часу выхода МСК. Так большой и маленький канал
   сравниваются честно; считается только для каналов, которые выходят в разное время.
"""
import csv
import datetime as dt
import glob
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

MSK = dt.timedelta(hours=3)
LOCAL = {"RU": (3, "МСК"), "EN": (-5, "Нью-Йорк"), "ES": (-6, "Мехико"), "PT": (-3, "Сан-Паулу")}
DOW = "пн вт ср чт пт сб вс".split()


def load():
    vids = {}
    snaps = defaultdict(set)
    for f in sorted(glob.glob("history/kids-*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if not r.get("published_utc"):
                continue
            try:
                p = dt.datetime.fromisoformat(r["published_utc"][:19])
                c = dt.datetime.strptime(r["checked_utc"], "%Y-%m-%d %H:%M")
                v = int(r["views"]) if r["views"] else None
            except ValueError:
                continue
            vids[r["video_id"]] = {"name": r["name"], "market": r["market"], "kind": r["kind"], "pub": p,
                                   "title": r["title"]}
            if v is not None:
                snaps[r["video_id"]].add((c, v))
    return vids, snaps


def at(s, p, hours):
    """Просмотры через hours ч после выхода: по прямой между снимками; None, если снимки далеко."""
    t = p + dt.timedelta(hours=hours)
    prev = (p, 0)
    for c, n in sorted(s):
        if c >= t:
            if (c - t).total_seconds() > 0.35 * hours * 3600 and (t - prev[0]).total_seconds() > 0.35 * hours * 3600:
                return None
            span = (c - prev[0]).total_seconds()
            return round(prev[1] + (n - prev[1]) * (t - prev[0]).total_seconds() / span) if span else n
        prev = (c, n)
    return None


def slot(d):
    m = (d.minute // 15) * 15
    return f"{d.hour:02d}:{m:02d}"


def main():
    days = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 30
    vids, snaps = load()
    if not vids:
        print("нет данных history/kids-*.csv")
        return
    now = max(c for s in snaps.values() for c, _ in s) if snaps else dt.datetime.utcnow()
    since = now - dt.timedelta(days=days)
    by_ch = defaultdict(list)
    for vid, m in vids.items():
        if m["pub"] >= since:
            by_ch[(m["market"], m["name"])].append((vid, m))
    L = [f"# Детские каналы — время выхода (окно {days} дн., данные до {now:%d.%m %H:%M} UTC)", ""]
    L.append("Слот = час:минуты (с точностью 15 мин), «×N» — сколько роликов в этом слоте; дни — по МСК.")
    L.append("")
    agg = defaultdict(Counter)
    for (market, name), items in sorted(by_ch.items()):
        off, tzname = LOCAL.get(market, (0, "UTC"))
        L.append(f"## {name} ({market})")
        for kind, label in (("V", "серии"), ("S", "Shorts")):
            it = [m for _, m in items if m["kind"] == kind]
            if not it:
                continue
            msk = Counter(slot(m["pub"] + MSK) for m in it)
            loc = Counter(slot(m["pub"] + dt.timedelta(hours=off)) for m in it)
            dows = Counter(DOW[(m["pub"] + MSK).weekday()] for m in it)
            for m in it:
                agg[(market, kind)][(m["pub"] + MSK).hour] += 1
            L.append(f"- {label}: {len(it)} за {days} дн. · МСК: " +
                     ", ".join(f"{s}×{n}" for s, n in msk.most_common(3)) +
                     f" · {tzname}: " + ", ".join(f"{s}×{n}" for s, n in loc.most_common(2)) +
                     " · дни: " + " ".join(f"{d}{n}" for d, n in sorted(dows.items(), key=lambda x: DOW.index(x[0]))))
        L.append("")
    L.append("## Сводка: на какой час МСК приходятся выходы (число роликов)")
    L.append("")
    L.append("| рынок · вид | " + " | ".join(f"{h:02d}" for h in range(24)) + " |")
    L.append("|---|" + "---|" * 24)
    for (market, kind), c in sorted(agg.items()):
        L.append(f"| {market} · {kind} | " + " | ".join(str(c.get(h, "")) for h in range(24)) + " |")
    L.append("")
    # индекс часа
    rel = defaultdict(list)
    for (market, name), items in by_ch.items():
        for kind in ("V", "S"):
            vals = []
            for vid, m in items:
                if m["kind"] != kind:
                    continue
                v24 = at(snaps[vid], m["pub"], 24)
                if v24:
                    vals.append((m, v24))
            hours = {(m["pub"] + MSK).hour for m, _ in vals}
            if len(vals) < 4 or len(hours) < 2:
                continue
            med = statistics.median(v for _, v in vals)
            if not med:
                continue
            for m, v in vals:
                rel[(market, kind, (m["pub"] + MSK).hour // 3 * 3)].append(v / med)
    if rel:
        L.append("## Индекс часа: просмотры за 24 ч к медиане своего канала (1.0 = как обычно у канала)")
        L.append("")
        for k in sorted(rel):
            r = rel[k]
            L.append(f"- {k[0]} · {k[1]} · выход {k[2]:02d}–{k[2] + 2:02d} МСК: медиана {statistics.median(r):.2f} (роликов {len(r)})")
        L.append("")
    else:
        L.append("Индекс часа появится, когда у роликов накопятся снимки около 24 ч после выхода (2 снимка в сутки).")
    text = "\n".join(L) + "\n"
    print(text)
    if "--write" in sys.argv:
        Path("status").mkdir(exist_ok=True)
        Path("status/kids_report.md").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
