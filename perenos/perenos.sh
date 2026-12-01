#!/bin/bash
# perenos.sh (команда kz-perenos) — день переноса ботов с казахстанского сервера (Hoster.kz, 89.126.192.214)
# на шведский (HostUp). Запускать НА ШВЕДСКОМ, после того как копия снята (kz-kopiya) и проверена (kz-kopiya proverka).
#
#   kz-perenos plan       — ПОСМОТРЕТЬ, что будет сделано и что сейчас на сервере. Ничего не меняет.
#   kz-perenos vklyuchit  — перенести: в Казахстане выключить ботов (с копией расписания), снять последнюю копию,
#                            на шведском включить ботов, будильник GitHub, страницы, игру, репетитора.
#   kz-perenos vernut     — откатить: на шведском выключить, в Казахстане вернуть расписание как было.
#   kz-perenos status     — что сейчас включено на шведском.
#   kz-perenos vse        — всё подряд одной командой, в фоне (окно можно закрыть):
#                            1) сервер ходит в интернет через выход (vpn-exit srv on, с самопроверкой);
#                            2) пробные ролики без выкладки (kz-kopiya proverka) — если бот не собрал ролик
#                               или вход в YouTube мёртв, ОСТАНАВЛИВАЕТСЯ и ничего не переносит;
#                            3) перенос (vklyuchit).  Итог потом:  kz-perenos itog
#
# Установка (Termius, хост входа шведского сервера):
#   curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/perenos/perenos/perenos.sh -o /usr/local/sbin/kz-perenos && chmod 755 /usr/local/sbin/kz-perenos && kz-perenos plan
#
# Что НЕ делает: VPN не трогает (только требует, чтобы был включён режим vpn-exit srv — боты не должны
# выходить в интернет через вход VPN); в Казахстане ничего не удаляет (страницы мебели там работают до 05.12);
# службу голоса multik-tts не включает (она и в Казахстане выключена).
#
# Весь код — внутри функций, запуск — последней строкой.

KZ=${KZ:-89.126.192.214}
K=/root/kz-kopiya
FS=$K/fs
OP=$K/opis
NAME=nimble-ibex.duckdns.org
TS=$(date +%Y%m%d-%H%M)
BOTS='clips-bot|kz-bot|quotes|shorts-cut|albina'      # строки расписания ботов
PAGES='mebel-sync|mebel-cleanup'                       # страницы (шведский тоже обновляет их из GitHub)
BAD='amnezia|xray|kz-kopiya|vpn-|duckdns|multik-tts'  # такое из Казахстана не переносим
SO=(-o StrictHostKeyChecking=accept-new -o ConnectTimeout=20 -o BatchMode=yes -o ServerAliveInterval=30)
LOG=$K/perenos.log
KZCRON=$K/crontab-kz-do-perenosa.txt   # расписание Казахстана ДО выключения (с него включаем на шведском)
KZTIMER=$K/gh-timer-kz-do-perenosa     # будильник GitHub из Казахстана

say() { echo "$*" | tee -a "$LOG"; }
hdr() { echo | tee -a "$LOG"; echo "== $*" | tee -a "$LOG"; }
kz()  { ssh -n "${SO[@]}" root@"$KZ" "$@"; }
mark_on() { [ -f "$K/perenos-vklyuchen" ]; }

# строки расписания Казахстана, которые переносим (без комментариев и переменных)
cron_src() { [ -s "$KZCRON" ] && echo "$KZCRON" || echo "$OP/crontab-root.txt"; }
timer_src() { [ -s "$KZTIMER" ] && echo "$KZTIMER" || echo "$FS/etc/cron.d/gh-timer"; }
cron_lines() {
  grep -vE '^[[:space:]]*(#|$)' "$(cron_src)" 2>/dev/null | grep -vE '^[A-Z_]+=' |
    grep -E "$BOTS|$PAGES" | grep -vE "$BAD"
}
cron_env() { grep -E '^(SHELL|PATH|MAILTO)=' "$(cron_src)" 2>/dev/null; }

