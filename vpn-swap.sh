#!/bin/bash
# vpn-swap — запасной вход VPN на ВТОРОМ адресе сервера (HostUp).
#
# Обычно (так настроил vpn-exit): устройства подключаются к входу 206.168.213.210 (eth0),
# а в интернет VPN выходит со второго адреса 103.177.249.102 (eth1), на котором снаружи ничего не открыто.
#
# Если вход заблокируют в России:  vpn-swap on
#   • сервер целиком переходит на второй адрес: VPN и сам сервер ходят через eth1;
#   • DuckDNS (таймер раз в 5 минут) сам переводит nimble-ibex.duckdns.org на второй адрес;
#   • на устройствах ключи прежние — выключить и включить VPN.
#   SSH на старый адрес продолжает работать (если он откуда-то доступен).
# Вернуть как было:  vpn-swap off
# Посмотреть:        vpn-swap status
# Проверить, что переключение возможно, НИЧЕГО не меняя:  vpn-swap check
#
# Без SSH (если из России до сервера уже не достучаться): в репозитории, ветка dns, файл swap.txt —
# первое слово on или off. Сервер раз в 5 минут читает этот файл и делает то же, что vpn-swap on/off.
# Файл может поменять сам Михаил (GitHub на телефоне), Claude или автопроверка блокировки.
#
# Поставить:  curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh | bash -s -- install
# Убрать:     vpn-swap uninstall   (если было переключено — сначала вернёт как было)
set -u
SELF_URL=https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh
FLAG_URL=https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/swap.txt
BIN=/usr/local/bin/vpn-swap
XCONF=/etc/vpn-exit.conf       # настройки vpn-exit: EXIT_IP XIF XGW XNET ENTRY_IF ENTRY_GW ENTRY_IP
SCONF=/etc/vpn-swap.conf       # копия этих настроек на случай, если vpn-exit уберут
STATE=/etc/vpn-swap.state      # есть файл со словом on — сервер живёт на втором адресе
LOG=/var/log/vpn-swap.log
FLAG_LAST=/etc/vpn-swap.flag   # последнее прочитанное значение флажка
T=176; P_ENTRY=1760            # таблица и правило: ответы со старого адреса уходят через старую карту

