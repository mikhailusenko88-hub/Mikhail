"""Один запуск на GitHub для канала «Kim yutadi?»: гонка → YouTube → таблица сохраняется в ветке uz-race.

Расписание по Ташкенту (UTC+5), 3 ролика в день:
  слот 1 — ~12:00 гонка городов   (Qaysi shahar yutadi?) — вт/чт/сб/вс; пн/ср/пт — вторая гонка машин
  слот 2 — ~16:00 гонка машин     (Qaysi mashina yutadi?)
  слот 3 — ~20:00 гонка футбольных клубов (Qaysi jamoa yutadi?)
Сезон — неделя (пн–вс по Ташкенту): в воскресенье последний заезд темы — ФИНАЛ (топ-8 недели), с понедельника
таблица заново, чемпионы недель сохраняются навсегда (★ у шарика).

request.txt (ручной запуск — поменять и запушить):
  mode:   test (собрать, не выкладывать) | publish (собрать и выложить) | login (вход в канал кодом,
          после входа сразу выкладывается гонка текущего слота) | check (что стоит на канале → status/channel.txt)
  league: auto | cities | cars | clubs
  final:  auto | yes
  mode: comments — только прочитать комментарии и добавить просьбы (без ролика)
  extra:  yes — ещё один ролик прямо сейчас, сверх расписания (то же делает кнопка Run workflow на GitHub)
  league: mass_cars | mass_cities — «1000 ta shar» (с 21.11.2026 по расписанию всегда, пока MASS_ON = True)
          mass_map — «Xarita»: 1000 шариков наполняют карту Узбекистана (H55, слот 2 со 2 по 6.12.2026, MAP_FROM/MAP_UNTIL)
Отчёт всегда в status/last.txt (логи Actions из облака не видно).
"""
import datetime as dt
import json
import os
import random
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path

BASE = Path(__file__).resolve().parent
os.chdir(BASE)
TASH = dt.timezone(dt.timedelta(hours=5))
WORK = Path("/tmp/uz")
LOG = []
SLOTS = {1: ("cities", 14), 2: ("cars", 17), 3: ("clubs", 20), 4: ("cars", 10)}
# 10.12.2026 (Михаил: «Да, время передела»): по «Когда зрители на YouTube» (28 дн.) пик — 14–20 Ташкента (12–18 МСК),
# 22–04 почти никого. Запуски теперь 09:35 / 13:35 / 16:35 / 19:35 Ташкента (07:35 / 11:35 / 14:35 / 17:35 МСК);
# было 07:35 / 11:35 / 15:35 / 19:35. Номера слотов прежние (state.json). Откат: 12 / 16 / 20 / 8 и старые часы в auto_slot.
# 08.12.2026 (Михаил: «4 ролика… каждый по времени разбить», «Да, давай»): утренний слот 4 — 08:00 Ташкента
# (запуск 07:35 = 02:35 UTC ≈ 05:35 МСК). Пик зрителей канала по часам 7–8.12 — 06:00–13:00 Ташкента, второй — 20–23.
# Номер 4, а не сдвиг нумерации: в state.json слоты 1–3 уже записаны по старым часам. Действует с MORNING_FROM,
# чтобы в день включения догонялка не выложила утренний слот днём. Откат: MORNING_FROM = None.
MORNING_FROM = dt.date(2026, 12, 9)
LAST_SLOT = {"cities": 1, "cars": 2, "clubs": 3}           # в воскресенье в этот слот — финал недели
PLAYLIST = {"cities": "Qaysi shahar yutadi? · Гонка городов", "cars": "Qaysi mashina yutadi? · Гонка машин",
            "clubs": "Qaysi jamoa yutadi? · Гонка клубов"}
HANDLE = "@kimyutadi_uz"
CLUBS_OFF = True      # H33: слот 3 без клубов, проверка 5 дней (до 24.11.2026) — медиана слота за 24 ч против 41–132
# 21.11.2026 (Михаил: «да, все 3 слота»): канал переходит на «1000 ta shar» — движок «1000 шарик» с «Білесің бе?»
# (там гонка городов умерла, а «1000 шарик» дал 600–1 040 на ролик). 12:00 и 20:00 Ташкента — машины, 16:00 — города.
# Без таблиц и финалов недели. Проверка H39 — 5 дней: медиана за 24 ч против 82. Откат: MASS_ON = False.
MASS_ON = True
MASS_SLOTS = {0: "cars", 1: "cars", 2: "cities", 3: "cars"}
# H55 (02.12.2026, Михаил: «всё делай»): «1000 ta shar» с 24.11 приелся — «просмотрено» 37–40% → 24–31%, 1.12 без ленты.
# 1) В слоте 2 (13:36 МСК) вместо городов — «Xarita»: шарики наполняют стеклянную карту Узбекистана, на карте метки
#    городов-участников. 5 дней, потом снова города. Цель к 08.12: досмотр выше трети и больше 600 за сутки (города ~300–400 по RSS).
MAP_FROM, MAP_UNTIL = dt.date(2026, 12, 2), dt.date(2026, 12, 6)
# 2) Машин больше: к 20 основным — весь запас из uz_places.CAR_POOL (Sonata, Camry, Moskvich, Volga, Zeekr…);
#    из «больших» (Cobalt, Gentra, Nexia) в заезде одна, в названии — новые и редкие, а не всё время одни и те же.
# H58 (05.12.2026, Михаил: «давай попробуем… туда какую-нибудь переписку на узбекском добавить»): в слоте 3
#    (20:00 Ташкента ≈ 18:00 МСК) с 05 по 10.12 — переписка на узбекском вместо машин (самый слабый вид канала).
#    Ролики собираются при выкладке (uz_chats.render_one), очередь — uz_chats.ORDER. Кончились — слот снова машины.
#    Проверка 11.12: просмотры и «просмотрено» переписок против машин и «Xarita». Откат: CHAT_UNTIL = CHAT_FROM - 1 день.
CHAT_FROM, CHAT_UNTIL, CHAT_SLOT = dt.date(2026, 12, 5), dt.date(2026, 12, 10), 3
# H60 (06.12.2026, Михаил: «Oila chati», «3 переписки в день»): первая узбекская переписка «Oyijon» — 4,7K за сутки
#    (лучший ролик канала, досматривают заметно лучше гонок; гонки — около 1K). Канал переименован в «Oila chati», с 07.12 все три
#    слота — переписки из uz_chat_bank.py, гонок нет. Переписки кончились — слот пропускается (статус «НУЖНЫ ПЕРЕПИСКИ»),
#    гонки не выходят. Проверка 13.12: медиана переписок за 48 ч и досмотр. Откат: CHAT_ALL_FROM = None.
CHAT_ALL_FROM = dt.date(2026, 12, 7)
MASS_BIG = {"cars": ["Cobalt", "Gentra", "Nexia"], "cities": ["Toshkent", "Samarqand"], "map": ["Toshkent", "Samarqand"]}
MASS_BIG_N = 1
PLAYLIST.update({"mass_cars": "1000 ta shar · Qaysi mashina yutadi?", "mass_cities": "1000 ta shar · Qaysi shahar yutadi?",
                 "mass_map": "1000 ta shar · Oʻzbekiston xaritasi", "chat": "Yozishmalar · Переписки"})