# свои службы Казахстана, которые переносим: файл службы есть в копии /etc и запускает то, что лежит у нас
units() {
  local f
  for f in "$FS"/etc/systemd/system/*.service; do
    [ -f "$f" ] && [ ! -L "$f" ] || continue
    grep -qE '^ExecStart=.*(/opt/ballio|/opt/repetitor)' "$f" || continue
    basename "$f"
  done
}

port_busy() { ss -ltnH "( sport = :$1 )" 2>/dev/null | grep -q .; }
who_port() { ss -ltnpH "( sport = :$1 )" 2>/dev/null | grep -o 'users:(("[^"]*"' | head -1 | cut -d'"' -f2; }

trebovaniya() { # общее для plan и vklyuchit
  local ok=1
  [ -d "$K" ] && [ -s "$OP/crontab-root.txt" ] || { say "!! Копии с казахстанского нет ($K) — сначала kz-kopiya."; return 1; }
  if [ -f /etc/vpn-exit.srv ]; then say "   vpn-exit srv: включён — боты пойдут в интернет через выход, вход не засветится"
  else say "!! vpn-exit srv выключен: боты пошли бы в интернет через вход VPN. Сначала: vpn-exit srv on"; ok=0; fi
  if kz true 2>/dev/null; then say "   связь с казахстанским: есть"
  else say "!! нет связи с казахстанским ($KZ) — расписание там не выключить (ролики выйдут дважды)"; ok=0; fi
  [ $ok = 1 ]
}

plan() {
  : > "$LOG"
  hdr "ПЛАН ПЕРЕНОСА (ничего не меняю)"
  trebovaniya
  say "   копия снята: $(cat "$K/poslednyaya-kopiya.txt" 2>/dev/null || echo ?)"
  hdr "Расписание, которое включу на шведском (и выключу в Казахстане — кроме страниц мебели)"
  cron_env | sed 's/^/   /' | tee -a "$LOG"
  cron_lines | cut -c1-160 | sed 's/^/   /' | tee -a "$LOG"
  [ -f "$(timer_src)" ] && { say "   [cron.d/gh-timer] будильник GitHub (Flagball, узбекский канал):"; grep -vE '^[[:space:]]*(#|$)' "$(timer_src)" | cut -c1-140 | sed 's/^/      /' | tee -a "$LOG"; } || say "!! нет cron.d/gh-timer в копии"
  [ -s /root/.gh_timer_token ] && say "   ключ будильника GitHub: есть" || say "!! ключа /root/.gh_timer_token нет"
  hdr "Часовой пояс"
  say "   Казахстан: $(cat "$FS/etc/timezone" 2>/dev/null || readlink "$FS/etc/localtime" 2>/dev/null)   шведский: $(timedatectl show -p Timezone --value 2>/dev/null)"
  hdr "Службы, которые запущу"
  local u
  for u in $(units); do say "   $u: $(grep -m1 '^ExecStart=' "$FS/etc/systemd/system/$u" | cut -c1-120)"; grep -E '^Environment=' "$FS/etc/systemd/system/$u" | grep -vE 'KEY|TOKEN|SECRET|PASS' | cut -c1-120 | sed 's/^/      /' | tee -a "$LOG"; done
  say "   nginx (страницы на :8080): сайты в копии — $(ls "$FS/etc/nginx/sites-enabled" 2>/dev/null | tr '\n' ' ')"
  hdr "Порты на шведском (должны быть свободны: 80, 8080, 8091)"
  local p; for p in 80 443 8080 8091; do port_busy $p && say "   $p: занят ($(who_port $p))" || say "   $p: свободен"; done
  hdr "Ссылки на сервер внутри ботов (web_base_url)"
  local c; for c in /root/*/config.json; do grep -o '"web_base_url"[^,}]*' "$c" 2>/dev/null | sed "s#^#   $c: #" | tee -a "$LOG"; done
  hdr "Страницы мебели"
  say "   /opt/mebel-src → $(git -C /opt/mebel-src remote get-url origin 2>/dev/null || echo 'нет')"
  say "   /var/www/mebel: $(ls /var/www/mebel 2>/dev/null | wc -l) папок"
  [ -x /usr/local/bin/ballio-cert ] && { say "   ballio-cert (сертификат игры в Казахстане, на шведском не нужен):"; head -c 600 /usr/local/bin/ballio-cert | sed 's/^/      /' | tee -a "$LOG"; echo | tee -a "$LOG"; }
  hdr "Память и диск"
  say "   $(free -m | awk '/^Mem/{print "память: всего "$2" МБ, свободно "$7" МБ"}'); диск: $(df -h / | awk 'NR==2{print $4" свободно"}')"
  echo; say "Пришлите этот экран Claude (можно несколькими фото). Ничего не изменено."
}

