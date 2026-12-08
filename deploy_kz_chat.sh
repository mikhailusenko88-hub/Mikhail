#!/bin/bash
# «Білесің бе?» H61 (06.12.2026, Михаил: «давай, так и сделаем… может и все 3 сразу поменяем»):
#   с 07.12 все три слота (12:00, 15:00, 18:00 Астаны = 10:00, 13:00, 16:00 МСК) — переписки на казахском.
#   Тексты — kz_chats.json (бот сам подтягивает свежий из ветки перед каждым роликом), ролик рисует рендер переписок
#   Living Lines (копия в папке quotes-lite). Не собралась переписка или кончились — выходит «1000 шарик».
# 08.12.2026 (Михаил: «картинки попробуем на казахском канале»): рендер с картинками «[photo:kz_…]» — в quotes-lite
#   добавлена папка brand/photos, kz_chats.py берёт очередь order2 (с 09.12 средний слот дня — переписка с картинкой).
#   Пробный ролик — первая переписка с картинкой. Тот же запуск обновляет и прежнюю установку.
# Ставит: race_bot.py (слот "chat"), kz_chats.py, kz_chats.json, папку quotes-lite, scipy; пробует собрать один ролик
#   (без выкладки) и только потом меняет расписание. Прежнее расписание хранится в config.json → race_slots_before_chat.
# Запуск на сервере (Termius):
#   RAW=https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/<коммит>; curl -fsSL --max-time 40 $RAW/deploy_kz_chat.sh | RAW=$RAW bash 2>&1
# Вернуть прежнее расписание:  ... | RAW=$RAW bash -s -- --back 2>&1
set -u
# ВАЖНО: скрипт идёт через «curl | bash» — всё, что читает stdin (ffmpeg внутри рендера), запускать с < /dev/null,
# иначе оно съедает кусок самого скрипта (06.12.2026: «bash: line 78: -f: command not found»).
RAW=${RAW:-https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot}
D=${D:-/root/kz-bot}
fail() { echo "!! $1"; echo "НЕ ВСТАЛО — расписание не менял"; exit 1; }

[ -f "$D/config.json" ] && [ -f "$D/race_bot.py" ] || fail "нет папки бота $D"
cd "$D" || fail "не открылась папка $D"
PY=python3; [ -x "$D/.venv/bin/python" ] && PY="$D/.venv/bin/python"
"$PY" -c "import json,sys; sys.exit(0 if json.load(open('config.json',encoding='utf-8')).get('mode')=='race' else 1)" \
  || fail "в $D не бот «Білесің бе?» (mode не race)"
if pgrep -f "run_daily.py" >/dev/null; then
  echo "Бот прямо сейчас делает ролик — запусти эту команду ещё раз через 5 минут (ничего не изменено)"; exit 0
fi

# ---------- вернуть как было ----------
if [ "${1:-}" = "--back" ]; then
  "$PY" - <<'PY' || fail "config.json не поправился"
import json
c = json.load(open("config.json", encoding="utf-8"))
old = c.pop("race_slots_before_chat", None)
if not old:
    raise SystemExit("прежнего расписания нет — возвращать нечего")
