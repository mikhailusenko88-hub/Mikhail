"""Описание, ключевые слова и баннер канала «Yaari Chat» (бывш. Ghar Ki Chat; mode: branding в request.txt).
20.12.2026 — переименован под молодёжные переписки. Аватар через API не ставится — только в Studio."""
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
DESCRIPTION = """Yaari Chat 😂 — dosti, pyaar aur padhai ki sabse funny WhatsApp chats!

Bestie ki roasting, crush ko propose, exam se pehle ki raat, hostel ki masti — sab ek chat mein.

📱 Roz 3 nayi chats — 12:30 PM, 6 PM aur 10 PM (IST)
👇 Apne us dost ko tag karo
❤️ Subscribe karo aur dosto ke group mein share karo

दोस्ती, प्यार और पढ़ाई की मज़ेदार चैट — रोज़ नई चैट!

Sab chats aur kirdaar kaalpanik hain — bas hasne ke liye.

#yaarichat #funnychat #whatsappchat #hindichat #dosti"""
KEYWORDS = ('"yaari chat" "funny chat" "whatsapp chat" "hindi chat" "chat story" dosti "best friend" crush '
            '"college life" "hostel life" hinglish "hindi comedy" shorts')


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
    ch.update(description=DESCRIPTION, keywords=KEYWORDS, defaultLanguage="hi")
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
