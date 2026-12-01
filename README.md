# perenos — перенос с казахстанского сервера на шведский

Казахстанский сервер (Hoster.kz, Астана, 89.126.192.214) оплачен до 05.12.2026.
Всё, что на нём работает, переезжает на шведский (HostUp, Стокгольм, 206.168.213.210 = nimble-ibex.duckdns.org;
VPS XS: 2 ядра, 4 ГБ памяти, 50 ГБ диска — больше казахстанского).

## Что на казахстанском (по веткам репозитория, 25.11.2026)
| Что | Где | Как запускается |
|---|---|---|
| «Білесің бе?» — гонки шариков, казахский канал | `/root/kz-bot`, команда `srv` | crontab |
| «Почему так?» — познавательные ролики, голос Альбина | `/root/clips-bot`, `/root/albina.sh`, `/opt/multik-tts` | crontab |
| «Живые строки» — цитаты | `/root/quotes-bot`, команда `quotes` | crontab, каждые 10 мин |
| Нарезка Shorts «Кот Барсик» | `/usr/local/bin/shorts-cut`, `/var/www/shorts` | crontab, 07:00 |
| Будильник GitHub для Flagball Arena и узбекского канала | `/etc/cron.d/gh-timer`, `/usr/local/bin/gh-kick`, `/root/.gh_timer_token` | /etc/cron.d |
| 3D-страницы мебели клиентам, страница роликов | `/var/www/mebel`, порт 8080 | веб-сервер |
| Игра «Шарики.io» онлайн | `/opt/ballio`, порт 8091 | служба ballio |
| Старый VPN (Amnezia) | `/opt/amnezia` | не переносится — VPN уже в Швеции |

Точный список даёт опись при первой копии (`/root/kz-kopiya/opis/`).

## Шаг 1. Полная копия, ничего не включая — `perenos/kopiya.sh`
Терминал Мака:
```
ssh -t root@206.168.213.210 'curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/perenos/perenos/kopiya.sh | bash'
```
Спросит пароль шведского сервера, потом (только в первый раз) — казахстанского. Дальше работает в фоне.
- боты, токены, данные — на те же места, что в Казахстане; /etc, crontab, ключи — в `/root/kz-kopiya/fs/`;
- нужные программы ставятся, но службы не запускаются; в расписание на шведском ничего не ставится;
- каждую ночь в 01:20 копия обновляется сама (`kz-kopiya stop` — убрать);
- защита: если казахстанский сервер переустановят или почистят — копия не перезаписывается.

Потом: `kz-kopiya otchet` — что скопировано; `kz-kopiya proverka` — каждый бот собирает пробный ролик без выкладки,
проверяются входы в YouTube и скачивание с YouTube со шведского адреса.

## Шаг 2. День переноса — `perenos/perenos.sh` (команда `kz-perenos`), готов 02.12.2026

Порядок (всё — Termius на iPhone, хост входа шведского сервера, сейчас 82.197.73.170):
1. Сервер сам ходит в интернет через выход (иначе боты засветят вход VPN — российские сервисы передают адреса):
   `curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-exit.sh -o /usr/local/bin/vpn-exit && chmod 700 /usr/local/bin/vpn-exit && curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh -o /usr/local/bin/vpn-swap && chmod 700 /usr/local/bin/vpn-swap && vpn-exit srv on`
2. Пробные ролики без выкладки (уже через выход): `kz-kopiya proverka`
3. Посмотреть план, ничего не меняя:
   `curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/perenos/perenos/perenos.sh -o /usr/local/sbin/kz-perenos && chmod 755 /usr/local/sbin/kz-perenos && kz-perenos plan`
