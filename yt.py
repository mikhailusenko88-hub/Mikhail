"""Выкладка на YouTube (канал Flagball Arena) напрямую через API, только requests.

Ключ берётся из секрета GitHub FLAGBALL_YT — одна строка JSON:
{"client_id": "...", "client_secret": "...", "refresh_token": "..."}
"""
import json
import os
import re
import time

import requests

API = "https://www.googleapis.com/youtube/v3"
UP = "https://www.googleapis.com/upload/youtube/v3"
TAGS = ["marble race", "country marble race", "countryballs", "marble run", "elimination", "survival",
        "flags", "satisfying", "marble league", "who wins"]
CHANNEL_MUST = ("flagball", "text")   # защита: выкладываем только на Flagball Arena (или её новое имя с «text»)
PLAYLIST = "daily races"


class YT:
    def __init__(self):
        raw = os.environ.get("FLAGBALL_YT", "").strip()
        if not raw:
            raise SystemExit("нет секрета FLAGBALL_YT — вход в YouTube ещё не сделан")
        if "FB1:" in raw and ":END" in raw:
            self.k = self._fb1(raw)
            self.tok, self.t_tok = None, 0
            return
        t = raw.replace("\u201c", '"').replace("\u201d", '"').replace("\u00ab", '"').replace("\u00bb", '"')
        i, j = t.find("{"), t.rfind("}")
        if i >= 0 and j > i:
            t = t[i:j + 1]
        # при копировании с телефона длинная строка рвётся переносами — в ключах пробелов не бывает, убираем всё лишнее
        t = re.sub(r"[\s\u200b-\u200f\ufeff\u2028\u2029\u00a0]+", "", t)
        if not t.startswith("{") and '"client_id"' in t:
            t = "{" + t[t.index('"client_id"'):]
        if not t.endswith("}"):
            t = t + "}"
        try:
            self.k = json.loads(t)
            assert all(self.k.get(x) for x in ("client_id", "client_secret", "refresh_token"))
        except Exception as e:
            print("разбор секрета:", type(e).__name__, str(e)[:80].split(":")[0], flush=True)
            # сам секрет не печатаем — только приметы, чтобы понять, что вставлено
            raise SystemExit(f"секрет FLAGBALL_YT не похож на строку входа: длина {len(raw)}, "
                             f"начало {'{' if raw[:1] == '{' else 'не {'}, "
                             f"есть client_id: {'client_id' in raw}, есть refresh_token: {'refresh_token' in raw}, "
                             f"строк: {raw.count(chr(10)) + 1}")
        self.tok = None
        self.t_tok = 0

    @staticmethod
    def _fb1(raw):
        """Формат с сервера (fb-token.sh): FB1:<base64>:<проверка>:END, разбит на короткие строки."""
        import base64, hashlib
        body = raw[raw.index("FB1:") + 4:raw.rindex(":END")]
        body = re.sub(r"[^A-Za-z0-9+/=:]", "", body)       # переносы, дефисы, мусор от копирования
        b64, chk = body.rsplit(":", 1)
        data = base64.b64decode(b64 + "=" * (-len(b64) % 4))
        if hashlib.sha256(data).hexdigest()[:8] != chk:
            raise SystemExit("строка входа испорчена при копировании (не сходится проверка) — скопируй ещё раз")
        k = json.loads(data)
        assert all(k.get(x) for x in ("client_id", "client_secret", "refresh_token"))
        return k

    def h(self, extra=None):
        if not self.tok or time.time() - self.t_tok > 2700:
            r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data=dict(
                client_id=self.k["client_id"], client_secret=self.k["client_secret"],
                refresh_token=self.k["refresh_token"], grant_type="refresh_token"))
            if r.status_code != 200:
                raise SystemExit(f"Google не пустил (вход устарел?): {r.status_code} {r.text[:300]}")
            self.tok, self.t_tok = r.json()["access_token"], time.time()
        h = {"Authorization": f"Bearer {self.tok}"}
        h.update(extra or {})
        return h

    def channel(self):
        r = requests.get(f"{API}/channels", params={"part": "snippet", "mine": "true"}, headers=self.h(), timeout=30)
        r.raise_for_status()
        items = r.json().get("items", [])
        if not items:
            raise SystemExit("под этим входом нет канала")
        title = items[0]["snippet"]["title"]
        if not any(m in title.lower() for m in CHANNEL_MUST):
            raise SystemExit(f"вход сделан не в тот канал: «{title}» — выкладку отменил")
        return title

    def upload(self, path, meta):
        body = {
            "snippet": {"title": meta["title"][:100], "description": meta["description"][:4900],
                        "tags": meta.get("tags") or TAGS, "categoryId": meta.get("category", "24"), "defaultLanguage": "en"},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "embeddable": True},
        }
        if meta.get("publish_at"):         # таймер YouTube (анонс финала, 01.12.2026): закрыт до этого времени UTC
            body["status"].update({"privacyStatus": "private", "publishAt": meta["publish_at"]})
        size = os.path.getsize(path)
        r = requests.post(f"{UP}/videos", params={"uploadType": "resumable", "part": "snippet,status"},
                          headers=self.h({"Content-Type": "application/json; charset=UTF-8",
                                          "X-Upload-Content-Type": "video/mp4",
                                          "X-Upload-Content-Length": str(size)}),
                          data=json.dumps(body), timeout=60)
        if r.status_code != 200:
            raise SystemExit(f"YouTube не начал загрузку: {r.status_code} {r.text[:500]}")
        url = r.headers["Location"]
        CH = 16 * 1024 * 1024
        pos, fails = 0, 0
        with open(path, "rb") as f:
            while True:
                f.seek(pos)
                chunk = f.read(CH)
                end = pos + len(chunk) - 1
                try:
                    rr = requests.put(url, headers=self.h({"Content-Length": str(len(chunk)),
                                                          "Content-Range": f"bytes {pos}-{end}/{size}"}),
                                      data=chunk, timeout=300)
                except requests.RequestException as e:
                    rr = None
                    err = str(e)
                if rr is not None and rr.status_code in (200, 201):
                    vid = rr.json()["id"]
                    print(f"загружено: {vid}", flush=True)
                    return vid
                if rr is not None and rr.status_code == 308:
                    rg = rr.headers.get("Range")
                    pos = int(rg.split("-")[1]) + 1 if rg else 0
                    fails = 0
                    print(f"  загрузка {pos * 100 // size}%", flush=True)
                    continue
                if rr is not None and rr.status_code < 500 and rr.status_code != 429:
                    raise SystemExit(f"YouTube отказал: {rr.status_code} {rr.text[:500]}")
                fails += 1
                if fails > 8:
                    raise SystemExit(f"загрузка оборвалась: {rr.status_code if rr is not None else err}")
                time.sleep(min(60, 2 ** fails))
                q = requests.put(url, headers=self.h({"Content-Length": "0", "Content-Range": f"bytes */{size}"}),
                                 timeout=60)
                if q.status_code in (200, 201):
                    return q.json()["id"]
                rg = q.headers.get("Range")
                pos = int(rg.split("-")[1]) + 1 if (q.status_code == 308 and rg) else 0

    def thumbnail(self, vid, jpg):
        with open(jpg, "rb") as f:
            r = requests.post(f"{UP}/thumbnails/set", params={"videoId": vid},
                              headers=self.h({"Content-Type": "image/jpeg"}), data=f.read(), timeout=120)
        return r.status_code, r.text[:300]

    def to_playlist(self, vid):
        r = requests.get(f"{API}/playlists", params={"part": "snippet", "mine": "true", "maxResults": 50},
                         headers=self.h(), timeout=30)
        if r.status_code != 200:
            return f"плейлисты не прочитались: {r.status_code}"
        pid = next((p["id"] for p in r.json().get("items", []) if p["snippet"]["title"].strip().lower() == PLAYLIST), None)
        if not pid:
            return "плейлист Daily Races не найден"
        r = requests.post(f"{API}/playlistItems", params={"part": "snippet"}, headers=self.h(), timeout=30,
                          json={"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
        return "в плейлисте" if r.status_code == 200 else f"плейлист: {r.status_code} {r.text[:200]}"

    def status(self, vid):
        r = requests.get(f"{API}/videos", params={"part": "status", "id": vid}, headers=self.h(), timeout=30)
        items = r.json().get("items", []) if r.status_code == 200 else []
        return items[0]["status"] if items else {}

    def retitle(self, vid, title=None, description=None):
        """Поменять название/описание уже выложенного ролика (snippet целиком: categoryId обязателен)."""
        r = requests.get(f"{API}/videos", params={"part": "snippet", "id": vid}, headers=self.h(), timeout=30)
        items = r.json().get("items", []) if r.status_code == 200 else []
        if not items:
            return r.status_code, "ролик не найден"
        sn = items[0]["snippet"]
        body = {"id": vid, "snippet": {"title": (title or sn["title"])[:100],
                                         "description": description if description is not None else sn.get("description", ""),
                                         "categoryId": sn.get("categoryId", "20"), "tags": sn.get("tags", []),
                                         "defaultLanguage": sn.get("defaultLanguage", "en")}}
        r = requests.put(f"{API}/videos", params={"part": "snippet"}, headers=self.h({"Content-Type": "application/json"}),
                         data=json.dumps(body), timeout=30)
        return r.status_code, (r.json().get("snippet", {}).get("title") if r.status_code == 200 else r.text[:300])

