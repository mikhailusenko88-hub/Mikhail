# Bizim Aile Grubu — семейные переписки на турецком

Канал: https://www.youtube.com/@bizimailegrubu (UCCovjC-H0G_Lt8P6rGYQEEA), создан 20.12.2026 (бренд-аккаунт на основном Google).
3 ролика в день по времени Турции (UTC+3, как Москва): 13:00, 18:00, 21:00.

- `tr_chat_bank.py` — тексты (очередь ORDER), перевод на русский — для Михаила; `tr_chats.py` — описание (только турецкий), теги, рендер (ветка quotes).
- `tr_run.py` — выкладка; `request.txt` — `mode: login | test | publish | check | branding`.
- Вход: `mode: login` → код в `status/login.txt` → google.com/device, выбрать «Bizim Aile Grubu».
- Запуск — `.github/workflows/tr-chat.yml` в main; по расписанию — будильник сервера (`gh_timer.txt` в ветке kz-bot).
