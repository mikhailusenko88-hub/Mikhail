# Ghar Ki Chat — семейные переписки на хинглише

Канал: https://www.youtube.com/@gharkichathindi (UCCRN6OoNQydbry0DY2JHLiw), создан 08.12.2026.
3 ролика в день по времени Индии (IST): 12:30, 18:00, 22:00 — под пики зрителей Индии.

- `hi_chat_bank.py` — тексты переписок (очередь ORDER), `hi_chats.py` — описание, теги, рендер (ветка quotes, render_fun).
- `hi_run.py` — выкладка; `request.txt` — `mode: login | test | publish | check`.
- Вход в канал: `mode: login` → код в `status/login.txt` → google.com/device, выбрать Ghar Ki Chat, «Разрешить».
- Запуск — `.github/workflows/hi-chat.yml` в main.