kz_stop_bots() { # выключить ботов в Казахстане, копия расписания остаётся там же
  kz 'crontab -l' > "$KZCRON.new" 2>/dev/null && [ -s "$KZCRON.new" ] && grep -qE "$BOTS" "$KZCRON.new" || { say "!! не прочитал расписание Казахстана"; rm -f "$KZCRON.new"; return 1; }
  mv -f "$KZCRON.new" "$KZCRON"
  kz 'cat /etc/cron.d/gh-timer 2>/dev/null' > "$KZTIMER" 2>/dev/null; [ -s "$KZTIMER" ] || rm -f "$KZTIMER"
  kz "crontab -l > /root/crontab.bak-perenos-$TS 2>/dev/null; crontab -l 2>/dev/null | sed -E '/^[[:space:]]*#/!{/($BOTS)/s/^/#perenos# /}' | crontab - && echo ok-crontab" | grep -q ok-crontab || return 1
  kz "[ -f /etc/cron.d/gh-timer ] && mv /etc/cron.d/gh-timer /root/gh-timer.cron.bak-perenos-$TS; echo ok" >/dev/null
  kz "crontab -l" | grep -E "$BOTS" | grep -vq '^#perenos#' && return 1
  return 0
}

kz_restore() {
  kz "f=\$(ls -t /root/crontab.bak-perenos-* 2>/dev/null | head -1); [ -n \"\$f\" ] && crontab \"\$f\" && echo \"расписание возвращено из \$f\"; g=\$(ls -t /root/gh-timer.cron.bak-perenos-* 2>/dev/null | head -1); [ -n \"\$g\" ] && cp \"\$g\" /etc/cron.d/gh-timer && chmod 644 /etc/cron.d/gh-timer && echo 'будильник GitHub возвращён'"
}

kz_wait_idle() { # дождаться, пока в Казахстане доработают уже начатые боты (до 25 минут)
  local i n
  for i in $(seq 1 50); do
    n=$(kz "pgrep -fc '[r]un_daily.py|[q]uotes tick|[s]horts-cut|[a]lbina' || true" 2>/dev/null)
    [ "${n:-0}" = 0 ] && return 0
    [ $((i % 4)) = 1 ] && say "   в Казахстане ещё работает бот ($n) — жду, пока закончит ролик…"
    sleep 30
  done
  say "   бот в Казахстане работает дольше 25 минут — продолжаю (он доделает свой ролик сам)"
}

