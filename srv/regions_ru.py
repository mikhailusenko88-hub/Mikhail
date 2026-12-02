# Доступен ли сервер из разных регионов России: Globalping (пробы у людей и в дата-центрах по всей РФ).
# TCP-«пинг» на порты 443 и 22 нашего сервера и, для сравнения, соседа по сети Hoster.kz.
import json, time, urllib.request, urllib.error, collections, sys
API = "https://api.globalping.io/v1"
# 02.12.2026: адрес входа не храним в открытом репозитории — берём по имени DuckDNS в момент проверки.
# Порт 22 (SSH) входа; рядом — сайты на выходе :8080: если закрыт только вход, выход это покажет.
import socket as _s
try:
    _ENTRY = _s.gethostbyname("nimble-ibex.duckdns.org")
except Exception as _e:
    print("не узнал адрес входа по имени nimble-ibex.duckdns.org:", _e); sys.exit(1)
TARGETS = [(_ENTRY, 22, "вход :22")]
# 02.12.2026: на входе 8080 закрыт (vpn-exit pub) — для сравнения берём сайты на выходе (flagball-arena :8080)
try:
    TARGETS.append((_s.gethostbyname("flagball-arena.duckdns.org"), 8080, "выход :8080 (сайты)"))
except Exception:
    pass

# 01.12.2026: строки «scan: CIDR | имя» в regions.txt — найти в сети живой адрес (порт 443/22, проверка из GitHub)
# и проверить из России его вместо TARGETS: так выбираем сеть для Change IP (не закрыта ли она целиком).
import socket, ipaddress, concurrent.futures as cf
def _live(cidr):
    hosts = [str(h) for h in ipaddress.ip_network(cidr, strict=False).hosts()]
    def chk(ip):
        for p in (443, 22):
            try:
                socket.create_connection((ip, p), timeout=2).close(); return (ip, p)
            except Exception: pass
        return None
    with cf.ThreadPoolExecutor(128) as ex:
        found = [r for r in ex.map(chk, hosts) if r]
    return found