MASS_TXT = {
    "cars": {"q": "Qaysi mashina yutadi? Какая машина победит?",
             "desc": ("1000 ta shar — 10 ta mashina. Qaysi mashinaning sharlari kubokka koʻproq tushadi?\n"
                      "1000 шариков — 10 машин. Чьих шариков в кубке окажется больше?\n\n"
                      "Ishtirokchilar / Участники: {list}\n\n"
                      "Sen qaysi mashina tarafdorisan? Izohlarda yoz 👇\n"
                      "А ты за какую машину? Пиши в комментариях 👇\n"
                      "Mashinang yoʻqmi? Yoz — qoʻshamiz! · Нет твоей машины? Напиши — добавим!\n\n"
                      "#uzbekistan #ozbekiston #mashina #cobalt #gentra #1000tashar #гонкашариков #shorts"),
             "tags": ["1000 ta shar", "1000 шариков", "qaysi mashina yutadi", "какая машина победит", "mashina",
                      "chevrolet", "1000 marbles"]},
    "cities": {"q": "Qaysi shahar yutadi? Какой город победит?",
               "desc": ("1000 ta shar — 10 ta shahar. Qaysi shaharning sharlari kubokka koʻproq tushadi?\n"
                        "1000 шариков — 10 городов Узбекистана. Чьих шариков в кубке окажется больше?\n\n"
                        "Ishtirokchilar / Участники: {list}\n\n"
                        "Sen qaysi shahar muxlisisan? Izohlarda yoz 👇\n"
                        "За какой город болеешь? Пиши в комментариях 👇\n"
                        "Shahring yoʻqmi? Yoz — qoʻshamiz! · Нет твоего города? Напиши — добавим!\n\n"
                        "#uzbekistan #ozbekiston #toshkent #samarqand #1000tashar #гонкашариков #shorts"),
               "tags": ["1000 ta shar", "1000 шариков", "qaysi shahar yutadi", "какой город победит",
                        "города узбекистана", "1000 marbles"]},
    "map": {"head": "1000 ta shar xaritada!", "q": "Qaysi shahar yutadi? Какой город победит?",
            "desc": ("1000 ta shar Oʻzbekiston xaritasiga tushadi — 10 ta shahar. Qaysi shaharning sharlari xaritada koʻproq?\n"
                     "1000 шариков падают в карту Узбекистана — 10 городов. Чьих шариков на карте окажется больше?\n\n"
                     "Ishtirokchilar / Участники: {list}\n\n"
                     "Sen qaysi shahar muxlisisan? Izohlarda yoz 👇\n"
                     "За какой город болеешь? Пиши в комментариях 👇\n"
                     "Shahring yoʻqmi? Yoz — qoʻshamiz! · Нет твоего города? Напиши — добавим!\n\n"
                     "#uzbekistan #ozbekiston #xarita #toshkent #samarqand #1000tashar #гонкашариков #shorts"),
            "tags": ["1000 ta shar", "1000 шариков", "oʻzbekiston xaritasi", "карта узбекистана", "qaysi shahar yutadi",
                     "какой город победит", "1000 marbles"]},
}


def slot_league(d, slot):
    """С 10.11.2026 (Studio: города берут 9–295 просмотров, машины и клубы ~1 тыс.): в полдень города идут
    только вт/чт/сб/вс (в воскресенье — финал недели), в пн/ср/пт вместо них вторая гонка машин."""
    if slot == 1 and d.weekday() in (0, 2, 4):
        return "cars"
    if slot == 3 and CLUBS_OFF:
        # H33 (19.11.2026, Михаил: «делай всё, что нужно»): клубы в 20:00 Ташкента — самый слабый слот 4 дня из 5
        # (41–132 просмотра за 24 ч против 132–253 у городов и машин). Вместо них — та лига, которой не было в полдень:
        # пн/ср/пт (в полдень машины) — города, остальные дни — машины. Откат: CLUBS_OFF = False.
        return "cities" if d.weekday() in (0, 2, 4) else "cars"
    return SLOTS[slot][0]


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(f"{dt.datetime.now(TASH):%H:%M:%S} {s}")
    print(s, flush=True)


def write_status(head, extra="", name="last.txt"):
    os.makedirs("status", exist_ok=True)
    with open(f"status/{name}", "w", encoding="utf-8") as f:
        f.write(head + "\n\n" + extra + "\n\n--- журнал (время Ташкента) ---\n" + "\n".join(LOG[-120:]) + "\n")


def git_push(msg, paths):
    subprocess.run(["git", "config", "user.name", "uz-race-bot"])
    subprocess.run(["git", "config", "user.email", "uz-race-bot@users.noreply.github.com"])
    subprocess.run(["git", "add", "-A"] + paths)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        return
    subprocess.run(["git", "commit", "-qm", msg])
    for _ in range(5):
        if subprocess.run(["git", "pull", "-q", "--rebase", "origin", "uz-race"]).returncode == 0 and \
                subprocess.run(["git", "push", "-q", "origin", "HEAD:uz-race"]).returncode == 0:
            return
        time.sleep(5)


