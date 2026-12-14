"""Описание, ключевые слова и баннер канала Ghar Ki Chat (mode: branding в request.txt; Михаил 08.12.2026 23:23:
«Делай всё, что надо, что к улучшению приведёт»). Аватар через API не ставится — только вручную."""
from pathlib import Path

import requests

API = "https://www.googleapis.com/youtube/v3"
DESCRIPTION = """Ghar Ki Chat 😂 — har ghar ki family chats!

Mummy ka "khana khaya?", Papa ke good morning forwards, Saas-Bahu ki baatein, Bhai-Behen ki ladai aur family group ka drama — sab kuch ek chat mein.

📱 Roz 3 nayi chats — 12:30 PM, 6 PM aur 10 PM (IST)
👇 Aapke ghar mein bhi aisa hota hai? Comment karo
❤️ Subscribe karo aur family group mein share karo

Sab chats aur kirdaar kaalpanik hain — bas hasne ke liye.

#gharkichat #familychat #chatstory #funnychat #hinglish"""
KEYWORDS = ('"ghar ki chat" "family chat" "whatsapp chat" "chat story" "funny chat" hinglish "saas bahu" '
            '"mummy papa" "family group" "hindi comedy" "desi family" shorts')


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
    ch.update(description=DESCRIPTION, keywords=KEYWORDS, defaultLanguage="hi", country="IN")   # страна — 15.12.2026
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
