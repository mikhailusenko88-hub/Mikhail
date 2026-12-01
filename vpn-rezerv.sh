#!/bin/bash
# vpn-rezerv — запасная копия семейного VPN (AmneziaWG) для переезда на другой сервер БЕЗ новых ключей у семьи.
# Устройства подключаются по имени nimble-ibex.duckdns.org, поэтому после переезда имя переводится на новый
# сервер, а семья только выключает и включает VPN.
#
#  На нынешнем сервере (Termius):
#    vpn-rezerv sdelat       — копия контейнеров Amnezia с ключами (шифруется кодом) + ссылка для Safari на 20 минут
#    vpn-rezerv skachat      — ссылка ещё раз на последнюю копию
#    vpn-rezerv spisok       — какие копии есть и код
#    vpn-rezerv otdat-imya   — перестать сообщать DuckDNS свой адрес (когда имя забрал новый сервер)
#  На НОВОМ сервере (Ubuntu, root):
#    vpn-rezerv priem        — страница, куда с iPhone загрузить файл копии (30 минут)
#    vpn-rezerv vernut КОД [ссылка|файл] — поднять VPN из копии и перевести имя на этот сервер
#
# Поставить: curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-rezerv.sh -o /usr/local/bin/vpn-rezerv && chmod 700 /usr/local/bin/vpn-rezerv
# Ничего в настройках AmneziaWG не меняет. VPN во время копии не прерывается (docker commit --pause=false).
set -u
set -o pipefail
DIR=${VPNR_DIR:-/root/vpn-rezerv}
DUCKCONF=${VPNR_DUCKCONF:-/etc/duckdns.conf}
DUCK_SETUP=${VPNR_DUCK_SETUP:-https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/duckdns-setup.sh}
SELF=$(readlink -f "$0")
KODF=$DIR/kod
ENC=(-aes-256-cbc -pbkdf2 -iter 200000 -md sha256)
W=""
trap '[ -n "$W" ] && rm -rf "$W"' EXIT

say(){ echo "$*"; }
die(){ echo "!! $*"; exit 1; }
need_root(){ [ "$(id -u)" = 0 ] || die "нужен root"; }
mk_dir(){ mkdir -p "$DIR" && chmod 700 "$DIR"; }
my_ip(){ local a; a=$(ip -4 route get 1.1.1.1 2>/dev/null | awk '{for(i=1;i<NF;i++) if($i=="src"){print $(i+1); exit}}')
  [ -n "$a" ] || a=$(hostname -I 2>/dev/null | awk '{print $1}'); echo "$a"; }