def read_request():
    req = {"mode": "publish", "league": "auto", "final": "auto", "date": "auto", "slot": "auto"}
    if os.environ.get("EVENT") == "push" and os.path.exists("request.txt"):
        for line in open("request.txt", encoding="utf-8"):
            line = line.split("#")[0].strip()
            if ":" in line:
                k, v = (x.strip() for x in line.split(":", 1))
                req[k] = v
    if os.environ.get("EVENT") == "workflow_dispatch":
        if os.environ.get("IN_KIND") == "schedule":         # будильник с сервера — как обычный запуск по расписанию
            req.update({"mode": "publish"})
        else:                                               # кнопка «Run workflow» на GitHub — ещё один ролик сейчас
            req.update({"mode": "publish", "extra": "yes", "league": os.environ.get("IN_LEAGUE") or "auto"})
    return req


def due_slot(now, history):
    """Догонялка: самый ранний слот, время которого уже наступило, а ролика ещё нет.
    GitHub иногда пропускает запуск по расписанию — тогда следующий запуск выложит пропущенный."""
    done = {(h.get("date"), h.get("slot")) for h in history}
    cands = []
    if now.hour < 5:                                        # вечерний слот вчера (запуск ушёл за полночь)
        cands.append((now.date() - dt.timedelta(days=1), 3))
    for s, (_, hr) in sorted(SLOTS.items(), key=lambda kv: kv[1][1]):      # по времени суток: 4 (08:00) раньше 1 (12:00)
        if s == 4 and (MORNING_FROM is None or now.date() < MORNING_FROM):
            continue
        start = dt.datetime(now.year, now.month, now.day, hr, tzinfo=TASH) - dt.timedelta(minutes=40)
        if now >= start:
            cands.append((now.date(), s))
    for d, s in cands:
        if (d.isoformat(), s) not in done:
            return d, s
    return None


def auto_slot(now):
    h = now.hour
    if h < 5:
        return now.date() - dt.timedelta(days=1), 3
    if h < 12 and MORNING_FROM is not None and now.date() >= MORNING_FROM:
        return now.date(), 4
    if h < 15:
        return now.date(), 1
    if h < 18:
        return now.date(), 2
    return now.date(), 3


# ---------------- вход в канал (google.com/device) ----------------

def login():
    import requests
    import ytkey
    import yt
    cid, sec = ytkey.app_client()
    r = requests.post("https://oauth2.googleapis.com/device/code", timeout=30,
                      data={"client_id": cid, "scope": "https://www.googleapis.com/auth/youtube"}).json()
    if "device_code" not in r:
        write_status(f"ВХОД: Google не выдал код: {r}", name="login.txt")
        raise SystemExit(f"Google не выдал код: {r}")
    url, code = r.get("verification_url", "https://www.google.com/device"), r["user_code"]
    left = r.get("expires_in", 1800)
    log(f"код {code}, действует {left // 60} мин")
    write_status(f"ВХОД: КОД {code}  ·  открыть {url}  ·  до {dt.datetime.now(TASH) + dt.timedelta(seconds=left):%H:%M} Ташкента",
                 "Открой ссылку, введи код, выбери аккаунт и канал Kim yutadi?, нажми «Разрешить».", name="login.txt")
    git_push(f"ВХОД: код {code}", ["status/login.txt"])
    iv, deadline = r.get("interval", 5), time.time() + left - 5
    while time.time() < deadline:
        time.sleep(iv)
        t = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
            "client_id": cid, "client_secret": sec, "device_code": r["device_code"],
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code"}).json()
        e = t.get("error")
        if e == "authorization_pending":
            continue
        if e == "slow_down":
            iv += 5
            continue
        if "refresh_token" not in t:
            write_status(f"ВХОД НЕ ПОЛУЧИЛСЯ: {t}", name="login.txt")
            raise SystemExit(f"вход не получился: {t}")
        c = yt.channel_info(t["access_token"])
        title, ch_id = c["title"], c["id"]
        why = yt.wrong_channel(c)
        if not why and c["videos"] > 30:
            why = f"на канале «{title}» уже {c['videos']} роликов — это не новый канал"
        if why:
            write_status(f"ВХОД В ДРУГОЙ КАНАЛ: {why} — нужен новый Kim yutadi?, запусти вход ещё раз",
                         name="login.txt")
            raise SystemExit(why)
        ytkey.seal(t["refresh_token"], cid, sec, title, ch_id)
        log(f"вход сделан: «{title}» {c['handle']} ({ch_id}), роликов {c['videos']}")
        write_status(f"ВХОД ОК: канал «{title}» https://www.youtube.com/channel/{ch_id}",
                     yt.channel_report(t["access_token"]), name="login.txt")
        git_push(f"ВХОД ОК: {title}", ["status/login.txt", "login"])
        return True
    write_status("ВХОД: код истёк, никто не ввёл — запусти вход ещё раз", name="login.txt")
    raise SystemExit("код истёк")


# ---------------- сезоны ----------------

CAP = {"cities": 30, "cars": 28, "clubs": 26}       # больше шариков трасса не вмещает красиво


