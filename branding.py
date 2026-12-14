"""Описание, ключевые слова и баннер канала «Үй-бүлө чаты» (mode: branding в request.txt; 14.12.2026, копия схемы
Ghar Ki Chat). Аватар через API не ставится — ставится в Studio (Настройка канала → Брендинг)."""
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
DESCRIPTION = """Үй-бүлө чаты 😂 — ар бир үйдөгү жазышуулар!

Апанын «тамак ичтиңби?», атанын «акча керекпи?», кайнене менен келин, эже-байкелер, үй-бүлө тобундагы той талкуусу — баары бир чатта.

📱 Күн сайын 3 жаңы чат — 13:00, 17:00, 20:00 (Бишкек)
👇 Сиздерде да ушундай болобу? Комментке жазыңыз
❤️ Жазылыңыз жана үй-бүлө тобуңузга бөлүшүңүз

Семейные переписки на кыргызском — смешно и знакомо каждому. Перевод на русский — в описании каждого ролика.

Бардык чаттар жана каармандар ойдон чыгарылган — күлүү үчүн гана.

#үйбүлөчаты #кыргызча #жазышуу #тамаша #kyrgyzstan"""
KEYWORDS = ('"үй-бүлө чаты" кыргызча жазышуу тамаша күлкү "кыргызча прикол" "семейный чат" переписка '
            'kyrgyzstan кыргызстан shorts')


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
    ch.update(description=DESCRIPTION, keywords=KEYWORDS, defaultLanguage="ky")
    body = {"id": c["id"], "brandingSettings": {"channel": ch}}
    if url:
        body["brandingSettings"]["image"] = {"bannerExternalUrl": url}
    r = requests.put(f"{API}/channels", params={"part": "brandingSettings"}, headers=h, json=body, timeout=60)
    log("канал:", r.status_code, r.text[:300])
    r.raise_for_status()
    got = r.json().get("brandingSettings", {})
    return (f"описание {len(got.get('channel', {}).get('description', ''))} знаков, "
            f"ключевые слова: {'да' if got.get('channel', {}).get('keywords') else 'нет'}, "
            f"баннер: {'да' if got.get('image', {}).get('bannerExternalUrl') or url else 'нет'}")
