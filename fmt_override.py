"""Тест форматов «Почему так?» (H64, 13.12.2026, «да» Михаила: «все три по очереди и посмотрим, какой лучше заходит»).
run_daily.py перед сборкой своего ролика спрашивает план: если на этот день и слот есть готовый ролик-проба
(«Угадай, что это», «Сравнение размеров», «Что будет, если…»), бот выкладывает его вместо своего и выходит.
План и ролики — ветка pochemu-format-out (plan.json, <key>.mp4). Нет записи или любая ошибка — бот работает как раньше.
"""
import datetime as dt
import json
import time
import urllib.request
from pathlib import Path

RAW = "https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/pochemu-format-out"
MSK = dt.timezone(dt.timedelta(hours=3))
WINDOW = dt.timedelta(minutes=100)


def _get(url, timeout=60):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return r.read()


def _same_recent(yt_mod, title):
    """Ролик с таким названием уже вышел за последние 20 минут? (загрузка дошла, а ответ YouTube потерялся)"""
    try:
        yt = yt_mod._yt()
        ch = yt.channels().list(part="contentDetails", mine=True).execute()
        up = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        items = yt.playlistItems().list(part="snippet", playlistId=up, maxResults=5).execute().get("items", [])
        want = f"{title[:91].rstrip()} #shorts"
        now = dt.datetime.now(dt.timezone.utc)
        for it in items:
            sn = it["snippet"]
            t = dt.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
            if sn["title"] == want and now - t < dt.timedelta(minutes=20):
                return f"https://youtube.com/shorts/{sn['resourceId']['videoId']}"
    except Exception:  # noqa: BLE001
        return None
    return None


def install_retry(log=print, pauses=(60, 120)):
    """Повтор выкладки на YouTube (13.12.2026, «да» Михаила): 12.12 в 15:00 загрузка оборвалась «timed out»
    и ролик пропал. Теперь 3 попытки (пауза 1 и 2 мин); перед повтором — проверка, не дошёл ли ролик всё же,
    чтобы не выложить дважды. Действует и на ролики теста, и на обычные ролики бота (тот же модуль yt_upload)."""
    try:
        import yt_upload
    except Exception:  # noqa: BLE001
        return
    if getattr(yt_upload.upload, "_retry", False):
        return
    orig = yt_upload.upload

    def upload(path, title, description, tags, cfg):
        for i in range(len(pauses) + 1):
            try:
                return orig(path, title, description, tags, cfg)
            except Exception as ex:  # noqa: BLE001
                if i == len(pauses):
                    raise
                log(f"YouTube: попытка {i + 1} не вышла ({ex}) — повтор через {pauses[i]} с")
                time.sleep(pauses[i])
                link = _same_recent(yt_upload, title)
                if link:
                    log("YouTube: ролик всё же дошёл с прошлой попытки — второй раз не выкладываю")
                    return link
    upload._retry = True
    yt_upload.upload = upload


def due(plan, now, done):
    for e in plan:
        h, m = map(int, e["time"].split(":"))
        t = dt.datetime.fromisoformat(e["date"]).replace(hour=h, minute=m, tzinfo=MSK)
        if abs(now - t) <= WINDOW and e["key"] not in done:
            return e
    return None


def run(base, cfg, log, now=None):
    base = Path(base)
    st_f = base / "fmt_state.json"
    st = json.loads(st_f.read_text(encoding="utf-8")) if st_f.exists() else {"done": [], "history": []}
    now = now or dt.datetime.now(MSK)
    install_retry(log)
    try:
        plan = json.loads(_get(f"{RAW}/plan.json?t={int(now.timestamp())}", 30))
    except Exception as e:  # noqa: BLE001
        log(f"тест форматов: план не скачался ({e}) — обычный ролик")
        return False
    e = due(plan, now, set(st["done"]))
    if not e:
        return False
    out = base / "out" / f"fmt_{e['key']}.mp4"
    out.parent.mkdir(exist_ok=True)
    data = _get(f"{RAW}/{e['key']}.mp4", 180)
    if len(data) < 300_000:
        raise RuntimeError(f"ролик {e['key']} скачался не целиком ({len(data)} байт)")
    out.write_bytes(data)
    log(f"тест форматов: {e['format']} — {e['title']}")
    links = []
    if cfg.get("post_to_youtube") and (base / "yt_token.json").exists():
        import yt_upload
        links.append("YouTube: " + yt_upload.upload(out, e["title"], e["description"], e.get("tags", []), cfg))
    if cfg.get("post_to_vk"):
        try:
            import vk_upload
            url, kind = vk_upload.upload(str(out), e["title"].replace(" #shorts", ""), e["description"], cfg, log)
            links.append(f"VK: {url}")
        except Exception as ex:  # noqa: BLE001
            log(f"тест форматов: VK не вышло ({ex})")
    st["done"].append(e["key"])
    st["history"].append({"at": f"{now:%Y-%m-%d %H:%M}", "key": e["key"], "format": e["format"], "links": links})
    st_f.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    log("тест форматов: " + " | ".join(links or ["выложено"]))
    try:
        out.unlink()
    except OSError:
        pass
    return True


if __name__ == "__main__":
    import sys
    plan = json.loads(_get(f"{RAW}/plan.json"))
    for e in plan:
        print(e["date"], e["time"], e["format"], "|", e["title"])
    if "--check" in sys.argv:
        for e in plan:
            n = len(_get(f"{RAW}/{e['key']}.mp4", 180))
            print(e["key"], f"{n / 1e6:.1f} МБ", "ok" if n > 300_000 else "!! мало")
