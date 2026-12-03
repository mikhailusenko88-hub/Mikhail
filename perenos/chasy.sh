#!/bin/bash
# chasy.sh — вернуть ботам на шведском сервере время выхода, как было в Казахстане.
#
# 03.12.2026: после переезда боты из crontab выходят на час раньше:
#   «Почему так?» 10:00 и 14:00 МСК вместо 11:00 и 15:00 (живые кадры привязаны к 15 и 19 МСК — не включились),
#   «Білесің бе?» 09:01 вместо 10:02. Расписание (crontab) писалось в часах казахстанского сервера,
#   а у шведского другой сдвиг от UTC.
#
# Что делает: по строке «Почему так?» в crontab считает, во сколько по МСК она срабатывает сейчас,
# и ставит серверу часовой пояс, при котором она снова срабатывает в 11, 15 и 19 МСК.
# crontab не меняет, VPN не трогает. Чтобы ни один бот не вышел дважды за день, переключает
# в «безопасную» минуту (если надо — ждёт в фоне до часа, журнал /root/chasy.log).
#
# Запуск (Termius, шведский сервер):
#   curl -fsSL <RAW>/perenos/chasy.sh -o /root/chasy.sh && bash /root/chasy.sh
# Только посмотреть:  bash /root/chasy.sh --check
# Откат:              bash /root/chasy.sh --back
set -u
MODE="${1:-}"
BAK=/root/tz.bak-chasy
LOG=/root/chasy.log

if [ "$MODE" = "--back" ]; then
  [ -s "$BAK" ] || { echo "!! нет $BAK — откатывать нечего"; exit 1; }
  old=$(cat "$BAK")
  timedatectl set-timezone "$old" && systemctl restart cron && echo "Откат: часовой пояс снова $old ($(date '+%H:%M %z'))"
  exit $?
fi

if [ "$MODE" = "--apply" ]; then
  Z="${2:?}"; T="${3:-0}"
  now=$(date +%s); [ "$T" -gt "$now" ] && sleep $((T - now))
  cur=$(timedatectl show -p Timezone --value 2>/dev/null)
  [ -s "$BAK" ] || echo "$cur" > "$BAK"
  if timedatectl set-timezone "$Z" && systemctl restart cron; then
    echo "$(TZ=Europe/Moscow date '+%d.%m %H:%M МСК'): часовой пояс $cur → $Z (сдвиг $(date +%z)), cron перезапущен"
  else
    echo "$(TZ=Europe/Moscow date '+%d.%m %H:%M МСК'): !! не получилось поставить $Z — ничего не изменено"
    exit 1
  fi
  python3 /root/chasy.py --after 2>&1
  exit 0
fi

cat > /root/chasy.py <<'PY'
import datetime as dt, re, subprocess, sys

def sh(c):
    return subprocess.run(c, shell=True, capture_output=True, text=True).stdout.strip()

