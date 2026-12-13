#!/bin/bash
# «Почему так?» — тест трёх новых форматов (H64, 13.12.2026). Бот перед своим роликом смотрит план
# (ветка pochemu-format-out) и в дни теста выкладывает готовые пробы вместо своих.
#   curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot/deploy_pochemu_fmt.sh | bash
#   … | bash -s -- --off   — выключить (вернуть run_daily.py как был)
# Безопасно: прежний run_daily.py хранится как run_daily.py.bak-fmt; при любой ошибке всё возвращается.
set -u
RAW=${RAW:-https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot}
MARK="# --- тест форматов (H64)"
OFF=0; for a in "$@"; do [ "$a" = "--off" ] && OFF=1; done
fail() { echo "!! $1"; echo "НЕ ВСТАЛО — на сервере ничего не изменено"; exit 1; }

is_bot() {
  [ -f "$1/make_video.py" ] && [ -f "$1/run_daily.py" ] && [ -f "$1/config.json" ] && [ -f "$1/topics_ru_v2.json" ] || return 1
  python3 -c "
import json, sys
c = json.load(open(sys.argv[1], encoding='utf-8'))
sys.exit(0 if c.get('bank_file') == 'topics_ru_v2.json' and c.get('lang', 'ru') != 'kk' and c.get('mode') != 'race' else 1)" "$1/config.json" 2>/dev/null
}
C=()
for d in /root/*/ /opt/*/ /home/*/*/ /srv/*/; do d=${d%/}; is_bot "$d" && C+=("$d"); done
if [ "${#C[@]}" -gt 1 ]; then
  CR=$(crontab -l 2>/dev/null | grep -v '^ *#' | grep run_daily)
  K=(); for d in "${C[@]}"; do echo "$CR" | grep -q "$d\(/\| \|$\)" && K+=("$d"); done
  [ "${#K[@]}" -eq 1 ] && C=("${K[@]}")
fi
[ "${#C[@]}" -eq 1 ] || fail "Не нашёл одну папку бота «Почему так?» (нашёл: ${C[*]:-ничего}). Пришли этот вывод Клоду."
D=${C[0]}
cd "$D" || fail "не открылась папка $D"
PY=python3; [ -x "$D/.venv/bin/python" ] && PY="$D/.venv/bin/python"
echo "== Бот: $D"

if [ "$OFF" = 1 ]; then
  if grep -q "$MARK" run_daily.py; then
    if [ -f run_daily.py.bak-fmt ]; then cp run_daily.py.bak-fmt run_daily.py; else
      "$PY" - <<'PY'
import re
s = open("run_daily.py", encoding="utf-8").read()
s = re.sub(r"\n    # --- тест форматов \(H64\).*?# --- конец теста форматов ---\n", "\n", s, flags=re.S)
open("run_daily.py", "w", encoding="utf-8").write(s)
PY
    fi
  fi
  "$PY" -m py_compile run_daily.py && echo "== Выключено: бот снова делает свои ролики" || echo "!! run_daily.py не компилируется — пришли вывод Клоду"
  exit 0
fi

curl -fsSL "$RAW/fmt_override.py" -o fmt_override.py.new && "$PY" -m py_compile fmt_override.py.new \
  && mv fmt_override.py.new fmt_override.py || fail "не скачался fmt_override.py"
if grep -q "$MARK" run_daily.py; then
  echo "   вставка уже есть"
else
  cp run_daily.py run_daily.py.bak-fmt
  "$PY" - <<'PY' || { cp run_daily.py.bak-fmt run_daily.py; fail "не нашёл место для вставки в run_daily.py"; }
import sys
s = open("run_daily.py", encoding="utf-8").read()
key = '    test = "--test" in sys.argv\n'
if s.count(key) != 1:
    sys.exit(1)
ins = key + '''    # --- тест форматов (H64): в дни теста — готовый ролик-проба из плана вместо своего ---
    if not test and "--no-fmt" not in sys.argv:
        try:
            import fmt_override
            if fmt_override.run(BASE, json.loads((BASE / "config.json").read_text(encoding="utf-8")), log):
                return 0
        except Exception as _e:  # noqa: BLE001
            log(f"тест форматов: ошибка {_e} — обычный ролик")
    # --- конец теста форматов ---
'''
open("run_daily.py", "w", encoding="utf-8").write(s.replace(key, ins))
PY
  "$PY" -m py_compile run_daily.py || { cp run_daily.py.bak-fmt run_daily.py; fail "ошибка в run_daily.py после вставки"; }
  echo "   вставка сделана (копия — run_daily.py.bak-fmt)"
fi
echo "== Расписание бота:"
crontab -l 2>/dev/null | grep -v '^ *#' | grep run_daily | sed 's/^/   /'
echo "== План теста (дата, время МСК, формат, название):"
timeout 60 "$PY" fmt_override.py --check 2>&1 | sed 's/^/   /'
echo "== Встало. Выключить: та же команда с  -s -- --off"
