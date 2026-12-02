#!/bin/bash
# obnovit-noch — ночное обновление сервера: обновления безопасности Ubuntu в пределах той же версии
# (НЕ переход на новую версию, do-release-upgrade не запускается), потом перезагрузка и проверка VPN после неё.
#
# Назначить на ближайшие 03:30 по Москве (один раз):
#   curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/obnovit-noch.sh | bash -s -- plan
# Другое время:   ... | bash -s -- plan "2026-12-03 04:00"      (время московское)
# Потом на сервере:  obnovit-noch itog     — что было ночью
#                    obnovit-noch otmena   — отменить назначенное
#
# Порядок ночью: ждёт, пока доработают уже начатые боты (до 40 мин) -> резервная копия VPN (vpn-rezerv sdelat)
# -> apt update + full-upgrade без вопросов, старые настройки сохраняются -> если всё прошло — перезагрузка;
# если обновление не прошло — сервер НЕ перезагружается. После загрузки: ждёт контейнер Amnezia, ставит правила
# vpn-exit (не ждёт таймера), пишет vpn-exit status в журнал. Журнал: /root/obnovit-noch.log (apt — obnovit-noch-apt.log)
set -u
SELF_URL=https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/obnovit-noch.sh
BIN=/usr/local/sbin/obnovit-noch
LOG=/root/obnovit-noch.log
ALOG=/root/obnovit-noch-apt.log   # подробный вывод apt и копии
U=/etc/systemd/system
TZN=Europe/Moscow
BUSY='[r]un_daily.py|[q]uotes tick|[s]horts-cut|[a]lbina|[y]t-dlp|[f]fmpeg'

say(){ echo "$(TZ=$TZN date '+%d.%m %H:%M:%S мск') $*" | tee -a "$LOG"; }
die(){ say "!! $*"; exit 1; }
awg_ct(){ docker ps --format '{{.Names}}' 2>/dev/null | grep -E '^amnezia-(awg|wireguard|xray)' | grep -v -- '-old-' | head -1; }

units_off(){
  systemctl disable -q obnovit-noch.timer obnovit-posle.service 2>/dev/null
  rm -f "$U/obnovit-noch.timer" "$U/obnovit-noch.service" "$U/obnovit-posle.service"
  systemctl daemon-reload
}

plan(){
  [ "$(id -u)" = 0 ] || die "нужен root"
  if curl -fsSL --max-time 30 "$SELF_URL" -o "$BIN.new"; then mv -f "$BIN.new" "$BIN"; chmod 700 "$BIN"
  else die "не скачал скрипт с GitHub"; fi
  local when="${1:-}" t
  if [ -z "$when" ]; then
    t=$(TZ=$TZN date -d 'today 03:30' +%s)
    [ "$(date +%s)" -lt "$t" ] || t=$(TZ=$TZN date -d 'tomorrow 03:30' +%s)
    when=$(TZ=$TZN date -d "@$t" '+%Y-%m-%d %H:%M:%S')
  fi
  systemd-analyze calendar "$when $TZN" >/dev/null 2>&1 || die "не понял время: $when"
  cat > "$U/obnovit-noch.service" <<EOF
[Unit]
Description=obnovit-noch: ночное обновление безопасности и перезагрузка
After=network-online.target
[Service]
Type=oneshot
ExecStart=$BIN run
TimeoutStartSec=3h
EOF
  cat > "$U/obnovit-noch.timer" <<EOF
[Unit]
Description=obnovit-noch: один раз
[Timer]
OnCalendar=$when $TZN
AccuracySec=1min
Persistent=false
Unit=obnovit-noch.service
[Install]
WantedBy=timers.target
EOF
  cat > "$U/obnovit-posle.service" <<EOF
[Unit]
Description=obnovit-noch: проверка VPN после перезагрузки
After=network-online.target docker.service
Wants=network-online.target
[Service]
Type=oneshot
ExecStart=$BIN posle
TimeoutStartSec=20min
[Install]
WantedBy=multi-user.target
EOF
  systemctl daemon-reload
  systemctl enable --now -q obnovit-noch.timer || die "таймер не включился"
  : > "$LOG"; : > "$ALOG"
  say "== Назначено: $when по Москве. Сервер обновится и перезагрузится сам, VPN пропадёт на 2–3 минуты."
  say "   Ждут установки пакетов: $(apt list --upgradable 2>/dev/null | grep -c upgradable) (по последней проверке)."
  say "   Таймер: $(systemctl list-timers obnovit-noch.timer --no-pager --no-legend | awk '{print $1, $2, $3, $4}')"
  say "   Утром: obnovit-noch itog    Отменить: obnovit-noch otmena"
}

