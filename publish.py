"""Студия «Кот Барсик»: выкладка на YouTube по строке в publish.txt (ветка studio). Вход — секрет BARSIK_YT (см. yt_barsik.py).

Строка (первая без «#»):
  check                                  — проверить вход: канал, плейлисты, последние ролики
  draft <релиз> <серия>                  — загрузить серию закрытым черновиком (никто не видит)
  plan  <релиз> <серия> <ГГГГ-ММ-ДДTЧЧ:ММ> — загрузить закрытой и поставить таймер выхода (время московское)
  short <релиз> <серия> <ГГГГ-ММ-ДДTЧЧ:ММ> — Shorts этой серии (ep-<релиз>-shorts.mp4) с таймером выхода; полная серия уже должна быть загружена
    … --file=<путь в ветке> — взять Shorts из файла ветки studio, а не из релиза (Shorts в формате сервера: shorts_server.py)
  cancel <id ролика>                     — снять таймер выхода (ролик остаётся закрытым)
  delete [--dry] <id>[=<id новой версии>] … — удалить закрытые дубли перезалитых серий (только без таймера, без просмотров, с живым двойником; «да» Михаила 25.11)
  retime <id ролика> <ГГГГ-ММ-ДДTЧЧ:ММ>  — перенести таймер выхода закрытого ролика (время московское)
  retime <id> <время> <id> <время> …     — то же для нескольких роликов за один запуск
  nomera [--playlist]                    — проверка номеров серий: порядок выхода, пропуски, названия на языках, порядок в плейлисте; --playlist — расставить плейлист по номерам
  stats                                  — последние ролики канала: просмотры, статус
  lang [сколько] [от скольки секунд]     — старым полным сериям проставить русский язык и категорию «Фильмы и анимация» (текст не меняется, Shorts не трогает)
  title [--dry] [--ref=<коммит mebel>] <id>:<серия> … — русское название невышедшей серии взять с карточки страницы (описание, метки, язык и таймер не меняются; Михаил 16.12: «почему не использовать»)
  thumb <id ролика> <серия> [--file=путь]  — заменить обложку ролика на serii/<серия>/cover.jpg со страницы (или файл ветки); только закрытому (ещё не вышедшему) ролику
  kanal [--go]                           — главная канала по kanal.json (описание, трейлер для неподписанных); без --go только показать «было/станет»
  sbornik <имя> <ГГГГ-ММ-ДДTЧЧ:ММ>       — сборник серий подряд по sborniki/<имя>.json (склейка ep-<релиз>.mp4 без пересжатия, главы в описании), закрытым с таймером
<релиз> — имя сборки студии (релиз studio-<релиз>, файл ep-<релиз>.mp4); название, описание и обложка — со страницы
супруги (ветка mebel, s9kbars/serii.json и serii/<серия>/cover.jpg). Итог — youtube/status.txt и youtube/<релиз>.json.
Куда что кладётся (как на канале): полная серия — в плейлист «Все серии подряд», Shorts — в «Смешные моменты и Shorts»;
категория «Фильмы и анимация», язык русский, «для детей»; в описание серии добавляется ссылка на плейлист всех серий.
DRY=1 — ничего не отправлять, только показать, что ушло бы.
"""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys

import requests

import yt_barsik as Y

REPO = "mikhailusenko88-hub/Mikhail"
RAW = f"https://raw.githubusercontent.com/{REPO}"
MSK = dt.timezone(dt.timedelta(hours=3))
DRY = os.environ.get("DRY") == "1"
OUT = "youtube"


def say(*a):
    print(*a, flush=True)