pub_host(){
  if [ -n "${VPNR_HOST:-}" ]; then echo "$VPNR_HOST"
  elif [ "${1:-}" = name ] && [ -f "$DUCKCONF" ]; then ( . "$DUCKCONF"; echo "$NAME.duckdns.org" )
  else my_ip; fi
}
latest(){ ls -1t "$DIR"/vpn-rezerv-*.bin 2>/dev/null | head -1; }
new_kod(){ python3 -c '
import secrets
a="abcdefghjkmnpqrstuvwxyz23456789"
print("-".join("".join(secrets.choice(a) for _ in range(4)) for _ in range(4)))'; }
free_port(){ python3 -c '
import socket, random
for _ in range(100):
    p = random.randint(20000, 59999); s = socket.socket()
    try:
        s.bind(("0.0.0.0", p)); s.close(); print(p); break
    except OSError:
        pass'; }

helpers(){ # python-помощники кладём рядом с копиями
  cat > "$DIR/.args.py" <<'PY'
import json, sys
mode = sys.argv[1]
if mode == 'order':                      # сначала контейнеры со своим адресом в сети (amnezia-dns), потом остальные
    items = []
    for p in sys.argv[2:]:
        d = json.load(open(p))[0]
        nets = (d.get('NetworkSettings') or {}).get('Networks') or {}
        st = any(((v or {}).get('IPAMConfig') or {}).get('IPv4Address') for v in nets.values())
        items.append((0 if st else 1, d['Name'].lstrip('/')))
    for _, n in sorted(items): print(n)
    sys.exit()
d = json.load(open(sys.argv[2]))[0]
if mode == 'net':
    a = ['--driver', d.get('Driver') or 'bridge']
    for c in (d.get('IPAM') or {}).get('Config') or []:
        if c.get('Subnet'): a += ['--subnet', c['Subnet']]
        if c.get('Gateway'): a += ['--gateway', c['Gateway']]
    sys.stdout.write('\0'.join(a) + '\0'); sys.exit()
hc = d.get('HostConfig') or {}; cfg = d.get('Config') or {}
nets = (d.get('NetworkSettings') or {}).get('Networks') or {}
nm = hc.get('NetworkMode') or 'default'
if mode == 'image':
    print(cfg.get('Image') or ''); sys.exit()
if mode == 'extra':
    for n, v in nets.items():
        if n == nm or n in ('host', 'none') or (n == 'bridge' and nm in ('default', 'bridge')): continue
        print(n, ((v or {}).get('IPAMConfig') or {}).get('IPv4Address') or '')
    sys.exit()
# mode == 'run': аргументы docker run как у исходного контейнера
a = ['-d', '--name', d['Name'].lstrip('/')]
rp = hc.get('RestartPolicy') or {}
if rp.get('Name') and rp['Name'] != 'no':
    r = rp['Name']
    if r == 'on-failure' and rp.get('MaximumRetryCount'): r += ':%d' % rp['MaximumRetryCount']
    a += ['--restart', r]
if hc.get('Privileged'): a.append('--privileged')
if cfg.get('Tty'): a.append('-t')
if cfg.get('OpenStdin'): a.append('-i')
for c in hc.get('CapAdd') or []: a += ['--cap-add', c]
for c in hc.get('CapDrop') or []: a += ['--cap-drop', c]
for dv in hc.get('Devices') or []:
    a += ['--device', '%s:%s:%s' % (dv['PathOnHost'], dv['PathInContainer'], dv.get('CgroupPermissions') or 'rwm')]
for k, v in (hc.get('Sysctls') or {}).items(): a += ['--sysctl', '%s=%s' % (k, v)]
for b in hc.get('Binds') or []: a += ['-v', b]
for k, v in (hc.get('Tmpfs') or {}).items(): a += ['--tmpfs', k + (':' + v if v else '')]
for x in hc.get('Dns') or []: a += ['--dns', x]
for x in hc.get('ExtraHosts') or []: a += ['--add-host', x]
lt = (hc.get('LogConfig') or {}).get('Type')
if lt and lt != 'json-file': a += ['--log-driver', lt]
for p, bs in (hc.get('PortBindings') or {}).items():
    for b in (bs or [{}]):
        a += ['-p', '%s:%s' % ((b or {}).get('HostPort') or p.split('/')[0], p)]
if nm not in ('default', 'bridge'):
    a += ['--network', nm]
    ip = ((nets.get(nm) or {}).get('IPAMConfig') or {}).get('IPv4Address')
    if ip: a += ['--ip', ip]
for m in d.get('Mounts') or []:
    if m.get('Type') == 'volume':
        sys.stderr.write('!! у контейнера есть том %s — его содержимое в копию не входит\n' % m.get('Name'))
sys.stdout.write('\0'.join(a) + '\0')
PY
  cat > "$DIR/.http.py" <<'PY'
import sys, os, re, time, shutil, html, http.server
mode, port, tok, f, minutes, d = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], float(sys.argv[5]), sys.argv[6]
end = time.time() + minutes * 60
st = {'done': None}
def log(s): print(time.strftime('%F %T'), mode, s, flush=True)
PAGE = ('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">'
        '<title>Копия VPN</title><body style="font:18px -apple-system,sans-serif;margin:24px;max-width:560px">%s</body>')
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def reply(self, code, body, ctype='text/html; charset=utf-8'):
        b = body.encode()
        self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        p = self.path.split('?')[0]
        if mode == 'send' and p == '/%s/%s' % (tok, os.path.basename(f)):
            size = os.path.getsize(f)
            self.send_response(200)
            self.send_header('Content-Type', 'application/octet-stream')
            self.send_header('Content-Disposition', 'attachment; filename="%s"' % os.path.basename(f))
            self.send_header('Content-Length', str(size)); self.send_header('Cache-Control', 'no-store'); self.end_headers()
            with open(f, 'rb') as fh: shutil.copyfileobj(fh, self.wfile)
            log('отдал %s (%d байт) на %s' % (os.path.basename(f), size, self.client_address[0]))
            if st['done'] is None: st['done'] = time.time()
        elif mode == 'recv' and p.rstrip('/') == '/' + tok:
            self.reply(200, PAGE % ('<h2>Копия VPN → этот сервер</h2>'
                '<form method=post enctype="multipart/form-data"><p><input type=file name=f></p>'
                '<p><button style="font-size:20px;padding:10px 24px">Отправить</button></p></form>'
                '<p>Нажмите «Выбрать файл», найдите в «Файлах» vpn-rezerv-….bin и нажмите «Отправить».</p>'))
        else:
            self.reply(404, 'not found', 'text/plain')
    def do_POST(self):
        p = self.path.split('?')[0]
        if mode != 'recv' or p.rstrip('/') != '/' + tok: return self.reply(404, 'not found', 'text/plain')
        n = int(self.headers.get('Content-Length') or 0)
        if n <= 0 or n > (1 << 30): return self.reply(400, PAGE % 'Пустой или слишком большой файл.')
        body = self.rfile.read(n)
        m = re.search(r'boundary="?([^";]+)"?', self.headers.get('Content-Type', ''))
        data = name = None
        if m:
            for part in body.split(b'--' + m.group(1).encode()):
                hdr, sep, val = part.partition(b'\r\n\r\n')
                fn = re.search(rb'filename="([^"]*)"', hdr)
                if not sep or not fn or not fn.group(1): continue
                data = val[:-2] if val.endswith(b'\r\n') else val
                name = fn.group(1).decode('utf-8', 'replace'); break
        if not data: return self.reply(400, PAGE % 'Файл не выбран. <a href="">Назад</a>')
        out = os.path.join(d, 'prinyat-%s.bin' % time.strftime('%Y-%m-%d-%H%M%S'))
        with open(out + '.tmp', 'wb') as fh: fh.write(data)
        os.chmod(out + '.tmp', 0o600); os.replace(out + '.tmp', out)
        log('принял %s (%d байт) от %s → %s' % (name, len(data), self.client_address[0], out))
        self.reply(200, PAGE % ('<h2>Получено ✓</h2><p>%s, %.1f МБ.</p><p>Вернитесь в Termius.</p>' % (html.escape(name), len(data) / 1e6)))
        st['done'] = time.time()
srv = http.server.ThreadingHTTPServer(('0.0.0.0', port), H)
srv.timeout = 1
log('порт %d открыт до %s' % (port, time.strftime('%H:%M', time.localtime(end))))
while time.time() < end:
    srv.handle_request()
    if st['done'] and time.time() - st['done'] > (180 if mode == 'send' else 2): break
srv.server_close()
log('закрыл порт %d' % port)
PY
}

_serve(){ # фоновый веб-сервер: mode port tok file minutes (сам открывает и закрывает порт в фаерволе, если он есть)
  local mode=$1 port=$2 tok=$3 f=$4 min=$5 fw=""
  if command -v ufw >/dev/null && ufw status 2>/dev/null | grep -q 'Status: active'; then
    ufw allow "$port/tcp" >/dev/null && fw=ufw
  elif iptables -S INPUT 2>/dev/null | head -1 | grep -q -- '-P INPUT DROP'; then
    iptables -I INPUT -p tcp --dport "$port" -j ACCEPT && fw=ipt
  fi
  python3 "$DIR/.http.py" "$mode" "$port" "$tok" "$f" "$min" "$DIR"
  case $fw in
    ufw) ufw delete allow "$port/tcp" >/dev/null ;;
    ipt) iptables -D INPUT -p tcp --dport "$port" -j ACCEPT ;;
  esac
}