_scan = [l.split(":", 1)[1].strip() for l in open("regions.txt", encoding="utf-8") if l.startswith("scan:")]
if _scan:
    TARGETS = []
    for s_ in _scan:
        cidr, label = [x.strip() for x in (s_.split("|", 1) + [s_])[:2]]
        f_ = _live(cidr)
        print(f"Сеть {cidr}: живых адресов из GitHub — {len(f_)}" + (f", беру {f_[len(f_)//2][0]}:{f_[len(f_)//2][1]}" if f_ else ""))
        if f_:
            ip_, port_ = f_[len(f_)//2]
            TARGETS.append((ip_, port_, f"{label} {ip_}:{port_}"))

# 02.12.2026: «target: имя или адрес | порт | подпись» в regions.txt — свои цели вместо входа
# (например, сайты на выходе flagball-arena:8080). Имя превращаем в адрес в момент проверки.
_tg = [l.split(":", 1)[1].strip() for l in open("regions.txt", encoding="utf-8") if l.startswith("target:")]
if _tg:
    TARGETS = []
    for s_ in _tg:
        h_, p_, lab_ = [x.strip() for x in (s_.split("|") + ["", ""])[:3]]
        try:
            TARGETS.append((_s.gethostbyname(h_), int(p_), lab_ or f"{h_}:{p_}"))
        except Exception as e_:
            print(f"цель {h_}:{p_} пропущена: {e_}")

def req(url, data=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data else None,
                               headers={"Content-Type": "application/json", "User-Agent": "srv-check"})
    with urllib.request.urlopen(r, timeout=30) as f:
        return json.loads(f.read().decode())

probes = req(API + "/probes")
ru = [p for p in probes if p["location"]["country"] == "RU"]
print(f"Проб Globalping всего: {len(probes)}, в России: {len(ru)}")
cnt = collections.Counter(f'{p["location"]["city"]} — {p["location"].get("network","?")}' for p in ru)
for k, n in sorted(cnt.items()):
    print(f"  {n}× {k}")
sys.stdout.flush()

cities = sorted({p["location"]["city"] for p in ru})
LOC = [{"country": "RU", "city": c, "limit": 1} for c in cities if c not in ("Moscow", "Saint Petersburg")]
LOC += [{"country": "RU", "city": "Moscow", "limit": 4}, {"country": "RU", "city": "Saint Petersburg", "limit": 4}]
magic = [l.split(":",1)[1].strip() for l in open("regions.txt", encoding="utf-8") if l.startswith("magic:")]
if magic:
    LOC = [{"magic": m.split("|")[0].strip(), "limit": int(m.split("|")[1])} for m in magic]
    print("Режим по сетям:", LOC)
print(f"Городов: {len(cities)}, запрашиваю до {sum(l['limit'] for l in LOC)} проб")
rows = collections.defaultdict(dict)
for ip, port, name in TARGETS:
    try:
        m = req(API + "/measurements", {"type": "ping", "target": ip, "locations": LOC,
                                        "measurementOptions": {"packets": 3, "protocol": "TCP", "port": port}})
    except urllib.error.HTTPError as e:
        print(f"{name}: не удалось запустить ({e}) {e.read().decode()[:600]}"); continue
    except Exception as e:
        print(f"{name}: не удалось запустить ({e})"); continue
    for _ in range(40):
        time.sleep(3)
        res = req(f'{API}/measurements/{m["id"]}')
        if res["status"] != "in-progress":
            break
    for r in res.get("results", []):
        p = r["probe"]; key = f'{p.get("city","?")} ({p.get("state") or p.get("region","")}) — {p.get("network","?")} AS{p.get("asn","")}'
        st = r["result"].get("stats") or {}
        ok = st.get("rcv", 0) > 0
        rows[key][name] = f'ОК {round(st.get("avg") or 0)} мс' if ok else "НЕТ"
    time.sleep(2)

print("\n=== Результат по точкам (регион — сеть: " + " | ".join(t[2] for t in TARGETS) + ")")
yes = 0
for key in sorted(rows):
    v = rows[key]
    vals = [v.get(t[2], "—") for t in TARGETS]
    if any(x.startswith("ОК") for x in vals[:2]): yes += 1
    print(f"{key}: " + " | ".join(vals))
print(f"\nТочек, откуда НАШ сервер открывается: {yes} из {len(rows)}")
for t in TARGETS:
    print(f"  {t[2]}: открыт из {sum(1 for k in rows if rows[k].get(t[2], '').startswith('ОК'))} из {len(rows)}")

# 30.11.2026: режим «mode: http» в regions.txt — проверка, идут ли ДАННЫЕ после соединения (а не только рукопожатие TCP).
# На порт 22 шлём HTTP-запрос: SSH отвечает своим баннером → ошибка разбора («Parse/Expected HTTP») = данные дошли;
# «Timeout» = соединение открылось, но данные режут (так выглядит «заморозка» TCP у провайдера).
if any(l.strip().lower().startswith("mode: http") for l in open("regions.txt", encoding="utf-8")):
    HT = [(TARGETS[0][0], 22, "HTTP", "вход :22 (SSH)", "/")]  # 01.12.2026: вход = первая цель TARGETS
    # 02.12.2026: «http: имя | порт | путь | подпись» — настоящая страница; «Timeout» при открытом TCP = данные режут
    _ht = [l.split(":", 1)[1].strip() for l in open("regions.txt", encoding="utf-8") if l.startswith("http:")]
    if _ht:
        HT = []
        for s_ in _ht:
            h_, p_, path_, lab_ = [x.strip() for x in (s_.split("|") + ["", "", ""])[:4]]
            try:
                HT.append((_s.gethostbyname(h_), int(p_), "HTTP", lab_ or f"{h_}:{p_}{path_}", path_ or "/"))
            except Exception as e_:
                print(f"http-цель {h_} пропущена: {e_}")
    hrows = collections.defaultdict(dict)
    for ip, port, proto, name, path in HT:
        try:
            m = req(API + "/measurements", {"type": "http", "target": ip, "locations": LOC,
                    "measurementOptions": {"port": port, "protocol": proto, "request": {"method": "GET", "path": path}}})
        except urllib.error.HTTPError as e:
            print(f"{name}: http не запустился ({e}) {e.read().decode()[:400]}"); continue
        except Exception as e:
            print(f"{name}: http не запустился ({e})"); continue
        for _ in range(40):
            time.sleep(3)
            res = req(f'{API}/measurements/{m["id"]}')
            if res["status"] != "in-progress":
                break
        for r in res.get("results", []):
            p = r["probe"]; key = f'{p.get("city","?")} — {p.get("network","?")} AS{p.get("asn","")}'
            rr = r["result"]; code = rr.get("statusCode"); raw = (rr.get("rawOutput") or "").replace("\n", " ")[:70]
            t = (rr.get("timings") or {}).get("total")
            hrows[key][name] = f"код {code}" if code else (raw or rr.get("status", "?"))
            if t: hrows[key][name] += f" ({t} мс)"
        time.sleep(2)
    print("\n=== Данные после соединения (http): " + " | ".join(h[3] for h in HT))
    for key in sorted(hrows):
        print(f"{key}: " + " | ".join(hrows[key].get(h[3], "—") for h in HT))