def finish(lines, data=None, name=None):
    os.makedirs(OUT, exist_ok=True)
    now = dt.datetime.now(MSK).strftime("%d.%m.%Y %H:%M МСК")
    if Y.REPAIR_NOTE and not lines[0].startswith("СБОЙ"):
        lines = lines + ["ВНИМАНИЕ: " + Y.REPAIR_NOTE]
    open(f"{OUT}/status.txt", "w", encoding="utf-8").write("\n".join([lines[0] + f"  ({now})"] + lines[1:]) + "\n")
    if data is not None and name:
        json.dump(data, open(f"{OUT}/{name}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    say("\n".join(lines))


def request_line():
    for ln in open("publish.txt", encoding="utf-8"):
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            return ln.split()
    return []


def card(num, ref="mebel"):
    loc = os.environ.get("SERII_JSON")                      # для проверки без сети
    d = json.load(open(loc, encoding="utf-8")) if loc else requests.get(f"{RAW}/{ref}/s9kbars/serii.json", timeout=30).json()
    it = next((x for x in d.get("items", []) if str(x.get("num")) == str(num)), None)
    if not it:
        raise SystemExit(f"серии {num} нет на странице (serii.json)")
    if f"серия {num}" not in it["title"].lower():
        raise SystemExit(f"в названии нет «серия {num}»: {it['title']}")
    return it


def fetch(url, path, min_bytes):
    subprocess.run(["curl", "-sSL", "--fail", "--retry", "3", "-o", path, url], check=True)
    n = os.path.getsize(path)
    if n < min_bytes:
        raise SystemExit(f"файл слишком мал ({n} байт): {url}")
    return n


def when_utc(s):
    t = dt.datetime.strptime(s, "%Y-%m-%dT%H:%M").replace(tzinfo=MSK)
    left = (t - dt.datetime.now(MSK)).total_seconds()
    if left < 20 * 60:
        raise SystemExit(f"время выхода {s} МСК ближе 20 минут или уже прошло")
    if left > 30 * 86400:
        raise SystemExit(f"время выхода {s} МСК дальше 30 дней — похоже на ошибку")
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), t.strftime("%d.%m.%Y %H:%M МСК")


def ep_num(title):
    """Номер полной серии из русского названия; Shorts и сборники — None."""
    t = title.lower()
    if "#shorts" in t or "подряд" in t:
        return None
    m = re.search(r"серия\s*(\d+)", t) or re.search(r"(\d+)\s*серия", t)
    return int(m.group(1)) if m else None


LATE = set()   # вышедшие не по порядку; 15–16.12.2026 такие были (61, 62) — перенумерованы 16.12 (youtube/renum-2026-12-16.json)


def order_errors(rows, start=None):
    """Порядок номеров. rows — [(номер, время ISO, открыта ли)]. Правило Михаила 16.12.2026: «чтобы все ровненько шло» —
    номер = порядок выхода, без пропусков и повторов. Вышедшие не по порядку, если такие есть, — в LATE."""
    err, fut = [], sorted([(t, n) for n, t, pub in rows if not pub])
    pub = {n for n, t, p in rows if p}
    for (t1, n1), (t2, n2) in zip(fut, fut[1:]):
        if n2 <= n1:
            err.append(f"{n1} ({t1[:16]}) выходит раньше {n2} ({t2[:16]})")
    have = pub | {n for _, n in fut}
    top = max([n for n in pub if n not in LATE], default=0)
    for t, n in fut:
        if n <= top:
            err.append(f"{n} ещё не вышла, а {top} уже открыта")
    if fut:
        err += [f"пропущен номер {k}" for k in range(min(n for _, n in fut), max(n for _, n in fut)) if k not in have]
    dup = [n for _, n in fut]
    err += [f"два ролика с номером {n} на таймере" for n in sorted({x for x in dup if dup.count(x) > 1 or x in pub})]
    return err


def ep_rows(vids):
    return [(ep_num(v["title"]), v.get("publishAt") or v.get("published") or "", v["privacy"] == "public") for v in vids
            if ep_num(v["title"]) and (v["privacy"] == "public" or v.get("publishAt"))]


def po_nomeram(yt, pe, its):
    """Плейлист «Все серии подряд» — по номерам (порядок в Studio — «Manually sorted», 16.12.2026). Сборники и ролики без номера остаются на местах."""
    moved = []
    for _ in range(60):
        nums = [(k, ep_num(x["title"])) for k, x in enumerate(its) if ep_num(x["title"])]
        wrong = next(((k, n) for (k0, n0), (k, n) in zip(nums, nums[1:]) if n < n0), None)
        if not wrong:
            break
        k, n = wrong
        dst = next(k2 for k2, n2 in nums if n2 > n)
        ok, msg = yt.move_item(pe["id"], its[k], dst)
        if not ok and "MANUAL" in msg:                  # у плейлиста сортировка «по дате добавления»: место не задать — хвост убрать и добавить заново по номерам
            cut = next(q for q, (x1, x2) in enumerate(zip([n3 for _, n3 in nums], sorted(n3 for _, n3 in nums))) if x1 != x2)
            tail = [its[q] for q, _ in nums[cut:]]
            first = sorted(ep_num(x["title"]) for x in tail)
            keepn = []                                   # начало хвоста, уже стоящее по порядку, не трогаем
            for x in tail:
                if len(keepn) < len(first) and ep_num(x["title"]) == first[len(keepn)]:
                    keepn.append(ep_num(x["title"]))
            redo = sorted([x for x in tail if ep_num(x["title"]) not in keepn], key=lambda x: ep_num(x["title"]))
            for x in redo:
                yt.drop_item(x)
            moved += [f"{ep_num(x['title'])} добавлена заново: {yt.to_playlist(x['id'])[:12]}" for x in redo]
            break
        moved.append(f"{n}: место {k + 1} → {dst + 1}" + ("" if ok else f" ❌ {msg}"))
        if not ok:
            break
        its.insert(dst, its.pop(k))
    return moved


_CAPS = [("новым годом", "Новым годом"), ("новый год", "Новый год"), ("нового года", "Нового года"), ("рождеством", "Рождеством"),
         ("рождество", "Рождество"), ("рождества", "Рождества"), ("барсик", "Барсик"), ("рон", "Рон"), ("пик", "Пик"), ("топа", "Топа"), ("филя", "Филя")]


def _caps(s):
    """01.01.2027: «С НОВЫМ ГОДОМ!» после lower() стало «С новым годом!» (Shorts 82) — праздники и имена героев — с большой буквы."""
    for lo, up in _CAPS:
        s = re.sub(r"(?<![\wЁё])" + lo + r"(?![\wЁё])", up, s)
    return s


def short_name(it):
    """Название серии для Shorts: из строки сценария «СЕРИЯ: 27. Почему лодка не тонет?», иначе — вопрос из названия ролика.
    12.12.2026 (Михаил: «у нас все мультики почему да почему»): если название ролика по новой схеме — картинка впереди
    («🐦 ВОРОБЕЙ-ШАРИК?! Почему птички зимой круглые | …»), Shorts берёт её же: «Воробей-шарик?! Почему птички зимой круглые»."""
    first = re.sub(r"^[^\wЁё]+", "", (it.get("title") or "").split("|")[0]).strip()
    mh = re.match(r"(.+?[?!]+)\s*(.*)$", first)
    if mh and not first.upper().startswith(("ПОЧЕМУ", "КАК ", "КУДА ", "КТО ", "ГДЕ ", "ЗАЧЕМ ")) and "Секрет" not in first:
        hook, rest = mh.group(1).strip(), mh.group(2).strip()
        if hook.isupper():
            hook = _caps(hook[:1] + hook[1:].lower())
        return (hook + (" " + rest if rest else "")).strip()
    m = re.search(r"СЕРИЯ:\s*\d+\.\s*(.+)", it.get("scenario") or "")
    if m:
        return m.group(1).strip()
    t = re.sub(r"[^\w\s?!,.«»—-]", "", it["title"].split("|")[0]).strip()
    return _caps(t[:1] + t[1:].lower()).replace("?!", "?") if t.isupper() else t


def short(yt, a, rel, num, it, body_when, last, pe):
    """Shorts серии: как на канале — своё название, ссылка на полную серию, плейлист «Смешные моменты и Shorts»."""
    full = [v for v in last if v["title"].strip() == it["title"].strip()]
    full.sort(key=lambda v: not (v["privacy"] == "public" or v.get("publishAt")))   # 23.11: при пересборке (38e) старый ролик без таймера — Shorts ведёт на тот, что выйдет
    if not full:
        return finish([f"SHORTS НЕ ЗАГРУЖАЛ: полной серии {num} на канале ещё нет — сначала plan {rel} {num} <время>"])
    nm = next((x.split("=", 1)[1].replace("_", " ") for x in a if x.startswith("--name=")), None) or short_name(it)   # в publish.txt пробелы в названии — через «_»   # 08.12: второй Shorts к серии — своё название (опыт по образцу Shorts 37)
    body = Y.short_body(nm, num, full[0]["id"], pe["id"] if pe else None, body_when[0])
    same = [v for v in last if v["title"].strip() == body["snippet"]["title"].strip()]
    if same and "--again" not in a:
        return finish([f"SHORTS НЕ ЗАГРУЖАЛ: такой уже есть ({same[0]['privacy']}, https://youtu.be/{same[0]['id']}). Повтор — только с --again"])
    full_at = full[0].get("publishAt") or full[0].get("published")
    if full[0]["privacy"] == "private" and full[0].get("publishAt") and body_when[0] < full[0]["publishAt"]:
        return finish([f"SHORTS НЕ ЗАГРУЖАЛ: он вышел бы раньше полной серии ({full_at}) — ссылка вела бы на закрытый ролик"])
    os.makedirs("tmp", exist_ok=True)
    own = next((x.split("=", 1)[1] for x in a if x.startswith("--file=")), None)   # 22.11: свой файл из ветки (Shorts в формате сервера, проба H28)
    if own:
        if not os.path.exists(own) or os.path.getsize(own) < 500_000:
            return finish([f"SHORTS НЕ ЗАГРУЖАЛ: нет файла {own} в ветке studio"])
        subprocess.run(["cp", own, "tmp/short.mp4"], check=True); mb = os.path.getsize(own) / 1e6
    else:
        mb = fetch(f"https://github.com/{REPO}/releases/download/studio-{rel}/ep-{rel}-shorts.mp4", "tmp/short.mp4", 500_000) / 1e6
    say(f"Shorts серии {num}, файл {mb:.0f} МБ; загружаю закрытым, выход {body_when[1]}")
    vid = yt.upload("tmp/short.mp4", body)
    pl, st = yt.to_playlist(vid, "short"), yt.status(vid)
    ok = st.get("privacyStatus") == "private" and bool(st.get("publishAt"))
    data = {"mode": "short", "release": rel, "episode": int(num), "id": vid, "url": f"https://youtu.be/{vid}", "full": full[0]["id"],
            "title": body["snippet"]["title"], "publishAt": st.get("publishAt"), "when": body_when[1], "status": st, "playlist": pl, "mb": round(mb, 1)}
    head = f"SHORTS ЗАГРУЖЕН, выйдет {body_when[1]}" if ok else f"SHORTS ЗАГРУЖЕН, НО СТАТУС НЕ ТОТ: {st}"
    finish([f"{head}: серия {num} — https://youtu.be/{vid}", body["snippet"]["title"], f"{pl}; для детей: {st.get('selfDeclaredMadeForKids')}; обработка: {st.get('processing')}",
            f"править в Studio: https://studio.youtube.com/video/{vid}/edit"], data, f"{rel}-short")


def main():
    a = request_line()
    mode = a[0] if a else ""
    if mode not in ("check", "draft", "plan", "short", "cancel", "stats", "lang", "retime", "thumb", "kanal", "sbornik", "delete", "delshort", "list", "title", "nomera", "loctitle", "renum", "opisnomer", "chistka"):
        return finish([f"НЕ ПОНЯЛ строку publish.txt: {' '.join(a)}"])
    if mode in ("draft", "plan", "short"):
        rel, num = a[1], a[2]
        it = card(num)
        body_when = when_utc(a[3]) if mode in ("plan", "short") else (None, None)
        if DRY:
            body = (Y.short_body(short_name(it), num, "<id полной серии>", "<id плейлиста>", body_when[0]) if mode == "short"
                    else Y.video_body(it["title"], Y.with_playlist_link(it["yt_desc"], "<id плейлиста>"), body_when[0]))
            say(json.dumps(body, ensure_ascii=False, indent=1))
            return finish([f"ПРОБА БЕЗ ОТПРАВКИ: {'Shorts серии' if mode == 'short' else 'серия'} {num} из сборки {rel}" + (f", выход {body_when[1]}" if body_when[1] else ", черновик")])
    if not os.environ.get(Y.SECRET, "").strip():
        return finish([f"ЖДУ ВХОД: нет секрета {Y.SECRET} — вход в канал ещё не сделан (режим {mode})"])
    yt = Y.YT()
    ch = yt.channel()
    title = ch["snippet"]["title"]
    if mode in ("check", "stats"):
        vids, pls = yt.last_videos(20), yt.playlists()
        os.makedirs(OUT, exist_ok=True)
        json.dump({"channel": title, "subs": ch["statistics"].get("subscriberCount"), "videos": ch["statistics"].get("videoCount"),
                   "playlists": pls, "last": vids}, open(f"{OUT}/channel.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        plan = [v for v in vids if v["privacy"] == "private" and v.get("publishAt")]
        pe, ps = yt.playlist_for("episode", pls), yt.playlist_for("short", pls)
        return finish([f"ВХОД РАБОТАЕТ: канал «{title}», роликов {ch['statistics'].get('videoCount')}",
                       "плейлисты: " + "; ".join(f"{p['title']} ({p['n']})" for p in pls),
                       f"серии пойдут в: {pe['title'] if pe else 'НЕ НАЙДЕН'}; Shorts — в: {ps['title'] if ps else 'НЕ НАЙДЕН'}",
                       "ждут выхода по таймеру: " + ("; ".join(f"{v['title'][:50]} → {v['publishAt']}" for v in plan) or "нет"),
                       "последний: " + (f"{vids[0]['title'][:70]} — {vids[0]['views']} просмотров, категория {vids[0]['category']}, для детей: {vids[0]['kids']}" if vids else "—")])
    if mode == "cancel":
        return finish([f"ОТМЕНА {a[1]}: {yt.cancel(a[1])}"])
    if mode == "list":                                         # 25.11.2026: все ролики канала (id, название, длина, доступ, просмотры) — youtube/all.json
        vids = yt.last_videos(50)
        os.makedirs(OUT, exist_ok=True); json.dump(vids, open(f"{OUT}/all.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return finish([f"СПИСОК РОЛИКОВ: {len(vids)} — youtube/all.json"])
    if mode == "delshort":                                     # 14.12.2026, «Удалить все 7» Михаила: Shorts на паузе — удалить закрытые Shorts 54–60 (только эти id; закрытые, без таймера, без просмотров)
        allow = {"_qw8RvVibZ8", "QFxO1-0700I", "RpHA2Iyv_wI", "_vf1DxKfM3c", "tYpJwRXgv1c", "Vo5KcrRdx1c", "wfAhjUjqnUY"}
        res = [f"{v}: {yt.delete_short(v, allow)}" for v in a[1:]]
        n = sum(1 for x in res if "УДАЛЁН" in x)
        return finish([f"УДАЛЕНО SHORTS: {n} из {len(a) - 1}"] + res)
    if mode == "delete":                                       # 25.11.2026, «да» Михаила: delete [--dry] <id> … — только закрытые дубли без таймера и без просмотров, у которых есть живой двойник
        dry = "--dry" in a
        ids = [x for x in a[1:] if not x.startswith("--")]
        keep = {"DSKSoIpqPvc", "nCJHU-PLZK8", "P6UAa77a-vE", "EuvuGeu65bU", "mo1ZnkhjVYI", "E7MJ9DqFk40", "kLap1CYx4bs", "x_yxFUnwokg",
                "3U-NlUBrul4", "WYEunfcK7QI", "9WkWQUeXjCk", "DplvBw_v7lQ", "gMOUtnaFbMo", "7iOil55C5UI", "2s6cvqVQV_w", "A6r6Yt8_U0A", "Y2dZtLjoXKI", "KipDUECNzwE", "rTKjyRowWIE", "NxPBVc1wM3s", "7qrfLsifEBc", "-SxEYxI4XyM", "2frUx8xZu24", "ko1NB7Hx32Q", "SCE7JcQNMAM", "cjAd-R1eaH0", "dxSzLbcBfRA", "fJ8ZJ2N9cx4"}   # серии 33–41 и сборники, что выходят (при перезаливке — заменить id здесь; 27.11: 37–39 — свои голоса, 40; 28.11: 41; 30.11: 41c вместо 41b, 42c вместо 42/42b, 43e вместо 43c; сборник 37–41; 01.12: 44b; 02.12: 43f, 44c вместо 43e, 44b)
        vids = yt.last_videos(50)
        res = [f"{v}: {yt.delete_dup(v.split('=')[0], vids, keep, dry, (v.split('=') + [None])[1])}" for v in ids]   # 17.12: <старый>=<новый> — когда название новой версии другое
        n = sum(1 for x in res if ("можно удалить" if dry else "УДАЛЁН") in x)
        return finish([("ПРОБА УДАЛЕНИЯ: можно" if dry else "УДАЛЕНО ДУБЛЕЙ:") + f" {n} из {len(ids)}"] + res)
    if mode == "retime":                                       # перенести таймер: retime <id ролика> <ГГГГ-ММ-ДДTЧЧ:ММ> [<id> <время> …]
        prs = [x for x in a[1:] if not x.startswith("--")]
        todo = [(prs[k], *when_utc(prs[k + 1])) for k in range(0, len(prs), 2)]
        new = {v: at for v, at, _ in todo}
        vids = yt.last_videos(50)
        was = order_errors(ep_rows(vids))
        err = [e for e in order_errors(ep_rows([{**v, "publishAt": new.get(v["id"], v.get("publishAt"))} for v in vids])) if e not in was]
        if err and "--vne-poryadka" not in a:
            return finish(["ТАЙМЕР НЕ ПЕРЕНЕСЁН: номера пойдут не по порядку — " + "; ".join(err)])
        res = [(v, human, *yt.retime(v, at)) for v, at, human in todo]
        n = sum(1 for r in res if r[2])
        return finish([f"ТАЙМЕР {'ПЕРЕНЕСЁН' if n == len(res) else 'ПЕРЕНЕСЁН НЕ У ВСЕХ'}: {n} из {len(res)}"] +
                      [f"{'✅' if ok else '❌'} https://youtu.be/{v} — {human}: {msg}" for v, human, ok, msg in res])
    if mode == "renum":                                        # 16.12.2026: перенумеровать по youtube/renum.json [{id, old, new, cover}] — названия на всех языках и русская обложка
        rows, dry = [], "--dry" in a
        for x in json.load(open(f"{OUT}/renum.json", encoding="utf-8")):
            ok, msg = yt.renumber(x["id"], x["old"], x["new"], dry, x.get("names"))
            if ok and x.get("cover"):
                if not os.path.exists(x["cover"]):
                    ok, msg = False, msg + f"; нет файла {x['cover']}"
                elif not dry:
                    th = yt.thumbnail(x["id"], x["cover"]); msg += f"; {th}"; ok = th == "обложка поставлена"
            rows.append((ok, f"{'✅' if ok else '❌'} {x['old']} → {x['new']} https://youtu.be/{x['id']}: {msg}"))
        return finish([f"НОМЕРА {'(проба) ' if dry else ''}ПЕРЕПИСАНЫ: {sum(1 for o, _ in rows if o)} из {len(rows)}"] + [r for _, r in rows])
    if mode == "opisnomer":                                    # 16.12.2026: старый номер в описаниях перенумерованных (youtube/renum-2026-12-16.json); без --ispravit — только посмотреть
        res = [(x, *yt.desc_number(x["id"], x["old"], x["new"], "--ispravit" not in a)) for x in json.load(open(f"{OUT}/renum-2026-12-16.json", encoding="utf-8"))]
        return finish([f"НОМЕРА В ОПИСАНИЯХ: {sum(1 for r in res if r[1])} из {len(res)} в порядке"] + [f"{'✅' if ok else '❌'} {x['old']} → {x['new']} https://youtu.be/{x['id']}: {msg}" for x, ok, msg in res])
    if mode == "chistka":                                      # 22.12.2026 (Михаил: «исправляй как нужно… даже у тех, которые уже сделаны»): названия на языках без цепочек запросов; chistka --dry — только список (youtube/chistka.json)
        dry = "--dry" in a
        names = yt.titles_all(yt.all_ids())
        plan = {v: {l: n for l, t in x["loc"].items() if (n := Y.chist(l, t)) and n != t} for v, x in names.items()}
        plan = {v: c for v, c in plan.items() if c}
        os.makedirs(OUT, exist_ok=True)
        json.dump({v: {"title": names[v]["title"], "loc": {l: [names[v]["loc"][l], n] for l, n in c.items()}} for v, c in plan.items()},
                  open(f"{OUT}/chistka.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        nn = sum(len(c) for c in plan.values())
        if dry:
            ex = [f"{names[v]['title'][:40]} | {l}: {names[v]['loc'][l]} → {n}" for v, c in list(plan.items())[:3] for l, n in list(c.items())[:3]]
            return finish([f"ЧИСТКА НАЗВАНИЙ (проба): роликов {len(plan)} из {len(names)}, названий на языках {nn} — youtube/chistka.json"] + ex)
        res = [(v, *yt.set_loc_titles(v, c, vyshli=True)) for v, c in plan.items()]
        return finish([f"ЧИСТКА НАЗВАНИЙ: роликов {sum(1 for r in res if r[1])} из {len(res)}, названий {nn}"] + [f"{'✅' if ok else '❌'} https://youtu.be/{v}: {msg}" for v, ok, msg in res])
    if mode == "loctitle":                                     # 16.12.2026: названия на языках из youtube/loc_title.json {id: {язык: название}} — у 59 и 60 на es, pt, fr, hi не было номера
        res = [(v, *yt.set_loc_titles(v, t)) for v, t in json.load(open(f"{OUT}/loc_title.json", encoding="utf-8")).items()]
        return finish([f"НАЗВАНИЯ НА ЯЗЫКАХ: {sum(1 for r in res if r[1])} из {len(res)}"] + [f"{'✅' if ok else '❌'} https://youtu.be/{v}: {msg}" for v, ok, msg in res])
    if mode == "nomera":                                       # 16.12.2026 (Михаил: «всю нумерацию пересмотри»)
        vids = yt.last_videos(50)
        live = [v for v in vids if ep_num(v["title"]) and (v["privacy"] == "public" or v.get("publishAt"))]
        err, names = order_errors(ep_rows(vids)), yt.titles_all([v["id"] for v in live])
        rows = []
        for v in sorted(live, key=lambda v: v.get("publishAt") or v.get("published") or ""):
            n, loc = ep_num(v["title"]), names.get(v["id"], {}).get("loc", {})
            bad = {l: t for l, t in loc.items() if re.findall(r"\d+", t) and str(n) not in re.findall(r"\d+", t)}
            none = [l for l, t in loc.items() if not re.findall(r"\d+", t)]
            err += [f"{n}: номер в названии на {l} другой — {t}" for l, t in bad.items()]
            rows.append(f"{n} | {(v.get('publishAt') or v.get('published') or '')[:16]} | {v['privacy']} | языков {len(loc)}" + (f", без номера: {','.join(none)}" if none else "") + f" | {v['id']} | {v['title'][:60]}")
        pe = yt.playlist_for("episode", yt.playlists())
        its = yt.playlist_items(pe["id"]) if pe else []
        old = {v["id"] for v in vids if v["privacy"] == "private" and not v.get("publishAt")}   # старые закрытые копии: из плейлиста убрать, сами ролики не трогать
        drop = [x for x in its if x["title"] in ("Deleted video", "Private video") or x["id"] in old]
        gone = 0
        if "--playlist" in a:
            for x in drop:
                gone += yt.drop_item(x)
            its = yt.playlist_items(pe["id"]) if gone else its
        seq, moved = [ep_num(x["title"]) for x in its], []
        if "--playlist" in a and its:                          # серии с номером — по возрастанию на тех же местах, остальное (сборники) не трогаем
            moved = po_nomeram(yt, pe, its)
            its = yt.playlist_items(pe["id"]); seq = [ep_num(x["title"]) for x in its]
        sn = [x for x in seq if x]
        pl = [f"{b} после {c}" for c, b in zip(sn, sn[1:]) if b < c]
        dupl = sorted({x for x in sn if sn.count(x) > 1} - {4})   # 4-я — две части (Хэллоуин), 5-й серии нет: так было до нас
        return finish([f"НОМЕРА: {'всё по порядку' if not err else 'ошибок ' + str(len(err))}; плейлист: {'по порядку' if not pl and not dupl else 'не по порядку'}"] + [f"❌ {e}" for e in err] +
                      rows + [f"плейлист ({len(its)}): " + " ".join(str(x or ("удалён" if "Deleted" in t["title"] or "Private" in t["title"] else "сб")) for x, t in zip(seq, its))] +
                      ([f"в плейлисте не по порядку: {'; '.join(pl)}"] if pl else []) + ([f"в плейлисте по два раза: {dupl}"] if dupl else []) + ([f"переставлено: {'; '.join(moved)}"] if moved else []) +
                      [f"мёртвых строк в плейлисте: {len(drop)}, убрано {gone}"] )
    if mode == "title":                                        # 16.12.2026 (Михаил: «Пока да»): русское название невышедших серий — с карточки
        ref = next((x.split("=", 1)[1] for x in a if x.startswith("--ref=")), "mebel")   # коммит ветки mebel: raw отдаёт ветку с опозданием до 5 мин
        rows = []
        for pair in [x for x in a[1:] if ":" in x and not x.startswith("--")]:
            vid, num = pair.rsplit(":", 1)
            ok, msg = yt.retitle(vid, card(num, ref)["title"], f"серия {num}", dry="--dry" in a)
            rows.append((ok, f"{'✅' if ok else '❌'} {num} https://youtu.be/{vid}: {msg}"))
            if not ok and "СТОП" in msg:
                break
        n = sum(1 for ok, _ in rows if ok)
        return finish([f"НАЗВАНИЯ {'(проба) ' if '--dry' in a else ''}{n} из {len(rows)}"] + [r for _, r in rows])
    if mode == "thumb":                                        # новая обложка ещё не вышедшему ролику: thumb <id ролика> <серия> (Михаил 19.11: надпись меньше)
        vid, num = a[1], a[2]
        LOCK = {"3U-NlUBrul4": "39", "9WkWQUeXjCk": "40", "2s6cvqVQV_w": "42", "Y2dZtLjoXKI": "43", "-SxEYxI4XyM": "44", "UrV5bt9F7wI": "45"}   # обложки v6 — у каждой серии своя схема (Михаил 03.12 08:17 «Ставь и делай новые варианты»)
        if vid in LOCK and "--force" not in a:
            return finish([f"ОБЛОЖКА НЕ ЗАМЕНЕНА: у серии {LOCK[vid]} стоит обложка v6 (Михаил 03.12 «Ставь») — zametki/2026-12-03-oblozhki-v6.md; менять только с --force после «да» Михаила"])
        LOCKN = {"52": "опыт обложек: v6 и v5 меняются по дням, меняет только Claude (Михаил 07.12: «попробуй на 1 серии… не перезаливать») — zametki/2026-12-07-opyt-oblozhek-52.md"}
        if num in LOCKN and "--force" not in a:
            return finish([f"ОБЛОЖКА НЕ ЗАМЕНЕНА: серия {num} — {LOCKN[num]}; менять только с --force"])
        it, st = card(num), yt.status(vid)
        if not st:
            return finish([f"ОБЛОЖКА НЕ ЗАМЕНЕНА: ролика {vid} нет на канале"])
        if st.get("privacyStatus") != "private" and "--public" not in a:
            return finish([f"ОБЛОЖКА НЕ ЗАМЕНЕНА: https://youtu.be/{vid} уже {st.get('privacyStatus')} — вышедшее меняю только с --public (после «да» Михаила)"])
        os.makedirs("tmp", exist_ok=True)
        own = next((x.split("=", 1)[1] for x in a if x.startswith("--file=")), None)   # --file=covers/38/cover_radost.jpg — файл из этой ветки (Михаил 24.11: обложка «радость» на 38)
        if own:
            shutil.copy(own, "tmp/cover.jpg"); n = os.path.getsize("tmp/cover.jpg")
        else:
            n = fetch(f"{RAW}/mebel/s9kbars/{it.get('cover') or f'serii/{num}/cover.jpg'}", "tmp/cover.jpg", 20_000)
        th = yt.thumbnail(vid, "tmp/cover.jpg")
        return finish([("ОБЛОЖКА ЗАМЕНЕНА" if th == "обложка поставлена" else "ОБЛОЖКА НЕ ЗАМЕНЕНА") + f": серия {num} — https://youtu.be/{vid} ({st.get('privacyStatus')}, выход {st.get('publishAt')})",
                       f"{th}; файл {own or 'со страницы'} {n} байт"])
    if mode == "lang":                                         # старым полным сериям — русский язык и категория «Фильмы и анимация» (разрешил Михаил 17.11.2026)
        done, skip, shorts, errs = yt.set_lang(limit=int(a[1]) if len(a) > 1 and a[1].isdigit() else 30,      # «lang 1» — сначала одна серия на пробу
                                               min_sec=int(a[2]) if len(a) > 2 and a[2].isdigit() else 180)   # «lang 5 60» — и короткие серии-части (не Shorts)
        bad = [d for d in done if not d["text_same"] or d["now"] != ["1", "ru", "ru"]]
        return finish([f"ЯЗЫК И КАТЕГОРИЯ: исправлено серий {len(done)}, уже были в порядке {skip}, Shorts не трогал {shorts}"
                       + (f", ОШИБОК {len(errs)}" if errs else "") + (f", ПРОВЕРИТЬ {len(bad)}" if bad else ""),
                       "название и описание остались как были: " + ("да, у всех" if all(d["text_same"] for d in done) else "НЕ У ВСЕХ")]
                      + [f"  {d['id']} {d['title'][:60]} — было {d['was']}, стало {d['now']}" for d in done] + errs
                      + ["короткие ролики длиннее минуты (проверить, не серии ли): " + ("; ".join(f"{x['title'][:40]} — {x['sec']} с" for x in getattr(yt, "short_list", []) if x["sec"] > 60) or "нет")],
                      {"done": done, "skip": skip, "shorts": shorts, "errs": errs, "short_list": getattr(yt, "short_list", [])}, "lang")
    if mode == "kanal":                                        # главная канала (Михаил 20.11: «ты менеджер, решаешь сам»)
        want = json.load(open("kanal.json", encoding="utf-8"))
        b = yt.branding().get("channel", {})
        lines = [f"КАНАЛ сейчас: трейлер {b.get('unsubscribedTrailer') or 'нет'}; описание {len(b.get('description') or '')} знаков",
                 "разделы главной: " + "; ".join(f"{s.get('pos')}: {s.get('type')} {s.get('title') or ''} {s.get('playlists') or ''}".strip() for s in yt.sections())]
        if "--go" not in a:
            return finish(["ПРОБА (без --go ничего не менял)"] + lines + ["станет: трейлер " + str(want.get("trailer")), "описание станет:", want.get("description", "")],
                          {"now": b, "want": want}, "kanal")
        ok, err, was, now = yt.set_branding(want.get("description"), want.get("trailer"))
        c = now.get("channel", {})
        return finish([("КАНАЛ ОБНОВЛЁН" if ok else "КАНАЛ НЕ ОБНОВЛЁН: " + err),
                       f"трейлер: было {was.get('channel', {}).get('unsubscribedTrailer') or 'нет'}, стало {c.get('unsubscribedTrailer') or 'нет'}",
                       f"описание: {'новое' if c.get('description') == want.get('description') else 'НЕ СОВПАЛО с kanal.json'}; ключевые слова сохранились: {was.get('channel', {}).get('keywords') == c.get('keywords')}"] + lines,
                      {"was": was, "now": now}, "kanal")
    if mode == "sbornik":                                      # сборник: sbornik <имя> <ГГГГ-ММ-ДДTЧЧ:ММ>
        name, (at, human) = a[1], when_utc(a[2])
        sb = json.load(open(f"sborniki/{name}.json", encoding="utf-8"))
        last, pls = yt.last_videos(50), yt.playlists()
        same = [v for v in last if v["title"].strip() == sb["title"].strip()]
        if same and "--again" not in a:
            return finish([f"НЕ ЗАГРУЖАЛ: сборник с таким названием уже есть ({same[0]['privacy']}, https://youtu.be/{same[0]['id']})"])
        # 08.12.2026 (разбор «почему нет показов», Михаил «🤝»): серии, лежавшие в уже загруженном сборнике к своему выходу (41, 43, 47, 48),
        # не получали обычной пробы YouTube. Сборник — только когда все его серии вышли не меньше 48 ч назад; обойти — флаг --early.
        early = []
        for it in sb["items"]:
            pj = f"{OUT}/{it['rel']}.json"
            eid = json.load(open(pj, encoding="utf-8")).get("id") if os.path.exists(pj) else None
            ev = next((v for v in last if v["id"] == eid), None)
            pub = ev.get("published") if ev and ev.get("privacy") == "public" else None
            age = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(pub.replace("Z", "+00:00"))).total_seconds() / 3600 if pub else -1
            if age < 48:
                early.append(f"{it['num']} ({'ещё не вышла' if age < 0 else f'{age:.0f} ч'})")
        if early and "--early" not in a:
            return finish([f"НЕ ЗАГРУЖАЛ: сборник {name} — серии вышли меньше 48 ч назад: {', '.join(early)}. Правило 08.12: сначала серия получает свою пробу, сборник — через 2 суток после последней серии"])
        if subprocess.run("command -v ffmpeg", shell=True).returncode:
            subprocess.run("sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg >/dev/null", shell=True, check=True)
        os.makedirs("tmp", exist_ok=True)
        t0, chapters, files = 0.0, [], []
        for it in sb["items"]:
            f = f"tmp/ep-{it['rel']}.mp4"
            fetch(f"https://github.com/{REPO}/releases/download/studio-{it['rel']}/ep-{it['rel']}.mp4", f, 20_000_000)
            d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())
            name_ep = it.get("name") or card(str(it["num"]))["title"].split(" | ")[0].strip()
            chapters.append(f"{int(t0 // 60)}:{int(t0 % 60):02d} {name_ep}")
            files.append(f)
            t0 += d
        open("tmp/list.txt", "w").write("".join(f"file '{os.path.basename(f)}'\n" for f in files))
        subprocess.run(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", "tmp/list.txt", "-c", "copy", "-movflags", "+faststart", "tmp/sbornik.mp4"], check=True)
        mb = os.path.getsize("tmp/sbornik.mp4") / 1e6
        pe = yt.playlist_for("episode", pls)
        desc = sb["desc"].replace("{CHAPTERS}", "\n".join(chapters)).replace("{PLAYLIST}", f"https://www.youtube.com/playlist?list={pe['id']}" if pe else f"https://www.youtube.com/{Y.HANDLE}")
        body = Y.video_body(sb["title"], desc, at)
        say(f"сборник {name}: {len(files)} серий, {t0 / 60:.1f} мин, {mb:.0f} МБ; загружаю закрытым, выход {human}")
        vid = yt.upload("tmp/sbornik.mp4", body)
        th = yt.thumbnail(vid, sb["cover"]) if os.path.exists(sb.get("cover", "")) else "обложки нет — YouTube возьмёт кадр"
        st = yt.status(vid)
        ok = st.get("privacyStatus") == "private" and bool(st.get("publishAt"))
        return finish([(f"СБОРНИК ЗАГРУЖЕН, выйдет {human}" if ok else f"СБОРНИК ЗАГРУЖЕН, НО СТАТУС НЕ ТОТ: {st}") + f": https://youtu.be/{vid}", sb["title"],
                       f"{len(files)} серий, {t0 / 60:.1f} мин, {mb:.0f} МБ; {th}; для детей: {st.get('selfDeclaredMadeForKids')}", "главы:"] + chapters,
                      {"id": vid, "url": f"https://youtu.be/{vid}", "title": sb["title"], "publishAt": st.get("publishAt"), "chapters": chapters, "mb": round(mb), "status": st}, f"sbornik-{name}")
    last, pls = yt.last_videos(50), yt.playlists()
    pe = yt.playlist_for("episode", pls)
    if mode == "short":
        return short(yt, a, rel, num, it, body_when, last, pe)
    body = Y.video_body(it["title"], Y.with_playlist_link(it["yt_desc"], pe["id"] if pe else None), body_when[0])
    same = [v for v in last if v["title"].strip() == it["title"].strip()]
    if same and "--again" not in a:
        v = same[0]
        return finish([f"НЕ ЗАГРУЖАЛ: ролик с таким названием уже есть ({v['privacy']}, https://youtu.be/{v['id']}). Повтор — только с --again"])
    if mode == "plan" and "--vne-poryadka" not in a:           # 16.12.2026 (Михаил: «чтобы все ровненько шло»): номер серии = порядок выхода
        was = order_errors(ep_rows(last))
        err = [e for e in order_errors(ep_rows(last) + [(int(num), body_when[0], False)]) if e not in was and not ("--again" in a and e.startswith("два ролика"))]
        if err:
            return finish([f"НЕ ЗАГРУЖАЛ: номер {num} на {body_when[1]} ломает порядок — {'; '.join(err)}. Номер даётся по дате выхода, без пропусков"])
    os.makedirs("tmp", exist_ok=True)
    mb = fetch(f"https://github.com/{REPO}/releases/download/studio-{rel}/ep-{rel}.mp4", "tmp/ep.mp4", 20_000_000) / 1e6
    fetch(f"{RAW}/mebel/s9kbars/{it.get('cover') or f'serii/{num}/cover.jpg'}", "tmp/cover.jpg", 20_000)
    say(f"канал «{title}»; серия {num}, файл {mb:.0f} МБ; загружаю закрытой" + (f", выход {body_when[1]}" if body_when[1] else ""))
    vid = yt.upload("tmp/ep.mp4", body)
    th, pl, st = yt.thumbnail(vid, "tmp/cover.jpg"), yt.to_playlist(vid), yt.status(vid)
    if mode == "plan" and pe:                                  # новая серия встаёт в плейлист на своё место по номеру
        try:
            mv = po_nomeram(yt, pe, yt.playlist_items(pe["id"]))
            pl += "; на месте по номеру" + (f" ({'; '.join(mv)})" if mv else "")
        except Exception as e:
            pl += f"; порядок в плейлисте не проверен: {e}"
    ok = st.get("privacyStatus") == "private" and (mode == "draft" or bool(st.get("publishAt")))
    data = {"mode": mode, "release": rel, "episode": int(num), "id": vid, "url": f"https://youtu.be/{vid}", "studio": f"https://studio.youtube.com/video/{vid}/edit",
            "title": it["title"], "publishAt": st.get("publishAt"), "when": body_when[1], "status": st, "thumbnail": th, "playlist": pl, "mb": round(mb)}
    head = (f"ЗАГРУЖЕНО, выйдет {body_when[1]}" if mode == "plan" else "ЗАГРУЖЕНО черновиком (закрыт)") if ok else f"ЗАГРУЖЕНО, НО СТАТУС НЕ ТОТ: {st}"
    finish([f"{head}: серия {num} — https://youtu.be/{vid}", it["title"], f"{th}; {pl}; для детей: {st.get('selfDeclaredMadeForKids')}; обработка: {st.get('processing')}",
            f"править в Studio: https://studio.youtube.com/video/{vid}/edit"], data, rel)


if __name__ == "__main__":
    try:
        main()
    except SystemExit as e:
        if e.code not in (None, 0):
            finish([f"СБОЙ: {e.code}"])
            sys.exit(1)
    except Exception as e:                                     # сеть, ответ YouTube не по форме и т. п. — секретов в тексте ошибки нет
        finish([f"СБОЙ: {type(e).__name__}: {str(e)[:300]}"])
        sys.exit(1)