c["race_slots"] = old
json.dump(c, open("config.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("   расписание:", old)
PY
  echo "ГОТОВО: прежнее расписание вернул (переписок больше нет)"; exit 0
fi

echo "== 1/5 Скачиваю код ($RAW)"
T=$(mktemp -d)
for f in race_bot.py kz_chats.py kz_chats.json; do
  curl -fsSL --max-time 60 "$RAW/$f" -o "$T/$f" || fail "не скачался $f"
done
"$PY" -m py_compile "$T/race_bot.py" "$T/kz_chats.py" || fail "код не проверился"
grep -q "def run_chat" "$T/race_bot.py" || fail "в race_bot.py нет переписок — не тот коммит"
"$PY" -c "import json,sys; b=json.load(open(sys.argv[1],encoding='utf-8')); print('   переписок в банке:', len(b['order']), '+ с картинками:', len(b.get('order2', b['order'])) - len(b['order']))" "$T/kz_chats.json" \
  || fail "kz_chats.json битый"

echo "== 2/5 Библиотеки (scipy, numpy)"
if ! "$PY" -c "import scipy, numpy, PIL" 2>/dev/null; then
  "$PY" -m pip install -q scipy numpy pillow 2>&1 | tail -2
  "$PY" -c "import scipy, numpy, PIL" || fail "scipy не поставился"
fi
command -v ffmpeg >/dev/null || fail "нет ffmpeg"

echo "== 3/5 Рендер переписок (ветка quotes → quotes-lite)"
command -v git >/dev/null || { apt-get install -y -qq git >/dev/null 2>&1 || (apt-get update -qq && apt-get install -y -qq git) >/dev/null 2>&1; }
command -v git >/dev/null || fail "нет git"
rm -rf quotes-lite.new
git clone -q --depth 1 --filter=blob:none --sparse -b quotes --single-branch \
    https://github.com/mikhailusenko88-hub/mikhail quotes-lite.new || fail "ветка quotes не скачалась"
git -C quotes-lite.new sparse-checkout set --no-cone '/*.py' '/fonts/' '/brand/emoji/' '/brand/photos/' || fail "sparse-checkout"
grep -q "names = c.get" quotes-lite.new/render_fun.py || fail "в render_fun.py нет группового чата — старая ветка quotes"
grep -q "PHOTOS" quotes-lite.new/render_fun.py && [ -f quotes-lite.new/brand/photos/kz_chek.png ] \
  || fail "в ветке quotes нет картинок для переписок"
echo "   картинок: $(ls quotes-lite.new/brand/photos | grep -c '^kz_')"
rm -rf quotes-lite.old; [ -d quotes-lite ] && mv quotes-lite quotes-lite.old; mv quotes-lite.new quotes-lite; rm -rf quotes-lite.old

echo "== 4/5 Ставлю код и пробую собрать один ролик (без выкладки, ~1 мин)"
cp -p race_bot.py race_bot.py.bak-chat
cp "$T/race_bot.py" race_bot.py && cp "$T/kz_chats.py" kz_chats.py && cp "$T/kz_chats.json" kz_chats.json
K=$("$PY" -c "
import json; b=json.load(open('kz_chats.json',encoding='utf-8'))
o=b.get('order2') or b['order']
print(next((k for k in o if any(m[1].startswith('[photo') for m in b['chats'][k]['msgs'])), o[0]))")
echo "   пробная переписка: $K"
rm -f /tmp/kz_chat_test.mp4
if ! timeout 600 "$PY" kz_chats.py render "$K" /tmp/kz_chat_test.mp4 < /dev/null > /tmp/kz_chat_test.log 2>&1 \
   || [ "$(stat -c %s /tmp/kz_chat_test.mp4 2>/dev/null || echo 0)" -lt 200000 ]; then
  tail -5 /tmp/kz_chat_test.log
  cp -p race_bot.py.bak-chat race_bot.py
  fail "пробный ролик не собрался (код вернул как был)"
fi
echo "   пробный ролик собран: $(du -h /tmp/kz_chat_test.mp4 | cut -f1), $(tail -1 /tmp/kz_chat_test.log)"
rm -f /tmp/kz_chat_test.mp4

echo "== 5/5 Расписание: все три слота — переписки"
"$PY" - <<'PY' || { cp -p race_bot.py.bak-chat race_bot.py; fail "config.json не поправился"; }
import json
c = json.load(open("config.json", encoding="utf-8"))
slots = dict(c.get("race_slots") or {"12": "aimaq", "15": "theme", "18": "cities"})
if "race_slots_before_chat" not in c and set(slots.values()) != {"chat"}:
    c["race_slots_before_chat"] = slots
c["race_slots"] = {h: "chat" for h in slots}
json.dump(c, open("config.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
for h in sorted(c["race_slots"], key=int):
    print(f"   {h}:00 Астаны ({int(h) - 2:02d}:00 МСК) — переписка")
print("   прежнее:", c.get("race_slots_before_chat"))
PY
"$PY" kz_chats.py next
echo
echo "ГОТОВО. Первая переписка — в ближайший слот. Вернуть как было: та же команда с  -s -- --back"
