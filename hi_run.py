"""«Ghar Ki Chat» (@gharkichathindi) — семейные переписки на хинглише, 3 ролика в день по времени Индии.

Создан 08.12.2026 по просьбе Михаила («давай сделаем новый канал… семейные чаты… месяца на 3»).
Запуск — GitHub Actions (.github/workflows/hi-chat.yml в main): по расписанию — выкладка; по изменению request.txt —
что там написано:
  mode: login    — вход в канал: код на google.com/device появится в status/login.txt (вводит Михаил)
  mode: test     — собрать следующую переписку, не выкладывать
  mode: publish  — выложить следующую в ближайший слот
  mode: check    — что стоит на канале (status/channel.txt)
Слоты — по времени Индии (IST, UTC+5:30), под пики зрителей (правило Михаила 08.12: время — местное, аудитории):
у Индии всплески днём 13–16 и вечером, самый сильный — поздний вечер 22–01; Shorts ставим за 1–1,5 ч до пика:
12:30, 18:00, 22:00 IST. Через 2–3 недели сверить с Studio («Когда ваши зрители на YouTube») и подвинуть.
Тексты — hi_chat_bank.py, ролик — рендер переписок ветки quotes.
"""
import datetime as dt
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
SLOTS = {1: (12, 30), 2: (18, 0), 3: (22, 0)}         # часы и минуты по Индии (IST)
LEAD_MIN = 40                                          # запуск не раньше чем за 40 мин до слота
START = dt.date(2026, 12, 8)                           # Михаил 8.12: выложить уже сегодня, в вечерний пик Индии
PLAYLIST = "Ghar Ki Chat 😂 Family WhatsApp Chats"
BRANCH = "hi-chat"
LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(f"{dt.datetime.now(IST):%H:%M:%S} {s}")
    print(s, flush=True)


def write_status(head, extra="", name="last.txt"):
    os.makedirs("status", exist_ok=True)
    with open(f"status/{name}", "w", encoding="utf-8") as f:
        f.write(head + "\n\n" + extra + "\n\n--- журнал (время Индии) ---\n" + "\n".join(LOG[-120:]) + "\n")


def git_push(msg, paths):
    subprocess.run(["git", "config", "user.name", "hi-chat-bot"])
    subprocess.run(["git", "config", "user.email", "hi-chat-bot@users.noreply.github.com"])
    subprocess.run(["git", "add", "-A"] + paths)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode == 0:
        return
    subprocess.run(["git", "commit", "-qm", msg])
    for _ in range(5):
        if subprocess.run(["git", "pull", "-q", "--rebase", "origin", BRANCH]).returncode == 0 and \
                subprocess.run(["git", "push", "-q", "origin", f"HEAD:{BRANCH}"]).returncode == 0:
            return
        time.sleep(5)


def read_request():
    req = {"mode": "publish", "date": "auto", "slot": "auto"}
    if os.environ.get("EVENT") == "push" and os.path.exists("request.txt"):
        for line in open("request.txt", encoding="utf-8"):
            line = line.split("#")[0].strip()
            if ":" in line:
                k, v = (x.strip() for x in line.split(":", 1))
                req[k] = v
    if os.environ.get("EVENT") == "workflow_dispatch" and os.environ.get("IN_KIND") != "schedule":
        req.update({"mode": "publish", "extra": "yes"})
    return req


def slot_time(d, s):
    h, m = SLOTS[s]
    return dt.datetime(d.year, d.month, d.day, h, m, tzinfo=IST)


def due_slot(now, history):
    """Последний слот, время которого (минус LEAD_MIN) наступило, если его ролика ещё нет. Вечерний слот вчера —
    если запуск ушёл за полночь (до 01:00 IST)."""
    done = {(h.get("date"), h.get("slot")) for h in history}
    cands = []
    if now.hour < 1:                       # вечерний слот вчера — только до часа ночи (дальше пик Индии кончился)
        cands.append((now.date() - dt.timedelta(days=1), 3))
    for s in sorted(SLOTS):
        if now >= slot_time(now.date(), s) - dt.timedelta(minutes=LEAD_MIN):
            cands.append((now.date(), s))
    # только последний наступивший слот: пропущенные раньше не догоняем пачкой (два ролика подряд — хуже)
    if not cands:
        return None
    d, s = cands[-1]
    if d < START or (d.isoformat(), s) in done:
        return None
    return d, s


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
    msk = dt.timezone(dt.timedelta(hours=3))
    log(f"код {code}, действует {left // 60} мин")
    write_status(f"ВХОД: КОД {code}  ·  открыть {url}  ·  до {dt.datetime.now(msk) + dt.timedelta(seconds=left):%H:%M} МСК",
                 "Открой ссылку, введи код, выбери аккаунт и канал Ghar Ki Chat, нажми «Разрешить».", name="login.txt")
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
        if why:
            write_status(f"ВХОД В ДРУГОЙ КАНАЛ: {why} — нужен Ghar Ki Chat, запусти вход ещё раз", name="login.txt")
            raise SystemExit(why)
        ytkey.seal(t["refresh_token"], cid, sec, title, ch_id)
        log(f"вход сделан: «{title}» {c['handle']} ({ch_id}), роликов {c['videos']}")
        write_status(f"ВХОД ОК: канал «{title}» https://www.youtube.com/channel/{ch_id}",
                     yt.channel_report(t["access_token"]), name="login.txt")
        git_push(f"ВХОД ОК: {title}", ["status/login.txt", "login"])
        return True
    write_status("ВХОД: код истёк, никто не ввёл — запусти вход ещё раз", name="login.txt")
    raise SystemExit("код истёк")