say(){ echo "$*"; }
log(){ echo "$(date '+%F %T') $*" >> "$LOG"; tail -n 300 "$LOG" > "$LOG.$$" 2>/dev/null && mv -f "$LOG.$$" "$LOG"; rm -f "$LOG.$$"; }
load(){
  if [ -f "$XCONF" ]; then . "$XCONF"; elif [ -f "$SCONF" ]; then . "$SCONF"; else say "!! Нет $XCONF и $SCONF — vpn-exit не настроен, переключать нечего."; exit 1; fi
  for v in EXIT_IP XIF XGW ENTRY_IF ENTRY_GW ENTRY_IP; do [ -n "${!v:-}" ] || { say "!! В настройках нет $v"; exit 1; }; done
}
is_on(){ [ "$(cat "$STATE" 2>/dev/null)" = on ]; }
trace_ip(){ curl -s --max-time 12 "$@" https://1.1.1.1/cdn-cgi/trace 2>/dev/null | awk -F= '/^ip=/{print $2}'; }
vpn_ct(){ docker ps --format '{{.Names}}' 2>/dev/null | grep -E '^amnezia-(awg|wireguard)' | head -1; }
ct_ip(){ local ct pid; ct=$(vpn_ct); [ -n "$ct" ] || return 0; pid=$(docker inspect -f '{{.State.Pid}}' "$ct" 2>/dev/null)
  [ -n "$pid" ] && nsenter -t "$pid" -n curl -s --max-time 12 https://1.1.1.1/cdn-cgi/trace 2>/dev/null | awk -F= '/^ip=/{print $2}'; }
defaults(){ ip -4 route show default table main; }
set_default(){ # шлюз карта
  while ip route del default table main 2>/dev/null; do :; done
  ip route add default via "$1" dev "$2" onlink
}

check(){
  load
  local ok=1
  say "== Сейчас: $(is_on && echo 'ПЕРЕКЛЮЧЕНО на второй адрес' || echo 'обычный режим')"
  say "   вход (основной):  $ENTRY_IP на $ENTRY_IF, шлюз $ENTRY_GW"
  say "   второй адрес:     $EXIT_IP на $XIF, шлюз $XGW"
  ip -4 -o addr show dev "$XIF" 2>/dev/null | grep -q " $EXIT_IP/" && say "   второй адрес на карте $XIF: есть" || { say "!! второго адреса нет на $XIF"; ok=0; }
  ip -4 -o addr show dev "$ENTRY_IF" 2>/dev/null | grep -q " $ENTRY_IP/" && say "   основной адрес на карте $ENTRY_IF: есть" || { say "!! основного адреса нет на $ENTRY_IF"; ok=0; }
  local g; g=$(trace_ip --interface "$EXIT_IP"); say "   в интернет со второго адреса: ${g:-нет ответа}"; [ "$g" = "$EXIT_IP" ] || ok=0
  g=$(trace_ip); say "   сервер сам выходит с: ${g:-нет ответа}"
  g=$(ct_ip); say "   VPN ($(vpn_ct)) выходит с: ${g:-нет ответа}"
  say "   DuckDNS: $(tail -n 1 /var/log/duckdns.log 2>/dev/null)"
  say "   флажок на GitHub (swap.txt): $(curl -fsS --max-time 15 "$FLAG_URL" 2>/dev/null | head -1 || echo 'не прочитался'), сервер последний раз видел: $(cat "$FLAG_LAST" 2>/dev/null)"
  say "   маршрут по умолчанию: $(defaults | tr '\n' ' ')"
  [ $ok = 1 ] && say "== Переключение возможно." || say "!! Что-то не так — переключать нельзя, пришлите это сообщение."
  [ $ok = 1 ]
}

on(){
  load
  if is_on; then say "Уже переключено на второй адрес ($EXIT_IP)."; return 0; fi
  [ -f "$XCONF" ] && cp -f "$XCONF" "$SCONF"
  say "== Переключаю VPN на второй адрес $EXIT_IP"
  log "on: начало"
  systemctl disable --now -q vpn-exit.timer 2>/dev/null
  command -v vpn-exit >/dev/null && vpn-exit down
  # ответы со старого адреса (SSH и т.п.) — через старую карту
  ip route flush table $T 2>/dev/null
  ip route add default via "$ENTRY_GW" dev "$ENTRY_IF" src "$ENTRY_IP" table $T onlink
  ip rule del pref $P_ENTRY 2>/dev/null; ip rule add pref $P_ENTRY from "$ENTRY_IP" lookup $T
  sysctl -q -w net.ipv4.conf.all.rp_filter=2 net.ipv4.conf.default.rp_filter=2 "net.ipv4.conf.$XIF.rp_filter=2" "net.ipv4.conf.$ENTRY_IF.rp_filter=2"
  # всё остальное — через вторую карту
  set_default "$XGW" "$XIF"
  echo on > "$STATE"
  sleep 3
  local h c; h=$(trace_ip); c=$(ct_ip)
  say "   сервер выходит с: ${h:-нет ответа}   VPN выходит с: ${c:-нет ответа}"
  if [ "$h" != "$EXIT_IP" ]; then
    say "!! Через второй адрес сервер в интернет не вышел — возвращаю как было."
    log "on: провал (сервер вышел с '${h}'), откат"
    off quiet; return 1
  fi
  local d; d=$(/usr/local/bin/duckdns-update 2>/dev/null)
  say "   DuckDNS: $d"
  log "on: готово, сервер $h, VPN ${c:-?}, DuckDNS $d"
  say "== Готово. Через 1–5 минут имя nimble-ibex.duckdns.org укажет на $EXIT_IP."
  say "   На телефонах и Маке: выключить и включить VPN. Ключи прежние."
}

off(){
  load
  local quiet=${1:-}
  [ -z "$quiet" ] && ! is_on && { say "И так обычный режим (вход $ENTRY_IP)."; return 0; }
  [ -z "$quiet" ] && say "== Возвращаю обычный режим: вход $ENTRY_IP, выход $EXIT_IP"
  log "off: начало"
  set_default "$ENTRY_GW" "$ENTRY_IF"
  ip rule del pref $P_ENTRY 2>/dev/null; ip route flush table $T 2>/dev/null
  rm -f "$STATE"
  if command -v vpn-exit >/dev/null && [ -f "$XCONF" ]; then vpn-exit up; systemctl enable --now -q vpn-exit.timer 2>/dev/null; fi
  sleep 3
  local d; d=$(/usr/local/bin/duckdns-update 2>/dev/null)
  log "off: готово, сервер $(trace_ip), VPN $(ct_ip), DuckDNS $d"
  [ -z "$quiet" ] && { say "   DuckDNS: $d"; command -v vpn-exit >/dev/null && vpn-exit status; say "== Готово. На устройствах выключить и включить VPN."; }
  return 0
}

boot(){ # после перезагрузки сервера: если было переключено — переключить снова
  if is_on; then rm -f "$STATE"; on; fi
}

pull(){ # флажок swap.txt на GitHub: действует, только когда его ПОМЕНЯЛИ (ручные vpn-swap on/off по SSH не перебивает)
  local f last
  f=$(curl -fsS --max-time 20 "$FLAG_URL?t=$(date +%s)" 2>/dev/null | head -1 | awk '{print tolower($1)}')
  last=$(cat "$FLAG_LAST" 2>/dev/null)
  case "$f" in
    on|off)
      if [ "$f" != "$last" ]; then
        echo "$f" > "$FLAG_LAST"; log "pull: флажок поменяли на $f"
        if [ "$f" = on ]; then is_on || on; else is_on && off; fi
      fi ;;
    *) : ;;
  esac
  # в режиме «переключено» следить, чтобы маршрут по умолчанию не вернулся на старую карту (DHCP и т.п.)
  if is_on; then load; defaults | grep -q "dev $XIF" && ! defaults | grep -q "dev $ENTRY_IF" || { log "pull: маршрут сбился, ставлю снова"; set_default "$XGW" "$XIF"; }; fi
  return 0
}