start_serve(){ # mode file minutes → печатает ссылку
  local mode=$1 f=$2 min=$3 port tok host i code=000
  helpers
  port=$(free_port); [ -n "$port" ] || die "не нашёл свободный порт"
  tok=$(python3 -c 'import secrets; print(secrets.token_hex(8))')
  setsid nohup bash "$SELF" _serve "$mode" "$port" "$tok" "$f" "$min" >> "$DIR/http.log" 2>&1 < /dev/null &
  for i in 1 2 3 4 5 6 7 8 9 10; do
    sleep 0.5
    code=$(curl --noproxy "*" -s -o /dev/null -w "%{http_code}" --max-time 3 "http://127.0.0.1:$port/proverka" 2>/dev/null) || true
    [ "$code" = 404 ] && break
  done
  [ "$code" = 404 ] || die "веб-страница не запустилась (журнал: $DIR/http.log)"
  if [ "$mode" = send ]; then host=$(pub_host name); LINK="http://$host:$port/$tok/$(basename "$f")"
  else host=$(pub_host); LINK="http://$host:$port/$tok/"; fi
}

sdelat(){
  need_root; mk_dir
  local c n sz free
  for c in docker openssl python3 tar gzip; do command -v $c >/dev/null || die "на сервере нет $c"; done
  mapfile -t CTS < <(docker ps --format '{{.Names}}' | grep -E '^amnezia-' | grep -vE -- '-old-[0-9]+$' | sort)
  [ ${#CTS[@]} -gt 0 ] || die "не нашёл работающих контейнеров Amnezia (docker ps)"
  n=$(docker ps -a --filter status=exited --filter status=created --format '{{.Names}}' | grep -E '^amnezia-' | tr '\n' ' ')
  [ -z "$n" ] || say "   остановленные контейнеры в копию не беру: $n"
  printf '%s\n' "${CTS[@]}" | grep -qE '^amnezia-(awg|wireguard)' || say "!! нет контейнера AmneziaWG — копирую что есть: ${CTS[*]}"
  sz=0; for c in "${CTS[@]}"; do n=$(docker image inspect -f '{{.Size}}' "$(docker container inspect -f '{{.Image}}' "$c")" 2>/dev/null || echo 0); sz=$((sz + n)); done
  free=$(df -PB1 "$DIR" | awk 'NR==2{print $4}')
  [ "${free:-0}" -gt $((sz * 2 + 200000000)) ] || die "мало места на диске: свободно $((free/1000000)) МБ, нужно ~$(((sz*2+200000000)/1000000)) МБ"
  [ -s "$KODF" ] || { new_kod > "$KODF"; chmod 600 "$KODF"; }
  W=$(mktemp -d "$DIR/.w.XXXXXX") || die "mktemp"
  mkdir -p "$W/ct" "$W/net" "$W/opt"
  local imgs=()
  say "Копирую контейнеры: ${CTS[*]} (VPN не прерывается)…"
  for c in "${CTS[@]}"; do
    docker container inspect "$c" > "$W/ct/$c.json" || die "docker inspect $c"
    docker commit --pause=false "$c" "vpn-rezerv/$c:snap" >/dev/null || die "docker commit $c"
    imgs+=("vpn-rezerv/$c:snap")
    docker cp "$c:/opt/amnezia" - > "$W/opt/$c.tar" 2>/dev/null || rm -f "$W/opt/$c.tar"
    for n in $(docker container inspect -f '{{range $k, $v := .NetworkSettings.Networks}}{{$k}} {{end}}' "$c"); do
      case $n in bridge|host|none) ;; *) [ -f "$W/net/$n.json" ] || docker network inspect "$n" > "$W/net/$n.json" ;; esac
    done
  done
  if ! docker save "${imgs[@]}" | gzip -1 > "$W/images.tar.gz"; then docker rmi "${imgs[@]}" >/dev/null 2>&1; die "docker save не удался"; fi
  docker rmi "${imgs[@]}" >/dev/null 2>&1
  [ -d /opt/amnezia ] && tar -C / -cf "$W/host-opt-amnezia.tar" opt/amnezia 2>/dev/null
  [ -f "$DUCKCONF" ] && cp "$DUCKCONF" "$W/duckdns.conf"
  { echo "копия от $(date '+%F %T %Z'), сервер $(hostname), адрес $(my_ip)"
    for c in "${CTS[@]}"; do echo "$c: $(docker port "$c" 2>/dev/null | tr '\n' ' ')"; done; } > "$W/info.txt"
  local F lst
  F="$DIR/vpn-rezerv-$(date +%Y-%m-%d-%H%M).bin"
  VPNR_KOD=$(cat "$KODF"); export VPNR_KOD
  tar -C "$W" -czf - . | openssl enc "${ENC[@]}" -salt -pass env:VPNR_KOD -out "$F.tmp" || die "шифрование не удалось"
  lst=$(openssl enc -d "${ENC[@]}" -pass env:VPNR_KOD -in "$F.tmp" | tar -tzf -) || die "копия не читается — не сохраняю"
  grep -q 'images.tar.gz' <<< "$lst" || die "в копии нет образов — не сохраняю"
  mv -f "$F.tmp" "$F"; chmod 600 "$F"
  ls -1t "$DIR"/vpn-rezerv-*.bin | tail -n +4 | xargs -r rm -f
  say ""
  say "== Копия готова: $(basename "$F"), $(du -h "$F" | cut -f1). Внутри: ${CTS[*]}, ключи, настройки, имя DuckDNS."
  say "== КОД копии:  $(cat "$KODF")"
  say "   Сохраните код в Заметки на iPhone — без него файл не открыть. Код у всех копий один."
  [ "${VPNR_NO_SERVE:-}" = 1 ] || skachat
}

