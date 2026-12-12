#!/bin/bash
# «Почему так?» — гипотеза H49 (27.11.2026, «да» Михаила): в слоте 15:00 МСК — живые кадры вместо значка.
#   Фон — настоящие видеоклипы по теме: Pixabay (28.11: Pexels перестал выдавать новые ключи), бесплатная лицензия,
#   указывать автора не нужно; горизонтальные клипы обрезаются по центру до 9:16;
#   на кадре — подпись 2–4 слова, голос Альбины, музыка и звуки — как сейчас. 7 роликов подряд, потом само выключится.
#   Нет ключа, нет клипов или любая ошибка — ролик выходит в обычном виде (значок), бот не ломается.
#   Ставит live.py, одну вставку в make_video.py (build → live при live_hours) и две настройки в config.json.
# Запуск на сервере (команда «Сервер» на iPhone):
#   RAW=https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/<коммит>; curl -fsSL --max-time 40 $RAW/deploy_pochemu_live.sh | RAW=$RAW bash 2>&1
# С ключом (одна команда: записать ключ и поставить):  K="КЛЮЧ"; RAW=...; curl ... | RAW=$RAW bash -s -- --key "$K" 2>&1
#   ключ Pixabay (цифры-дефис-буквы, pixabay.com/api/docs после входа) → PIXABAY_API_KEY; любой другой → PEXELS_API_KEY.
# Вернуть как было:  ... | RAW=$RAW bash -s -- --back 2>&1
# --hours 15,19 — живые кадры в этих часах МСК (02.12.2026 Михаил: «2 из 3 переведем»); без флага — как было.
# 05.12.2026 (H49b): в часы живых кадров бот сам берёт тему, для которой кадры есть; тема без кадров уходит в 11:00 (значок).
# 02.12.2026: точный подбор кадров — live_media.json (запросы, проверка тегов клипа, темы только со значком);
#   --restart — начать опыт заново: 7 роликов 15:00 с ближайшего (прежние 4 шли с неточными кадрами).
# 12.12.2026: --days N — срок живых кадров в днях (по умолчанию 7). Опыт 02–08.12 выигран: живые 15:00/19:00
#   досматривали лучше значка, а 09.12 срок кончился и все ролики снова пошли со значком.
#   В конце — какие клипы бот возьмёт для ближайших роликов (теги и ссылки), без сборки и выкладки.
# Безопасно: всё скачивается и проверяется в стороне; прежний make_video.py хранится как make_video.py.bak-live;
# при любой ошибке возвращает назад и пишет «НЕ ВСТАЛО». Повторный запуск ничего не ломает.
set -u
RAW=${RAW:-https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot}
TAG=bak-live
NDAYS=7
RESTART=0; for a in "$@"; do [ "$a" = "--restart" ] && RESTART=1; done
HOURS=""; prev=""; for a in "$@"; do [ "$prev" = "--hours" ] && HOURS="$a"; prev="$a"; done   # --hours 15,19 — в какие часы МСК живые кадры
prev=""; for a in "$@"; do [ "$prev" = "--days" ] && NDAYS="$a"; prev="$a"; done   # --days 60 — на сколько дней (12.12: опыт окончен, живые кадры — насовсем)
case "$NDAYS" in [1-9]|[1-9][0-9]|[1-3][0-9][0-9]) ;; *) echo "!! --days: число дней, например 60"; exit 1;; esac
case "$HOURS" in ""|[0-9]*) ;; *) echo "!! --hours: часы через запятую, например 15,19"; exit 1;; esac
MARK="# --- живые кадры (H49)"

fail() { echo "!! $1"; echo "НЕ ВСТАЛО — на сервере ничего не изменено"; exit 1; }

# ---------- папка бота «Почему так?» ----------
is_bot() {
  [ -f "$1/make_video.py" ] && [ -f "$1/run_daily.py" ] && [ -f "$1/config.json" ] && [ -f "$1/topics_ru_v2.json" ] || return 1
  python3 -c "
import json, sys
c = json.load(open(sys.argv[1], encoding='utf-8'))
sys.exit(0 if c.get('bank_file') == 'topics_ru_v2.json' and c.get('lang', 'ru') != 'kk' and c.get('mode') != 'race' else 1)" "$1/config.json" 2>/dev/null
}
C=()
if [ -n "${BOT:-}" ]; then
  is_bot "${BOT%/}" && C=("${BOT%/}")
