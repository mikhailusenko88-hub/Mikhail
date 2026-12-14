#!/bin/bash
# «Отбасы чаты»: обновить на сервере копию рендера переписок (папка quotes-lite) из ветки quotes.
# 15.12.2026, H67 (Михаил: «чтобы чат начинался быстрее»): первое сообщение видно с первого кадра,
# без пустого чата и «жазып жатыр…». Ключ "fast" уже лежит в kz_chats.json (бот берёт банк из ветки сам),
# но старая копия рендера его не знает — поэтому нужен этот шаг.
#
# Запуск — Termius «vpn-тихий» (шведский сервер), одна строка:
#   curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot/deploy_quotes_lite.sh | bash
# Что делает: скачивает рендер, собирает один пробный ролик (не выкладывает), если ролик собрался — ставит
# новый рендер, если нет — оставляет прежний. Расписание и бота не трогает.
# Всё, что может читать ввод, — с < /dev/null (скрипт идёт через «curl | bash»).

D=${D:-/root/kz-bot}
fail() { echo "!! $1"; echo "НЕ ВСТАЛО — рендер прежний, ничего не поменял"; exit 1; }

cd "$D" 2>/dev/null || fail "нет папки бота $D"
[ -f kz_chats.py ] && [ -d quotes-lite ] || fail "в $D нет kz_chats.py или quotes-lite"
if pgrep -f "run_daily.py" >/dev/null; then
  echo "Бот прямо сейчас делает ролик — запусти эту команду ещё раз через 5 минут (ничего не изменено)"; exit 0
fi
PY=python3; [ -x "$D/.venv/bin/python" ] && PY="$D/.venv/bin/python"

echo "== 1/3 Скачиваю рендер переписок (ветка quotes)"
rm -rf quotes-lite.new
git clone -q --depth 1 --filter=blob:none --sparse -b quotes --single-branch \
    https://github.com/mikhailusenko88-hub/mikhail quotes-lite.new </dev/null || fail "ветка quotes не скачалась"
git -C quotes-lite.new sparse-checkout set --no-cone '/*.py' '/fonts/' '/brand/emoji/' '/brand/photos/' </dev/null \
  || fail "sparse-checkout"
grep -q 'v.get("fast")' quotes-lite.new/render_fun.py || fail "в ветке quotes нет быстрого старта"
grep -q "PHOTOS" quotes-lite.new/render_fun.py && grep -q "names = c.get" quotes-lite.new/render_fun.py \
  || fail "в ветке quotes нет картинок или группового чата"

echo "== 2/3 Свежий банк и пробный ролик (не выкладывается)"
"$PY" -c "import kz_chats; kz_chats.refresh()" </dev/null
KEY=$("$PY" -c "import json; b=json.load(open('kz_chats.json', encoding='utf-8')); print((b.get('order2') or b['order'])[0])" </dev/null)
FAST=$("$PY" -c "import json; print(json.load(open('kz_chats.json', encoding='utf-8')).get('ui', {}).get('fast'))" </dev/null)
echo "   переписка для пробы: $KEY, быстрый старт в банке: $FAST"
rm -rf quotes-lite.old
mv quotes-lite quotes-lite.old && mv quotes-lite.new quotes-lite || fail "не переложилась папка"
rm -f /tmp/kz_fast_test.mp4
timeout 600 "$PY" kz_chats.py render "$KEY" /tmp/kz_fast_test.mp4 </dev/null 2>&1 | tail -n 2
SIZE=$(stat -c %s /tmp/kz_fast_test.mp4 2>/dev/null || echo 0)
if [ "$SIZE" -lt 100000 ]; then
  rm -rf quotes-lite && mv quotes-lite.old quotes-lite
  fail "пробный ролик не собрался (размер $SIZE) — вернул прежний рендер"
fi
rm -rf quotes-lite.old

echo "== 3/3 ГОТОВО: рендер обновлён, пробный ролик собрался ($((SIZE / 1024)) КБ, /tmp/kz_fast_test.mp4)"
echo "   Следующая переписка «Отбасы чаты» начнётся сразу с первого сообщения."