fix_urls() { # ссылки ботов на страницы роликов: со старого адреса на постоянное имя
  local c
  for c in /root/*/config.json; do
    grep -q '"web_base_url"' "$c" 2>/dev/null || continue
    cp -a "$c" "$c.bak-perenos-$TS"
    python3 - "$c" "$NAME" <<'PY' && say "   $c: web_base_url → http://$NAME:8080"
import json, re, sys
p, name = sys.argv[1], sys.argv[2]
c = json.load(open(p, encoding='utf-8'))
u = c.get('web_base_url', '')
m = re.match(r'^(https?://)([^/:]+)(:\d+)?(.*)$', u)
port = (m.group(3) if m else None) or ':8080'
c['web_base_url'] = f'http://{name}{port}' + ((m.group(4) or '') if m else '')
json.dump(c, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
PY
  done
}

cron_on() { # блок расписания на шведском (между метками; повторный запуск заменяет блок)
  local cur new
  cur=$(crontab -l 2>/dev/null | sed '/^# >>> perenos/,/^# <<< perenos/d')
  new=$( { printf '%s\n' "$cur" | sed '/^$/N;/^\n$/D'
           echo "# >>> perenos $TS — боты с казахстанского сервера (kz-perenos vernut — убрать)"
           cron_env
           cron_lines
           echo "# <<< perenos"; } )
  printf '%s\n' "$new" | crontab - || return 1
  if [ -s "$(timer_src)" ]; then install -m 644 "$(timer_src)" /etc/cron.d/gh-timer; fi
  return 0
}

cron_off() {
  crontab -l 2>/dev/null | sed '/^# >>> perenos/,/^# <<< perenos/d' | crontab -
  rm -f /etc/cron.d/gh-timer
}

nginx_on() {
  [ -d "$FS/etc/nginx" ] || { say "!! в копии нет настроек nginx"; return 1; }
  command -v nginx >/dev/null || { say "!! nginx не установлен"; return 1; }
  [ -d /root/nginx.bak-perenos ] || cp -a /etc/nginx /root/nginx.bak-perenos
  local d
  for d in sites-available sites-enabled conf.d snippets; do
    [ -d "$FS/etc/nginx/$d" ] || continue
    rm -rf "/etc/nginx/$d"; cp -a "$FS/etc/nginx/$d" "/etc/nginx/$d"
  done
  if ! nginx -t >/dev/null 2>&1; then
    say "   nginx с казахстанскими настройками не прошёл проверку ($(nginx -t 2>&1 | grep -m1 emerg | cut -c1-120)) — ставлю простой сайт на :8080"
    rm -rf /etc/nginx; cp -a /root/nginx.bak-perenos /etc/nginx
    rm -f /etc/nginx/sites-enabled/default
    cat > /etc/nginx/sites-available/perenos-8080 <<'NG'
# Страницы на :8080 (как в Казахстане): /mebel/<код>/, /shorts/, всё из /var/www/html (банк Альбины, klipy-…)
server {
    listen 8080 default_server;
    listen [::]:8080 default_server;
    root /var/www/html;
    index index.html;
    charset utf-8;
    location /mebel/  { alias /var/www/mebel/; }
    location /shorts/ { alias /var/www/shorts/; }
    location ~ /\.(?!well-known/) { return 404; }
}
NG
    ln -sf /etc/nginx/sites-available/perenos-8080 /etc/nginx/sites-enabled/perenos-8080
    nginx -t >/dev/null 2>&1 || { say "!! и простой сайт не прошёл: $(nginx -t 2>&1 | grep -m1 emerg)"; return 1; }
  fi
  systemctl enable -q nginx 2>/dev/null; systemctl restart nginx
}

units_on() {
  local u f
  for u in $(units); do
    f=/etc/systemd/system/$u
    cp -a "$FS/etc/systemd/system/$u" "$f"
    if grep -q '/opt/ballio' "$f"; then
      # игра без своего сертификата: на шведском — обычный ws на порту 8091 (видео Flagball снимаются через него)
      sed -i -E '/^Environment=(TLS_CERT|TLS_KEY|TLS_PORT|ACME_ALPN_PORT)=/d' "$f"
      sed -i -E 's#^(Environment=)"?(TLS_CERT|TLS_KEY|TLS_PORT|ACME_ALPN_PORT)=[^ ]*"? ?##' "$f"
    fi
  done
  systemctl daemon-reload
  for u in $(units); do
    systemctl enable -q "$u" 2>/dev/null; systemctl restart "$u" && say "   служба $u — запущена" || say "!! служба $u не запустилась"
  done
  systemctl enable -q --now haveged.service 2>/dev/null || true
}

proverit_vse() {
  hdr "Проверка"
  local c u
  say "   страница супруги (s9kbars): $(curl -s -o /dev/null -m 8 -w '%{http_code}' http://127.0.0.1:8080/mebel/s9kbars/)"
  say "   банк фраз Альбины:          $(curl -s -o /dev/null -m 8 -w '%{http_code}' http://127.0.0.1:8080/albina/bank.json)"
  say "   игра (ballio /health):      $(curl -s -m 8 http://127.0.0.1:8091/health | head -c 80)"
  say "   репетитор (порт 80):        $(curl -s -o /dev/null -m 8 -w '%{http_code}' http://127.0.0.1/)"
  for u in $(units) nginx.service; do say "   $u: $(systemctl is-active "$u")"; done
  say "   расписание ботов на шведском: $(crontab -l 2>/dev/null | sed -n '/^# >>> perenos/,/^# <<< perenos/p' | grep -cvE '^#|^[A-Z_]+=') строк; будильник GitHub: $([ -f /etc/cron.d/gh-timer ] && echo есть || echo НЕТ)"
  say "   в Казахстане ботов в расписании: $(kz "crontab -l 2>/dev/null | grep -E '$BOTS' | grep -vc '^#'" 2>/dev/null)  (должно быть 0)"
  say "   сервер сам выходит в интернет с: $(curl -s -m 10 https://1.1.1.1/cdn-cgi/trace | awk -F= '/^ip=/{print $2}')  (должен быть выход, не вход)"
}

vklyuchit() {
  : >> "$LOG"
  hdr "ПЕРЕНОС $(date '+%d.%m.%Y %H:%M')"
  mark_on && { say "Перенос уже сделан. Повторить: kz-perenos vernut, потом снова kz-perenos vklyuchit."; return 0; }
  trebovaniya || { say "Ничего не менял."; return 1; }
  local tmp; tmp=$(mktemp)
  if curl -fsSL --max-time 30 https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/perenos/perenos/kopiya.sh -o "$tmp" && head -1 "$tmp" | grep -q '^#!/bin/bash'; then install -m 755 "$tmp" /usr/local/sbin/kz-kopiya; fi; rm -f "$tmp"
  [ -x /usr/local/sbin/kz-kopiya ] || { say "!! нет команды kz-kopiya — ничего не менял"; return 1; }
  hdr "1. Казахстан: выключаю ботов в расписании (копия — /root/crontab.bak-perenos-$TS там же)"
  if ! kz_stop_bots; then say "!! Не получилось выключить расписание в Казахстане — возвращаю и останавливаюсь."; kz_restore; return 1; fi
  say "   выключено; страницы мебели в Казахстане работают до конца оплаты"
  kz_wait_idle
  hdr "2. Последняя копия (5–20 минут, окно не закрывать)"
  if ! /usr/local/sbin/kz-kopiya tiho > "$K/perenos-kopiya.log" 2>&1; then
    say "!! Последняя копия не снялась (конец журнала ниже) — возвращаю расписание в Казахстане."; tail -5 "$K/perenos-kopiya.log" | sed 's/^/     /'
    kz_restore; return 1
  fi
  say "   готово: $(cat "$K/poslednyaya-kopiya.txt" 2>/dev/null)"
  /usr/local/sbin/kz-kopiya stop >/dev/null 2>&1
  touch "$K/perenos-vklyuchen"
  say "   ночное копирование убрано — копия больше не перезапишет работающих ботов"
  hdr "3. Часовой пояс как в Казахстане (расписание ботов — в то же время)"
  local tz; tz=$(cat "$FS/etc/timezone" 2>/dev/null)
  [ -z "$tz" ] && tz=$(readlink "$FS/etc/localtime" 2>/dev/null | sed 's#.*/zoneinfo/##')
  if [ -n "$tz" ] && [ "$tz" != "$(timedatectl show -p Timezone --value 2>/dev/null)" ]; then timedatectl set-timezone "$tz" && systemctl restart cron; fi
  say "   часовой пояс: $(timedatectl show -p Timezone --value 2>/dev/null)"
  hdr "4. Ссылки ботов на страницы роликов — на постоянное имя $NAME"
  fix_urls
  hdr "5. Страницы (nginx :8080) и обновление из GitHub"
  if git -C /opt/mebel-src remote get-url origin 2>/dev/null | grep -q '^git@'; then
    git -C /opt/mebel-src remote set-url origin https://github.com/mikhailusenko88-hub/Mikhail.git && say "   /opt/mebel-src: забирает ветку по https (репозиторий открытый)"
  fi
  nginx_on && say "   nginx запущен" || say "!! nginx — см. выше"
  [ -x /usr/local/bin/mebel-sync ] && timeout 120 /usr/local/bin/mebel-sync >/dev/null 2>&1; say "   страницы обновлены из GitHub"
  hdr "6. Службы: игра, репетитор"
  units_on
  hdr "7. Расписание ботов и будильник GitHub на шведском"
  if cron_on; then say "   включено"; else say "!! расписание не записалось — возвращаю Казахстан"; vernut; return 1; fi
  proverit_vse
  hdr "Готово"
  say "   Новые адреса:"
  say "   • страница супруги:   http://$NAME:8080/mebel/s9kbars/"
  say "   • ролики «Почему так?» для ВК: http://$NAME:8080/klipy-…/ (ссылку бот пишет в журнал; та же, что была, только с новым адресом)"
  say "   • репетитор:          http://$NAME/"
  say "   • игра (для видео Flagball): ws://$NAME:8091/ws"
  say "   Пришлите этот экран Claude: он поправит адреса в GitHub (озвучка Альбины, видео Flagball, проверки)."
}

