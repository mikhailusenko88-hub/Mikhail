#!/bin/bash
# «Чат с продавцом» (16.12.2026): казахский канал @bilesin_be_kz → русские смешные переписки покупателей и продавцов
# для Казахстана (Михаил: «казахский канал переделаем на русский… переписку в виде покупателей… чтобы была смешной»).
# Время выхода не меняется (с 16.12 — 08:00, 13:00, 19:00 Астаны, deploy_kz_time.sh). Тексты — kz_chats_ru.json из ветки (бот тянет его сам перед
# каждым роликом), описание и теги — тоже из банка.
# Заодно ставит новый будильник роликов на GitHub (deploy_gh_timer.sh: расписание теперь в ветке, gh_timer.txt) —
# с ним снова выходят переписки «Үй-бүлө чаты» (кыргызский).
# Ставит: kz_chats.py, kz_chats.json (= kz_chats_ru.json), config.json (lang ru, название, теги); пробует собрать
# один ролик (без выкладки) и только потом меняет. Всё прежнее — в *.bak-shop-<время>.
# Запуск на сервере (Termius):
#   curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot/deploy_shop.sh | bash 2>&1
# Вернуть как было:  ... | bash -s -- --back 2>&1
set -u
RAW=${RAW:-https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot}
D=${D:-/root/kz-bot}
STAMP=$(date +%Y%m%d-%H%M%S)
fail() { echo "!! $1"; echo "НЕ ВСТАЛО — ничего не поменял"; exit 1; }

[ -f "$D/config.json" ] && [ -f "$D/race_bot.py" ] || fail "нет папки бота $D"
cd "$D" || fail "не открылась папка $D"
PY=python3; [ -x "$D/.venv/bin/python" ] && PY="$D/.venv/bin/python"
if pgrep -f "run_daily.py" >/dev/null; then
  echo "Бот прямо сейчас делает ролик — запусти эту команду ещё раз через 5 минут (ничего не изменено)"; exit 0
fi

if [ "${1:-}" = "--back" ]; then
  last=$(ls -1t kz_chats.py.bak-shop-* 2>/dev/null | head -1)
  [ -n "$last" ] || fail "нет копии — возвращать нечего"
  s=${last#kz_chats.py.bak-shop-}
  cp -p "kz_chats.py.bak-shop-$s" kz_chats.py && cp -p "kz_chats.json.bak-shop-$s" kz_chats.json \
    && cp -p "config.json.bak-shop-$s" config.json || fail "копия не вернулась"
  echo "ГОТОВО: вернул казахские переписки (копия $s)"; exit 0
fi

echo "== 1/4 Скачиваю код ($RAW)"
T=$(mktemp -d)
curl -fsSL --max-time 60 "$RAW/kz_chats.py" -o "$T/kz_chats.py" || fail "не скачался kz_chats.py"
curl -fsSL --max-time 60 "$RAW/kz_chats_ru.json" -o "$T/kz_chats.json" || fail "не скачался kz_chats_ru.json"
"$PY" -m py_compile "$T/kz_chats.py" || fail "код не проверился"
grep -q "kz_chats_ru.json" "$T/kz_chats.py" || fail "в kz_chats.py нет русского банка — не тот коммит"
"$PY" - "$T" <<'PY' || fail "банк битый"
import json, sys
b = json.load(open(sys.argv[1] + "/kz_chats.json", encoding="utf-8"))
assert b.get("meta") and b.get("ui") and b["order"] and all(k in b["chats"] for k in b["order"])
print("   переписок в банке:", len(b["order"]), "— первая:", b["chats"][b["order"][0]]["title"])
PY

echo "== 2/4 Ставлю и пробую собрать один ролик (без выкладки, ~1 мин)"
cp -p kz_chats.py "kz_chats.py.bak-shop-$STAMP"
cp -p kz_chats.json "kz_chats.json.bak-shop-$STAMP"
cp -p config.json "config.json.bak-shop-$STAMP"
back() { cp -p "kz_chats.py.bak-shop-$STAMP" kz_chats.py; cp -p "kz_chats.json.bak-shop-$STAMP" kz_chats.json
         cp -p "config.json.bak-shop-$STAMP" config.json; fail "$1 (вернул как было)"; }
cp "$T/kz_chats.py" kz_chats.py && cp "$T/kz_chats.json" kz_chats.json || back "не скопировалось"
K=$("$PY" -c "import json; print(json.load(open('kz_chats.json',encoding='utf-8'))['order'][0])")
rm -f /tmp/kz_shop_test.mp4
if ! timeout 600 "$PY" kz_chats.py render "$K" /tmp/kz_shop_test.mp4 < /dev/null > /tmp/kz_shop_test.log 2>&1 \
   || [ "$(stat -c %s /tmp/kz_shop_test.mp4 2>/dev/null || echo 0)" -lt 200000 ]; then
  tail -5 /tmp/kz_shop_test.log
  back "пробный ролик не собрался"
fi
echo "   пробный ролик собран: $(du -h /tmp/kz_shop_test.mp4 | cut -f1), $(tail -1 /tmp/kz_shop_test.log)"
rm -f /tmp/kz_shop_test.mp4
"$PY" -c "import kz_chats as K; m=K.meta(K.load()['order'][0]); print('   описание:', m['description'].splitlines()[0], '…', len(m['tags']), 'тегов')" \
  < /dev/null || back "описание не собралось"

echo "== 3/4 Настройки канала: язык ru, название, все три слота — переписки"
"$PY" - <<'PY' || back "config.json не поправился"
import json
c = json.load(open("config.json", encoding="utf-8"))
c["lang"] = "ru"
c["channel_name"] = "Чат с продавцом"
c["youtube_category_id"] = "24"
c["yt_extra_tags"] = ["переписка", "юмор", "казахстан"]
slots = dict(c.get("race_slots") or {})
if slots and set(slots.values()) != {"chat"}:
    c.setdefault("race_slots_before_shop", slots)
    c["race_slots"] = {h: "chat" for h in slots}
json.dump(c, open("config.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("   слоты (Астана):", ", ".join(f"{h}:00" for h in sorted(c.get("race_slots", {}), key=int)) or "как были")
PY
"$PY" kz_chats.py next < /dev/null

echo "== 4/4 Будильник роликов на GitHub (расписание из ветки, + кыргызский канал)"
curl -fsSL --max-time 60 "$RAW/deploy_gh_timer.sh" | bash 2>&1 | tail -4

echo
echo "ГОТОВО. Первая русская переписка — в ближайший слот по расписанию бота."
echo "Вернуть казахские: та же команда с  -s -- --back"