install(){
  [ "$(id -u)" = 0 ] || { say "!! Нужен root"; exit 1; }
  load
  [ -f "$XCONF" ] && cp -f "$XCONF" "$SCONF"
  curl -fsSL --max-time 30 "$SELF_URL" -o "$BIN.new" && mv -f "$BIN.new" "$BIN" && chmod 700 "$BIN" || { say "!! Не скачал vpn-swap с GitHub"; exit 1; }
  cat > /etc/systemd/system/vpn-swap-boot.service <<UNIT
[Unit]
Description=vpn-swap: после перезагрузки вернуть переключение на второй адрес, если оно было
After=network-online.target docker.service
Wants=network-online.target
[Service]
Type=oneshot
ExecStart=$BIN boot
[Install]
WantedBy=multi-user.target
UNIT
  cat > /etc/systemd/system/vpn-swap-pull.service <<UNIT
[Unit]
Description=vpn-swap: прочитать флажок swap.txt на GitHub
After=network-online.target
[Service]
Type=oneshot
ExecStart=$BIN pull
UNIT
  cat > /etc/systemd/system/vpn-swap-pull.timer <<UNIT
[Unit]
Description=vpn-swap: флажок на GitHub раз в 5 минут
[Timer]
OnBootSec=2min
OnUnitActiveSec=5min
[Install]
WantedBy=timers.target
UNIT
  curl -fsS --max-time 20 "$FLAG_URL" 2>/dev/null | head -1 | awk '{print tolower($1)}' > "$FLAG_LAST"  # запомнить флажок как есть, не действовать
  systemctl daemon-reload
  systemctl enable -q vpn-swap-boot.service
  systemctl enable --now -q vpn-swap-pull.timer
  log "install"
  say "== vpn-swap поставлен. Ничего не переключено, VPN работает как раньше."
  say ""
  check
}

uninstall(){
  is_on && off
  systemctl disable --now -q vpn-swap-pull.timer vpn-swap-boot.service 2>/dev/null
  rm -f /etc/systemd/system/vpn-swap-pull.timer /etc/systemd/system/vpn-swap-pull.service /etc/systemd/system/vpn-swap-boot.service "$SCONF" "$FLAG_LAST" "$BIN"
  systemctl daemon-reload
  say "vpn-swap убран."
}

case "${1:-}" in
  on) on ;;
  off) off ;;
  status|check) check ;;
  pull) pull ;;
  boot) boot ;;
  install) install ;;
  uninstall) uninstall ;;
  *) say "vpn-swap on | off | status | check | install | uninstall"; exit 1 ;;
esac