vernut() {
  hdr "ОТКАТ $(date '+%d.%m.%Y %H:%M')"
  cron_off; say "   шведский: расписание ботов и будильник GitHub убраны"
  local u; for u in $(units); do systemctl disable --now -q "$u" 2>/dev/null; done; say "   шведский: игра и репетитор остановлены"
  if kz true 2>/dev/null; then kz_restore | sed 's/^/   Казахстан: /' | tee -a "$LOG"; else say "!! нет связи с Казахстаном — расписание там не вернул"; fi
  rm -f "$K/perenos-vklyuchen"
  say "   Ночное копирование НЕ включаю обратно (включить: rm -f $K/nochnoe-ubrano && kz-kopiya)."
}

status() {
  hdr "Шведский сервер"
  say "   перенос: $(mark_on && echo 'сделан' || echo 'ещё не делали')"
  say "   расписание ботов: $(crontab -l 2>/dev/null | sed -n '/^# >>> perenos/,/^# <<< perenos/p' | grep -cvE '^#|^[A-Z_]+=') строк; будильник GitHub: $([ -f /etc/cron.d/gh-timer ] && echo есть || echo нет)"
  local u; for u in $(units) nginx.service; do say "   $u: $(systemctl is-active "$u" 2>/dev/null)"; done
  say "   часовой пояс: $(timedatectl show -p Timezone --value 2>/dev/null)"
}