run(){
  systemctl disable -q obnovit-noch.timer 2>/dev/null
  say "== Ночное обновление началось. Ядро сейчас: $(uname -r)"
  local i n
  for i in $(seq 1 40); do
    n=$(pgrep -fc "$BUSY" || true)
    [ "${n:-0}" = 0 ] && break
    [ "$i" = 1 ] && say "   жду, пока доработают боты ($n процессов)…"
    sleep 60
  done
  [ "${n:-0}" = 0 ] || say "   боты всё ещё работают ($n) — продолжаю, перезагрузка их прервёт, следующий запуск по расписанию"
  if command -v vpn-rezerv >/dev/null; then
    say "   резервная копия VPN…"
    vpn-rezerv sdelat >> "$ALOG" 2>&1 && say "   копия готова" || say "   !! копия не сделалась — продолжаю (старая копия на месте)"
  fi
  export DEBIAN_FRONTEND=noninteractive NEEDRESTART_MODE=l NEEDRESTART_SUSPEND=1 UCF_FORCE_CONFFOLD=1
  local A=(-o DPkg::Lock::Timeout=900 -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold)
  say "   apt update…"
  apt-get "${A[@]}" update >> "$ALOG" 2>&1 || say "   !! apt update с ошибкой — пробую дальше"
  say "   ставлю обновления…"
  if ! apt-get -y "${A[@]}" full-upgrade >> "$ALOG" 2>&1; then
    say "   !! с первого раза не прошло — dpkg --configure -a и ещё раз"
    dpkg --configure -a >> "$ALOG" 2>&1
    if ! apt-get -y "${A[@]}" full-upgrade >> "$ALOG" 2>&1; then
      say "!! Обновление НЕ прошло. Сервер НЕ перезагружаю, VPN работает как был."
      units_off; posle_check "обновление не встало, VPN"; return 1
    fi
  fi
  say "   обновления встали. Осталось: $(apt list --upgradable 2>/dev/null | grep -c upgradable) (часть Ubuntu выдаёт постепенно — это нормально)"
  systemctl enable -q obnovit-posle.service
  say "== Перезагрузка…"
  sync; sleep 2; systemctl reboot
}

posle_check(){
  local ct i n c what="${1:-всё}"
  for i in $(seq 1 30); do ct=$(awg_ct); [ -n "$ct" ] && break; sleep 10; done
  if [ -z "$ct" ]; then
    say "   контейнер Amnezia не поднялся сам — запускаю"
    for c in $(docker ps -a --format '{{.Names}}' | grep -E '^amnezia-' | grep -v -- '-old-'); do docker start "$c" >> "$ALOG" 2>&1; done
    sleep 15; ct=$(awg_ct)
  fi
  [ -n "$ct" ] && say "   контейнер $ct работает" || say "!! контейнер Amnezia не работает"
  if [ -n "$ct" ]; then
    n=$(docker exec "$ct" sh -c 'awg show 2>/dev/null || wg show 2>/dev/null' | grep -c '^peer:' || true)
    say "   AmneziaWG: устройств в настройке — ${n:-?}"
  fi
  local st=""
  if command -v vpn-exit >/dev/null; then vpn-exit up >/dev/null 2>&1; sleep 2; st=$(vpn-exit status 2>&1); echo "$st" >> "$LOG"; fi
  if [ -n "$ct" ] && echo "$st" | grep -q 'Всё в порядке'; then say "== ИТОГ: $what в порядке. Ядро: $(uname -r)"
  else say "== ИТОГ: !! что-то не так — пришлите фото: obnovit-noch itog"; fi
}

posle(){
  sleep 20
  say "== Сервер загрузился после обновления. Ядро: $(uname -r)"
  posle_check
  units_off
}

case "${1:-}" in
  plan) plan "${2:-}" ;;
  run) run ;;
  posle) posle ;;
  itog) tail -n 30 "$LOG" 2>/dev/null || echo "журнала ещё нет"
        systemctl list-timers obnovit-noch.timer --no-pager --no-legend 2>/dev/null | grep -q . && echo "(ещё назначено: $(systemctl list-timers obnovit-noch.timer --no-pager --no-legend | awk '{print $1, $2, $3}'))" ;;
  otmena) units_off; say "== Ночное обновление отменено." ;;
  *) echo "obnovit-noch plan [\"ГГГГ-ММ-ДД ЧЧ:ММ\"] | itog | otmena"; exit 1 ;;
esac
