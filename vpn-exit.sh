#!/bin/bash
# vpn-exit — VPN-трафик (контейнеры Amnezia) выходит в интернет через ВТОРОЙ адрес сервера.
# Устройства по-прежнему подключаются к основному адресу (вход), а сайты и приложения видят только второй (выход).
# Сам сервер (SSH, DuckDNS, обновления) ходит в интернет по-старому, через основной адрес.
# Режим «сервер тоже через выход» (vpn-exit srv on, с 02.12.2026): новые соединения самого сервера (боты, YouTube,
# GitHub, обновления) тоже идут через второй адрес. Вход только принимает подключения (VPN, SSH, сайты на сервере)
# и нигде не светится. Проверки входа запускаются от группы vhod — им можно через вход. Убрать: vpn-exit srv off
#
# Режим pub (vpn-exit pub on ИМЯ, с 02.12.2026): страницы, игра, репетитор (порты 80 8080 8091) открыты на ВЫХОДЕ
# под отдельным именем DuckDNS, а на входе закрыты — снаружи на входе только VPN и SSH. Убрать: vpn-exit pub off
#
# Поставить:   curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-exit.sh | bash -s -- ВТОРОЙ_IP
# Потом на сервере:  vpn-exit status   |   vpn-exit remove
# После установки скрипт сам проверяет, с какого адреса VPN выходит в интернет; если не с второго — всё откатывает.
set -u
SELF_URL=https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-exit.sh
BIN=/usr/local/bin/vpn-exit
CONF=/etc/vpn-exit.conf
UNIT=/etc/systemd/system/vpn-exit.service
TIMER=/etc/systemd/system/vpn-exit.timer
T=177; MARK=0x177; P_FROM=1770; P_MARK=1771
SRV=/etc/vpn-exit.srv; SMARK=0x179; P_SRV=1772; GRP=vhod   # режим «сервер тоже через выход»
PUB=/etc/vpn-exit.pub   # режим pub: страницы/игра/репетитор открыты на ВЫХОДЕ под своим именем, на входе закрыты
PRIV=0.0.0.0/8,10.0.0.0/8,100.64.0.0/10,127.0.0.0/8,169.254.0.0/16,172.16.0.0/12,192.168.0.0/16,224.0.0.0/3