skachat(){
  need_root; mk_dir
  local F; F=$(latest); [ -n "$F" ] || die "копий ещё нет — сначала: vpn-rezerv sdelat"
  start_serve send "$F" 20
  say ""
  say "== Ссылка для Safari на iPhone (20 минут):"
  say "$LINK"
  say "   Safari спросит «Загрузить?» → «Загрузить». Файл будет в «Файлы → Загрузки»;"
  say "   лучше переложить его в iCloud Drive (долгое нажатие → Переместить)."
}

priem(){
  need_root; mk_dir
  command -v python3 >/dev/null || die "на сервере нет python3"
  start_serve recv - 30
  say "== Откройте в Safari на iPhone (30 минут) и отправьте файл копии:"
  say "$LINK"
  say "   Когда страница скажет «Получено ✓», вернитесь сюда: vpn-rezerv vernut КОД"
}

ensure_docker(){
  if command -v docker >/dev/null && docker info >/dev/null 2>&1; then return 0; fi
  if ! command -v docker >/dev/null; then
    say "Ставлю Docker (2–3 минуты)…"
    export DEBIAN_FRONTEND=noninteractive
    { apt-get update -qq && apt-get install -y -qq docker.io; } >/dev/null 2>&1 || die "не поставил docker.io (apt)"
  fi
  systemctl enable --now docker >/dev/null 2>&1
  docker info >/dev/null 2>&1 || die "Docker не запустился"
}

