#!/bin/bash
# «Білесің бе?»: время выхода — по всплеску зрителей канала (правило Михаила 08.12.2026: «время по местному
# времени аудитории… когда у них самые сильные всплески активности»).
# Studio «Когда ваши зрители на YouTube» (28 дней): зрителей больше всего в 17–18 МСК = 19–20 по Астане,
# утром (до 13 МСК) заметно меньше. Было: 12:00, 15:00, 18:00 Астаны. Стало: 15:00, 17:00, 19:00 Астаны
# (13:00, 15:00, 17:00 МСК) — все три слота перед вечерним всплеском. Переписки и их очередь не меняются.
# 16.12.2026 «Чат с продавцом» (русские переписки, Михаил: «утренние в 9 утра… время между ними хорошее, на 3
# разных времени»): 09:00, 14:00, 19:00 Астаны (07:00, 12:00, 17:00 МСК) — утро, обед, вечерний пик, по 5 ч между.
# Другие часы: TIMES="9 15 19" bash (через curl: ... | TIMES="9 15 19" bash).
# Запуск на сервере (Termius):
#   curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot/deploy_kz_time.sh | bash
# Вернуть прежнее время: ... | bash -s -- --back
set -u
D=${D:-/root/kz-bot}
STAMP=$(date +%Y%m%d-%H%M%S)
TIMES=${TIMES:-"9 14 19"}   # часы по Астане (UTC+5)
fail() { echo "!! $1"; echo "НЕ ВСТАЛО — время не менял"; exit 1; }

[ -f "$D/config.json" ] && [ -f "$D/race_bot.py" ] || fail "нет папки бота $D"
cd "$D" || fail "не открылась папка $D"
PY=python3; [ -x "$D/.venv/bin/python" ] && PY="$D/.venv/bin/python"
"$PY" -c "import json,sys; sys.exit(0 if json.load(open('config.json',encoding='utf-8')).get('mode')=='race' else 1)" \
  || fail "в $D не бот «Білесің бе?» (mode не race)"
if pgrep -f "run_daily.py" >/dev/null; then
  echo "Бот прямо сейчас делает ролик — запусти эту команду ещё раз через 5 минут (ничего не изменено)"; exit 0
fi
cp -p config.json "config.json.bak-time-$STAMP"
crontab -l > "crontab.bak-time-$STAMP" 2>/dev/null || fail "не прочитал crontab"
restore() {
  cp -p "config.json.bak-time-$STAMP" config.json
  [ -s "crontab.bak-time-$STAMP" ] && crontab "crontab.bak-time-$STAMP"
  fail "$1 (вернул как было)"
}
BACK=0; [ "${1:-}" = "--back" ] && BACK=1

"$PY" - "$D" "$TIMES" "$BACK" <<'PY' || restore "не получилось поменять время"
import json, re, subprocess, sys, time
d, times, back = sys.argv[1], [int(x) for x in sys.argv[2].split()], sys.argv[3] == "1"
c = json.load(open("config.json", encoding="utf-8"))
slots = c.get("race_slots") or {"12": "aimaq", "15": "theme", "18": "cities"}
if back:
    old = c.pop("race_slots_before_time", None)
    if not old:
        raise SystemExit("прежнего времени нет — возвращать нечего")
    new_slots = old
else:
    c["race_slots_before_time"] = slots   # --back вернёт ровно то, что было перед этим запуском
    kinds = [v for _, v in sorted(slots.items(), key=lambda kv: int(kv[0]))]
    if len(kinds) != len(times):
        raise SystemExit(f"в расписании {len(kinds)} слота, а часов {len(times)}")
    new_slots = {str(h): k for h, k in zip(times, kinds)}
hours = sorted(int(h) for h in new_slots)
# crontab: строки запуска бота (run_daily из папки бота) — на новые часы
off = time.localtime().tm_gmtoff // 60
def server_time(h, m=0):
    t = (h * 60 + m - 300 + off) % 1440
    return t // 60, t % 60
lines = subprocess.run(["crontab", "-l"], capture_output=True, text=True).stdout.splitlines()
pat = re.compile(re.escape(d) + r"(?=[/\s;&|)'\"]|$)")
idx = [i for i, l in enumerate(lines) if not l.lstrip().startswith("#") and "run_daily" in l and pat.search(l)]
if not idx:
    raise SystemExit("в crontab нет строки запуска бота")
l = lines[idx[0]].strip()
cmd = l.split(None, 1)[1] if l.split()[0].startswith("@") else l.split(None, 5)[5]
cmd = re.sub(r"\s--league\s+\S+", "", cmd)
hdr = "# Білесің бе? (Чат с продавцом): " + ", ".join(f"{h}:00" for h in hours) + " по Астане (deploy_kz_time.sh)"
new = [hdr] + [f"{sm} {sh} * * * {cmd}" for sh, sm in (server_time(h) for h in hours)]
drop = set(idx) | {i - 1 for i in idx if i > 0 and lines[i - 1].startswith("# Білесің бе?")}
first = min(drop)
out = lines[:first] + new + [x for i, x in enumerate(lines) if i > first and i not in drop]
r = subprocess.run(["crontab", "-"], input="\n".join(out) + "\n", text=True)
if r.returncode:
    raise SystemExit("crontab не принял изменения")
c["race_slots"] = new_slots
json.dump(c, open("config.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("   строки расписания:")
for x in new:
    print("     " + x)
for h in hours:
    print(f"   {h}:00 Астаны ({h - 2:02d}:00 МСК) — {new_slots[str(h)]}")
PY
echo
echo "ГОТОВО. Проверка: crontab -l | grep run_daily"
