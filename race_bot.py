"""Гонки шариков для бота «Білесің бе?» — 3 ролика в день.

Расписание по времени Астаны (config.json → "race_slots"):
    12:00 — «Облыс апталығы / Неделя области» (лига aimaq, kz_aimaq.py): каждую неделю одна область,
            её города и аулы; в воскресенье в 12:00 — финал области; с 10.11.2026 вместо первой гонки городов
    15:00 — тема дня по очереди (config "theme_leagues"): мүшел → регионы по номерам → имена
    18:00 — гонка городов
С 07.12.2026 слот "chat" — переписка на казахском (H61, kz_chats.py, run_chat ниже); не собралась — «1000 шарик».
С 16.11.2026 слот "mass" — «1000 шарик: қай қала жеңеді?» (папка mass/, run_mass ниже):
            1000 шариков 10 городов сыплются в кубок, чьих больше — победил; каждый день свои города и трасса.
            Если не собрался — вместо него выходит гонка городов.
Вручную:  run_daily.py --league names     (cities | regions | mushel | names | ru | clubs)
Проба без выкладки:  run_daily.py --test --league mushel
Если тема почему-то не собралась — вместо неё выходит гонка городов (слот не пропадает).

Сезоны:
  города — неделя (пн–вс по Астане): в воскресенье в 18:00 ФИНАЛ топ-8 недели, с понедельника заново;
  темы (мүшел, регионы, имена) — месяц: последний заезд темы в месяце — ФИНАЛ месяца
  (топ-8, у мүшел топ-6; у имён — итог месяца «мальчики vs девочки»), с 1-го числа заново.
Финал без очков, победитель — чемпион (★ у шарика, история чемпионов хранится всегда).
Вручную финал: run_daily.py --league cities --final

Включается в config.json: "mode": "race". Вернуть старые ролики-факты: "mode": "facts".
Таблицы в state.json: "race" — города (как раньше), "leagues" → regions / mushel / names.
Для имён бот сам читает комментарии под прошлыми роликами с именами и добавляет
названные имена (только настоящие имена из списка) в следующий заезд.
Ещё можно вписать имена вручную в файл names_requests.txt (по одному в строке).
"""
import datetime as dt
import json
import random
import sys
import time
import traceback

ASTANA = dt.timezone(dt.timedelta(hours=5))
DEFAULT_SLOTS = {"12": "aimaq", "15": "theme", "18": "cities"}
DEFAULT_THEMES = ["mushel", "regions", "names", "ru", "clubs"]


def pick_league(cfg, state, argv):
    """Какую гонку делать сейчас. Возвращает (лига, это_тема_дня, последний_слот_этой_лиги_за_день)."""
    slots = cfg.get("race_slots") or DEFAULT_SLOTS
    now = dt.datetime.now(ASTANA)
    if "--league" in argv:
        return argv[argv.index("--league") + 1], False, False
    mins = now.hour * 60 + now.minute
    kind, hour = "cities", None
    for h, v in sorted(slots.items(), key=lambda kv: int(kv[0])):
        if 0 <= mins - int(h) * 60 < 120:      # cron мог запуститься чуть позже
            kind, hour = v, int(h)
    if kind == "theme":
        themes = cfg.get("theme_leagues") or DEFAULT_THEMES
        return themes[state.get("theme_turn", 0) % len(themes)], True, True
    last = hour is not None and hour == max(int(h) for h, v in slots.items() if v == kind)
    return kind, False, last


