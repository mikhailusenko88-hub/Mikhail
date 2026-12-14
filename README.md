# Үй-бүлө чаты — семейные переписки на кыргызском

Канал: https://www.youtube.com/@uybulochaty (UCsLO2DcNc_SqefxMWAmCLpw), создан 14.12.2026 (бренд-аккаунт на основном Google).
3 ролика в день по времени Бишкека (UTC+6): 13:00, 17:00, 20:00. Первый ролик — 14.12 вечером (по просьбе Михаила).

- `kg_chat_bank.py` — тексты переписок (очередь ORDER) с переводом на русский, `kg_chats.py` — описание, теги, рендер (ветка quotes, render_fun).
- `kg_run.py` — выкладка; `request.txt` — `mode: login | test | publish | check`.
- Вход в канал: `mode: login` → код в `status/login.txt` → google.com/device, выбрать «Үй-бүлө чаты», «Разрешить».
- Запуск — `.github/workflows/kg-chat.yml` в main.