def take_requests(state, yt, log):
    """Новые города и машины из комментариев: узнаём в любом написании, уже участвующих не добавляем второй раз."""
    import race_leagues as RL
    import uz_places as P
    vids = [h["link"].rsplit("/", 1)[-1] for h in state.get("history", []) if h.get("link")]
    try:
        items, err = yt.comments(yt.k.get("channel_id"), vids)
    except Exception as e:  # noqa: BLE001
        log(f"комментарии не прочитались: {str(e)[:150]}")
        return
    if err:
        log(f"комментарии: {err.strip(' ·')}")
    seen = state.setdefault("seen_comments", [])
    seen_set = set(seen)
    fresh = [c for c in items if c[0] not in seen_set][::-1]          # от старых к новым
    rows = []
    for cid, text, _ in fresh:
        seen.append(cid)
        for lg in ("cities", "cars"):
            ls = league_state(state, lg)
            for key in P.find(text, lg):
                have = {e["key"] for e in RL.entries(lg, ls.get("extra"))}
                if key in have:
                    res = "уже есть"
                elif len(have) >= CAP[lg]:
                    q = ls.setdefault("queue", [])
                    res = "в очереди (трасса полная)" if key in q else (q.append(key) or "в очереди (трасса полная)")
                else:
                    ls.setdefault("extra", []).append(key)
                    ls.setdefault("new_pending", []).append(key)
                    res = "ДОБАВЛЕН"
                    log(f"из комментария добавлен: {key} ({lg})")
                rows.append(f"| {dt.datetime.now(TASH):%m-%d %H:%M} | {lg} | {key} | {res} | {text[:60].replace('|', '/')} |")
    state["seen_comments"] = seen[-3000:]
    if fresh:
        log(f"комментариев новых: {len(fresh)}, просьб: {len(rows)}")
    if rows:
        f = Path("status/comments.md")
        old = f.read_text(encoding="utf-8").splitlines()[2:] if f.exists() else []
        f.write_text("| когда | гонка | что | итог | комментарий |\n|---|---|---|---|---|\n" +
                     "\n".join((rows[::-1] + old)[:300]) + "\n", encoding="utf-8")


def league_state(state, key):
    return state.setdefault("leagues", {}).setdefault(key, {"no": 0, "points": {}, "results": []})


def season_id(now):
    y, w, _ = now.isocalendar()
    return f"{y}-W{w:02d}"


def new_season(ls, sid):
    if ls.get("season") == sid:
        return
    if ls.get("season") is not None:
        arch = ls.setdefault("seasons", [])
        top = sorted(ls.get("points", {}).items(), key=lambda kv: -kv[1])[:8]
        arch.append({"season": ls["season"], "top": top, "champion": ls.get("champion")})
        ls["seasons"] = arch[-60:]
        log(f"новая неделя ({sid}): таблица начата заново")
    ls["points"], ls["champion"], ls["season_races"] = {}, None, 0
    ls["season"] = sid


