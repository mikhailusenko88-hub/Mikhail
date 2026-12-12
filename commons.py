"""Фото со свободной лицензией с Wikimedia Commons для формата «Угадай, что это» (GitHub Actions).
python3 commons.py name=NAME q="strawberry macro" [n=4] [minw=3000]
Берёт только CC0 / общественное достояние / CC BY (без SA и NC), ширина от minw.
Кладёт в out/NAME/: cand_K.jpg (до 3600 px), cand_K.json (автор, лицензия, ссылка), sheet.jpg (обзор).
"""
import io
import json
import re
import sys
from pathlib import Path

import requests
from PIL import Image

A = dict(a.split("=", 1) for a in sys.argv[1:] if "=" in a)
NAME, Q = A["name"], A["q"].replace("+", " ")
N, MINW = int(A.get("n", 4)), int(A.get("minw", 3000))
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "PochemuTakFormatBot/1.0 (https://github.com/mikhailusenko88-hub/Mikhail; educational shorts)"}
OK = re.compile(r"^(cc0|public domain|pd|cc by \d(\.\d)?|cc-by-\d(\.\d)?)$", re.I)


def strip(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


r = requests.get("https://commons.wikimedia.org/w/api.php", headers=UA, timeout=60, params=dict(
    action="query", format="json", generator="search", gsrsearch=f"{Q} filetype:bitmap", gsrnamespace=6,
    gsrlimit=40, prop="imageinfo", iiprop="url|size|extmetadata|mime", iiurlwidth=3600))
pages = sorted(r.json().get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
got = []
for p in pages:
    ii = (p.get("imageinfo") or [{}])[0]
    md = ii.get("extmetadata", {})
    lic = strip(md.get("LicenseShortName", {}).get("value"))
    if ii.get("width", 0) < MINW or not OK.match(lic) or ii.get("mime") not in ("image/jpeg", "image/png"):
        print("пропуск:", p["title"], ii.get("width"), lic)
        continue
    url = ii.get("thumburl") or ii["url"]
    try:
        im = Image.open(io.BytesIO(requests.get(url, headers=UA, timeout=120).content)).convert("RGB")
    except Exception as e:  # noqa: BLE001
        print("не скачалось:", p["title"], e)
        continue
    k = len(got)
    im.save(OUT / f"cand_{k}.jpg", quality=93)
    info = dict(title=p["title"], page=ii.get("descriptionurl"), license=lic,
                artist=strip(md.get("Artist", {}).get("value")), credit=strip(md.get("Credit", {}).get("value")),
                desc=strip(md.get("ImageDescription", {}).get("value"))[:300], size=[im.width, im.height])
    (OUT / f"cand_{k}.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print("взял:", k, p["title"], im.size, lic, info["artist"][:60])
    got.append(im)
    if len(got) >= N:
        break
if got:
    th = [g.copy() for g in got]
    for t in th:
        t.thumbnail((600, 600))
    sheet = Image.new("RGB", (600 * len(th), 600), "white")
    for k, t in enumerate(th):
        sheet.paste(t, (600 * k, 0))
    sheet.save(OUT / "sheet.jpg", quality=85)
print("итого:", len(got))