4. Перенос: `kz-perenos vklyuchit`. Откат: `kz-perenos vernut`. Что включено: `kz-perenos status`.
Или всё сразу одной командой, в фоне (01.12 Михаил попросил «одной ссылкой»): `kz-perenos vse` — режим srv,
пробные ролики (не собрал ролик или мёртв вход YouTube — СТОП, ничего не переносит; YouTube не отдаёт видео для
нарезки — shorts-cut остаётся в Казахстане), потом перенос. Итог: `kz-perenos itog`.

Что делает `vklyuchit`:
- Казахстан: строки ботов в crontab комментирует (`#perenos# …`, копия `/root/crontab.bak-perenos-<время>`),
  `/etc/cron.d/gh-timer` убирает в `/root/gh-timer.cron.bak-perenos-<время>`; ждёт, пока доработает начатый бот.
  mebel-sync и страницы там остаются до конца оплаты (05.12).
- последняя копия (`kz-kopiya tiho`), потом ночное копирование выключается навсегда (флаг `perenos-vklyuchen`:
  kz-kopiya после переноса копию не обновляет и пробы не запускает — иначе перезапишет работающих ботов);
- часовой пояс — как в Казахстане (расписание в те же часы);
- `web_base_url` в `/root/*/config.json` → `http://nimble-ibex.duckdns.org:8080` (страницы роликов klipy-…);
- nginx :8080 — настройки из копии (если не проходят `nginx -t` — простой сайт: `/mebel/`, `/shorts/`, `/var/www/html`);
- службы из копии, которые запускают `/opt/ballio` (игра, без своего сертификата — ws на 8091) и `/opt/repetitor`;
  multik-tts не включается;
- crontab на шведском: блок `# >>> perenos … # <<< perenos` (боты, quotes, shorts-cut, mebel-sync/cleanup) и
  `/etc/cron.d/gh-timer`;
- проверка и новые адреса.

После переноса — поправить адреса в GitHub (Claude):
- `pochemu-albina/.github/workflows/voice-farm.yml` — банк фраз Альбины: `http://nimble-ibex.duckdns.org:8080/albina/bank.json`;
- `games/.github/workflows/arena-shorts.yml` (`SERVER`), `games/build.sh` (`FB_WSS`), `flagball/ci_run.py` (`ARENA_SERVER`) —
  `ws://nimble-ibex.duckdns.org:8091/ws` (видео Flagball Arena снимают живую арену);
- проверки: `games-check`, `shorts` и `shorts-check` (страница s9kbars), `mebel/ballio-check`, `domain-check` (server-ping),
  `srv-check` (`urls.txt`, `regions_ru.py`).
- Уже сделано 01.12: `pochemu-albina/voice-farm.yml` и `svoy-golos/svoy-bank.yml` берут банк фраз сначала с nimble-ibex,
  потом с казахстанского.
- `studio/server_sborniki.sh` (сборники «Кота Барсика» для Rutube) и `barsik-login.sh` — запускались на казахстанском;
  после переноса — на шведском (навыки multik-studiya, server-komandy).
- **Telegram-бот магазина** ходит в Telegram через туннель на казахстанский сервер (`server/bot/tg-tunnel.sh`, ключ
  `tg-tunnel@nashdekor` в `/root/.ssh/authorized_keys` Казахстана — копия в `/root/kz-kopiya/fs/root/.ssh/`).
  После 05.12 туннель оборвётся. Перевод на шведский — только с согласия Михаила: строку ключа дописать в
  `/root/.ssh/authorized_keys` шведского, на сервере магазина
  `curl -fsSL …/server/bot/tg-tunnel.sh | TG_TUNNEL_HOST=nimble-ibex.duckdns.org bash -s -- on`.
- Сборка Flagball Arena на CrazyGames (на проверке) ходит на арену казахстанского сервера — после 05.12 онлайн в ней
  отвалится; Михаил 01.12: «в шарики никто не играет» — сборки пока не трогаем.

Страницы мебели клиентам — на сервер магазина (`nashdekor.ru/3d/<код>/`, только коды из реестра ветки `mebel`), отдельно.