def run_mass(d, slot, theme, mode, yt, state, t0):
    """«1000 ta shar»: один ролик без таблицы и финалов. 10 участников: большие всегда, новые из комментариев,
    остальные — кто реже был в «1000 ta shar»."""
    import race_leagues as RL
    sim = BASE / "mass" / "mass_sim"
    if not sim.exists():
        subprocess.run(["gcc", "-O2", "-o", str(sim), str(BASE / "mass" / "mass_sim.c"), "-lm"], check=True)
    sys.path.insert(0, str(BASE / "mass"))
    import mass_video
    lg = "mass_" + theme
    src = "cities" if theme == "map" else theme                  # карта — те же города
    ms = state.setdefault("mass", {}).setdefault(theme, {"no": 0, "cnt": {}})
    no = ms.get("no", 0) + 1
    rnd = random.SystemRandom()
    ls = league_state(state, src)
    pool = list(ls.get("extra") or [])
    if src == "cars":
        import uz_places as P
        pool += [r[0] for r in P.CAR_POOL]
    by = {e["key"]: e for e in RL.entries(src, pool)}
    cnt = ms.setdefault("cnt", {})
    big_all = [k for k in MASS_BIG[theme] if k in by]
    big = sorted(big_all, key=lambda k: (cnt.get(k, 0), rnd.random()))[:MASS_BIG_N]
    newp = [k for k in ls.get("new_pending", []) if k in by and k not in big][:3]
    rest = [k for k in by if k not in big and k not in newp and k not in big_all]
    rest += [k for k in big_all if k not in big]                 # остальные «большие» — как все, по очереди
    rnd.shuffle(rest)
    rest.sort(key=lambda k: cnt.get(k, 0))
    if src == "cars":         # пополам: основные 20 и запас (иначе новые неделю вытесняли бы привычные машины)
        main = {r_[0] for r_ in RL.CARS}
        a_, b_ = [k for k in rest if k in main], [k for k in rest if k not in main]
        rest = [k for pair in zip(a_, b_) for k in pair] + a_[len(b_):] + b_[len(a_):]
    keys = (big + newp + rest)[:10]
    rnd.shuffle(keys)
    parts = [(by[k]["kk"], by[k]["ru"]) for k in keys]
    WORK.mkdir(parents=True, exist_ok=True)
    out = WORK / f"{d}_{slot}_{lg}{no}.mp4"
    log(f"«1000 ta shar» ({theme}) №{no}: {', '.join(k for k, _ in parts)}")
    geo = [(by[k].get("lat"), by[k].get("lon")) for k in keys] if theme == "map" else None
    info = mass_video.render(out, seed=rnd.randrange(1, 10 ** 9), cities=parts, no=no, log=log, theme=theme, geo=geo)
    size = out.stat().st_size / 1e6
    log(f"ролик готов: {info['duration']:.0f} с, {size:.0f} МБ, сборка {time.time() - t0:.0f} с; "
        f"победил {info['winner']}, топ-3: {', '.join(info['ranking'][:3])}, в кубке {info['in_cup']}")
    T = MASS_TXT[theme]
    # в названии: новые по просьбам, потом те, кто реже был в заездах (названия не повторяются из ролика в ролик)
    named = sorted((k for k, _ in parts), key=lambda k: (k not in newp, cnt.get(k, 0), rnd.random()))[:3]
    head = T.get("head", "1000 ta shar!")
    title = f"{head} {', '.join(named)}… {T['q']} №{no} #shorts"
    if len(title) > 100:
        title = f"{head} {', '.join(named[:2])}… {T['q']} №{no} #shorts"
    if len(title) > 100:
        title = f"{head} {T['q']} №{no} #shorts"
    desc = T["desc"].format(list=", ".join(k for k, _ in parts))
    if newp:
        ru = ", ".join(by[k]["ru"] for k in newp)
        desc = f"🆕 Yangi: {', '.join(newp)} — izohlaringiz boʻyicha! · Новые по вашим комментариям: {ru}\n\n" + desc
    meta = {"title": title, "description": desc, "tags": RL.TAGS_COMMON + T["tags"] + [k for k, _ in parts][:4]}

    if mode != "publish":
        shutil.rmtree("status/test", ignore_errors=True)
        os.makedirs("status/test", exist_ok=True)
        dur = info["duration"]
        for k, ts in enumerate((0.5, dur * 0.3, dur * 0.6, dur - 5.0, dur - 0.5)):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{max(0, ts):.2f}", "-i", str(out),
                            "-frames:v", "1", "-vf", "scale=540:-1", f"status/test/{lg}_{k + 1}.jpg"])
        write_status(f"ТЕСТ ОК: {lg} №{no} собран за {time.time() - t0:.0f} с, {size:.0f} МБ, {info['duration']:.0f} с "
                     f"(не выложен)", json.dumps(meta, ensure_ascii=False, indent=1))
        return

    vid = yt.upload(str(out), meta)
    link = f"https://youtube.com/shorts/{vid}"
    log("YouTube:", link)
    pl = yt.to_playlist(vid, PLAYLIST[lg])
    log(pl)
    st = yt.status(vid)
    log("статус:", st.get("privacyStatus"), st.get("uploadStatus"))
    ms["no"] = no
    for k in keys:
        cnt[k] = cnt.get(k, 0) + 1
    if newp:
        ls["new_pending"] = [k for k in ls.get("new_pending", []) if k not in newp]
    ms.setdefault("results", []).append({"no": no, "date": d.isoformat(), "slot": slot, "winner": info["winner"],
                                         "top3": info["ranking"][:3], "in_cup": info["in_cup"], "link": link})
    ms["results"] = ms["results"][-300:]
    state.setdefault("history", []).append({"date": d.isoformat(), "slot": slot, "league": lg, "no": no,
                                            "final": False, "link": link, "title": title, "pl": pl == "в плейлисте"})
    state["history"] = state["history"][-500:]
    Path("state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    with open("status/uploads.md", "a", encoding="utf-8") as f:
        f.write(f"| {d} | {slot} | {lg} №{no} | {info['winner']} | {link} | {st.get('privacyStatus')} |\n")
    warn = "" if st.get("privacyStatus") == "public" else "  ⚠️ НЕ ОТКРЫТ"
    write_status(f"ВЫЛОЖЕНО {d} слот {slot}: {lg} №{no} {link}{warn}, за {time.time() - t0:.0f} с",
                 json.dumps(meta, ensure_ascii=False, indent=1))


# 23.12.2026 (Михаил: «одну, самую слабую… под одну в день, чтобы продолжалась на следующий»): слот 2 (16:35 Ташкента) —
# сериалы, часть в день (uz_chat_bank.SERIES). Слот 2 за 14–21.12 самый слабый. Сериалы кончились — обычная очередь.
# Откат: SERIES_FROM = None.
SERIES_SLOT = 2
SERIES_FROM = dt.date(2026, 12, 24)


def next_chat(state, d=None, slot=None):
    """Следующая переписка из банка (uz_chats.ORDER), ещё не выложенная; с датой — с учётом окон праздничных
    (uz_chat_bank.WIN); кончились — None. В слот SERIES_SLOT — следующая часть сериала."""
    import uz_chats
    done = set(state.get("chat_done", []))
    if SERIES_FROM and slot == SERIES_SLOT and d and d >= SERIES_FROM:
        c = next((c for c in uz_chats.series_queue() if c["key"] not in done), None)
        if c:
            return c
    return next((c for c in uz_chats.queue(d) if c["key"] not in done), None)


def prev_part_link(state, key):
    """Ссылка на прошлую часть сериала (по uz_chat_bank: prev=…) — из истории выкладки."""
    import uz_chat_bank as bank
    pk = bank.CHATS.get(key, {}).get("prev")
    done = state.get("chat_done", [])
    if not pk or pk not in done:
        return None
    no = done.index(pk) + 1
    return next((h.get("link") for h in state.get("history", []) if h.get("league") == "chat" and h.get("no") == no), None)


def series_playlists(yt, state):
    """Каждая вышедшая часть сериала — в плейлист своего сериала, по порядку (uz_chat_bank.SERIES_NAMES)."""
    import uz_chat_bank as bank
    done = state.get("chat_done", [])
    links = {h.get("no"): h.get("link") for h in state.get("history", []) if h.get("league") == "chat"}
    added = state.setdefault("series_pl", [])
    for name, keys in zip(getattr(bank, "SERIES_NAMES", []), getattr(bank, "SERIES", [])):
        for k in keys:
            if k not in done:
                break
            link = links.get(done.index(k) + 1)
            if not link or k in added:
                continue
            res = yt.to_playlist(link.rsplit("/", 1)[-1], name)
            log(f"сериал «{name}»: {k} — {res}")
            if res == "в плейлисте":
                added.append(k)


def run_chat(d, slot, c, mode, yt, state, t0):
    """H58: готовый ролик-переписка на узбекском — выложить в слот."""
    meta = {"title": c["title"], "description": c["description"], "tags": c["tags"]}
    no = len(state.get("chat_done", [])) + 1
    if not Path(c["file"]).exists():          # H60: ролик рендерится при выкладке (ветка quotes, render_fun)
        import uz_chats
        tr = time.time()
        uz_chats.render_one(c["key"], c["file"], log=log)
        log(f"переписка {c['key']} отрендерена за {time.time() - tr:.0f} с")
    log(f"переписка №{no}: {c['key']} ({c['file']}, {Path(c['file']).stat().st_size / 1e6:.1f} МБ)")
    plink = prev_part_link(state, c["key"])
    if plink:                                   # сериал: ссылка на прошлую часть первой строкой описания
        meta["description"] = f"Oldingi qism · Предыдущая часть: {plink}\n\n" + meta["description"]
    if mode != "publish":
        write_status(f"ТЕСТ ОК: переписка №{no} {c['key']} готова (не выложена)", json.dumps(meta, ensure_ascii=False, indent=1))
        return
    vid = yt.upload(c["file"], meta)
    link = f"https://youtube.com/shorts/{vid}"
    log("YouTube:", link)
    pl = yt.to_playlist(vid, PLAYLIST["chat"])
    log(pl)
    st = yt.status(vid)
    log("статус:", st.get("privacyStatus"), st.get("uploadStatus"))
    state.setdefault("chat_done", []).append(c["key"])
    state.setdefault("history", []).append({"date": d.isoformat(), "slot": slot, "league": "chat", "no": no,
                                            "final": False, "link": link, "title": c["title"], "pl": pl == "в плейлисте"})
    state["history"] = state["history"][-500:]
    try:                                        # сериалы — в свои плейлисты (и догнать уже вышедшие части)
        series_playlists(yt, state)
    except Exception as e:
        log("плейлист сериала не обновился:", e)
    Path("state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    with open("status/uploads.md", "a", encoding="utf-8") as f:
        f.write(f"| {d} | {slot} | chat №{no} | {c['key']} | {link} | {st.get('privacyStatus')} |\n")
    warn = "" if st.get("privacyStatus") == "public" else "  ⚠️ НЕ ОТКРЫТ"
    write_status(f"ВЫЛОЖЕНО {d} слот {slot}: переписка №{no} {c['key']} {link}{warn}, за {time.time() - t0:.0f} с",
                 json.dumps(meta, ensure_ascii=False, indent=1))


def run_long(req, mode, t0):
    """Длинная серия: long_test — только собрать (+ 4 кадра в status/long/), long — собрать и выложить."""
    import subprocess as sp
    import uz_chats
    import uz_long
    ep = req.get("episode", "toy_1")
    state = json.loads(Path("state.json").read_text(encoding="utf-8"))
    if mode == "long" and ep in state.get("long_done", []):
        write_status(f"ПРОПУСК: серия {ep} уже выложена", name="long.txt")
        return
    out = Path("long_out") / f"{ep}.mp4"
    out.parent.mkdir(exist_ok=True)
    total, meta = uz_long.build(ep, uz_chats.ensure_quotes(), str(out), log=log)
    log(f"серия {ep}: {total:.0f} с, {out.stat().st_size / 1e6:.0f} МБ, собрана за {time.time() - t0:.0f} с")
    os.makedirs("status/long", exist_ok=True)
    for k, f in enumerate((0.12, 0.45, 0.8, 0.99)):
        sp.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{total * f:.1f}", "-i", str(out), "-frames:v", "1",
                "-vf", "scale=960:-1", f"status/long/{ep}_{k}.jpg"])
    if mode == "long_test":
        write_status(f"ТЕСТ ОК: серия {ep} собрана ({total / 60:.1f} мин), не выложена",
                     json.dumps(meta, ensure_ascii=False, indent=1), name="long.txt")
        return
    import ytkey
    if not ytkey.credentials():
        write_status("ЖДУ ВХОД: канал не подключён", name="long.txt")
        return
    import yt as ytmod
    yt = ytmod.YT()
    log("канал:", yt.channel())
    vid = yt.upload(str(out), meta)
    link = f"https://youtu.be/{vid}"
    log("YouTube:", link)
    pl = yt.to_playlist(vid, "Katta oila: Toʻy · Serial")
    st = yt.status(vid)
    state.setdefault("long_done", []).append(ep)
    state.setdefault("long_history", []).append({"ep": ep, "link": link, "title": meta["title"], "at": time.strftime("%Y-%m-%d %H:%M")})
    Path("state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    write_status(f"ВЫЛОЖЕНО: серия {ep} {link} ({st.get('privacyStatus')}, {pl}), {total / 60:.1f} мин",
                 json.dumps(meta, ensure_ascii=False, indent=1), name="long.txt")


