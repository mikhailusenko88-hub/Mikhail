# Чати оилавӣ — семейные переписки на таджикском

Канал: https://www.youtube.com/@chatioilavi (UCSX6KSXsODWSmxMWsz08ANA), создан 20.12.2026 (бренд-аккаунт на основном Google).
3 ролика в день по времени Душанбе (UTC+5): 13:00, 17:00, 20:00. Первый ролик — 20.12 вечером.

- `tj_chat_bank.py` — тексты переписок (очередь ORDER) с переводом на русский, `tj_chats.py` — описание, теги, рендер (ветка quotes, render_fun).
- `tj_run.py` — выкладка; `request.txt` — `mode: login | test | publish | check | branding`.
- Вход в канал: `mode: login` → код в `status/login.txt` → google.com/device, выбрать «Чати оилавӣ», «Разрешить».
- Запуск — `.github/workflows/tj-chat.yml` в main; по расписанию — будильник сервера (`gh_timer.txt` в ветке kz-bot).
- Оформление: `make_brand.py` → `brand/avatar.png`, `brand/banner.png`; `mode: branding` — описание, ключевые слова, баннер.