def next_chat(state, d=None, slot=0):
    """Праздничные — в свой день (и на следующий, если не успели); потом H72: линия слота
    (1 — семья, 2 — подколы, 3 — пахели); кончилась — общая очередь ORDER."""
    import hi_chats
    import hi_chat_bank as bank
    done = set(state.get("chat_done", []))
    if d:
        for k, ds in sorted(bank.SEASON.items(), key=lambda kv: kv[1]):
            day = dt.date.fromisoformat(ds)
            if k not in done and k in hi_chats.CHATS and day <= d <= day + dt.timedelta(days=1):
                return k
    for k in getattr(bank, "H72_LINES", {}).get(slot, []):
        if k not in done:
            return k
    return next((k for k in hi_chats.ORDER if k not in done and k not in bank.SEASON), None)


def run_chat(d, slot, key, mode, yt, state, t0):
    import hi_chats
    meta = hi_chats.meta(key)
    no = len(state.get("chat_done", [])) + 1
    f = Path("out") / f"{key}.mp4"
    tr = time.time()
    hi_chats.render_one(key, f, log=log)
    log(f"переписка №{no} {key} отрендерена за {time.time() - tr:.0f} с ({f.stat().st_size / 1e6:.1f} МБ)")
    if mode != "publish":
        write_status(f"ТЕСТ ОК: переписка №{no} {key} собрана (не выложена)", json.dumps(meta, ensure_ascii=False, indent=1))
        return
    vid = yt.upload(str(f), meta)
    link = f"https://youtube.com/shorts/{vid}"
    log("YouTube:", link)
    pl = yt.to_playlist(vid, PLAYLIST)
    log(pl)
    st = yt.status(vid)
    log("статус:", st.get("privacyStatus"), st.get("uploadStatus"))
    state.setdefault("chat_done", []).append(key)
    state.setdefault("history", []).append({"date": d.isoformat(), "slot": slot, "key": key, "no": no, "link": link,
                                            "title": meta["title"], "pl": pl == "в плейлисте",
                                            "theme": hi_chats.CHATS[key].get("theme") or "",
                                            "at": f"{dt.datetime.now(dt.timezone(dt.timedelta(hours=3))):%Y-%m-%d %H:%M} МСК"})
    state["history"] = state["history"][-600:]
    Path("state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    with open("status/uploads.md", "a", encoding="utf-8") as fh:
        fh.write(f"| {d} | {slot} | №{no} | {key} | {link} | {st.get('privacyStatus')} |\n")
    warn = "" if st.get("privacyStatus") == "public" else "  ⚠️ НЕ ОТКРЫТ"
    write_status(f"ВЫЛОЖЕНО {d} слот {slot}: переписка №{no} {key} {link}{warn}, за {time.time() - t0:.0f} с",
                 json.dumps(meta, ensure_ascii=False, indent=1))


def main():
    t0 = time.time()
    req = read_request()
    mode = req["mode"]
    log(f"режим {mode}, событие {os.environ.get('EVENT')}")
    if mode == "login":
        then = req.get("then", "none")
        import ytkey
        if ytkey.credentials():                 # вход уже сделан (второй запуск в очереди) — сразу дальше
            log("вход в канал уже сделан — пропускаю")
        elif not login():
            return
        if then not in ("publish", "test", "check"):
            return
        mode = req["mode"] = then
    if mode == "branding":                       # описание, ключевые слова, баннер (branding.py)
        import branding
        import yt as ytmod
        y_ = ytmod.YT()
        log("канал:", y_.channel())
        res = branding.apply(y_, log=log)
        write_status("ОФОРМЛЕНИЕ КАНАЛА: " + res, ytmod.channel_report(y_.tok), name="channel.txt")
        return
    if mode == "check":
        import yt as ytmod
        y_ = ytmod.YT()
        y_.h()
        write_status("КАНАЛ: " + y_.channel(), ytmod.channel_report(y_.tok), name="channel.txt")
        return

    state = json.loads(Path("state.json").read_text(encoding="utf-8"))
    now = dt.datetime.now(IST)
    d, slot = now.date(), 0
    if mode == "publish" and req.get("extra") != "yes":
        due = due_slot(now, state.get("history", []))
        if due is None:
            log("все слоты на это время уже выложены — ничего не делаю")
            write_status(f"ПРОПУСК {now:%Y-%m-%d %H:%M} IST: по расписанию всё выложено", name="kick.txt")
            return
        d, slot = due
    if req["date"] != "auto":
        d = dt.date.fromisoformat(req["date"])
    if req["slot"] != "auto":
        slot = int(req["slot"])

    key = req.get("key") or next_chat(state, d, slot)
    if not key:
        write_status(f"НУЖНЫ ПЕРЕПИСКИ: {d} слот {slot} пропущен — в hi_chat_bank.py кончились новые")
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
    run_chat(d, slot, key, mode, yt, state, t0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        if str(e) not in ("", "None", "0"):
            log("СТОП:", e)
            if not Path("status/last.txt").exists() or "СТОП" not in Path("status/last.txt").read_text("utf-8")[:80]:
                write_status(f"СТОП: {e}")
        raise
    except Exception as e:  # noqa: BLE001
        log("ОШИБКА:", type(e).__name__, e)
        write_status(f"ОШИБКА: {type(e).__name__}: {str(e)[:300]}", traceback.format_exc())
        sys.exit(1)