def run_sbornik(req, mode, t0):
    """12.12.2026: сборник вышедших переписок (uz_sbornik.py), вертикальный, > 3:00 — обычное видео.
    sbornik_test — собрать (+ кадры в status/sbornik/), sbornik — собрать и выложить. Имя: sbornik: top_1."""
    import subprocess as sp
    import uz_chats
    import uz_sbornik
    name = req.get("sbornik", "top_1")
    state = json.loads(Path("state.json").read_text(encoding="utf-8"))
    if mode == "sbornik" and name in state.get("sbornik_done", []):
        write_status(f"ПРОПУСК: сборник {name} уже выложен", name="sbornik.txt")
        return
    out = (Path("long_out") / f"sbornik_{name}.mp4").resolve()
    out.parent.mkdir(exist_ok=True)
    total, meta = uz_sbornik.build(name, str(out), uz_chats.ensure_quotes(), log=log)
    log(f"сборник {name}: {total:.0f} с, {out.stat().st_size / 1e6:.0f} МБ, собран за {time.time() - t0:.0f} с")
    os.makedirs("status/sbornik", exist_ok=True)
    for k, f in enumerate((0.01, 0.3, 0.98)):
        sp.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{total * f:.1f}", "-i", str(out), "-frames:v", "1",
                "-vf", "scale=540:-1", f"status/sbornik/{name}_{k}.jpg"])
    if total <= 181:
        write_status(f"СТОП: сборник {name} {total:.0f} с — это станет Shorts (нужно больше 3:00)", name="sbornik.txt")
        return
    if mode == "sbornik_test":
        write_status(f"ТЕСТ ОК: сборник {name} собран ({total:.0f} с), не выложен",
                     json.dumps(meta, ensure_ascii=False, indent=1), name="sbornik.txt")
        return
    import ytkey
    if not ytkey.credentials():
        write_status("ЖДУ ВХОД: канал не подключён", name="sbornik.txt")
        return
    import yt as ytmod
    yt = ytmod.YT()
    log("канал:", yt.channel())
    vid = yt.upload(str(out), meta)
    link = f"https://youtu.be/{vid}"
    log("YouTube:", link)
    pl = yt.to_playlist(vid, "Eng kulgili yozishmalar · Toʻplam")
    st = yt.status(vid)
    state.setdefault("sbornik_done", []).append(name)
    state.setdefault("sbornik_history", []).append({"name": name, "link": link, "title": meta["title"],
                                                    "at": time.strftime("%Y-%m-%d %H:%M")})
    Path("state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    write_status(f"ВЫЛОЖЕНО: сборник {name} {link} ({st.get('privacyStatus')}, {pl}), {total:.0f} с",
                 json.dumps(meta, ensure_ascii=False, indent=1), name="sbornik.txt")


