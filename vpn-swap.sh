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
# Отдельный выход в переключённом режиме:  vpn-swap split
#   • телефоны подключаются ко второму адресу, а сайты видят СТАРЫЙ (заблокированный в России) адрес —
#     блокировка выходу не мешает, а вход не светится в приложениях. Убрать: vpn-swap unsplit
# После смены адреса основной карты в HostUp (Change IP):  vpn-swap newentry
#   • новый адрес основной карты становится ВХОДОМ, второй адрес — снова ВЫХОДОМ (обычный режим vpn-exit),
#     настройки (ENTRY_IP/ENTRY_GW) переписываются сами; если с нового адреса в интернет не выйти — вход возвращается на второй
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
SPLIT=/etc/vpn-swap.split      # есть файл — в переключённом режиме VPN выходит в интернет со старого адреса
MARK=0x176; P_MARK=1761; CH=VPNSX

say(){ echo "$*"; }
log(){ echo "$(date '+%F %T') $*" >> "$LOG"; tail -n 300 "$LOG" > "$LOG.$$" 2>/dev/null && mv -f "$LOG.$$" "$LOG"; rm -f "$LOG.$$"; }
load(){
  if [ -f "$XCONF" ]; then . "$XCONF"; elif [ -f "$SCONF" ]; then . "$SCONF"; else say "!! Нет $XCONF и $SCONF — vpn-exit не настроен, переключать нечего."; exit 1; fi
  for v in EXIT_IP XIF XGW ENTRY_IF ENTRY_GW ENTRY_IP; do [ -n "${!v:-}" ] || { say "!! В настройках нет $v"; exit 1; }; done
}
is_on(){ [ "$(cat "$STATE" 2>/dev/null)" = on ]; }
# проверки адреса — от группы vhod: в режиме vpn-exit srv они идут через вход (а не через выход, как боты)
as_entry(){ if getent group vhod >/dev/null 2>&1 && command -v setpriv >/dev/null; then setpriv --regid vhod --clear-groups "$@"; else "$@"; fi; }
trace_ip(){ as_entry curl -s --max-time 12 "$@" https://1.1.1.1/cdn-cgi/trace 2>/dev/null | awk -F= '/^ip=/{print $2}'; }
vpn_ct(){ docker ps --format '{{.Names}}' 2>/dev/null | grep -E '^amnezia-(awg|wireguard)' | head -1; }
ct_ip(){ local ct pid; ct=$(vpn_ct); [ -n "$ct" ] || return 0; pid=$(docker inspect -f '{{.State.Pid}}' "$ct" 2>/dev/null)
  [ -n "$pid" ] && nsenter -t "$pid" -n curl -s --max-time 12 https://1.1.1.1/cdn-cgi/trace 2>/dev/null | awk -F= '/^ip=/{print $2}'; }
defaults(){ ip -4 route show default table main; }
set_default(){ # шлюз карта
  while ip route del default table main 2>/dev/null; do :; done
  ip route add default via "$1" dev "$2" onlink
}

amn_ports(){ local c; for c in $(docker ps --format '{{.Names}}' 2>/dev/null | grep '^amnezia-'); do docker port "$c" 2>/dev/null | awk '{print $1}'; done | sort -u; }
jump(){ iptables -t "$1" -C "$2" -j "$3" 2>/dev/null || iptables -t "$1" -I "$2" 1 -j "$3"; }
split_ok(){ iptables -t mangle -C PREROUTING -j $CH 2>/dev/null && iptables -t nat -C POSTROUTING -j $CH 2>/dev/null && ip rule show | grep -q "fwmark $MARK"; }
split_up(){ # новые соединения ИЗ контейнеров VPN в интернет -> через старую карту со старым адресом
  load
  ip route show table $T | grep -q default || ip route add default via "$ENTRY_GW" dev "$ENTRY_IF" src "$ENTRY_IP" table $T onlink
  ip rule del pref $P_MARK 2>/dev/null; ip rule add pref $P_MARK fwmark $MARK lookup $T
  iptables -t mangle -N $CH 2>/dev/null; iptables -t mangle -F $CH
  iptables -t mangle -A $CH -i lo -j RETURN
  iptables -t mangle -A $CH -i "$ENTRY_IF" -j RETURN
  iptables -t mangle -A $CH -i "$XIF" -j RETURN
  iptables -t mangle -A $CH -m conntrack --ctstate DNAT -j RETURN
  local pr
  # ответы устройствам (с портов самих VPN-служб) — всегда через второй адрес, где устройства подключаются
  for pr in $(amn_ports); do iptables -t mangle -A $CH -p "${pr#*/}" --sport "${pr%/*}" -j RETURN; done
  iptables -t mangle -A $CH -m addrtype --dst-type LOCAL -j RETURN
  iptables -t mangle -A $CH -d 0.0.0.0/8,10.0.0.0/8,100.64.0.0/10,127.0.0.0/8,169.254.0.0/16,172.16.0.0/12,192.168.0.0/16,224.0.0.0/3 -j RETURN
  iptables -t mangle -A $CH -j MARK --set-mark $MARK
  jump mangle PREROUTING $CH
  iptables -t nat -N $CH 2>/dev/null; iptables -t nat -F $CH
  iptables -t nat -A $CH -o "$ENTRY_IF" -m mark --mark $MARK -j SNAT --to-source "$ENTRY_IP"
  jump nat POSTROUTING $CH
}
split_down(){
  iptables -t mangle -D PREROUTING -j $CH 2>/dev/null; iptables -t mangle -F $CH 2>/dev/null; iptables -t mangle -X $CH 2>/dev/null
  iptables -t nat -D POSTROUTING -j $CH 2>/dev/null; iptables -t nat -F $CH 2>/dev/null; iptables -t nat -X $CH 2>/dev/null
  ip rule del pref $P_MARK 2>/dev/null
  return 0
}
split_cmd(){
  load
  is_on || { say "!! Сначала vpn-swap on: отдельный выход через старый адрес бывает только в переключённом режиме."; return 1; }
  say "== Делаю отдельный выход: телефоны подключаются к $EXIT_IP, а сайты будут видеть $ENTRY_IP"
  touch "$SPLIT"; split_up; sleep 2
  local c h; c=$(ct_ip); h=$(trace_ip)
  say "   VPN выходит с: ${c:-нет ответа}   сервер сам выходит с: ${h:-нет ответа}"
  if [ "$c" != "$ENTRY_IP" ] || [ "$h" != "$EXIT_IP" ]; then
    split_down; rm -f "$SPLIT"; log "split: провал (VPN '${c}', сервер '${h}'), откат"
    say "!! Не получилось — вернул как было: VPN снова выходит с $EXIT_IP. Пришлите этот экран."
    return 1
  fi
  log "split: готово, VPN выходит с $c"
  say "== Готово. Телефоны подключаются к $EXIT_IP, сайты видят $ENTRY_IP. На телефонах ничего делать не нужно."
}
unsplit_cmd(){
  load; split_down; rm -f "$SPLIT"; log "unsplit"
  say "== Отдельный выход убран: VPN выходит с $(ct_ip)."
}

gw_for(){ # карта адрес префикс -> шлюз: аренда DHCP, маршрут в main, иначе первый адрес сети (у HostUp шлюз .1)
  local ifc=$1 a=$2 p=$3 g="" idx
  idx=$(cat "/sys/class/net/$ifc/ifindex" 2>/dev/null)
  [ -n "$idx" ] && g=$(awk -F= '/^ROUTER=/{split($2,r," "); print r[1]; exit}' "/run/systemd/netif/leases/$idx" 2>/dev/null)
  [ -z "$g" ] && g=$(ip -4 route show table main default dev "$ifc" 2>/dev/null | awk '{print $3; exit}')
  if [ -z "$g" ] || ! python3 -c 'import ipaddress,sys; sys.exit(0 if ipaddress.ip_address(sys.argv[2]) in ipaddress.ip_interface(sys.argv[1]).network else 1)' "$a/$p" "$g" 2>/dev/null; then
    g=$(python3 -c 'import ipaddress,sys; print(next(ipaddress.ip_interface(sys.argv[1]).network.hosts()))' "$a/$p")
  fi
  echo "$g"
}
new_addr(){ # первый адрес на основной карте, кроме старого: "адрес префикс"
  ip -4 -o addr show dev "$ENTRY_IF" scope global 2>/dev/null | awk -v o="$ENTRY_IP" '{split($4,a,"/"); if (a[1]!=o) {print a[1], a[2]; exit}}'
}
newentry(){ # после HostUp «Change IP» у основной карты: новый адрес — вход, второй адрес — снова выход
  load
  local old=$ENTRY_IP nip="" npfx="" ngw h c d
  read -r nip npfx < <(new_addr)
  if [ -z "$nip" ]; then
    say "   На $ENTRY_IF пока старый адрес — прошу новый у HostUp (DHCP)…"
    networkctl renew "$ENTRY_IF" >/dev/null 2>&1 || true
    sleep 8; read -r nip npfx < <(new_addr)
  fi
  if [ -z "$nip" ]; then
    say "!! На основной карте $ENTRY_IF нового адреса нет (сейчас: $(ip -4 -o addr show dev "$ENTRY_IF" 2>/dev/null | awk '{printf "%s ", $4}'))."
    say "   Если в HostUp адрес уже сменили: перезагрузите сервер в панели (Restart), подождите 2 минуты и повторите команду."
    log "newentry: нового адреса на $ENTRY_IF нет"
    return 1
  fi
  ngw=$(gw_for "$ENTRY_IF" "$nip" "${npfx:-24}")
  say "== Новый адрес основной карты: $nip (шлюз $ngw), был $old"
  for f in "$XCONF" "$SCONF"; do [ -f "$f" ] && sed -i -e "s|^ENTRY_IP=.*|ENTRY_IP=$nip|" -e "s|^ENTRY_GW=.*|ENTRY_GW=$ngw|" "$f"; done
  log "newentry: вход $old -> $nip, шлюз $ngw"
  rm -f "$SPLIT"
  if is_on; then off quiet; else load; set_default "$ngw" "$ENTRY_IF"; command -v vpn-exit >/dev/null && vpn-exit up; fi
  load; sleep 3
  h=$(trace_ip); c=$(ct_ip)
  say "   сервер выходит с: ${h:-нет ответа}   VPN выходит с: ${c:-нет ответа}"
  if [ "$h" != "$nip" ]; then
    say "!! С нового адреса сервер в интернет не вышел — возвращаю вход на $EXIT_IP, как было. Пришлите этот экран."
    log "newentry: провал (сервер вышел с '${h}'), возвращаю on"
    on; return 1
  fi
  d=$(/usr/local/bin/duckdns-update 2>/dev/null)
  say "   DuckDNS: $d"
  log "newentry: готово, вход $nip, VPN выходит с ${c:-?}, DuckDNS $d"
  say "== Готово. Вход теперь $nip, выход $EXIT_IP. Через 1–5 минут имя nimble-ibex.duckdns.org укажет на $nip."
  say "   На телефонах и Маке: выключить и включить VPN. Ключи прежние."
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
  if [ -f "$SPLIT" ]; then split_ok && say "   отдельный выход (split): включён, VPN должен выходить с $ENTRY_IP" || say "!! отдельный выход (split) включён, но правил нет — их поставит таймер или: vpn-swap split"; fi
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
  [ -f "$SPLIT" ] && { split_up; c=$(ct_ip); say "   отдельный выход: VPN выходит с ${c:-нет ответа}"; }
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
  split_down; [ -z "$quiet" ] && rm -f "$SPLIT"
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
  if is_on; then load; defaults | grep -q "dev $XIF" && ! defaults | grep -q "dev $ENTRY_IF" || { log "pull: маршрут сбился, ставлю снова"; set_default "$XGW" "$XIF"; }
    [ -f "$SPLIT" ] && ! split_ok && { log "pull: правила отдельного выхода пропали, ставлю снова"; split_up; }; fi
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
  rm -f /etc/systemd/system/vpn-swap-pull.timer /etc/systemd/system/vpn-swap-pull.service /etc/systemd/system/vpn-swap-boot.service "$SCONF" "$FLAG_LAST" "$SPLIT" "$BIN"
  systemctl daemon-reload
  say "vpn-swap убран."
}

case "${1:-}" in
  on) on ;;
  off) off ;;
  status|check) check ;;
  split) split_cmd ;;
  unsplit) unsplit_cmd ;;
  newentry) newentry ;;
  pull) pull ;;
  boot) boot ;;
  install) install ;;
  uninstall) uninstall ;;
  *) say "vpn-swap on | off | split | unsplit | newentry | status | check | install | uninstall"; exit 1 ;;
esac