vse_rabota() { # всё подряд, с остановкой при проблемах (запускается в фоне из vse)
  echo "Начало: $(date '+%d.%m.%Y %H:%M')"
  hdr "А. Сервер ходит в интернет через выход (vpn-exit srv on)"
  local tmp ok=1
  for f in vpn-exit vpn-swap; do
    tmp=$(mktemp)
    if curl -fsSL --max-time 30 "https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/$f.sh" -o "$tmp" && head -1 "$tmp" | grep -q '^#!/bin/bash'; then
      install -m 700 "$tmp" "/usr/local/bin/$f"
    else say "!! не скачал $f с GitHub"; ok=0; fi
    rm -f "$tmp"
  done
  [ $ok = 1 ] && /usr/local/bin/vpn-exit srv on 2>&1 | tee -a "$LOG"
  if [ ! -f /etc/vpn-exit.srv ]; then say "!! Режим srv не включился — дальше не иду, ничего не перенесено. Пришлите этот экран Claude."; return 1; fi
  hdr "Б. Пробные ролики без выкладки (10–40 минут)"
  KZK_FON=1 /usr/local/sbin/kz-kopiya proverka 2>&1 | tee "$K/vse-proverka.log" | tee -a "$LOG"
  local bad
  bad=$(grep -E 'НЕ СОБРАЛОСЬ|yt_token[^:]*\.json: ' "$K/vse-proverka.log" | grep -v 'OK — вход живой')
  if [ -n "$bad" ]; then
    hdr "СТОП: проверка не прошла — ничего не переношу, боты работают в Казахстане как раньше"
    printf '%s\n' "$bad" | cut -c1-200 | sed 's/^/   /' | tee -a "$LOG"
    say "Пришлите этот экран Claude."; return 1
  fi
  if grep -q 'НЕ КАЧАЕТ' "$K/vse-proverka.log"; then
    BOTS='clips-bot|kz-bot|quotes|albina'
    say "   (!) со шведского YouTube не отдаёт видео для нарезки «Кота Барсика» — нарезку (shorts-cut) оставляю в Казахстане"
    say "       до конца оплаты, остальных ботов переношу. Нарезку Claude починит отдельно."
  fi
  hdr "В. Перенос"
  vklyuchit
}