say(){ echo "$*"; }
ip_of_if(){ ip -4 -o addr show dev "$1" scope global 2>/dev/null | awk '{split($4,a,"/"); print a[1]; exit}'; }
if_of_ip(){ ip -4 -o addr show 2>/dev/null | awk -v ip="$1" '{split($4,a,"/"); if (a[1]==ip) {print $2; exit}}'; }
pfx_of_ip(){ ip -4 -o addr show 2>/dev/null | awk -v ip="$1" '{split($4,a,"/"); if (a[1]==ip) {print a[2]; exit}}'; }
net_of(){ python3 -c "import ipaddress,sys; n=ipaddress.ip_interface(sys.argv[1]).network; print(n.with_prefixlen, n.network_address+1)" "$1"; }
phys_nics(){ for d in /sys/class/net/*; do [ -e "$d/device" ] && basename "$d"; done; }
trace_ip(){ curl -s --max-time 12 https://1.1.1.1/cdn-cgi/trace 2>/dev/null | awk -F= '/^ip=/{print $2}'; }
as_entry(){ # запустить команду так, чтобы её соединения шли через ВХОД (группа vhod — исключение из режима srv)
  if getent group "$GRP" >/dev/null 2>&1 && command -v setpriv >/dev/null; then setpriv --regid "$GRP" --clear-groups "$@"; else "$@"; fi; }
entry_trace(){ as_entry curl -s --max-time 12 https://1.1.1.1/cdn-cgi/trace 2>/dev/null | awk -F= '/^ip=/{print $2}'; }
awg_ct(){ docker ps --format '{{.Names}}' 2>/dev/null | grep -E '^amnezia-(awg|wireguard|xray)' | head -1; }

detect(){ # -> XIF ENTRY_IF ENTRY_GW ENTRY_IP XPFX XNET XGW NEED_ADDR
  NEED_ADDR=0
  XIF=$(if_of_ip "$EXIT_IP")
  if [ -z "$XIF" ]; then # адрес ещё не настроен в системе — ищем сетевую карту без адреса
    local c=() n
    for n in $(phys_nics); do [ -z "$(ip_of_if "$n")" ] && c+=("$n"); done
    if [ ${#c[@]} -eq 1 ]; then XIF=${c[0]}; NEED_ADDR=1; fi
  fi
  read -r ENTRY_IF ENTRY_GW < <(ip -4 route show default table main | awk -v x="${XIF:-none}" '{d="";g=""; for(i=1;i<NF;i++){if($i=="dev")d=$(i+1); if($i=="via")g=$(i+1)} if(d!=x){print d, g; exit}}')
  ENTRY_IP=$(ip_of_if "${ENTRY_IF:-none}")
  XPFX=$(pfx_of_ip "$EXIT_IP"); [ -z "$XPFX" ] && XPFX=24
  read -r XNET XGW < <(net_of "$EXIT_IP/$XPFX")
  local g; g=$(ip -4 route show default table main dev "${XIF:-none}" 2>/dev/null | awk '{for(i=1;i<NF;i++) if($i=="via"){print $(i+1); exit}}')
  [ -n "$g" ] && XGW=$g
}

jump(){ # таблица цепочка-откуда цепочка-куда
  iptables -t "$1" -C "$2" -j "$3" 2>/dev/null || iptables -t "$1" -I "$2" 1 -j "$3"
}

up(){
  . "$CONF"
  ip link set "$XIF" up
  ip_of_if "$XIF" | grep -q . || ip addr add "$EXIT_IP/$XPFX" dev "$XIF"
  # основной маршрут сервера — только через вход
  while ip route del default dev "$XIF" table main 2>/dev/null; do :; done
  ip -4 route show default table main | grep -q "dev $ENTRY_IF" || ip route add default via "$ENTRY_GW" dev "$ENTRY_IF"
  # отдельная таблица для выхода
  ip route flush table $T 2>/dev/null
  ip route add "$XNET" dev "$XIF" src "$EXIT_IP" table $T
  ip route add default via "$XGW" dev "$XIF" src "$EXIT_IP" table $T onlink
  ip rule del pref $P_FROM 2>/dev/null; ip rule add pref $P_FROM from "$EXIT_IP" lookup $T
  ip rule del pref $P_MARK 2>/dev/null; ip rule add pref $P_MARK fwmark $MARK lookup $T
  sysctl -q -w net.ipv4.ip_forward=1 net.ipv4.conf.all.rp_filter=2 net.ipv4.conf.default.rp_filter=2 "net.ipv4.conf.$XIF.rp_filter=2"
  # метка: новые соединения ИЗ контейнеров в интернет (не ответы клиентам, не локальные адреса)
  iptables -t mangle -N VPNX 2>/dev/null; iptables -t mangle -F VPNX
  iptables -t mangle -A VPNX -i lo -j RETURN
  iptables -t mangle -A VPNX -i "$ENTRY_IF" -j RETURN
  iptables -t mangle -A VPNX -i "$XIF" -j RETURN
  iptables -t mangle -A VPNX -m conntrack --ctstate DNAT -j RETURN
  # пакеты с портов самих VPN-служб (ответы устройствам) — всегда через вход, чтобы устройства не узнали второй адрес
  local c pr
  for c in $(docker ps --format '{{.Names}}' 2>/dev/null | grep '^amnezia-'); do
    for pr in $(docker port "$c" 2>/dev/null | awk '{print $1}' | sort -u); do
      iptables -t mangle -A VPNX -p "${pr#*/}" --sport "${pr%/*}" -j RETURN
    done
  done
  iptables -t mangle -A VPNX -m addrtype --dst-type LOCAL -j RETURN
  iptables -t mangle -A VPNX -d "$PRIV" -j RETURN
  iptables -t mangle -A VPNX -j MARK --set-mark $MARK
  jump mangle PREROUTING VPNX
  # подмена адреса на выходе
  iptables -t nat -N VPNX 2>/dev/null; iptables -t nat -F VPNX
  iptables -t nat -A VPNX -o "$XIF" -m mark --mark $MARK -j SNAT --to-source "$EXIT_IP"
  jump nat POSTROUTING VPNX
  # снаружи на второй адрес — ничего не открыто (ни SSH, ни VPN): только ответы на наши соединения
  iptables -N VPNX_IN 2>/dev/null; iptables -F VPNX_IN
  iptables -A VPNX_IN -i "$XIF" -m conntrack --ctstate ESTABLISHED,RELATED -j RETURN
  iptables -A VPNX_IN -i "$XIF" -p udp --sport 67 --dport 68 -j RETURN
  pub_rules
  iptables -A VPNX_IN -i "$XIF" -j DROP
  jump filter INPUT VPNX_IN
  iptables -n -L DOCKER-USER >/dev/null 2>&1 && jump filter DOCKER-USER VPNX_IN
  if [ -f "$SRV" ]; then srv_up; else srv_down; fi
  return 0
}

srv_up(){ # новые соединения самого сервера -> через выход (метка в OUTPUT, правило, подмена адреса)
  getent group "$GRP" >/dev/null 2>&1 || groupadd --system "$GRP" 2>/dev/null
  ip rule del pref $P_SRV 2>/dev/null; ip rule add pref $P_SRV fwmark $SMARK lookup $T
  iptables -t mangle -N VPNXO 2>/dev/null; iptables -t mangle -F VPNXO
  iptables -t mangle -A VPNXO -m connmark --mark $SMARK -j MARK --set-mark $SMARK
  iptables -t mangle -A VPNXO -m connmark --mark $SMARK -j RETURN
  iptables -t mangle -A VPNXO -m conntrack ! --ctstate NEW -j RETURN
  iptables -t mangle -A VPNXO -o lo -j RETURN
  iptables -t mangle -A VPNXO -m addrtype --dst-type LOCAL -j RETURN
  iptables -t mangle -A VPNXO -d "$PRIV" -j RETURN
  iptables -t mangle -A VPNXO -m owner --gid-owner "$GRP" -j RETURN
  iptables -t mangle -A VPNXO -j MARK --set-mark $SMARK
  iptables -t mangle -A VPNXO -j CONNMARK --save-mark
  jump mangle OUTPUT VPNXO
  iptables -t nat -C VPNX -o "$XIF" -m mark --mark $SMARK -j SNAT --to-source "$EXIT_IP" 2>/dev/null ||
    iptables -t nat -A VPNX -o "$XIF" -m mark --mark $SMARK -j SNAT --to-source "$EXIT_IP"
  # IPv6 у сервера есть — новые соединения самого сервера по IPv6 запрещаем (иначе боты вышли бы через вход по IPv6);
  # программы сами переходят на IPv4
  if command -v ip6tables >/dev/null && ip -6 addr show scope global 2>/dev/null | grep -q inet6; then
    ip6tables -N VPNXO6 2>/dev/null; ip6tables -F VPNXO6
    ip6tables -A VPNXO6 -m conntrack ! --ctstate NEW -j RETURN
    ip6tables -A VPNXO6 -o lo -j RETURN
    ip6tables -A VPNXO6 -m owner --gid-owner "$GRP" -j RETURN
    ip6tables -A VPNXO6 -d 2000::/3 -j REJECT
    ip6tables -C OUTPUT -j VPNXO6 2>/dev/null || ip6tables -I OUTPUT 1 -j VPNXO6
  fi
  return 0
}

srv_down(){
  iptables -t mangle -D OUTPUT -j VPNXO 2>/dev/null; iptables -t mangle -F VPNXO 2>/dev/null; iptables -t mangle -X VPNXO 2>/dev/null
  [ -n "${XIF:-}" ] && [ -n "${EXIT_IP:-}" ] && iptables -t nat -D VPNX -o "$XIF" -m mark --mark $SMARK -j SNAT --to-source "$EXIT_IP" 2>/dev/null
  ip rule del pref $P_SRV 2>/dev/null
  if command -v ip6tables >/dev/null; then
    ip6tables -D OUTPUT -j VPNXO6 2>/dev/null; ip6tables -F VPNXO6 2>/dev/null; ip6tables -X VPNXO6 2>/dev/null
  fi
  return 0
}

pub_rules(){ # режим pub: открыть порты сайтов на выходе (в цепочке VPNX_IN до DROP) и закрыть их на входе
  local p PUB_NAME="" PUB_PORTS=""
  iptables -D INPUT -j VPNX_ENT 2>/dev/null; iptables -F VPNX_ENT 2>/dev/null; iptables -X VPNX_ENT 2>/dev/null
  [ -f "$PUB" ] || return 0
  . "$PUB"
  for p in $PUB_PORTS; do iptables -A VPNX_IN -i "$XIF" -p tcp --dport "$p" -j RETURN; done
  iptables -N VPNX_ENT 2>/dev/null; iptables -F VPNX_ENT
  for p in $PUB_PORTS; do iptables -A VPNX_ENT -i "$ENTRY_IF" -p tcp --dport "$p" -j DROP; done
  jump filter INPUT VPNX_ENT
}

pub_cmd(){ # vpn-exit pub on ИМЯ [порты] | off | (без слов — показать)
  [ -f "$CONF" ] || { say "!! vpn-exit не установлен."; return 1; }
  . "$CONF"
  local PUB_NAME="" PUB_PORTS="" name ports p r ip lst
  case "${1:-}" in
    on)
      name=${2:-}; name=${name%.duckdns.org}; ports=${3:-80 8080 8091}
      [[ "$name" =~ ^[a-z0-9-]+$ ]] || { say "!! Нужно имя DuckDNS: vpn-exit pub on ИМЯ"; return 1; }
      [[ "$ports" =~ ^[0-9[:space:]]+$ ]] || { say "!! Порты — числа через пробел"; return 1; }
      for p in $ports; do [ "$p" = 22 ] && { say "!! Порт 22 (SSH) в pub не добавляю — он нужен на входе"; return 1; }; done
      printf 'PUB_NAME=%s\nPUB_PORTS="%s"\n' "$name" "$ports" > "$PUB"
      up
      say "== Сайты сервера (порты $ports) теперь открыты на выходе $EXIT_IP, а на входе $ENTRY_IP закрыты."
      if [ -f /etc/duckdns.conf ]; then
        r=$( (. /etc/duckdns.conf; curl -fsS --max-time 25 "https://www.duckdns.org/update?domains=$name&token=$TOKEN&ip=$EXIT_IP") 2>&1 | head -c 60)
        say "   DuckDNS $name.duckdns.org → $EXIT_IP: ${r:-нет ответа}"
      else say "   (нет /etc/duckdns.conf — имя $name.duckdns.org направьте на $EXIT_IP вручную)"; fi
      for p in $ports; do
        lst=$(ss -ltnpH "( sport = :$p )" 2>/dev/null | grep -o 'users:(("[^"]*"' | head -1 | cut -d'"' -f2)
        say "   порт $p: ${lst:-никто не слушает}"
      done
      ip=$(getent ahostsv4 "$name.duckdns.org" 2>/dev/null | awk 'NR==1{print $1}')
      say "   имя сейчас указывает на: ${ip:-ещё не видно (DuckDNS обновит за минуту)}"
      say "   Адреса: http://$name.duckdns.org:8080/…  http://$name.duckdns.org/  ws://$name.duckdns.org:8091/ws" ;;
    off)
      rm -f "$PUB"; up
      say "== Режим pub выключен: сайты сервера снова открыты на входе $ENTRY_IP, на выходе закрыты." ;;
    "")
      if [ -f "$PUB" ]; then . "$PUB"; say "pub: on — $PUB_NAME.duckdns.org → выход $EXIT_IP, порты $PUB_PORTS (на входе закрыты)"
      else say "pub: off (сайты сервера на входе $ENTRY_IP)"; fi ;;
    *) say "vpn-exit pub on ИМЯ [порты] | pub off | pub"; return 1 ;;
  esac
}

down(){
  srv_down
  iptables -D INPUT -j VPNX_ENT 2>/dev/null; iptables -F VPNX_ENT 2>/dev/null; iptables -X VPNX_ENT 2>/dev/null
  iptables -t mangle -D PREROUTING -j VPNX 2>/dev/null; iptables -t mangle -F VPNX 2>/dev/null; iptables -t mangle -X VPNX 2>/dev/null
  iptables -t nat -D POSTROUTING -j VPNX 2>/dev/null; iptables -t nat -F VPNX 2>/dev/null; iptables -t nat -X VPNX 2>/dev/null
  iptables -D INPUT -j VPNX_IN 2>/dev/null; iptables -D DOCKER-USER -j VPNX_IN 2>/dev/null
  iptables -F VPNX_IN 2>/dev/null; iptables -X VPNX_IN 2>/dev/null
  ip rule del pref $P_MARK 2>/dev/null; ip rule del pref $P_FROM 2>/dev/null
  ip route flush table $T 2>/dev/null
  return 0
}

check(){ # выход VPN через второй адрес? (в режиме srv — и сам сервер тоже, а вход отвечает со своего адреса)
  local ct pid got host ent ok=1
  ct=$(awg_ct)
  host=$(trace_ip)
  if [ -f "$SRV" ]; then
    ent=$(entry_trace)
    say "   сервер сам (боты) выходит в интернет с: ${host:-?}  (должен быть второй $EXIT_IP)"
    say "   через вход (проверка) выходит с:        ${ent:-?}  (должен быть основной $ENTRY_IP)"
    [ "$host" = "$EXIT_IP" ] && [ "$ent" = "$ENTRY_IP" ] || ok=0
  else
    say "   сервер сам выходит в интернет с: ${host:-?}  (должен быть основной $ENTRY_IP)"
  fi
  if [ -z "$ct" ]; then say "!! не нашёл контейнер Amnezia (docker ps)"; return 1; fi
  pid=$(docker inspect -f '{{.State.Pid}}' "$ct" 2>/dev/null)
  got=$(nsenter -t "$pid" -n curl -s --max-time 12 https://1.1.1.1/cdn-cgi/trace 2>/dev/null | awk -F= '/^ip=/{print $2}')
  say "   VPN ($ct) выходит в интернет с: ${got:-нет ответа}  (должен быть второй $EXIT_IP)"
  [ "$got" = "$EXIT_IP" ] && [ $ok = 1 ]
}

srv_cmd(){ # vpn-exit srv on|off
  [ -f "$CONF" ] || { say "!! vpn-exit не установлен."; return 1; }
  . "$CONF"
  case "${1:-}" in
    on)
      say "== Сервер тоже пойдёт в интернет через выход $EXIT_IP; вход $ENTRY_IP только принимает подключения"
      touch "$SRV"; up; sleep 2
      if ! check; then
        rm -f "$SRV"; up
        say "!! Не получилось — вернул как было (сервер выходит через вход). Пришлите этот экран."; return 1
      fi
      say "== Готово. Боты и обновления сервера выходят с $EXIT_IP. VPN, SSH и сайты на входе работают как раньше." ;;
    off)
      rm -f "$SRV"; up; sleep 1
      say "== Сервер снова выходит в интернет через вход $ENTRY_IP (VPN — по-прежнему через $EXIT_IP)."; check ;;
    *) say "vpn-exit srv on | off   (сейчас: $([ -f "$SRV" ] && echo on || echo off))"; return 1 ;;
  esac
}

status(){
  [ -f "$CONF" ] || { say "vpn-exit не установлен."; return 1; }
  . "$CONF"
  say "== Вход (к нему подключаются устройства): $ENTRY_IP на $ENTRY_IF"
  say "== Выход (его видят сайты):               $EXIT_IP на $XIF, шлюз $XGW"
  say "== Сам сервер (боты) выходит через:       $([ -f "$SRV" ] && echo "выход $EXIT_IP (srv on)" || echo "вход $ENTRY_IP (srv off)")"
  say "== Сайты сервера:                        $(pub_cmd)"
  check && say "== Всё в порядке." || say "!! Выход работает не через второй адрес."
}

install(){
  [[ "$EXIT_IP" =~ ^[0-9]{1,3}(\.[0-9]{1,3}){3}$ ]] || { say "!! Укажите второй адрес, например: bash -s -- 103.177.249.102"; exit 1; }
  [ "$(id -u)" = 0 ] || { say "!! Нужен root"; exit 1; }
  for c in iptables ip docker nsenter curl python3; do command -v $c >/dev/null || { say "!! На сервере нет $c"; exit 1; }; done
  detect
  say "== Нашёл на сервере"
  say "   вход:  ${ENTRY_IF:-?}  ${ENTRY_IP:-?}  шлюз ${ENTRY_GW:-?}"
  say "   выход: ${XIF:-?}  $EXIT_IP/$XPFX  шлюз $XGW$( [ $NEED_ADDR = 1 ] && echo '  (адрес на карту поставлю сам)')"
  if [ -z "$XIF" ] || [ -z "$ENTRY_IF" ] || [ -z "$ENTRY_GW" ] || [ -z "$ENTRY_IP" ] || [ "$XIF" = "$ENTRY_IF" ]; then
    say ""; say "!! Не смог однозначно определить сетевые карты — ничего не менял. Пришлите это:"
    ip -br addr; ip -4 route show table main; exit 1
  fi
  printf 'EXIT_IP=%s\nXIF=%s\nXPFX=%s\nXNET=%s\nXGW=%s\nENTRY_IF=%s\nENTRY_GW=%s\nENTRY_IP=%s\n' \
    "$EXIT_IP" "$XIF" "$XPFX" "$XNET" "$XGW" "$ENTRY_IF" "$ENTRY_GW" "$ENTRY_IP" > "$CONF"
  down; up
  say ""; say "== Проверка"
  sleep 2
  if ! check; then
    say ""; say "!! Выход через второй адрес не заработал — откатываю, всё как было."
    down; rm -f "$CONF"
    say "   Для разбора пришлите фото экрана. Маршруты сейчас:"; ip -4 route show table main | head -5
    exit 1
  fi
  if curl -fsSL --max-time 30 "$SELF_URL" -o "$BIN.new"; then mv "$BIN.new" "$BIN"; chmod 700 "$BIN"; fi
  if [ -x "$BIN" ]; then
    cat > "$UNIT" <<UNITEOF
[Unit]
Description=vpn-exit: VPN выходит в интернет через второй адрес
After=network-online.target docker.service
Wants=network-online.target
[Service]
Type=oneshot
ExecStart=$BIN up
UNITEOF
    cat > "$TIMER" <<UNITEOF
[Unit]
Description=vpn-exit: подтверждать правила раз в 10 минут
[Timer]
OnBootSec=40s
OnUnitActiveSec=10min
[Install]
WantedBy=timers.target
UNITEOF
    systemctl daemon-reload; systemctl enable --now -q vpn-exit.timer
  else
    say "   (не скачал vpn-exit с GitHub — выход работает, но после перезагрузки сервера команду надо будет повторить)"
  fi
  say ""; say "== Готово: устройства подключаются к $ENTRY_IP, а в интернет VPN выходит с $EXIT_IP."
  say "   Проверить: vpn-exit status    Убрать: vpn-exit remove"
}

case "${1:-}" in
  up) up ;;
  down) down ;;
  status) status ;;
  srv) srv_cmd "${2:-}" ;;
  pub) pub_cmd "${2:-}" "${3:-}" "${4:-}" ;;
  remove) [ -f "$CONF" ] && . "$CONF"; down; systemctl disable --now -q vpn-exit.timer 2>/dev/null; rm -f "$UNIT" "$TIMER" "$CONF" "$SRV" "$PUB" "$BIN"; systemctl daemon-reload; say "vpn-exit убран: VPN снова выходит через основной адрес." ;;
  *) EXIT_IP="${1:-}"; install ;;
esac
