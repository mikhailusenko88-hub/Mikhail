#!/bin/bash
# vpn-dozor — раз в день просит GitHub проверить из России, открыт ли вход VPN (Globalping, ветка srv-check,
# проверка regions-ru с dozor=1). Вход закрыт — проверка станет КРАСНОЙ, и GitHub пришлёт Михаилу письмо.
# Сервер сам ничего не переключает (автопереключение Михаил не хочет).
#
#   Поставить (Termius, хост входа):  curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-dozor.sh | bash -s -- install
#   Запустить проверку сейчас:        vpn-dozor run
#   Журнал:                           vpn-dozor status
#   Убрать:                           vpn-dozor remove
#
# Ключ GitHub — тот же, что у будильника роликов (/root/.gh_timer_token, права Actions: Read and write).
set -u
SELF_URL=https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-dozor.sh
TOK=/root/.gh_timer_token
BIN=/usr/local/bin/vpn-dozor
CRON=/etc/cron.d/vpn-dozor
LOG=/var/log/vpn-dozor.log
API=https://api.github.com/repos/mikhailusenko88-hub/Mikhail/actions/workflows/regions-ru.yml/dispatches

run() {
  [ -s "$TOK" ] || { echo "!! нет ключа GitHub $TOK"; return 1; }
  local code tmp; tmp=$(mktemp)
  code=$(curl -s -o "$tmp" -w '%{http_code}' --max-time 30 -X POST \
    -H "Authorization: Bearer $(cat "$TOK")" -H "Accept: application/vnd.github+json" \
    "$API" -d '{"ref":"srv-check","inputs":{"dozor":"1"}}')
  echo "$(date '+%F %T') $code $(head -c 200 "$tmp" | tr '\n' ' ')" >> "$LOG"
  rm -f "$tmp"
  tail -n 200 "$LOG" > "$LOG.tmp" 2>/dev/null && mv -f "$LOG.tmp" "$LOG"
  if [ "$code" = 204 ]; then echo "проверка из России запущена (итог — через 3–4 минуты в GitHub, ветка srv-check, status/regions.txt)"; return 0; fi
  echo "!! GitHub ответил $code (журнал: vpn-dozor status)"; return 1
}

ustanovit() {
  [ "$(id -u)" = 0 ] || { echo "!! нужен root"; exit 1; }
  local tmp; tmp=$(mktemp)
  if curl -fsSL --max-time 30 "$SELF_URL" -o "$tmp" && head -1 "$tmp" | grep -q '^#!/bin/bash'; then install -m 755 "$tmp" "$BIN"; fi
  rm -f "$tmp"
  [ -x "$BIN" ] || { echo "!! не скачал vpn-dozor с GitHub"; exit 1; }
  cat > "$CRON" <<EOF
# Дозор входа VPN: раз в день проверка из России через GitHub (vpn-dozor). Убрать: vpn-dozor remove
SHELL=/bin/bash
17 6 * * * root $BIN run >/dev/null 2>&1
EOF
  chmod 644 "$CRON"
  touch "$LOG"
  echo "== Дозор поставлен: каждый день в 06:17 (время сервера). Закрыт вход — придёт письмо от GitHub (красная проверка regions-ru)."
  "$BIN" run
}

case "${1:-}" in
  install) ustanovit ;;
  run) run ;;
  status) tail -n 10 "$LOG" 2>/dev/null || echo "ещё не запускали"; [ -f "$CRON" ] && echo "расписание: $(grep -v '^#' "$CRON" | grep run)" ;;
  remove) rm -f "$CRON" "$BIN"; echo "дозор убран" ;;
  *) echo "vpn-dozor install | run | status | remove"; exit 1 ;;
esac
