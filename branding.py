"""Описание, ключевые слова и баннер канала «Чати оилавӣ» (mode: branding в request.txt; 20.12.2026, копия схемы
Үй-бүлө чаты). Аватар через API не ставится — ставится в Studio (Настройка канала → Брендинг)."""
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
DESCRIPTION = """Чати оилавӣ 😂 — чатҳое, ки дар ҳар хона ҳаст!

«Хӯрок хӯрдӣ?»-и оча, «пул лозим?»-и дада, келин ва хушдоман, апаю акаҳо, тӯй дар чати оилавӣ — ҳама дар як чат.

📱 Ҳар рӯз 3 чати нав — 13:00, 17:00, 20:00 (Душанбе)
👇 Дар оилаи шумо ҳам ҳамин хел мешавад? Дар коммент нависед
❤️ Обуна шавед ва ба чати оилаатон фиристед

Семейные переписки на таджикском — смешно и знакомо каждому. Перевод на русский — в описании каждого ролика.

Ҳамаи чатҳо ва қаҳрамонон бофта шудаанд — фақат барои хандидан.

#чатиоилавӣ #тоҷикӣ #чат #шӯхӣ #tajikistan"""
KEYWORDS = ('"чати оилавӣ" тоҷикӣ чат шӯхӣ хандаовар "хушдоман ва келин" "семейный чат" переписка '
            'tajikistan тоҷикистон точикистон душанбе shorts')


def apply(y, banner="brand/banner.png", log=print):
    h = y.h()
    url = None
    p = Path(banner)
    if p.exists():
        r = requests.post(f"https://www.googleapis.com/upload/youtube/v3/channelBanners/insert?uploadType=media",
                          headers={**h, "Content-Type": "image/png"}, data=p.read_bytes(), timeout=120)
        log("баннер:", r.status_code, r.text[:200])
        r.raise_for_status()
        url = r.json()["url"]
    c = requests.get(f"{API}/channels", params={"part": "brandingSettings", "mine": "true"}, headers=h,
                     timeout=30).json()["items"][0]
    br = c.get("brandingSettings", {})
    ch = dict(br.get("channel", {}))
    ch.update(description=DESCRIPTION, keywords=KEYWORDS, defaultLanguage="tg")
    body = {"id": c["id"], "brandingSettings": {"channel": ch}}
    if url:
        body["brandingSettings"]["image"] = {"bannerExternalUrl": url}
    r = requests.put(f"{API}/channels", params={"part": "brandingSettings"}, headers=h, json=body, timeout=60)
    if r.status_code == 400:                       # «tg» могут не принять — тогда без языка
        log("канал (с tg):", r.status_code, r.text[:200])
        ch.pop("defaultLanguage", None)
        r = requests.put(f"{API}/channels", params={"part": "brandingSettings"}, headers=h, json=body, timeout=60)
    log("канал:", r.status_code, r.text[:300])
    r.raise_for_status()
    got = r.json().get("brandingSettings", {})
    return (f"описание {len(got.get('channel', {}).get('description', ''))} знаков, "
            f"ключевые слова: {'да' if got.get('channel', {}).get('keywords') else 'нет'}, "
            f"баннер: {'да' if got.get('image', {}).get('bannerExternalUrl') or url else 'нет'}")
