"""Описание, ключевые слова и баннер канала «Bizim Aile Grubu» (mode: branding в request.txt; 20.12.2026, копия схемы
Чати оилавӣ). Аватар через API не ставится — ставится в Studio (Настройка канала → Брендинг)."""
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
DESCRIPTION = """Bizim Aile Grubu 😂 — her evde olan mesajlaşmalar!

Annenin «Yemek yedin mi?», babanın «Kombiyi kim açtı?», kayınvalide ve gelin, abla-kardeş, aile grubundaki yılbaşı planları — hepsi tek bir grupta.

📱 Her gün 3 yeni mesajlaşma — 13:00, 18:00, 21:00
👇 Sizin evde de böyle mi? Yorumlara yazın
❤️ Abone olun ve aile grubunuza gönderin

Tüm mesajlaşmalar ve karakterler hayal ürünüdür — sadece gülmek için.

#bizimailegrubu #komik #mesajlaşma #ailegrubu #mizah"""
KEYWORDS = ('"bizim aile grubu" komik mesajlaşma "aile grubu" whatsapp komedi mizah "komik mesajlar" '
            'anne baba kayınvalide shorts')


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
    ch.update(description=DESCRIPTION, keywords=KEYWORDS, defaultLanguage="tr")
    body = {"id": c["id"], "brandingSettings": {"channel": ch}}
    if url:
        body["brandingSettings"]["image"] = {"bannerExternalUrl": url}
    r = requests.put(f"{API}/channels", params={"part": "brandingSettings"}, headers=h, json=body, timeout=60)
    if r.status_code == 400:                       # язык могут не принять — тогда без языка
        log("канал (с языком):", r.status_code, r.text[:200])
        ch.pop("defaultLanguage", None)
        r = requests.put(f"{API}/channels", params={"part": "brandingSettings"}, headers=h, json=body, timeout=60)
    log("канал:", r.status_code, r.text[:300])
    r.raise_for_status()
    got = r.json().get("brandingSettings", {})
    return (f"описание {len(got.get('channel', {}).get('description', ''))} знаков, "
            f"ключевые слова: {'да' if got.get('channel', {}).get('keywords') else 'нет'}, "
            f"баннер: {'да' if got.get('image', {}).get('bannerExternalUrl') or url else 'нет'}")
