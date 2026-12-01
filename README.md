# DuckDNS для своего сервера

Сервер сам сообщает DuckDNS свой адрес каждые 5 минут (systemd-таймер). После смены IP в панели хостера
постоянное имя через несколько минут начинает указывать на новый адрес — ключи на устройствах, выданные по имени, менять не нужно.

Поставить (на сервере, root):
    curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/duckdns-setup.sh | bash -s -- ИМЯ ТОКЕН

Проверить: `duckdns-update`, журнал: `tail /var/log/duckdns.log`.
Убрать: `curl -fsSL .../duckdns-setup.sh | bash -s -- remove`.

Имя и токен в репозиторий не кладутся — только в команду на сервере (/etc/duckdns.conf, права 600).

# Отдельный выход VPN (vpn-exit.sh)

Устройства подключаются к основному адресу сервера, а VPN выходит в интернет со второго адреса (второй сетевой интерфейс у хостера).
Приложения и сайты видят только второй адрес. Сам сервер (SSH, DuckDNS) ходит через основной. На второй адрес снаружи ничего не открыто.

Поставить (root):
    curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-exit.sh | bash -s -- ВТОРОЙ_IP
После установки скрипт сам проверяет выход и при неудаче всё откатывает. Дальше: `vpn-exit status`, `vpn-exit remove`.

## vpn-swap — запасной вход на втором адресе (30.11.2026)
- `vpn-swap.sh` — переключение VPN на второй адрес 103.177.249.102, если вход 206.168.213.210 заблокируют в России. Ключи на устройствах прежние (имя nimble-ibex.duckdns.org), DuckDNS переключается сам за ≤5 мин.
  Поставить: `ssh root@206.168.213.210 'curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh | bash -s -- install'`
  На сервере: `vpn-swap check` (ничего не меняет) · `vpn-swap on` · `vpn-swap off` · журнал `/var/log/vpn-swap.log`.
- 01.12.2026: вход 206.168.213.210 заблокировали (Дом.ру, Ростелеком, SkyNET, Миран), поставили через Termius + сторонний VPN: `install && vpn-swap on`. Сейчас вход — 103.177.249.102 (открыт из всех российских точек), DuckDNS указывает на него.
- `vpn-swap split` — в переключённом режиме VPN выходит в интернет со СТАРОГО адреса 206 (блокировка выходу не мешает), устройства подключаются к 103 — вход снова не виден сайтам и приложениям. Проверяет себя и откатывает при неудаче; правила ставятся заново после перезагрузки и таймером. Убрать: `vpn-swap unsplit`.
  Поставить (Termius к 103.177.249.102): `curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh | bash -s -- install && vpn-swap split`
- Если позже сменить адрес eth0 (HostUp → Change IP), в /etc/vpn-exit.conf останутся старые ENTRY_IP/ENTRY_GW — перед `vpn-swap off`/`split` обновить настройки.
- `swap.txt` — флажок без SSH: первое слово `on`/`off`. Сервер читает раз в 5 минут, действует только при изменении.
- `watch/vpn_watch.py` — автопроверка блокировки (Globalping) — 30.11.2026 по решению Михаила из расписания убрана (vpn-watch.yml удалён из main): переключаем только вручную.