vernut(){
  need_root; mk_dir
  local kod=${1:-} src=${2:-} F c n ip img old st ports bad=0
  [ -n "$kod" ] || die "нужен код: vpn-rezerv vernut КОД [ссылка]"
  for c in openssl python3 tar gzip curl; do command -v $c >/dev/null || die "на сервере нет $c"; done
  case "$src" in
    http://*|https://*)
      F="$DIR/skachano-$(date +%Y-%m-%d-%H%M%S).bin"; say "Качаю копию…"
      curl -fsSL --max-time 900 -o "$F" "$src" || { rm -f "$F"; die "не скачал $src"; }
      chmod 600 "$F" ;;
    "") F=$(ls -1t "$DIR"/prinyat-*.bin "$DIR"/skachano-*.bin "$DIR"/vpn-rezerv-*.bin 2>/dev/null | head -1)
        [ -n "$F" ] || die "нет файла копии — сначала vpn-rezerv priem (загрузить с iPhone)" ;;
    *) F=$src; [ -f "$F" ] || die "нет файла $F" ;;
  esac
  helpers
  W=$(mktemp -d "$DIR/.v.XXXXXX") || die "mktemp"
  VPNR_KOD=$kod; export VPNR_KOD
  openssl enc -d "${ENC[@]}" -pass env:VPNR_KOD -in "$F" 2>/dev/null | tar -C "$W" -xzf - 2>/dev/null \
    || die "копия не открылась: неверный код или файл повреждён ($(basename "$F"))"
  [ -f "$W/images.tar.gz" ] || die "в копии нет образов"
  say "Открыл: $(head -1 "$W/info.txt")"
  ensure_docker
  say "Загружаю образы…"
  gunzip -c "$W/images.tar.gz" | docker load >/dev/null || die "docker load не удался"
  for j in "$W"/net/*.json; do
    [ -f "$j" ] || continue; n=$(basename "$j" .json)
    docker network inspect "$n" >/dev/null 2>&1 && continue
    mapfile -d '' -t A < <(python3 "$DIR/.args.py" net "$j")
    docker network create "${A[@]}" "$n" >/dev/null || die "не создал сеть $n"
  done
  mapfile -t CTS < <(python3 "$DIR/.args.py" order "$W"/ct/*.json | grep -vE -- '-old-[0-9]+$')
  [ ${#CTS[@]} -gt 0 ] || die "в копии нет контейнеров"
  for c in "${CTS[@]}"; do
    if docker container inspect "$c" >/dev/null 2>&1; then
      old="$c-old-$(date +%m%d%H%M%S)"
      docker update --restart=no "$c" >/dev/null 2>&1; docker stop "$c" >/dev/null 2>&1
      docker rename "$c" "$old" || die "не смог убрать с дороги контейнер $c"
      say "   здесь уже был $c — остановил и переименовал в $old"
    fi
    img=$(python3 "$DIR/.args.py" image "$W/ct/$c.json"); [ -n "$img" ] || img="vpn-rezerv/$c:snap"
    [ "$img" = "vpn-rezerv/$c:snap" ] || docker tag "vpn-rezerv/$c:snap" "$img" || die "docker tag $c"
    mapfile -d '' -t A < <(python3 "$DIR/.args.py" run "$W/ct/$c.json")
    docker run "${A[@]}" "$img" >/dev/null || die "не запустился $c"
    while read -r n ip; do
      [ -n "$n" ] || continue
      if [ -n "$ip" ]; then docker network connect --ip "$ip" "$n" "$c"; else docker network connect "$n" "$c"; fi \
        || say "!! не подключил $c к сети $n"
    done < <(python3 "$DIR/.args.py" extra "$W/ct/$c.json")
  done
  sleep 5
  say ""
  for c in "${CTS[@]}"; do
    st=$(docker container inspect -f '{{.State.Status}}' "$c" 2>/dev/null); ports=$(docker port "$c" 2>/dev/null | awk '{print $1}' | sort -u | tr '\n' ' ')
    [ "$st" = running ] || bad=1
    say "   $c: $st ${ports:+порты $ports}"
  done
  [ $bad = 0 ] || die "не все контейнеры запустились — имя DuckDNS не трогаю (docker logs <имя>)"
  local ME; ME=$(my_ip)
  say "== VPN поднят на этом сервере ($ME), ключи прежние."
  if [ -f "$W/duckdns.conf" ] && [ "${VPNR_NO_DNS:-}" != 1 ]; then
    local NM TK t r
    NM=$(sed -n 's/^NAME=//p' "$W/duckdns.conf"); TK=$(sed -n 's/^TOKEN=//p' "$W/duckdns.conf")
    t=$(mktemp)
    case "$DUCK_SETUP" in http*) curl -fsSL --max-time 60 "$DUCK_SETUP" -o "$t" ;; *) cp "$DUCK_SETUP" "$t" ;; esac \
      || { rm -f "$t"; die "не скачал duckdns-setup — имя переведите вручную"; }
    r=$(bash "$t" "$NM" "$TK" 2>&1 | grep -E 'DuckDNS ответил|указывает' | sed 's/^ *//'); rm -f "$t"
    say "== Имя $NM.duckdns.org переведено на этот сервер: $r"
    say "   Если СТАРЫЙ сервер ещё жив — на нём: vpn-rezerv otdat-imya (иначе он через 5 минут заберёт имя обратно)."
  else
    say "   В копии нет настроек DuckDNS — имя не трогал."
  fi
  say "   Семье: минут через 5 выключить и включить VPN. Новые ключи не нужны."
  say "   Отдельного выхода (vpn-exit) здесь нет: VPN выходит с адреса этого сервера."
}

otdat_imya(){
  need_root
  systemctl disable --now -q duckdns.timer 2>/dev/null
  say "== Этот сервер больше не сообщает DuckDNS свой адрес (настройки оставлены в $DUCKCONF)."
  say "   Вернуть: systemctl enable --now duckdns.timer && duckdns-update"
}

spisok(){
  need_root
  ls -lh "$DIR"/vpn-rezerv-*.bin "$DIR"/prinyat-*.bin "$DIR"/skachano-*.bin 2>/dev/null | awk '{print "   " $5, $6, $7, $8, $9}' || true
  [ -s "$KODF" ] && say "   код: $(cat "$KODF")" || say "   кода ещё нет (копий не делали)"
  [ -f "$DIR/http.log" ] && { say "   ссылки:"; tail -n 5 "$DIR/http.log" | sed 's/^/   /'; }
}

case "${1:-}" in
  sdelat) sdelat ;;
  skachat) skachat ;;
  priem) priem ;;
  vernut) shift; vernut "$@" ;;
  otdat-imya) otdat_imya ;;
  spisok) spisok ;;
  _serve) shift; _serve "$@" ;;
  *) sed -n '2,15p' "$SELF" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
