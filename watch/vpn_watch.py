# vpn-watch: не заблокирован ли в России вход VPN. Запускается GitHub по расписанию (ветка main, .github/workflows/vpn-watch.yml),
# работает с веткой dns. Пробы Globalping из России + для сравнения из Европы, TCP к порту 22 сервера.
# Два провала подряд (Россия не достаёт, Европа достаёт) и swap.txt = off  →  пишем в swap.txt «on»:
# сервер раз в 5 минут читает swap.txt и сам переходит на второй адрес (vpn-swap on). Обратно сам НЕ переключает.
import json, time, os, datetime, urllib.request, urllib.error

API = "https://api.globalping.io/v1"
ENTRY, SECOND = "206.168.213.210", "103.177.249.102"
STATUS, STATE, FLAG = "status/watch.txt", "status/watch-state.json", "swap.txt"
NEED_FAILS = 2

def req(url, data=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data else None,
                               headers={"Content-Type": "application/json", "User-Agent": "vpn-watch"})
    with urllib.request.urlopen(r, timeout=30) as f:
        return json.loads(f.read().decode())

def tcp(target, port=22):
    m = req(API + "/measurements", {"type": "ping", "target": target,
            "locations": [{"country": "RU", "limit": 14}, {"country": "DE", "limit": 2}, {"country": "SE", "limit": 1}, {"country": "NL", "limit": 1}],
            "measurementOptions": {"packets": 3, "protocol": "TCP", "port": port}})
    res = {}
    for _ in range(40):
        time.sleep(3)
        res = req(f'{API}/measurements/{m["id"]}')
        if res.get("status") != "in-progress":
            break
    ru = [0, 0]; eu = [0, 0]
    for r in res.get("results", []):
        ok = (r["result"].get("stats") or {}).get("rcv", 0) > 0
        b = ru if r["probe"].get("country") == "RU" else eu
        b[0] += ok; b[1] += 1
    return ru, eu

now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=3)
stamp = now.strftime("%Y-%m-%d %H:%M МСК")
st = {"fails": 0, "last_write": ""}
if os.path.exists(STATE):
    try: st.update(json.load(open(STATE)))
    except Exception: pass
flag = (open(FLAG).read().split() or ["off"])[0].lower() if os.path.exists(FLAG) else "off"
target = SECOND if flag == "on" else ENTRY

try:
    ru, eu = tcp(target)
except Exception as e:
    print(f"{stamp}: Globalping не ответил ({e}) — пропускаю"); raise SystemExit(0)

blocked = ru[1] >= 6 and ru[0] <= 1 and eu[0] >= 2
verdict = "НЕ ДОСТАЁТ из России" if blocked else ("из Европы тоже не отвечает — сервер лежит, это не блокировка" if eu[0] < 2 else "доступен")
line = f"{stamp}  вход {target} (swap={flag}): Россия {ru[0]}/{ru[1]}, Европа {eu[0]}/{eu[1]}  →  {verdict}"
print(line)
changed = False
if blocked:
    st["fails"] += 1; changed = True
    if st["fails"] >= NEED_FAILS and flag == "off":
        open(FLAG, "w").write(f"on\n# {stamp}: vpn-watch — вход {ENTRY} из России не достаётся {st['fails']} проверки подряд, переключили на {SECOND}\n")
        line += f"\n{stamp}  →→ swap.txt = on: сервер в течение 5 минут перейдёт на {SECOND}"
    elif flag == "on" and st["fails"] >= NEED_FAILS:
        line += "\n   !! заблокирован и запасной адрес — нужна смена адреса в панели HostUp (Network → Change IP)"
elif st["fails"]:
    st["fails"] = 0; changed = True

# писать файлы только при изменениях или раз в 6 часов, чтобы не засорять историю
last = st.get("last_write") or "1970-01-01 00:00"
stale = (now - datetime.datetime.strptime(last[:16], "%Y-%m-%d %H:%M")).total_seconds() > 6 * 3600
if changed or stale or blocked:
    st["last_write"] = now.strftime("%Y-%m-%d %H:%M")
    os.makedirs("status", exist_ok=True)
    old = open(STATUS, encoding="utf-8").read().splitlines()[-200:] if os.path.exists(STATUS) else []
    open(STATUS, "w", encoding="utf-8").write("\n".join(old + [line]) + "\n")
    json.dump(st, open(STATE, "w"))