else
  for d in /root/*/ /opt/*/ /home/*/*/ /srv/*/; do d=${d%/}; is_bot "$d" && C+=("$d"); done
  if [ "${#C[@]}" -eq 0 ]; then
    while read -r f; do d=$(dirname "$f"); is_bot "$d" && C+=("$d"); done \
      < <(timeout 25 find / -xdev -maxdepth 6 -name topics_ru_v2.json -not -path '*/.git/*' -not -path '/tmp/*' \
            -not -path '/var/tmp/*' -not -path '/proc/*' -not -path '*.bak*' 2>/dev/null)
  fi
  if [ "${#C[@]}" -gt 1 ]; then
    CR=$(crontab -l 2>/dev/null | grep -v '^ *#' | grep run_daily)
    K=(); for d in "${C[@]}"; do echo "$CR" | grep -q "$d\(/\| \|$\)" && K+=("$d"); done
    [ "${#K[@]}" -eq 1 ] && C=("${K[@]}")
  fi
fi
[ "${#C[@]}" -eq 1 ] || fail "Не нашёл одну папку бота «Почему так?» (нашёл: ${C[*]:-ничего}). Пришли этот вывод Клоду."
D=${C[0]}
cd "$D" || fail "не открылась папка $D"
PY=python3; [ -x "$D/.venv/bin/python" ] && PY="$D/.venv/bin/python"

lock_bot() {
  [ "$(date +%M)" = "59" ] && { echo "Через минуту бот начнёт делать ролик — запусти эту команду ещё раз через 5 минут (ничего не изменено)"; exit 0; }
  exec 9>>"$D/.lock"
  if command -v flock >/dev/null; then
    flock -n 9 || { echo "Бот прямо сейчас делает ролик — запусти эту команду ещё раз через 5 минут (ничего не изменено)"; exit 0; }
  elif pgrep -f "run_daily.py" >/dev/null; then
    echo "Бот прямо сейчас делает ролик — запусти эту команду ещё раз через 5 минут (ничего не изменено)"; exit 0
  fi
}
unlock_bot() { command -v flock >/dev/null && flock -u 9; exec 9>&-; }

# ---------- ключ (Pixabay или Pexels): записать в .env и дальше ставить как обычно ----------
if [ "${1:-}" = "--key" ]; then
  KEY="${2:-}"
  [ ${#KEY} -ge 20 ] || fail "ключ короткий — скопируй его целиком (Pixabay: pixabay.com/api/docs после входа, поле key)"
  case "$KEY" in *[!A-Za-z0-9-]*) fail "в ключе лишние знаки (пробел, кавычка?) — скопируй ещё раз";; esac
  if [[ "$KEY" =~ ^[0-9]+-[A-Za-z0-9]+$ ]]; then NAME=PIXABAY_API_KEY; else NAME=PEXELS_API_KEY; fi
  touch .env && chmod 600 .env
  grep -v "^$NAME=" .env > .env.tmp; echo "$NAME=$KEY" >> .env.tmp; mv .env.tmp .env; chmod 600 .env
  echo "== Ключ записан в $D/.env ($NAME)"
fi

# ---------- вернуть как было ----------
if [ "${1:-}" = "--back" ]; then
  [ -f "make_video.py.$TAG" ] || fail "нет make_video.py.$TAG — возвращать нечего"
  lock_bot
  cp -p "make_video.py.$TAG" make_video.py || { echo "!! не вернулся make_video.py"; echo "НЕ ВСТАЛО"; exit 1; }
  "$PY" - <<'PY' || { echo "!! config.json не поправился"; echo "НЕ ВСТАЛО"; exit 1; }
import json
c = json.load(open("config.json", encoding="utf-8"))
for k in ("live_hours", "live_until"):
    c.pop(k, None)
open("config.json.tmp", "w", encoding="utf-8").write(json.dumps(c, ensure_ascii=False, indent=2) + "\n")
json.load(open("config.json.tmp", encoding="utf-8"))
PY
  mv config.json.tmp config.json
  "$PY" -m py_compile make_video.py || { echo "!! прежний make_video.py не проверился"; echo "НЕ ВСТАЛО"; exit 1; }
  unlock_bot
  echo "== Готово: «Почему так?» снова везде со значком, живые кадры выключены. Бот: $D"
  exit 0
fi

# ---------- скачать и проверить в стороне ----------
grep -q "^def build_v2" make_video.py && grep -q "^def build(" make_video.py || fail "make_video.py на сервере не того вида (нет build_v2) — пришли вывод Клоду"
T=$(mktemp -d) || fail "нет временной папки"
trap 'rm -rf "$T"' EXIT
echo "== Скачиваю (бот: $D)"
curl -fsSL --connect-timeout 10 --max-time 40 "$RAW/live.py" -o "$T/live.py" || fail "не скачался live.py"
grep -q "^def build_live" "$T/live.py" || fail "скачался не тот live.py"
"$PY" -m py_compile "$T/live.py" || fail "в скачанном live.py ошибка"
curl -fsSL --connect-timeout 10 --max-time 40 "$RAW/live_media.json" -o "$T/live_media.json" || fail "не скачался live_media.json"
"$PY" -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); assert isinstance(d,dict) and len(d)>10; print('   темы с точным подбором кадров:', len(d))" "$T/live_media.json" || fail "live_media.json не того вида"

# ---------- поставить ----------
lock_bot
[ -f "make_video.py.$TAG" ] || cp -p make_video.py "make_video.py.$TAG" || fail "не сохранилась копия make_video.py"
cp -p make_video.py make_video.py.prevl && cp -p config.json config.json.prevl || fail "не сохранились копии"
restore() {
  echo "!! $1 — возвращаю как было"
  cp -p make_video.py.prevl make_video.py; cp -p config.json.prevl config.json
  rm -f make_video.py.prevl config.json.prevl config.json.tmp
  echo "НЕ ВСТАЛО — на сервере всё как было"; exit 1
}
cp "$T/live.py" live.py.newl && mv live.py.newl live.py || restore "не записался live.py"
cp "$T/live_media.json" live_media.json.newl && mv live_media.json.newl live_media.json || restore "не записался live_media.json"
"$PY" - "$MARK" <<'PY' || restore "не получилось вставить живые кадры в make_video.py"
import re, sys
mark = sys.argv[1]
s = open("make_video.py", encoding="utf-8").read()
if mark in s:
    print("   код: вставка уже есть")
    sys.exit(0)
m = list(re.finditer(r"^def build\(script, cfg, out_path, work_dir, tts=speak, log=print\):\n", s, re.M))
assert len(m) == 1, "не нашёл def build(...)"
ins = (f"    {mark}: в часы live_hours — фон из настоящих клипов; не вышло — обычный вид ---\n"
       "    if cfg.get(\"live_hours\"):\n"
       "        try:\n"
       "            import live as _live\n"
       "            if _live.want(cfg):\n"
       "                return _live.build_live(script, cfg, out_path, work_dir, tts, log)\n"
       "        except Exception as _e:  # noqa: BLE001\n"
       "            log(f\"живые кадры не вышли ({_e}) — делаю обычный вид\")\n")
s = s[:m[0].end()] + ins + s[m[0].end():]
open("make_video.py", "w", encoding="utf-8").write(s)
print("   код: вставка сделана")
PY
"$PY" - <<'PY' || restore "не получилось вставить выбор темы для живых кадров в make_video.py"
# H49b (05.12.2026): в часы живых кадров бот берёт тему, для которой кадры есть; тема без кадров — в 11:00 со значком
import re, sys
mark = "# --- живые кадры (H49b)"
s = open("make_video.py", encoding="utf-8").read()
if mark in s:
    print("   выбор темы: вставка уже есть")
    sys.exit(0)
m = list(re.finditer(r"^    if formats:\n        want = formats\[n_done % len\(formats\)\]\n", s, re.M))
if len(m) != 1 or "def bank_script" not in s[:m[0].start()]:
    print("   ⚠ выбор темы: не нашёл места в bank_script — живые кадры будут как раньше (без подбора темы)")
    sys.exit(0)
ins = (f"    {mark}: в часы живых кадров — тема, для которой кадры есть ---\n"
       "    if (cfg or {}).get(\"live_hours\"):\n"
       "        try:\n"
       "            import live as _live\n"
       "            fresh = _live.live_first(fresh, formats[n_done % len(formats)] if formats else None, cfg)\n"
       "        except Exception as _e:  # noqa: BLE001\n"
       "            print(f\"живые кадры: выбор темы не вышел ({_e})\")\n")
s = s[:m[0].start()] + ins + s[m[0].start():]
open("make_video.py", "w", encoding="utf-8").write(s)
print("   выбор темы: вставка сделана (в 15:00 и 19:00 — тема, для которой есть кадры)")
PY
"$PY" -m py_compile make_video.py live.py || restore "ошибка в коде после вставки"
"$PY" - "$NDAYS" "$RESTART" "$HOURS" <<'PY' || restore "не получилось поправить config.json"
import datetime as dt, json, sys
msk = dt.datetime.now(dt.timezone(dt.timedelta(hours=3)))
start = msk.date() if (msk.hour, msk.minute) < (14, 40) else msk.date() + dt.timedelta(days=1)
until = start + dt.timedelta(days=int(sys.argv[1]) - 1)
c = json.load(open("config.json", encoding="utf-8"))
if c.get("live_until") and sys.argv[2] != "1":   # повторный запуск — срок опыта не сдвигаем (--restart — сдвигаем)
    until = dt.date.fromisoformat(c["live_until"])
    start = until - dt.timedelta(days=int(sys.argv[1]) - 1)
hours = [int(h) for h in sys.argv[3].split(",") if h.strip()] if len(sys.argv) > 3 and sys.argv[3] else (c.get("live_hours") or [15])
assert hours and all(h in (11, 15, 19) for h in hours), f"часы {hours}: бот выходит в 11, 15 и 19"
c["live_hours"] = sorted(set(hours))
c["live_until"] = until.isoformat()
open("config.json.tmp", "w", encoding="utf-8").write(json.dumps(c, ensure_ascii=False, indent=2) + "\n")
json.load(open("config.json.tmp", encoding="utf-8"))
hh = ", ".join(f"{h}:00" for h in c["live_hours"])
print(f"   живые кадры: {hh} МСК, с {start:%d.%m} по {until:%d.%m} включительно ({int(sys.argv[1]) * len(c['live_hours'])} роликов)")
PY
mv config.json.tmp config.json || restore "не записался config.json"
"$PY" - <<'PY' || restore "проверка на сервере не прошла"
import datetime as dt, json
import make_video as M
import live
cfg = json.load(open("config.json", encoding="utf-8"))
msk = dt.timezone(dt.timedelta(hours=3))
d = dt.date.fromisoformat(cfg["live_until"])
hs = cfg["live_hours"]
for h in (11, 15, 19):
    assert live.want(cfg, dt.datetime(d.year, d.month, d.day, h, 1, tzinfo=msk)) == (h in hs), h
assert "живые кадры (H49)" in open("make_video.py", encoding="utf-8").read()
live.overlay("body", "Минимум 7 см", cfg.get("channel_handle", ""), "/tmp/pochemu_live_t.png")
print("   проверка: живые кадры в " + ", ".join(f"{h}:00" for h in hs) + ", в остальные часы — значок; подпись рисуется шрифтом сервера")
PY
rm -f make_video.py.prevl config.json.prevl
unlock_bot
echo "== Встало. Бот: $D"
crontab -l 2>/dev/null | grep -v '^ *#' | grep -q "$D.*run_daily\|run_daily.*$D" \
  || echo "   ⚠ На ЭТОМ сервере бот «Почему так?» не стоит в расписании — ролики делает другой сервер. Запусти команду там."

# ---------- ключ и клипы ----------
"$PY" live.py --check 2>&1 | sed 's/^/   /'
"$PY" live.py --check >/dev/null 2>&1; RC=$?
if [ "$RC" = 3 ]; then
  echo "   ⚠ Без ключа ролик в 15:00 выйдет в обычном виде (значок). Ключ бесплатный:"
  echo "     pixabay.com/api/docs → войти (Google) → в разделе Parameters у поля key — ключ,"
  echo "     потом та же команда с --key \"КЛЮЧ\" в конце."
elif [ "$RC" != 0 ]; then
  echo "   ⚠ Ключ есть, но клипы не нашлись или сайт не ответил — ролик в 15:00 выйдет со значком. Пришли этот вывод Клоду."
fi

# ---------- справка: какие клипы бот возьмёт для ближайших роликов 15:00 (на установку не влияет) ----------
if [ "$RC" = 0 ]; then
  echo "   Какие клипы возьмёт бот (теги клипа — что на нём; ссылка — страница на Pixabay):"
  timeout 240 "$PY" live.py --preview 14 2>&1 | sed 's/^/   /' || echo "   (просмотр не собрался — на установку это не влияет)"
fi