def season_id(league, d=None):
    import race_leagues as RL
    d = d or dt.datetime.now(ASTANA)
    if RL.LEAGUES[league].get("season") == "month":
        return f"{d.year}-{d.month:02d}"
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def new_season(ls, league, log):
    """Новая неделя (города) / новый месяц (темы): таблица начинается заново, старая — в архив."""
    sid = season_id(league)
    if ls.get("season") == sid:
        return
    if ls.get("season") is None:
        # первый запуск после обновления: уже набранные очки считаем очками этого сезона
        ls["season_races"] = ls.get("no", 0)
        ls["season"] = sid
        return
    arch = ls.setdefault("seasons", [])
    top = sorted(ls.get("points", {}).items(), key=lambda kv: -kv[1])[:8]
    arch.append({"season": ls["season"], "top": top, "teams": ls.get("teams"), "champion": ls.get("champion")})
    ls["seasons"] = arch[-60:]
    ls["points"], ls["teams"], ls["champion"], ls["season_races"] = {}, {}, None, 0
    ls["week_cnt"] = {}
    ls["season"] = sid
    log(f"Новый сезон ({sid}): таблица «{league}» начата заново")


def days_to_final(cfg, league, ls):
    """Сколько дней до финала этого сезона (для надписи «До финала N дней»)."""
    import race_leagues as RL
    if ls.get("final_season") == season_id(league):
        return None                                   # финал уже был — ждём новый сезон
    now = dt.datetime.now(ASTANA)
    if RL.LEAGUES[league].get("season") == "month":
        n = len(cfg.get("theme_leagues") or DEFAULT_THEMES)
        nxt = (now.replace(day=28) + dt.timedelta(days=4)).replace(day=1)
        left = (nxt.date() - now.date()).days - 1    # дней после сегодняшнего до конца месяца
        return n * (left // n)
    return 6 - now.weekday()


def want_final(cfg, league, is_theme, last_slot, argv):
    """Финал: города — воскресенье, последний заезд дня; тема — её последний заезд в этом месяце."""
    import race_leagues as RL
    if "--final" in argv:
        return True
    now = dt.datetime.now(ASTANA)
    if RL.LEAGUES[league].get("season") == "month":
        if not is_theme:
            return False
        n = len(cfg.get("theme_leagues") or DEFAULT_THEMES)
        return (now + dt.timedelta(days=n)).month != now.month     # в этом месяце эта тема больше не выйдет
    return now.weekday() == 6 and last_slot


def league_state(state, key):
    if key == "cities":
        return state.setdefault("race", {"no": 0, "points": {}, "results": []})
    return state.setdefault("leagues", {}).setdefault(key, {"no": 0, "points": {}, "results": []})


def _vid(link):
    return (link or "").rstrip("/").rsplit("/", 1)[-1]


def collect_name_requests(BASE, ls, cfg, log):
    """Имена, которые зрители написали в комментариях под прошлыми роликами с именами + из файла."""
    import race_leagues as RL
    req = ls.setdefault("requests", [])
    have = {n for n, _ in req}
    added = []
    # вручную: names_requests.txt
    f = BASE / "names_requests.txt"
    if f.exists():
        left = []
        for line in f.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s:
                continue
            team = {"м": "boys", "ж": "girls"}.get(s[:2].strip().lower()) if s[1:2] == " " else None
            name = s[2:].strip() if team else s
            hit = RL.NAME_INDEX.get(RL._norm(name))
            if hit:
                name, team = hit
            if team:
                if name not in have:
                    req.append([name, team])
                    have.add(name)
                    added.append(name)
            else:
                left.append(s)
        f.write_text("\n".join(left) + ("\n" if left else ""), encoding="utf-8")
    # из комментариев
    if cfg.get("post_to_youtube") and (BASE / "yt_token.json").exists() and cfg.get("read_comments", True):
        try:
            import yt_upload
            yt = yt_upload._yt()
            seen = ls.setdefault("seen_comments", [])
            seen_set = set(seen)
            for r in ls.get("results", [])[-4:]:
                vid = _vid(r.get("link"))
                if not vid:
                    continue
                resp = yt.commentThreads().list(part="snippet", videoId=vid, maxResults=100,
                                                textFormat="plainText").execute()
                for it in resp.get("items", []):
                    if it["id"] in seen_set:
                        continue
                    seen_set.add(it["id"])
                    seen.append(it["id"])
                    sn = it["snippet"]["topLevelComment"]["snippet"]
                    if sn.get("authorChannelId", {}).get("value") == it["snippet"].get("channelId"):
                        continue          # свои комментарии не считаем
                    for name, team in RL.names_in_text(sn.get("textOriginal") or sn.get("textDisplay")):
                        if name not in have:
                            req.append([name, team])
                            have.add(name)
                            added.append(name)
            ls["seen_comments"] = seen[-600:]
        except Exception as e:
            log(f"Комментарии: не прочитал ({e})")
    if added:
        log(f"Имена из комментариев/файла: {', '.join(added)}")


def post_first_comment(link, text, log, tries=4, pause=60):
    """Комментарий от канала под роликом. Сразу после загрузки YouTube может ещё не пускать —
    тогда пробуем снова через минуту (до 4 раз)."""
    import yt_upload
    err = None
    for k in range(tries):
        if k:
            time.sleep(pause)
        try:
            yt_upload._yt().commentThreads().insert(part="snippet", body={"snippet": {
                "videoId": _vid(link), "topLevelComment": {"snippet": {"textOriginal": text}}}}).execute()
            log("Первый комментарий: оставил" + (f" (с {k + 1}-й попытки)" if k else ""))
            return True
        except Exception as e:
            err = e
            msg = str(e)
            if "insufficient" in msg.lower():      # нет прав — повтор не поможет
                break
    log(f"Первый комментарий: ошибка — {str(err)[:300]}")
    return False


def comment_last(BASE, log=print):
    """srv comment — оставить первый комментарий под последним выложенным роликом."""
    import race_leagues as RL
    state = json.loads((BASE / "state.json").read_text(encoding="utf-8"))
    for h in reversed(state.get("history", [])):
        link = next((l for l in h.get("links", []) if "youtu" in l), None)
        if not link:
            continue
        lg = next((k for k, v in RL.LEAGUES.items() if h.get("title", "").startswith(v["q"])), "cities")
        log(f"Ролик: {h.get('title', '')[:60]} → {link}")
        return 0 if post_first_comment(link, RL.LEAGUES[lg]["first_comment"], log, tries=2, pause=20) else 1
    log("Не нашёл выложенных роликов")
    return 1


CITY_RACE_N = 12     # 15.11.2026: в гонке городов 12 участников (было все 22–30 — свой город не найти)


def city_subset(ls, n=CITY_RACE_N, must=()):
    """12 городов на заезд: сначала те, что просили в комментариях, потом кто реже бежал на этой неделе."""
    import race_leagues as RL
    allx = RL.entries("cities")
    if len(allx) <= n:
        return None
    cnt = ls.setdefault("week_cnt", {})
    keys = [e["key"] for e in allx]
    random.Random().shuffle(keys)
    keys.sort(key=lambda k: (k not in must, cnt.get(k, 0)))
    by = {e["key"]: e for e in allx}
    out = []
    for i, k in enumerate(keys[:n]):
        e = dict(by[k])
        e["num"] = str(i + 1)
        out.append(e)
        cnt[k] = cnt.get(k, 0) + 1
    return out


def run_league(BASE, cfg, log, notify, state, state_f, league, is_theme, test, no_youtube, last_slot=False):
    import race_video as rv
    import race_leagues as RL
    ls = league_state(state, league)
    new_season(ls, league, log)
    # города по просьбам из комментариев (kz_places.py)
    new_cities = []
    try:
        import kz_places as KP
        if league == "cities" and not test:
            new_cities, _ = KP.take_requests(state, ls, log, cfg)
    except Exception as e:
        log(f"Города из комментариев: ошибка {e}")
    RL.set_extra_cities(state.get("race", {}).get("extra", []))
    # ру по просьбам из комментариев (kz_ru.py) — только настоящие ру из справочника
    new_ru = []
    if league == "ru":
        try:
            import kz_ru as KR
            if not test:
                new_ru, _ = KR.take_requests(state, ls, log, cfg)
        except Exception as e:
            log(f"Ру из комментариев: ошибка {e}")
        RL.set_extra_ru(ls.get("extra", []))
    sid = season_id(league)
    if league == "aimaq":          # неделя области: новая неделя — следующая область
        if ls.get("reg_season") != sid:
            ls["reg_turn"] = ls.get("reg_turn", -1) + 1
            ls["reg_season"] = sid
        ls["reg_turn"] = RL.set_aimaq(ls["reg_turn"], ls.get("champ_ents", []))
        log(f"Неделя области: {RL.AIMAQ_NOW['row'][4]} ({len(RL.entries('aimaq'))} участников)")
    no = ls.get("no", 0) + 1
    ent = None
    if league == "names":
        if not test:
            collect_name_requests(BASE, ls, cfg, log)
        ent = RL.entries("names", ls, random.Random())
    final = False
    if want_final(cfg, league, is_theme, last_slot, sys.argv) and ls.get("final_season") != sid:
        if RL.LEAGUES[league].get("teams"):
            final = True
            log(f"ФИНАЛ МЕСЯЦА ({league}): итог «мальчики vs девочки»")
    if not final and want_final(cfg, league, is_theme, last_slot, sys.argv) and ls.get("final_season") != sid \
            and not RL.LEAGUES[league].get("teams"):
        allx = RL.entries(league)
        top_n = 8 if len(allx) >= 16 else 6
        best = [k for k, _ in sorted(ls.get("points", {}).items(), key=lambda kv: -kv[1])][:top_n]
        by_key = {e["key"]: e for e in allx}
        best = [k for k in best if k in by_key]
        if len(best) >= 4:
            ent = [by_key[k] for k in best]
            final = True
            log(f"ФИНАЛ ({league}, {sid}): {', '.join(best)}")
    if league == "cities" and not final and ent is None:
        ent = city_subset(ls, must=tuple(new_cities))
        if ent:
            log(f"Заезд городов: {len(ent)} из {len(RL.entries('cities'))} — {', '.join(e['key'] for e in ent)}")
    out_dir = BASE / "out"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / f"{dt.datetime.now():%Y-%m-%d_%H%M%S}_{league}{no}.mp4"
    info = rv.build_race(out, race_no=no, points=ls.get("points", {}), log=log, music_dir=BASE / "music",
                         handle=cfg.get("channel_handle", "@bilesin_be_kz"), league=league, entries=ent,
                         team_total=ls.get("teams"), final=final,
                         season_races=None if final else ls.get("season_races", 0) + 1,
                         champions=ls.get("champions", []), season_id=sid,
                         final_in=None if final else days_to_final(cfg, league, ls))
    if league == "cities":
        try:
            import kz_places as KP
            info["description"] = KP.note(new_cities) + KP.fix_desc(info["description"], len(ent) if ent else len(RL.entries("cities")))
        except Exception as e:
            log(f"Описание: {e}")
    if league == "ru" and new_ru:
        try:
            import kz_ru as KR
            info["description"] = KR.note(new_ru) + info["description"]
        except Exception as e:
            log(f"Описание: {e}")
    out.with_suffix(".txt").write_text(info["title"] + "\n\n" + info["description"], encoding="utf-8")
    log(f"Заезд №{no} ({RL.LEAGUES[league]['name']}{', ФИНАЛ' if final else ''}): победил {info['winner']}, "
        f"топ-3: {', '.join(info['ranking'][:3])}, ролик {info['duration']:.0f} с")
    if test:
        log(f"Тестовый режим: ничего не выкладываю, таблицу не меняю. Ролик: {out}")
        return 0

    link = None
    want_yt = cfg.get("post_to_youtube") and (BASE / "yt_token.json").exists() and not no_youtube
    if want_yt:
        try:
            import yt_upload
            link = yt_upload.upload(out, info["title"], info["description"], info["tags"], cfg)
            log(f"YouTube: {link}")
        except Exception as e:
            log(f"YouTube: ошибка {e}")
            notify(f"Заезд №{no} собран, но не выложен: {e}")
    if link or not want_yt:   # заезд засчитываем, только если ролик вышел (или выкладка выключена)
        ls["no"] = no
        if league == "names":
            ls["teams"] = info["team_total"]
            used = ls.setdefault("used", {})
            names_now = set(info["ranking"])
            for n in names_now:
                used[n] = used.get(n, 0) + 1
            ls["requests"] = [r for r in ls.get("requests", []) if r[0] not in names_now]
            if final:
                tb, tg = info["team_total"].get("boys", 0), info["team_total"].get("girls", 0)
                if tb != tg:
                    ls["champion"] = "boys" if tb > tg else "girls"
                    ls.setdefault("champions", []).append({"season": sid, "champion": ls["champion"],
                                                           "score": [tb, tg], "link": link})
                ls["final_season"] = sid
        elif final:
            ls["champion"] = info["winner"]
            ls["final_season"] = sid
            ls.setdefault("champions", []).append({"season": sid, "champion": info["winner"], "link": link})
            if league == "aimaq":      # чемпион области — в копилку для недели «чемпионы областей»
                we = next((e for e in RL.entries("aimaq") if e["key"] == info["winner"]), None)
                ls["champions"][-1]["label"] = f"{RL.AIMAQ_NOW['row'][1]} · {RL.AIMAQ_NOW['row'][2]}"
                if we and RL.AIMAQ_NOW["row"][0] != "champions":
                    ls.setdefault("champ_ents", []).append({"kk": we["kk"], "ru": we["ru"], "lat": we["lat"],
                                                            "lon": we["lon"], "reg": RL.AIMAQ_NOW["row"][0]})
                    ls["champ_ents"] = ls["champ_ents"][-40:]
        else:
            ls["points"] = info["points"]
        if not final:
            ls["season_races"] = ls.get("season_races", 0) + 1
        ls.setdefault("results", []).append({"no": no, "date": f"{dt.datetime.now(ASTANA).date()}",
                                             "winner": info["winner"], "top3": info["ranking"][:3],
                                             "link": link, "final": final})
        ls["results"] = ls["results"][-300:]
        if is_theme:
            state["theme_turn"] = state.get("theme_turn", 0) + 1
        state["n_done"] = state.get("n_done", 0) + 1
        state.setdefault("history", []).append({"date": f"{dt.date.today()}", "title": info["title"],
                                                "links": [link] if link else ["вручную"]})
        state["history"] = state["history"][-200:]
        state_f.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    if link and cfg.get("first_comment", True):
        post_first_comment(link, RL.LEAGUES[league]["first_comment"], log)
    return 0 if (link or not want_yt) else 1


MASS_BIG = ("Алматы", "Астана", "Шымкент")      # в каждом «1000 шарик» (там больше всего зрителей)


def mass_cities(ms, rnd):
    """10 городов: три больших всегда, остальные 7 — кто реже был в «1000 шарик»."""
    import race_leagues as RL
    allx = RL.entries("cities")
    by = {e["key"]: e for e in allx}
    cnt = ms.setdefault("cnt", {})
    rest = [k for k in by if k not in MASS_BIG]
    rnd.shuffle(rest)
    rest.sort(key=lambda k: cnt.get(k, 0))
    keys = [k for k in MASS_BIG if k in by] + rest
    keys = keys[:10]
    rnd.shuffle(keys)
    return [(by[k]["kk"], by[k]["ru"]) for k in keys]


def run_mass(BASE, cfg, log, notify, state, state_f, test, no_youtube):
    """«1000 шарик: қай қала жеңеді?» — один ролик, без таблицы и сезонов."""
    import race_leagues as RL
    sys.path.insert(0, str(BASE / "mass"))
    import mass_video
    ms = state.setdefault("mass", {})
    no = ms.get("no", 0) + 1
    rnd = random.Random()
    cities = mass_cities(ms, rnd)
    out_dir = BASE / "out"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / f"{dt.datetime.now():%Y-%m-%d_%H%M%S}_mass{no}.mp4"
    log(f"«1000 шарик» №{no}: {', '.join(k for k, _ in cities)}")
    info = mass_video.render(out, seed=rnd.randrange(1, 10 ** 9), cities=cities, no=no, log=log)
    named = rnd.sample([k for k, _ in cities], 3)
    title = f"1000 шарик! {', '.join(named)}… Қай қала жеңеді? Какой город победит? №{no}"
    if len(title) > 90:
        title = f"1000 шарик! Қай қала жеңеді? 1000 шариков — какой город победит? №{no}"
    city_line = ", ".join(k for k, _ in cities)
    desc = ("1000 шарик — 10 қала. Қай қаланың шариктері кубокқа көбірек түседі?\n"
            "1000 шариков — 10 городов. Чьих шариков в кубке окажется больше?\n\n"
            f"Қатысушылар / Участники: {city_line}\n\n"
            "Сен қай қалаға жанкүйерсің? Пікірге жаз 👇\n"
            "За какой город болеешь? Пиши в комментариях 👇\n\n"
            "#қайқалажеңеді #қазақстан #казахстан #гонкашариков #1000шариков")
    tags = ["1000 шарик", "1000 шариков", "қай қала жеңеді", "какой город победит", "гонка шариков",
            "marble race", "1000 marbles"] + [k for k, _ in cities][:4]
    out.with_suffix(".txt").write_text(title + "\n\n" + desc, encoding="utf-8")
    log(f"«1000 шарик» №{no}: победил {info['winner']}, топ-3: {', '.join(info['ranking'][:3])}, "
        f"в кубке {info['in_cup']}, ролик {info['duration']:.0f} с")
    if test:
        log(f"Тестовый режим: ничего не выкладываю. Ролик: {out}")
        return 0
    link = None
    want_yt = cfg.get("post_to_youtube") and (BASE / "yt_token.json").exists() and not no_youtube
    if want_yt:
        try:
            import yt_upload
            link = yt_upload.upload(out, title, desc, tags, cfg)
            log(f"YouTube: {link}")
        except Exception as e:
            log(f"YouTube: ошибка {e}")
            notify(f"«1000 шарик» №{no} собран, но не выложен: {e}")
    if link or not want_yt:
        ms["no"] = no
        cnt = ms.setdefault("cnt", {})
        for k, _ in cities:
            cnt[k] = cnt.get(k, 0) + 1
        ms.setdefault("results", []).append({"no": no, "date": f"{dt.datetime.now(ASTANA).date()}",
                                             "winner": info["winner"], "top3": info["ranking"][:3],
                                             "in_cup": info["in_cup"], "link": link})
        ms["results"] = ms["results"][-300:]
        state["n_done"] = state.get("n_done", 0) + 1
        state.setdefault("history", []).append({"date": f"{dt.date.today()}", "title": title,
                                                "links": [link] if link else ["вручную"]})
        state["history"] = state["history"][-200:]
        state_f.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    if link and cfg.get("first_comment", True):
        post_first_comment(link, RL.LEAGUES["cities"]["first_comment"], log)
    return 0 if (link or not want_yt) else 1


def run_chat(BASE, cfg, log, notify, state, state_f, test, no_youtube):
    """H61 (06.12.2026): переписка на казахском — текст из kz_chats.json, ролик рендерится отдельным процессом
    (kz_chats.py render). Переписки кончились или ролик не собрался — выходит «1000 шарик» (слот не пропадает)."""
    import subprocess
    import kz_chats
    kz_chats.refresh(log)
    bank = kz_chats.load()
    key = (kz_chats.mix_key(state, bank) if hasattr(kz_chats, "mix_key") else None) or kz_chats.next_key(state, bank)
    if not key:
        log("Переписки кончились — вместо них «1000 шарик»")
        notify("Переписки на казахском кончились — вышел «1000 шарик». Нужны новые в kz_chat_bank.py")
        return run_mass(BASE, cfg, log, notify, state, state_f, test, no_youtube)
    no = len(state.get("chat_done", [])) + 1
    m = kz_chats.meta(key, bank)
    out_dir = BASE / "out"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / f"{dt.datetime.now():%Y-%m-%d_%H%M%S}_chat_{key}.mp4"
    log(f"Переписка №{no}: {key} — {m['title']}")
    t0 = time.time()
    r = subprocess.run([sys.executable, str(BASE / "kz_chats.py"), "render", key, str(out)], cwd=str(BASE),
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=1200)
    if r.returncode != 0 or not out.exists() or out.stat().st_size < 200_000:
        raise RuntimeError(f"переписка {key} не собралась: {(r.stderr or r.stdout)[-400:]}")
    log(f"Переписка №{no} собрана за {time.time() - t0:.0f} с ({out.stat().st_size / 1e6:.1f} МБ)")
    out.with_suffix(".txt").write_text(m["title"] + "\n\n" + m["description"], encoding="utf-8")
    if test:
        log(f"Тестовый режим: ничего не выкладываю. Ролик: {out}")
        return 0
    link = None
    want_yt = cfg.get("post_to_youtube") and (BASE / "yt_token.json").exists() and not no_youtube
    if want_yt:
        try:
            import yt_upload
            link = yt_upload.upload(out, m["title"], m["description"], m["tags"], cfg)
            log(f"YouTube: {link}")
        except Exception as e:
            log(f"YouTube: ошибка {e}")
            notify(f"Переписка №{no} собрана, но не выложена: {e}")
    if link and cfg.get("first_comment", True) and bank.get("first_comment"):
        post_first_comment(link, bank["first_comment"], log, tries=2, pause=30)   # 13.12: вопрос зрителям под переписку
    if link or not want_yt:
        state.setdefault("chat_done", []).append(key)
        state["n_done"] = state.get("n_done", 0) + 1
        state.setdefault("history", []).append({"date": f"{dt.date.today()}", "title": m["title"],
                                                "links": [link] if link else ["вручную"]})
        state["history"] = state["history"][-200:]
        state_f.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if (link or not want_yt) else 1


def run(BASE, cfg, log, notify, test=False, no_youtube=False):
    state_f = BASE / "state.json"
    state = json.loads(state_f.read_text(encoding="utf-8")) if state_f.exists() else \
        {"used_titles": [], "n_done": 0, "history": []}
    league, is_theme, last_slot = pick_league(cfg, state, sys.argv)
    try:
        if league == "chat":
            try:
                rc = run_chat(BASE, cfg, log, notify, state, state_f, test, no_youtube)
            except Exception as e:
                log(f"Переписка не вышла: {e}\n{traceback.format_exc()}")
                notify(f"Переписка не собралась ({str(e)[:200]}) — вместо неё «1000 шарик»")
                league = "mass"
                rc = run_mass(BASE, cfg, log, notify, state, state_f, test, no_youtube)
        elif league == "mass":
            rc = run_mass(BASE, cfg, log, notify, state, state_f, test, no_youtube)
        else:
            rc = run_league(BASE, cfg, log, notify, state, state_f, league, is_theme, test, no_youtube, last_slot)
    except Exception as e:
        if league == "cities":
            raise
        log(f"Тема «{league}» не собралась: {e}\n{traceback.format_exc()}")
        log("Вместо неё — гонка городов")
        notify(f"Тема «{league}» не собралась ({e}) — вышла гонка городов")
        if is_theme and not test:
            state["theme_turn"] = state.get("theme_turn", 0) + 1   # завтра — следующая тема
        rc = run_league(BASE, cfg, log, notify, state, state_f, "cities", False, test, no_youtube)

    if cfg.get("post_to_youtube") and (BASE / "yt_token.json").exists() and not no_youtube and not test:
        try:
            import yt_queue
            if yt_queue.pending():
                yt_queue.upload_next(cfg, 1)
        except Exception as e:
            log(f"Очередь YouTube: ошибка {e}")

    out_dir = BASE / "out"
    keep = cfg.get("keep_days", 7)
    for f in list(out_dir.glob("*.mp4")) + list(out_dir.glob("*.txt")):
        if time.time() - f.stat().st_mtime > keep * 86400:
            f.unlink()
    return rc


if __name__ == "__main__":
    from pathlib import Path
    if "comment" in sys.argv:
        sys.exit(comment_last(Path(__file__).resolve().parent))
    print(__doc__)