vse() {
  if pgrep -f '[k]z-perenos vse-rabota' >/dev/null; then echo "Уже идёт. Смотреть: kz-perenos itog"; return 0; fi
  : > "$K/vse.log"
  setsid nohup /usr/local/sbin/kz-perenos vse-rabota > "$K/vse.log" 2>&1 < /dev/null &
  local pid=$!
  echo "Идёт в фоне — окно можно закрыть, работа не прервётся (обычно 30–60 минут)."
  echo "Итог потом:  kz-perenos itog"
  sleep 2; tail -n +1 -f --pid="$pid" "$K/vse.log"
}

dobavit() { # kz-perenos dobavit shorts-cut — перенести бота, которого при основном переносе оставили в Казахстане
  local b=${1:-}
  [[ "$b" =~ ^[a-z0-9_-]+$ ]] || { echo "kz-perenos dobavit <бот>, например: kz-perenos dobavit shorts-cut"; return 1; }
  : >> "$LOG"
  hdr "ПЕРЕНОС «$b» $(date '+%d.%m.%Y %H:%M')"
  mark_on || { say "Основной перенос ещё не сделан — сначала kz-perenos vse. Ничего не менял."; return 1; }
  command -v rsync >/dev/null || { say "!! на шведском нет rsync — ничего не менял"; return 1; }
  kz true 2>/dev/null || { say "!! нет связи с Казахстаном — ничего не менял"; return 1; }
  local cr="$K/crontab-kz-$b-$TS.txt" bak="/root/crontab.bak-perenos-$b-$TS" lines dirs pys d py i n tmpc first
  kz 'crontab -l' > "$cr" 2>/dev/null || { say "!! не прочитал расписание Казахстана — ничего не менял"; return 1; }
  lines=$(grep -vE '^[[:space:]]*(#|$)' "$cr" | grep -vE '^[A-Z_]+=' | grep -F -- "$b" | grep -vE "$BAD")
  [ -n "$lines" ] || { say "   в Казахстане нет включённых строк «$b» — переносить нечего"; return 1; }
  if crontab -l 2>/dev/null | sed -n '/^# >>> perenos/,/^# <<< perenos/p' | grep -v '^#' | grep -qF -- "$b"; then
    say "   «$b» уже включён на шведском. Ничего не менял."; return 0
  fi
  say "   строки расписания:"; printf '%s\n' "$lines" | cut -c1-160 | sed 's/^/     /' | tee -a "$LOG"
  dirs=$( { printf '%s\n' "$lines" | grep -oE '/(root|opt)/[A-Za-z0-9._-]+' | grep -F -- "$b"; echo "/root/$b"; echo "/opt/$b"; } | sort -u)
  pys=$(printf '%s\n' "$lines" | grep -oE '/[^ ;&|]*/bin/python3?' | sort -u)
  undo() { kz "[ -s $bak ] && crontab $bak && echo ok" 2>/dev/null | grep -q ok && say "   Казахстан: расписание возвращено, «$b» работает там как раньше" || say "!! не вернул расписание Казахстана — пришлите этот экран Claude"; }

  hdr "1. Казахстан: выключаю «$b» (копия расписания — $bak там же)"
  kz "crontab -l > $bak 2>/dev/null && crontab -l | sed -E '/^[[:space:]]*#/!{/$b/s/^/#perenos# /}' | crontab - && echo ok-crontab" | grep -q ok-crontab \
    || { say "!! не получилось выключить"; undo; return 1; }
  if kz "crontab -l" | grep -F -- "$b" | grep -vq '^#'; then say "!! строка «$b» в Казахстане осталась включённой"; undo; return 1; fi
  say "   выключено"
  for i in $(seq 1 50); do
    n=$(kz "pgrep -fc '[${b:0:1}]${b:1}' || true" 2>/dev/null)
    [ "${n:-0}" = 0 ] && break
    [ $((i % 4)) = 1 ] && say "   в Казахстане «$b» ещё работает — жду, пока доделает ролик…"
    sleep 30
  done

  hdr "2. Свежая папка «$b» из Казахстана (без библиотек Python)"
  for d in $dirs; do
    kz "[ -d '$d' ]" 2>/dev/null || continue
    mkdir -p "$d"
    if rsync -aHs --numeric-ids --partial -e "ssh ${SO[*]}" --exclude=.venv --exclude=venv --exclude=__pycache__ --exclude=.cache \
         "root@$KZ:$d/" "$d/" </dev/null >> "$LOG" 2>&1; then say "   $d — обновлено ($(du -sh "$d" 2>/dev/null | cut -f1))"
    else say "!! не скопировал $d"; undo; return 1; fi
  done
  fix_urls

  hdr "3. yt-dlp для «$b»"
  for py in $pys $(for d in $dirs; do echo "$d/.venv/bin/python" "$d/venv/bin/python"; done); do
    [ -x "$py" ] && "$py" -c 'import yt_dlp' 2>/dev/null || continue
    "$py" -m pip install -q -U "yt-dlp[default]" >> "$LOG" 2>&1
    say "   $py: yt-dlp $("$py" -m yt_dlp --version 2>/dev/null)"
  done
  say "   общий yt-dlp: $(yt-dlp --version 2>/dev/null) ($(command -v yt-dlp))"

  hdr "4. Включаю «$b» на шведском"
  tmpc=$(mktemp)
  crontab -l 2>/dev/null > "$tmpc.old"
  if grep -q '^# <<< perenos' "$tmpc.old"; then
    while IFS= read -r l; do
      [ "$l" = "# <<< perenos" ] && printf '%s\n' "$lines"
      printf '%s\n' "$l"
    done < "$tmpc.old" > "$tmpc"
  else
    { cat "$tmpc.old"; echo "# >>> perenos $TS — боты с казахстанского сервера"; cron_env; printf '%s\n' "$lines"; echo "# <<< perenos"; } > "$tmpc"
  fi
  first=$(printf '%s\n' "$lines" | head -1)
  if ! crontab "$tmpc" || ! crontab -l | grep -qxF -- "$first"; then
    crontab "$tmpc.old" 2>/dev/null; rm -f "$tmpc" "$tmpc.old"; say "!! расписание шведского не записалось"; undo; return 1
  fi
  rm -f "$tmpc" "$tmpc.old"
  say "   включено: $(printf '%s\n' "$lines" | wc -l) строк"
  say "   в Казахстане включённых строк «$b»: $(kz "crontab -l 2>/dev/null | grep -F -- '$b' | grep -vc '^#'" 2>/dev/null)  (должно быть 0)"
  hdr "Готово: «$b» теперь на шведском. Журнал бота — там же, где был: $(printf '%s\n' "$lines" | grep -oE '>> *[^ ]+' | head -1 | tr -d '> ')"
  say "   Пришлите этот экран Claude."
}