MSK = dt.timezone(dt.timedelta(hours=3))
off = int(dt.datetime.now().astimezone().utcoffset().total_seconds() // 60)   # минуты от UTC
tz = sh("timedatectl show -p Timezone --value")
lines = [l for l in sh("crontab -l").splitlines() if l.strip() and not l.lstrip().startswith("#")]

def times(l):
    f = l.split()
    if len(f) < 6 or f[0].startswith("@") or "=" in f[0]:
        return []
    m, h = f[0], f[1]
    if not re.fullmatch(r"[0-9,]+", m) or not re.fullmatch(r"[0-9,]+", h):
        return []
    return [(int(H), int(M)) for H in h.split(",") for M in m.split(",")]

def msk(hm, o):                      # во сколько по МСК (минуты от полуночи)
    return (hm[0] * 60 + hm[1] - o + 180) % 1440

def hhmm(x):
    return "%02d:%02d" % (x // 60, x % 60)

def bot(key):
    return sorted(t for l in lines if key in l and "run_daily" in l for t in times(l))

poch, kz = bot("clips-bot"), bot("kz-bot")

if "--after" in sys.argv:
    print("   «Почему так?» теперь в", ", ".join(hhmm(msk(t, off)) for t in poch) or "?", "МСК (нужно 11:00, 15:00, 19:00)")
    print("   «Білесің бе?» теперь в", ", ".join(hhmm(msk(t, off)) for t in kz) or "?", "МСК (нужно 10:02, 13:02, 16:02)")
    sys.exit(0)

print(f"Сервер: часовой пояс {tz}, сдвиг UTC{off/60:+g}, сейчас {dt.datetime.now(MSK):%H:%M} МСК; tzdata {sh("dpkg-query -W -f='${Version}' tzdata")}")
if not poch:
    print("!! в crontab нет строки «Почему так?» (clips-bot … run_daily) — ничего не менял. Пришли экран Claude.")
    sys.exit(1)
now_p = [msk(t, off) for t in poch]
print("«Почему так?» сейчас выходит в", ", ".join(hhmm(x) for x in now_p), "МСК")
if kz:
    print("«Білесің бе?» сейчас выходит в", ", ".join(hhmm(msk(t, off)) for t in kz), "МСК")

want = [660, 900, 1140]
if len(now_p) != 3:
    print("!! у «Почему так?» не 3 выхода в день — ничего не менял. Пришли экран Claude.")
    sys.exit(1)
d = [((a - b + 720) % 1440) - 720 for a, b in zip(sorted(now_p), want)]
if len(set(d)) != 1 or d[0] % 60:
    print("!! расписание не похоже на «11, 15, 19 со сдвигом» — ничего не менял. Пришли экран Claude.")
    sys.exit(1)
d = d[0]
if d == 0:
    print("Время уже верное (11:00, 15:00, 19:00) — менять нечего.")
    sys.exit(0)

new = off + d
named = {0: "Etc/UTC", 180: "Europe/Moscow", 240: "Asia/Dubai", 300: "Asia/Tashkent", 360: "Asia/Bishkek"}
if new in named:
    zone = named[new]
elif new % 60 == 0 and -720 <= new <= 840:
    h = new // 60
    zone = "Etc/GMT%+d" % (-h) if h else "Etc/UTC"
else:
    print(f"!! нужен сдвиг UTC{new/60:+g} — такого пояса не подобрал, ничего не менял.")
    sys.exit(1)
print(f"Нужно: UTC{new/60:+g} (пояс {zone}) — тогда «Почему так?» снова в 11:00, 15:00, 19:00.")
if kz:
    print("   «Білесің бе?» станет в", ", ".join(hhmm(msk(t, new)) for t in kz), "МСК")

# не дать ни одной задаче с точным временем сработать дважды или пропасть: ждём, пока «сейчас» не попадает
# между старым и новым временем ни одной из них
allt = [t for l in lines for t in times(l)]
now = dt.datetime.now(MSK)
cur = now.hour * 60 + now.minute
wait_to = cur
span = abs(d)
for _ in range(10):
    moved = False
    for t in allt:
        a, b = msk(t, off), msk(t, new)
        start = a if d < 0 else b          # от более раннего из двух времён — на span минут вперёд
        if (wait_to - start) % 1440 <= span + 1:
            wait_to += span + 3 - (wait_to - start) % 1440
            moved = True
    if not moved:
        break
if wait_to - cur > 130:
    print("!! пришлось бы ждать больше двух часов — ничего не менял. Пришли экран Claude.")
    sys.exit(1)
ts = int((now + dt.timedelta(minutes=wait_to - cur)).timestamp())
print(f"ZONE={zone} AT={ts if wait_to > cur else 0} HHMM={hhmm(wait_to % 1440)}")
PY

OUT=$(python3 /root/chasy.py 2>&1); RC=$?
echo "$OUT" | grep -v '^ZONE='
[ $RC -eq 0 ] || exit $RC
L=$(echo "$OUT" | grep '^ZONE=') || exit 0
[ "$MODE" = "--check" ] && { echo "(--check: только посмотрел, ничего не менял)"; exit 0; }
Z=$(echo "$L" | sed -E 's/.*ZONE=([^ ]+).*/\1/'); AT=$(echo "$L" | sed -E 's/.*AT=([0-9]+).*/\1/'); HM=$(echo "$L" | sed -E 's/.*HHMM=([0-9:]+).*/\1/')
[ -f /usr/share/zoneinfo/"$Z" ] || { echo "!! на сервере нет пояса $Z — ничего не менял"; exit 1; }
if [ "$AT" = "0" ]; then
  bash /root/chasy.sh --apply "$Z" 0 2>&1 | tee -a "$LOG"
else
  nohup bash /root/chasy.sh --apply "$Z" "$AT" >> "$LOG" 2>&1 &
  echo "Переключу сам в $HM МСК (чтобы ни один бот не вышел дважды). Окно можно закрыть."
  echo "Проверить потом: cat $LOG"
fi
echo "Откат, если что: bash /root/chasy.sh --back"
