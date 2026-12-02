# Открывается ли страница с точек check-host.net в разных странах (сначала Россия и Казахстан).
# Список адресов — url_from.txt (строки без #), отчёт — status/url_from.txt. Адрес сервера в отчёт не пишем.
import json, time, urllib.request, urllib.parse, re
H = {"Accept": "application/json", "User-Agent": "srv-check"}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30) as r:
        return json.load(r)
urls = [l.strip() for l in open("url_from.txt", encoding="utf-8") if l.strip() and not l.startswith("#")]
for u in urls:
    q = urllib.parse.urlencode({"host": u, "max_nodes": 100})
    try:
        req = get(f"https://check-host.net/check-http?{q}")
    except Exception as e:
        print(f"## {u}: check-host не ответил ({e})\n"); continue
    nodes, rid, res = req.get("nodes", {}), req.get("request_id"), {}
    for _ in range(14):
        time.sleep(5)
        try: res = get(f"https://check-host.net/check-result/{rid}")
        except Exception: continue
        if res and all(v is not None for v in res.values()): break
    rows = []
    for n, info in nodes.items():
        cc, city = info[0].upper(), info[2]
        v = res.get(n)
        x = v[0] if v and v[0] else None
        if v is None: s = "нет данных"
        elif x and len(x) > 3 and x[0] == 1: s = f"ОК {x[3]} за {x[1]:.1f} с"
        else: s = f"НЕТ ({x[2] if x and len(x) > 2 else '?'})"
        rows.append(({"RU": 0, "KZ": 1}.get(cc, 2), cc, city, s))
    print(f"## {re.sub(r'//[0-9.]+', '//<адрес>', u)}")
    for _, cc, city, s in sorted(rows):
        print(f"- {cc} {city}: {s}")
    print()