def main():
    t0 = time.time()
    req = read_request()
    mode = req["mode"]
    log(f"режим {mode}, событие {os.environ.get('EVENT')}")
    if mode == "login":
        then = req.get("then", "publish")
        if not login() or then not in ("publish", "comments"):
            return
        log(f"вход сделан — дальше: {then}")
        mode = req["mode"] = then
    if mode in ("long", "long_test"):    # 10.12.2026: сериал «Katta oila: Toʻy» (uz_serial.py, uz_long.py), 16:9
        run_long(req, mode, t0)
        return
    if mode in ("sbornik", "sbornik_test"):    # 12.12.2026: сборник переписок (uz_sbornik.py)
        run_sbornik(req, mode, t0)
        return
    if mode == "probe":          # проверка чтения комментариев на чужом/старом ролике: probe: VIDEOID
        import comments_pub
        import uz_places as P
        from youtube_comment_downloader import SORT_BY_RECENT, YoutubeCommentDownloader
        got = []
        for n, c in enumerate(YoutubeCommentDownloader().get_comments_from_url(
                f"https://www.youtube.com/watch?v={req.get('probe')}", sort_by=SORT_BY_RECENT)):
            if n >= 20:
                break
            got.append(f"- {c.get('text', '')[:80]} → города {P.find(c.get('text', ''), 'cities')}")
        write_status(f"ПРОБА комментариев {req.get('probe')}: прочитано {len(got)}", "\n".join(got))
        return
    if mode == "comments":       # только прочитать комментарии и добавить просьбы (без ролика)
        import yt as ytmod
        y_ = ytmod.YT()
        log("канал:", y_.channel())
        st_ = json.loads(Path("state.json").read_text(encoding="utf-8"))
        take_requests(st_, y_, log)
        Path("state.json").write_text(json.dumps(st_, ensure_ascii=False, indent=1), encoding="utf-8")
        ex = {lg: v.get("extra", []) for lg, v in st_.get("leagues", {}).items()}
        write_status(f"КОММЕНТАРИИ прочитаны; добавлены по просьбам: {json.dumps(ex, ensure_ascii=False)}")
        return
    if mode == "check":          # что сейчас стоит на канале (описание, страна, ключевые слова…)
        import yt as ytmod
        y_ = ytmod.YT()
        y_.h()
        write_status("КАНАЛ: " + y_.channel(), ytmod.channel_report(y_.tok), name="channel.txt")
        return

    now = dt.datetime.now(TASH)
    d, slot = auto_slot(now)
    if mode == "publish" and req.get("extra") != "yes" and req["date"] == "auto" and req["slot"] == "auto":
        st0 = json.loads(Path("state.json").read_text(encoding="utf-8"))
        due = due_slot(now, st0.get("history", []))
        if due is None:
            log("все слоты на это время уже выложены — ничего не делаю")
            write_status(f"ПРОПУСК {now:%Y-%m-%d %H:%M}: всё по расписанию уже выложено", name="kick.txt")
            return
        if due != (d, slot):
            log(f"догоняю пропущенный слот: {due[0]} слот {due[1]}")
        d, slot = due
    if req["date"] != "auto":
        d = dt.date.fromisoformat(req["date"])
    if req["slot"] != "auto":
        slot = int(req["slot"])
    league = slot_league(d, slot) if req["league"] == "auto" else req["league"]
    day = dt.datetime(d.year, d.month, d.day, SLOTS[slot][1], tzinfo=TASH)

    state = json.loads(Path("state.json").read_text(encoding="utf-8"))
    extra = req.get("extra") == "yes"
    if extra:            # дополнительный ролик сверх расписания: слот 0, расписание не трогает
        d, slot, day = now.date(), 0, now
        if req["league"] == "auto":
            last = [h.get("league") for h in state.get("history", [])]
            league = {"cities": "cars", "cars": "clubs"}.get(last[-1] if last else "", "cities")
        log(f"дополнительный ролик сейчас: {league}")
    if mode == "publish" and not extra and any(h.get("date") == d.isoformat() and h.get("slot") == slot
                                 for h in state.get("history", [])):
        log("этот слот уже выложен — пропускаю")
        write_status(f"ПРОПУСК {d} слот {slot}: уже выложено")
        return

    yt = None
    if mode == "publish":
        import ytkey
        if not ytkey.credentials():
            log("вход в канал ещё не сделан — ничего не выкладываю")
            write_status(f"ЖДУ ВХОД: канал не подключён ({d} слот {slot} пропущен)")
            return
        import yt as ytmod
        yt = ytmod.YT()
        log("канал:", yt.channel())
        # ролики, которые сразу после выкладки не встали в плейлист (YouTube ещё обрабатывал) — добавляем сейчас
        for h_ in state.get("history", [])[-12:]:
            if h_.get("link") and not h_.get("pl"):
                try:
                    res = yt.to_playlist(h_["link"].rsplit("/", 1)[-1], PLAYLIST[h_["league"]])
                except Exception as e:  # noqa: BLE001
                    res = str(e)[:120]
                h_["pl"] = res == "в плейлисте"
                log(f"плейлист для {h_['league']} №{h_['no']}: {res[:120]}")
        try:
            take_requests(state, yt, log)
        except Exception as e:  # noqa: BLE001 — просьбы из комментариев не должны мешать выкладке
            log(f"просьбы из комментариев: ошибка {type(e).__name__}: {str(e)[:150]}")

    chat_all = CHAT_ALL_FROM is not None and d >= CHAT_ALL_FROM and req["league"] == "auto"
    if req["league"] == "chat" or chat_all or (MASS_ON and req["league"] == "auto" and slot == CHAT_SLOT
                                               and CHAT_FROM <= d <= CHAT_UNTIL):
        c = next_chat(state, d, slot)
        if c:
            run_chat(d, slot, c, mode, yt, state, t0)
            return
        if chat_all:
            log("готовых переписок нет — слот пропускаю (гонки на «Oila chati» не выходят)")
            write_status(f"НУЖНЫ ПЕРЕПИСКИ: {d} слот {slot} пропущен — в uz_chat_bank.py кончились новые")
            return
        log("готовых переписок нет — слот как обычно")

    mass_theme = None
    if req["league"] in ("mass_cars", "mass_cities"):
        mass_theme = req["league"][5:]
    elif req["league"] == "mass_map":
        mass_theme = "map"
    elif MASS_ON and req["league"] == "auto":
        mass_theme = MASS_SLOTS.get(slot, "cars")
        if mass_theme == "cities" and MAP_FROM <= d <= MAP_UNTIL:
            mass_theme = "map"
    if mass_theme:
        run_mass(d, slot, mass_theme, mode, yt, state, t0)
        return

    import race_leagues as RL
    import race_video as rv
    ls = league_state(state, league)
    sid = season_id(day)
    new_season(ls, sid)
    no = ls.get("no", 0) + 1
    extra = ls.get("extra", [])
    ent, final = RL.entries(league, extra), False
    want_final = req["final"] == "yes" or (day.weekday() == 6 and slot == LAST_SLOT[league])
    if want_final and ls.get("final_season") != sid and (ls.get("season_races", 0) >= 2 or req["final"] == "yes"):
        allx = RL.entries(league, extra)
        by_key = {e["key"]: e for e in allx}
        best = [k for k, _ in sorted(ls.get("points", {}).items(), key=lambda kv: -kv[1]) if k in by_key][:8]
        if len(best) >= 4:
            ent, final = [by_key[k] for k in best], True
            log(f"ФИНАЛ НЕДЕЛИ ({league}, {sid}): {', '.join(best)}")
    final_in = None if (final or ls.get("final_season") == sid) else 6 - day.weekday()

    WORK.mkdir(parents=True, exist_ok=True)
    out = WORK / f"{d}_{slot}_{league}{no}.mp4"
    info = rv.build_race(out, race_no=no, points=ls.get("points", {}), log=log, music_dir=BASE / "music",
                         handle=(yt.handle if yt and yt.handle else HANDLE), league=league, entries=ent, final=final,
                         season_races=None if final else ls.get("season_races", 0) + 1,
                         champions=ls.get("champions", []), season_id=sid, final_in=final_in,
                         seed=random.SystemRandom().randrange(100000), extra=extra,
                         new=None if final else ls.get("new_pending", []))
    size = out.stat().st_size / 1e6
    log(f"ролик готов: {info['duration']:.0f} с, {size:.0f} МБ, сборка {time.time() - t0:.0f} с; "
        f"победил {info['winner']}, топ-3: {', '.join(info['ranking'][:3])}")
    meta = {"title": info["title"], "description": info["description"], "tags": info["tags"]}

    if mode != "publish":
        # кадры для проверки: начало, середина, победа, финал
        shutil.rmtree("status/test", ignore_errors=True)
        os.makedirs("status/test", exist_ok=True)
        dur = info["duration"]
        for k, ts in enumerate((2.5, dur * 0.45, dur - 9.0, dur - 3.0, dur - 0.5)):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{max(0, ts):.2f}", "-i", str(out),
                            "-frames:v", "1", "-vf", "scale=540:-1", f"status/test/{league}_{k + 1}.jpg"])
        write_status(f"ТЕСТ ОК: {league} №{no}{' ФИНАЛ' if final else ''} собран за {time.time() - t0:.0f} с, "
                     f"{size:.0f} МБ (не выложен)", json.dumps(meta, ensure_ascii=False, indent=1))
        return

    vid = yt.upload(str(out), meta)
    link = f"https://youtube.com/shorts/{vid}"
    log("YouTube:", link)
    pl = yt.to_playlist(vid, PLAYLIST[league])
    log(pl)
    st = yt.status(vid)
    log("статус:", st.get("privacyStatus"), st.get("uploadStatus"))
    # таблица двигается только после удачной выкладки
    ls["no"] = no
    if not final:
        ls["new_pending"] = []
    if final:
        ls["champion"] = info["winner"]
        ls["final_season"] = sid
        ls.setdefault("champions", []).append({"season": sid, "champion": info["winner"], "link": link})
    else:
        ls["points"] = info["points"]
        ls["season_races"] = ls.get("season_races", 0) + 1
    ls.setdefault("results", []).append({"no": no, "date": d.isoformat(), "slot": slot, "winner": info["winner"],
                                         "top3": info["ranking"][:3], "link": link, "final": final})
    ls["results"] = ls["results"][-300:]
    state.setdefault("history", []).append({"date": d.isoformat(), "slot": slot, "league": league, "no": no,
                                            "final": final, "link": link, "title": info["title"],
                                            "pl": pl == "в плейлисте"})
    state["history"] = state["history"][-500:]
    Path("state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    with open("status/uploads.md", "a", encoding="utf-8") as f:
        f.write(f"| {d} | {slot} | {league} №{no}{' ФИНАЛ' if final else ''} | {info['winner']} | {link} | "
                f"{st.get('privacyStatus')} |\n")
    warn = "" if st.get("privacyStatus") == "public" else "  ⚠️ НЕ ОТКРЫТ"
    write_status(f"ВЫЛОЖЕНО {d} слот {slot}: {league} №{no}{' ФИНАЛ' if final else ''} {link}{warn}, "
                 f"за {time.time() - t0:.0f} с", json.dumps(meta, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    try:
        main()
    except BaseException as e:
        LOG.append(traceback.format_exc()[-2500:])
        if not isinstance(e, SystemExit) or str(e):
            write_status(f"ОШИБКА: {e}")
        print(e, flush=True)
        sys.exit(1)
