"""Детские каналы из kids.txt: время выхода и просмотры из RSS (последние 15 роликов канала).

Вызывается из yt_check.py (полный ежедневный обход, вечерний запуск или строка «kids» в request.txt).
Пишет history/kids-ГГГГ-ММ.csv (снимок на каждый запуск) и status/kids/last.json, затем отчёт
status/kids_report.md (tools/kids_time.py). Только чтение открытых данных.
"""
import csv
import json
import re
import time
from pathlib import Path

FIELDS = ["checked_utc", "market", "name", "channel_id", "video_id", "published_utc", "views", "kind", "title"]


def read_kids(path="kids.txt"):
    out = []
    p = Path(path)
    if not p.exists():
        return out
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 2)
        if len(parts) == 3 and parts[0].startswith("UC"):
            out.append(tuple(parts))
    return out


def parse(xml):
    rows = []
    for e in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        def g(rx):
            m = re.search(rx, e, re.S)
            return m.group(1) if m else ""
        link = g(r'<link rel="alternate" href="([^"]+)"')
        rows.append({
            "video_id": g(r"<yt:videoId>([^<]+)"),
            "published_utc": g(r"<published>([^<]+)")[:19],
            "views": g(r'<media:statistics views="(\d+)"'),
            "kind": "S" if "/shorts/" in link else "V",
            "title": g(r"<title>([^<]*)").replace("&amp;", "&")[:120],
        })
    return rows


def run(get, log, now_dt):
    kids = read_kids()
    if not kids:
        return 0
    stamp = now_dt.strftime("%Y-%m-%d %H:%M")
    hist = Path("history")
    hist.mkdir(exist_ok=True)
    f = hist / f"kids-{now_dt:%Y-%m}.csv"
    new = not f.exists()
    last, ok = {}, 0
    with f.open("a", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            w.writeheader()
        for cid, market, name in kids:
            st, xml = get(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}")
            if st != 200 or not xml:
                time.sleep(3)
                st, xml = get(f"https://www.youtube.com/feeds/videos.xml?playlist_id=UU{cid[2:]}")
            rows = parse(xml) if st == 200 and xml else []
            last[name] = {"market": market, "id": cid, "http": st, "n": len(rows)}
            for r in rows:
                w.writerow({"checked_utc": stamp, "market": market, "name": name, "channel_id": cid, **r})
            ok += bool(rows)
            time.sleep(1.2)
    out = Path("status") / "kids"
    out.mkdir(parents=True, exist_ok=True)
    (out / "last.json").write_text(json.dumps({"checked": stamp, "ok": ok, "total": len(kids), "channels": last},
                                              ensure_ascii=False, indent=1), encoding="utf-8")
    log.append(f"kids: RSS {ok}/{len(kids)} каналов")
    try:
        import subprocess, sys
        subprocess.run([sys.executable, "tools/kids_time.py", "--write"], timeout=120, check=False)
    except Exception as e:  # noqa: BLE001
        log.append(f"ERR kids_time {e}")
    return ok
