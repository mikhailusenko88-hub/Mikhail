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

**Сервер тоже через выход** (02.12.2026, перед переносом ботов с казахстанского): `vpn-exit srv on`.
Новые соединения самого сервера (боты, YouTube, GitHub, обновления) идут через выход 103.177.249.102 —
вход только принимает подключения (VPN, SSH, сайты) и нигде не светится.
Зачем: российские сервисы передают зарубежные адреса для блокировки (новости 01.12.2026: блокируют за 1–2 дня);
если бот хоть раз обратится к ним со входа — сгорит вход. IPv6 сервера для своих новых соединений закрыт.
Проверки входа (vpn-swap, vpn-exit status) идут от группы `vhod` — им через вход можно. Убрать: `vpn-exit srv off`.
Обновить и включить (Termius, хост входа):
    curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-exit.sh -o /usr/local/bin/vpn-exit && chmod 700 /usr/local/bin/vpn-exit && curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh -o /usr/local/bin/vpn-swap && chmod 700 /usr/local/bin/vpn-swap && vpn-exit srv on

## obnovit-noch — ночное обновление безопасности с перезагрузкой (02.12.2026)
Ставит обновления Ubuntu в пределах той же версии (не do-release-upgrade), перезагружает сервер и после загрузки
проверяет VPN (контейнер Amnezia, правила vpn-exit, `vpn-exit status`). Перед обновлением ждёт, пока доработают
боты, и делает `vpn-rezerv sdelat`. Если обновление не встало — не перезагружает.
- Назначить на ближайшие 03:30 по Москве: `curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/obnovit-noch.sh | bash -s -- plan`
- Утром: `obnovit-noch itog`; отменить: `obnovit-noch otmena`. Журнал `/root/obnovit-noch.log`, вывод apt — `/root/obnovit-noch-apt.log`.

## vpn-rezerv — переезд VPN на другой сервер без новых ключей у семьи (01.12.2026)
Копия контейнеров Amnezia целиком (ключи сервера, ключи устройств, настройки AmneziaWG, сеть amnezia-dns-net) и имени DuckDNS,
зашифрована кодом (AES-256, код в /root/vpn-rezerv/kod). Устройства подключаются по имени, поэтому на новом сервере
достаточно поднять ту же копию и перевести имя — семья только выключает и включает VPN.
- Сделать копию и скачать на iPhone (ссылка для Safari на 20 мин):
  `curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-rezerv.sh -o /usr/local/bin/vpn-rezerv && chmod 700 /usr/local/bin/vpn-rezerv && vpn-rezerv sdelat`
- На новом сервере (Ubuntu, root): поставить так же, затем `vpn-rezerv priem` (страница загрузки файла с iPhone, 30 мин) и `vpn-rezerv vernut КОД`.
  Старый сервер жив — можно без iPhone: на старом `vpn-rezerv skachat`, на новом `vpn-rezerv vernut КОД <ссылка>`; потом на старом `vpn-rezerv otdat-imya`.
- `vpn-rezerv spisok` — копии и код. После добавления нового устройства в Amnezia копию сделать заново.
- Настройки AmneziaWG не меняет, VPN во время копии не прерывается (`docker commit --pause=false`). Проверено на Docker: контейнеры после возврата совпадают с исходными.

## vpn-swap — запасной вход на втором адресе (30.11.2026)
- `vpn-swap.sh` — переключение VPN на второй адрес 103.177.249.102, если вход 206.168.213.210 заблокируют в России. Ключи на устройствах прежние (имя nimble-ibex.duckdns.org), DuckDNS переключается сам за ≤5 мин.
  Поставить: `ssh root@206.168.213.210 'curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh | bash -s -- install'`
  На сервере: `vpn-swap check` (ничего не меняет) · `vpn-swap on` · `vpn-swap off` · журнал `/var/log/vpn-swap.log`.
- 01.12.2026: вход 206.168.213.210 заблокировали (Дом.ру, Ростелеком, SkyNET, Миран), поставили через Termius + сторонний VPN: `install && vpn-swap on`. Сейчас вход — 103.177.249.102 (открыт из всех российских точек), DuckDNS указывает на него.
- `vpn-swap split` — в переключённом режиме VPN выходит в интернет со СТАРОГО адреса 206 (блокировка выходу не мешает), устройства подключаются к 103 — вход снова не виден сайтам и приложениям. Проверяет себя и откатывает при неудаче; правила ставятся заново после перезагрузки и таймером. Убрать: `vpn-swap unsplit`.
  Поставить (Termius к 103.177.249.102): `curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh | bash -s -- install && vpn-swap split`
- 01.12.2026 вечером: 103 закрыт у T2 на мобильном (9 дней был выходом — видели приложения), дома открыт. План: HostUp → Change IP у eth0 (206, €2) → `vpn-swap newentry`.
- `vpn-swap newentry` — после Change IP основной карты: берёт её новый адрес и шлюз (аренда DHCP / маршрут / .1 сети), переписывает ENTRY_IP/ENTRY_GW в /etc/vpn-exit.conf и /etc/vpn-swap.conf, возвращает обычный режим (вход — новый адрес, выход — 103), DuckDNS. Нет нового адреса — просит DHCP, потом советует Restart в панели. С нового адреса не вышел в интернет — возвращает вход на 103.
  Запуск (Termius к 103, из дома): `curl -fsSL https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/dns/vpn-swap.sh -o /usr/local/bin/vpn-swap && chmod 700 /usr/local/bin/vpn-swap && vpn-swap newentry`
- Урок: бывший выход входом не делать — мобильные операторы его закрывают быстрее домашних.
- `swap.txt` — флажок без SSH: первое слово `on`/`off`. Сервер читает раз в 5 минут, действует только при изменении.
- `watch/vpn_watch.py` — автопроверка блокировки (Globalping) — 30.11.2026 по решению Михаила из расписания убрана (vpn-watch.yml удалён из main): переключаем только вручную.