imya() { # kz-perenos imya flagball-arena — ссылки ботов и адреса страниц на публичное имя (сайты на выходе, vpn-exit pub)
  local n=${1:-}; n=${n%.duckdns.org}
  [[ "$n" =~ ^[a-z0-9-]+$ ]] || { echo "kz-perenos imya ИМЯ, например: kz-perenos imya flagball-arena"; return 1; }
  : >> "$LOG"
  hdr "Ссылки ботов → $n.duckdns.org $(date '+%d.%m.%Y %H:%M')"
  NAME="$n.duckdns.org"
  fix_urls
  say "   Новые адреса:"
  say "   • страница супруги:   http://$NAME:8080/mebel/s9kbars/"
  say "   • ролики «Почему так?» для ВК: http://$NAME:8080/klipy-…/ (ссылку бот пишет в журнал)"
  say "   • репетитор:          http://$NAME/"
  say "   • игра (видео Flagball): ws://$NAME:8091/ws"
}

itog() { tail -n 45 "$K/vse.log" 2>/dev/null || echo "Ещё не запускали: kz-perenos vse"; }

main() {
  [ "$(id -u)" = 0 ] || { echo "Нужен root"; return 1; }
  mkdir -p "$K"; touch "$LOG"
  case "${1:-plan}" in
    plan) plan ;;
    vklyuchit) vklyuchit ;;
    vernut) vernut ;;
    status) status ;;
    vse) vse ;;
    vse-rabota) vse_rabota ;;
    itog) itog ;;
    dobavit) dobavit "${2:-}" ;;
    imya) imya "${2:-}" ;;
    *) echo "kz-perenos plan | vse | vklyuchit | vernut | status | itog | dobavit <бот> | imya <имя>"; return 1 ;;
  esac
}

main "$@"
