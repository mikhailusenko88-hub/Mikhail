// Ежедневный обход Авито за 2 подтверждения (запуск + чтение): кабинет, места по основным запросам,
// широкие запросы «как ищут люди» (по кругу, 8 в день), продавцы-соседи и профили новых соседей. Навык avito-poisk-rost.
// Идёт 3,5–4 минуты; вызов сразу возвращает «запущено». Журнал — sessionStorage.nd_log15, обзор — sessionStorage.nd_day15.
// Первый полный запуск 14.11.2026: 19 запросов и 4 профиля за 2 мин 53 с, без блокировки, 3 подтверждения (открыть вкладку, запуск, чтение).
// 15.11: вторая страница для основных запросов проверена. Браузер оказался разлогинен: /profile во фрейме ушёл на /#login, кабинет не прочитался,
// а места были сняты без входа (со вчерашними, снятыми со входом, напрямую не сравнивать). Теперь скрипт сам пишет «ВХОД: да/нет»,
// просмотры (всего и за сегодня) берёт ещё и со страниц объявлений — они видны без входа, — и не ходит в профили продавцов из других городов.
// Разовые добавки: EXTRA — запросы, которые надо снять как основные (со второй страницей); WIDE_ON / PROF_ON — выключить широкие запросы и профили.
// 15.11, перемер со входом через 15 минут после замера без входа: по редким запросам места те же (±5), а по частым со входом мы видим себя
// намного выше — «плинтус напольный» №2 со входом и №20 без входа, «плинтус дюрополимер» №7 и №16. Поэтому ANON: те же запросы ещё раз во фрейме
// без куки (credentialless) — «как посторонний». 16.11 проверено: фрейм читается, Авито показывает гостевую выдачу (в десятке 7–8 платных);
// 3-15 по «реечные панели для стен» — №4 со входом и №32 как посторонний, плинтус по «плинтус напольный» — №5 и нет на первой странице.
// Один запрос из трёх пришёл пустым (0 карточек) — теперь одна повторная попытка и честная пометка «не загрузилось».
// Полный обход 16.11: 21 запрос, 3 замера «как посторонний», 4 вторые страницы, 4 профиля — 3 мин 40 с, без блокировки.
// Страницы своих объявлений со входом открываются в виде для владельца, счётчиков просмотров там нет — pages() зовём, только когда входа нет.
// Запрос страницы объявления без входа сам может засчитаться как просмотр (до +1 на объявление) — помнить об этом при сравнении суток.
// 17.11: обход и правка описаний одним вызовом — этот файл и s16-opisanie-zamena.js подряд (s16 ждёт «ВСЁ» в nd_log15). Обход 3 мин 44 с.
// 18.11: браузер снова оказался разлогинен (как 15.11) — обход прошёл без входа за 3 мин 31 с; вкладка и tabs_context при этом выглядят как обычно.
// 18.11, перемер со входом через 20 минут: фрейм без куки получил блок на первом же запросе (около 50 страниц поиска за 25 минут). При втором проходе в тот же день — ANON = [].
// Страницы объявлений, запрошенные без входа, засчитались как просмотры: +1 у каждого объявления (видно в кабинете через 20 минут).
// 20.11: обход и строка в конец описания одним вызовом — этот файл и s17-opisanie-stroka.js подряд (s17 ждёт «ВСЁ» в nd_log15). Обход 3 мин 0 с, правка с проверкой 18 с.
// На дни опыта со строкой в 3-9 (до 23.11) — три запроса в EXTRA и NEED; после вывода убрать.
// 23.11: опыт со строкой в 3-9 закончен (не сработала) — EXTRA и NEED пустые. NEED_LOGIN по умолчанию true. Обход 3 мин 10 с, без сбоев.
// 22.11: вход, сделанный 21.11, не удержался и суток. Полный обход теперь запускать с NEED_LOGIN = true: без входа скрипт сразу останавливается,
// а без входа идти (NEED_LOGIN = false) только по слову Михаила. В тот же день обход оборвался ошибкой на пятом широком запросе
// (contentDocument фрейма поиска — null); теперь это «страница не прочиталась», запись в журнал и остановка, список продавцов всё равно пишется.
// 21.11: браузер разлогинен в третий раз (15.11, 18.11, 21.11 — каждые три дня); обход без входа с тремя запросами опыта — 3 мин 36 с, без блокировки.
// 24.11: входа опять нет — первый запуск с NEED_LOGIN = true остановился за 7 секунд и поиска не тронул. На «го» Михаила без уточнения
// (вошёл он или идти без входа) второй запуск делать с NEED_LOGIN = false: вошёл — будет полный обход с кабинетом, нет — обход без входа.
// В файле по умолчанию остаётся true. Обход со входом 3 мин 0 с. Описание объявления после обхода читать отдельным вызовом:
// фрейм /items/edit/<номер>, textarea[name=description] приходит за 4 с (первая попытка сразу после обхода за 27 с текста не дала — повторить один раз).
(() => {
const IDS = { '8402676722': '3-7', '8530976650': '3-15', '8546190071': '3-9', '8523521242': 'A910', '8495178294': 'A703', '8068817087': 'старое' };
// основные запросы — каждый день, набор не менять без причины (иначе не с чем сравнивать)
const CORE = ['реечные панели под дерево', 'плинтус напольный под покраску', 'стеновые панели полистирол', 'реечные панели под покраску',
  'декоративные рейки на стену', 'панели дюрополимер', 'стеновые панели', 'плинтус дюрополимер', 'реечные панели', 'реечные панели для стен', 'плинтус напольный',
  'стеновые панели под покраску', 'белые реечные панели',   // эти два добавлены 16.11: по ним стоит A910
  'плинтус 80 мм', 'плинтус под покраску'];   // перенесены из широких 24.11: A703 встал по ним на первую страницу (№2 и №5 со входом)
// широкие запросы: как это называют люди (Вордстат по СПб из claude/artdec-semantika-nazvaniya.md); три группы по кругу
const WIDE = [
  ['декоративные рейки', 'рейки на стену', 'стеновые панели под дерево', 'панели для стен', 'плинтус напольный белый', 'панели на стену', 'стеновые панели под покраску', 'декоративные рейки мдф'],   // «ламели на стену» убрали 14.11: в выдаче одни жалюзи
  ['рейки для стен', 'стеновые панели для внутренней отделки', 'реечные панели мдф', '3d панели для стен', 'плинтус широкий'],   // 24.11: «плинтус под покраску» и «плинтус 80 мм» ушли в основные, дубль «белые реечные панели» убран
  ['акустические панели', 'стеновые панели мдф', 'декоративные панели для стен', 'молдинги на стену', 'молдинги для стен', 'потолочный плинтус', 'плинтус с кабель-каналом', 'скрытый плинтус'],
];
const DAY = Math.floor((Date.now() - Date.parse('2026-11-14T00:00:00+03:00')) / 86400000);
const GROUP = ((DAY % 3) + 3) % 3;          // 14.11 — группа 0, 15.11 — группа 1, 16.11 — группа 2, дальше по кругу; можно задать числом
const NPROF = 4;                             // сколько профилей новых соседей открыть за день
const EXTRA = [];   // разовые запросы «как основные» (со второй страницей), например после смены заголовка. 20–23.11 здесь стояли три запроса опыта со строкой «Также ищут» в 3-9: 'стеновые панели под дерево', 'реечная панель орех', 'рейки на стену под дерево'
const WIDE_ON = true, PROF_ON = true;        // false — короткий перемер: только кабинет и основные запросы
const NEED_LOGIN = true;                     // true — перемер после входа Михаила: если входа всё-таки нет, сразу остановиться (не запрашивать страницы объявлений и поиск второй раз за день)
const ANON = [];   // запросы «как посторонний» (фрейм без куки). 18–19.11 Авито блокирует такой фрейм на первом же запросе — замер выключен; пробовать не чаще раза в неделю одним запросом: ['реечные панели для стен']. Вид покупателя — снимки с телефона Михаила (его личный аккаунт).
const WATCH = { 'реечные панели под дерево': ['3-7', '3-15'], 'реечные панели для стен': ['3-15'], 'плинтус напольный': ['A703'] };   // если этих объявлений нет на первой странице — смотреть вторую, даже когда там нашлось другое наше (18.11: по «реечные панели под дерево» со входом нашлось только старое, рейки пропали)
const NEED = {};   // 28.11: опыт с заголовком 3-9 закрыт (вывод 57: №8 → №21 → №59). 24–28.11 стояло { 'реечные панели под дерево': ['3-9'] }: 3-9 вернули заголовок «Реечные панели под дерево орех тёмный, рейки 3 м» — смотреть, встал ли; потом вернуть {}. Формат: { запрос: [артикулы] } — смотреть вторую страницу, если именно этого объявления нет на первой (20–23.11: { 'реечные панели под дерево': ['3-9'] })
const SEEN = ['/brands/i189669386', '/brands/9b74c0149fa35c68ab3583d2482cccd3', '/brands/e6722563236e2eed0c7215d87dd4b379', '/brands/plintusy', '/brands/i35021401',
  '/brands/i303422686', '/brands/544ffd9a46ae4cb7b0de074a6ec6d7e3', '/brands/arhidea', '/brands/90967ed0df52f22382beaf3e0f587006',
  '/brands/i188920544', '/brands/i122608885', '/brands/i72526920', '/brands/akupanel.ru', '/brands/i200336086', '/brands/6fce8c6bbc94076bfb4ce1c8c3d3fd4e',
  '/brands/i223454591', '/brands/i350145740', '/brands/4e13e6a698f4de9a0380a6a3c5aa2ed6', '/brands/i365350883',
  '/brands/22b0cbf19d8679a2fca050974ba7bbe4', '/brands/2dfafb93c25eb5d799945de7a940e663', '/brands/i260900186', '/brands/comiron',
  '/brands/i276441096', '/user/dda57445c56e3f3a81a211bfa4cb87a1/profile', '/brands/i359673217', '/brands/991aadba8a7adbe4f33914f5eee8d244',
  '/brands/i164736912', '/brands/6777436e74e10ed0cf68f0b29f67b76a', '/brands/i152621269', '/brands/i344978249', '/brands/7e715c9bb89036de8d9a193048a3c47f',
  '/brands/i370368749', '/brands/745d46bc6d018b36e775d6e43089bd36', '/brands/bystroy', '/brands/6f07cfd3ccbd001817da37504de55c6c',
  '/brands/2e8fa42bebbc44dc7fb86fd62d9ac7da', '/brands/i313308586', '/user/02a5d2213e0f67020d21d4e87ce46697/profile', '/brands/i38132793',
  '/brands/plintuscentr', '/brands/3faff01365fe0536904d505f0d24fdf4', '/brands/93c422a55bda3a0c33a754a440c5ac18', '/brands/b4c6455cca518c1c89b2f392de403cc1', '/brands/i17527889', '/brands/i98524509',
  '/brands/i10599695', '/brands/i320675794', '/brands/i166483797', '/brands/550b3ad63d44386534cd847b41996fa8', '/brands/i216102592', '/brands/i111517543', '/brands/i87527812',
  '/brands/i197637890', '/brands/535e4116f9bd6812a36422b89417fa08', '/user/d7d2830fa71347023da1fb82a58b0a7a/profile', '/user/583d23153ff5188a12e57f7c28b1da0b/profile',
  '/brands/20807ecb7bde7f5097a76d2b4b260d63', '/user/8f9d4c914145b8d12e0351a1a7a3f7fa/profile', '/user/3c84a6dd1e76cc602c1706d5e46a0241/profile', '/brands/style-electro.ru', '/brands/i96490945',
  '/brands/366dced5f028e825250852a53a3de939', '/brands/i50072180', '/brands/5ba5d9598188f414e2096ba70b5f1e54', '/brands/i329223238', '/brands/i214249284', '/brands/saidingmarket', '/brands/i145792608',
  '/brands/i403981', '/brands/92872cbf83931330975734c41a78faf8', '/brands/19e1af4e06c1429dc4e30083979d27bb', '/user/2972fcfca3b4e5b3d6c87f4bfe1311a8/profile', '/brands/i129063745',
  '/brands/i6724428', '/brands/ab82f5197d10e458d7c05b5c0503dc9c', '/brands/i178990799', '/brands/fly_acoustic',
  '/brands/stenarium', '/brands/90496a5983d00329f356dd18f19863d2', '/brands/i1249563', '/brands/48bdf66c458d83ce604f5d17217856d4', '/brands/b0e944b500bea5f5cd0c211312d2a3a7',
  '/user/947fcb8ed96c87bfe28d0579e6b9b264/profile', '/brands/i1578814', '/user/4cd26ba1d396fee48c69330d871429b7/profile', '/brands/i306762345', '/brands/5a9d084bcc79752e7161db6f561edbeb', '/brands/baijaxiang',
  '/brands/i357900298', '/brands/a1269f02af8220b08c3076301a84905a', '/brands/i10814940', '/brands/d06561afe49f81da62e1aa6fb3235d0b',
  '/brands/509ae13a262bd63340bbc330fcb56c14', '/brands/77ec17d049ace31462f699382a9d1429', '/brands/stroyberrizpro',
  '/brands/7925887d115b957b83d83dc0c55ec336', '/brands/moldingi_russia', '/user/ef9af237801cd61b0f87253b80cd09a9/profile', '/brands/2179aa489f4fca591c9b1e968beac1bc', '/brands/i94569449',
  '/brands/i77478632', '/brands/d5d9ca55fe5a4e8b1e53e28c266db6e6', '/brands/i214750738', '/brands/i205531872',
  '/brands/asnad', '/brands/i130634667', '/user/6122b62f9f4f10e1b47c15b4a1d6ea38/profile', '/user/05afdcc347efce265ec4596e1bdbfdec/profile',
  '/brands/dbe9b80305a497dd5196686dfba29149', '/brands/i167840415', '/brands/evodoor-official', '/brands/d6b19eef7f436cc53d63a35b826f21d9',
  '/brands/1fa6ebeb35474b98972ad11b0fab110e', '/brands/i864199', '/brands/mk_les', '/user/ebcd0b23ecfe03417a498577f7515ff6/profile',
  '/brands/3e255115d19bf8b417bfe8f303cd02f7', '/brands/007c39f90beb03c3aad3bbfa7aac59cc', '/brands/f9e9debeed062164722779ef9dfe7fb5', '/brands/i175935868',
  '/brands/bf8775c6d814964d5cc5867ea40d90d1', '/user/d88499a4afc9962d98e2bf53e8998e25/profile', '/brands/i99132415', '/brands/765c456b197e40d087cb955cabf4bd8a',
  '/brands/27d4fa257a215064fed80d8e209fd4ef', '/brands/i214351793', '/brands/48e5d07ad17b3065581dba53aed5ea5d', '/user/1a254c210aecf9669bbb8baecde8e09d/profile',
  '/brands/i18781804', '/brands/stella-pro', '/brands/0941e0eeb97c468548483ce3ea3bea49', '/brands/1c7597d71eba915d189996ddfba86081', '/brands/remeslo', '/brands/latitudo-m',
  '/brands/i172581266', '/brands/i370530104', '/brands/i30956444', '/brands/i6798445', '/brands/aa196b4e5a3d8e48c8c9e75464797ba7',
  '/brands/ec13f2fa3f90eb3ca3a7acfe55671ae5', '/brands/i187626345', '/user/753d08d465b7d5b685394e8dd6d4469b/profile', '/user/dbd207a9101fdbad27db9b373fe6fa68/profile', '/user/d5e838f17a8eb44332c8725c3ab8f201/profile', '/user/49bf6d40fb40a3888a39fb49168229b0/profile',
  '/brands/2fa18108af0c58403435755208ac5206', '/brands/i71278589', '/user/1da7692ad8ae2f6513a934bd7553074f/profile', '/brands/29c6954df712d6ee2c5b5c81aa128c60'];   // 18.12: Давид (частный, плинтус Orac), ПК «Рейки-Клуб» (реечные перегородки, 322 объявления), Елена (частная), «Бамбуковые панели». 17.12: частные Ольга (ПВХ), Игорь (плинтус МДФ), дарья (реечные панели), Тимур (плинтус Winart); не открывали — СтройДом (ДПК), «ТОП ХАУС» (кровля). MORUS 17.12 вернулся: «Активные 26», 57 мест. 16.12: «Все для пола» (Москва, плинтус дюрополимер 250–350 ₽), M-IDILLIA (мебель), DIA-timber (термодерево), «амк строй» (крепёж); не открывали — «Мир ДЕКОРА» (фасадные молдинги). DKSPROFILE 16.12 — больше всех мест, почти без оплаты. 14.12: «Напольные покрытия/Тёплые полы» (акустические панели войлок+МДФ, кварцвинил), Stella (реечные МДФ, Екатеринбург), Татьяна (пластиковый плинтус), Иван (Rico); не открывали — REMESLO (фасадные ламели), ЛАТИТУДО (ДПК). MORUS 14.12: «Активные 0» — снял все объявления. 11.12: SKILLPANEL (бамбук), KraskiDoski (пиломатериал), «Модульные объекты», Ксения (частная). 10.12: АЛЮМПРОФИ (алюминиевые скрытые плинтусы с подсветкой), Игорь (бамбук), ООО «Виктис» (потолки), Виолетта (частная). 9.12: Жанна и Лариса (Москва, 3D-панели из дюрополимера 800–970 ₽ + «визуализация» 100 ₽), Строй Мир Москва (потолки), Красовик (пиломатериал). 8.12: Сергей Сокол (частный, рейки 1 000 ₽), Стройбаза «Ржевка» и МК ЛЕС (пиломатериалы), Ольга (частная, панели 7 000 ₽). 7.12: ООО ВИНТЕР (гипсовинил 320 ₽), Grace-ElectroRU (электроплинтус Hager), EVO DOOR (шпон, Москва), «Алюминиевый плинтус»; не открывали — СтройДом (ДПК), OSKprofil. 6.12: ASNAD (бамбук), «Амиран» (мягкие панели), Екатерина (плинтус DG-nova 80 мм 260 ₽), Алексей (пиломатериалы). 5.12: СК-Евродом (СИП), ДОСКИ98, Строй-Вест (пиломатериалы), LiEnergy-Tech (вентиляция). 4.12: ГК ЛЕГИОН (панели на заказ 2 500 ₽), РМ ДЕКОР (металлические молдинги 590–2 990 ₽), Ангелина (частная), Кронвальд (пиломатериалы), GardenParkett (ДПК). 3.12: АКУПАНЕЛЬ (МДФ со шпоном 8–11 тыс. ₽), «Стеновые панели» (Одинцово, на заказ), СТРОЙБЕРРИЗ (Москва, 3D под покраску 1 700 ₽). 2.12: Альбико Северо-Запад (панели под мрамор 10 000 ₽, рейки 450–900 ₽), ПлинМак (реечные панели дюрополимер 2 800×120 — 900 ₽), Фортрент (спецтехника), Игорь (бамбук). 1.12: Анна и Али (частные лица, плинтус), «не компания» (ПВХ/МДФ 120 ₽), Алексей (дуб, плинтус 570 ₽); не открывали — Rich Home и Байджакс (панели под мрамор). 30.11: Стенариум (бамбук, Москва), Kamenhouse (3D-панели Pharaon, Мытищи), Никита (частное лицо, плинтус полистирол), Tania Rulle (частное лицо); не открывали — «гарант» (бамбук, гибкий мрамор). 28.11: «Электротехнический плинтус» (Hager), Александр (De-Baget 650 ₽), Юлия (пластиковый плинтус), Алексей (акустика); OSKprofil (скрытый плинтус) не открывали — откроется следующим. 27.11: «Потолки/перегородки/зеркала» (рейки с подсветкой 1 100 ₽), Оксана Молодых (Москва, панели), СЕРЕГА (плинтус из массива), Ирина (частное лицо, плинтус дюрополимер 400 ₽); не открывали — Vterrasa (ДПК). 25.11: Сергей Назаров (дюрополимер, Москва), «Строительный базар», тома, ТД Материк; не открывали — Алексей Пилипчук (монтаж), Сайдинг-Маркет, «Лестницы Романова». 24.11: ТАЙХУ (ПВХ, Москва), Елена и Лера Воробьева (частные лица), Style Electro; не открывали — Павел (фасадные панели). Профили уже разобраны (13–14.11: MORUS, «Высота», «Обои панели плинтусы», СТРОЙ-МИКС; 15.11: DKSPROFILE, Panelio, «Интересный выбор», COMIRON; 16.11: Sebastian & Belvidere, «Любовь», МаксиСтрой-Комплект, СЭНДВИЧ МАРКЕТ; 17.11: ТД «Союз», Панда Декор, «Премьера», ДОМЭРА, «Гибкий мрамор номер ОДИН»; 18.11: «ФБ тренд», TAURUS, «Экономкин», «Устрой Комфорт»; 19.11: Де-Багет Производство, Александр, ПСМ, «Лёгкий Декор»; 20.11: «Плинтус центр», «Алюминиевые Плинтуса», «Стеновые панели.», «Стальные двери», не открывали — «Дереву Нет», «Сэндвич-панели»; 21.11: Илья А, «Мир паркета Воронеж», ОТДЕЛКА, 3dDecorIs, не открывали — «Сергей (Не магазин)», VinDoor, «Кубанская Терраса»; 23.11: Алексей (шпон), Анатолий (ПВХ), Candyfloss, Александра) — дописывать сюда после каждого дня
const WATCH_S = { '/brands/i223454591': 'MORUS', '/brands/22b0cbf19d8679a2fca050974ba7bbe4': 'DKSPROFILE' };   // 17.12: + DKSPROFILE (16.12 — 27 мест почти без оплаты, 17.12 — 10)   // 7.12: у MORUS 51 место (6.12) → не больше трёх; 8.12 — ни разу в первых 15; 9.12 — снова 43 / 30 / 16, «Активные 26». Считать места каждый день и открывать профиль (сколько активных объявлений)
const FEE_ID = '';   // 10.12 проба не вышла: пока у объявления есть срок, /bbl/<номер>/period уводит на /profile — цену брать после окончания срока или при оплате. 8.12: на 10.12 поставить '8402676722' — прочитать цены размещения (14 / 30 / 60 дней) со страницы /bbl/<номер>/period; ТОЛЬКО ЧТЕНИЕ, ничего не нажимать
const WATCH_PROF = true;   // 8.12: открыть профили из WATCH_S перед профилями новых соседей
const SKIP = /монтаж|установка|поклейка|покраска|ремонт|остеклен|лестниц|жалюзи|забор|фасад|террас|дпк|кирпич|утеплител|сайдинг|мрамор|с[эе]ндвич|штукатур|шпакл[её]вк|натяжн|таракан|поролон|двер/i;   // услуги и чужие товары в профили не ходим
const CITY = / в (Екатеринбург|Челябинск|Оренбург|Москв|Казан|Новосибирск|Краснодар|Нижнем|Самар|Ростов|Уф[еы]|Перм|Воронеж|Тюмен|Омск|Красноярск)/i;   // продавцы из других городов, купившие показ в СПб
const SS = sessionStorage; SS.setItem('nd_log15', ''); SS.setItem('nd_day15', '');
const L = (...a) => { SS.setItem('nd_log15', (SS.getItem('nd_log15') || '') + new Date().toTimeString().slice(0, 8) + ' ' + a.join(' ') + '\n'); };
const S = s => SS.setItem('nd_day15', (SS.getItem('nd_day15') || '') + s + '\n');
const mc = new MessageChannel(); let wake = null;   // паузы без setTimeout: при скрытой панели таймеры срабатывают раз в минуту
mc.port1.onmessage = () => { const r = wake; wake = null; if (r) r(); };
const tick = () => new Promise(r => { wake = r; mc.port2.postMessage(0); });
const sleep = async ms => { const t = Date.now() + ms; while (Date.now() < t) await tick(); };
const until = async (cond, ms, step = 300) => { const t = Date.now() + ms; while (Date.now() < t) { let ok = false; try { ok = cond(); } catch (e) {} if (ok) return true; await sleep(step); } return false; };
const pause = () => sleep(1600 + Math.random() * 1000);
function mk(url, h, anon) {
  let fr = document.getElementById('nd_fr'); if (fr) fr.remove();
  fr = document.createElement('iframe'); fr.id = 'nd_fr';
  if (anon) { fr.credentialless = true; fr.setAttribute('credentialless', ''); }   // без куки: Авито видит постороннего
  fr.setAttribute('sandbox', 'allow-scripts allow-same-origin allow-forms allow-popups allow-modals');
  fr.style.cssText = 'position:fixed;left:0;top:0;width:1366px;height:' + (h || 900) + 'px;z-index:2147483647;background:#fff;border:0;opacity:0.02;pointer-events:none';
  fr.src = url; document.body.appendChild(fr); return fr;
}
const blocked = d => { try { const t = (d.title || '') + ' ' + ((d.body && d.body.innerText) || '').slice(0, 300); return /Доступ ограничен|проблема с IP|не робот/i.test(t) ? t.replace(/\s+/g, ' ').slice(0, 120) : ''; } catch (e) { return ''; } };
const idOf = c => (c.getAttribute('data-item-id') || c.id || '').replace(/\D/g, '');
const itemLinks = d => [...d.querySelectorAll('a[href]')].filter(a => /_\d{9,11}(\?|$)/.test(a.getAttribute('href') || ''));
const sellers = {};
let a910card = '';   // 2.12: опыт «A910 в наличии» — что видно в карточке выдачи (есть ли пометка о наличии)
async function pages() {   // просмотры со страниц объявлений: видны и без входа; заодно — что объявление живо и какой у него заголовок
  S('# СТРАНИЦЫ ОБЪЯВЛЕНИЙ (заголовок | просмотры всего | сегодня | дата)');
  for (const id of Object.keys(IDS)) {
    try {
      let r = await fetch('/' + id, { credentials: 'include' }), h = await r.text();
      let d = new DOMParser().parseFromString(h, 'text/html');
      const g = m => ((d.querySelector('[data-marker="' + m + '"]') || {}).textContent || '').replace(/\s+/g, ' ').trim();
      if (!g('item-view/total-views')) {   // 18.11 у одного объявления из шести счётчик пришёл пустым — одна повторная попытка
        await sleep(1500);
        r = await fetch('/' + id, { credentials: 'include' }); h = await r.text(); d = new DOMParser().parseFromString(h, 'text/html');
      }
      S(IDS[id] + ' | http ' + r.status + ' | ' + (((d.querySelector('h1') || {}).textContent || d.title || '').replace(/\s+/g, ' ').trim().slice(0, 60)) + ' | ' + g('item-view/total-views') + ' | ' + g('item-view/today-views') + ' | ' + g('item-view/item-date') + (/Доступ ограничен|проблема с IP/i.test(h.slice(0, 4000)) ? ' | БЛОК' : ''));
    } catch (e) { S(IDS[id] + ' | ошибка ' + String(e).slice(0, 80)); }
    await sleep(600);
  }
}
async function cabinet() {
  const fr = mk('/profile');
  const ok = await until(() => { const dd = fr.contentDocument; if (!dd) return false; let h = ''; try { h = fr.contentWindow.location.href; } catch (e) {} return /#login/.test(h) || Object.keys(IDS).filter(id => dd.querySelector('a[href*="' + id + '"]')).length >= 4; }, 30000);
  await sleep(2500);
  const d = fr.contentDocument;
  if (blocked(d)) { S('кабинет: блок'); return; }
  let href = ''; try { href = fr.contentWindow.location.href; } catch (e) {}
  if (/#login/.test(href) || /Вход и регистрация/.test(((d.body && d.body.innerText) || '').slice(0, 1500))) {
    L('НЕ ВОШЛИ'); S('# ВХОД: НЕТ — браузер разлогинен (' + href.replace(/^https:\/\/www\.avito\.ru/, '') + '). Контакты, избранное, кошелёк и сроки не видны; места сняты БЕЗ входа — с замерами со входом напрямую не сравнивать. Войти должен Михаил.');
    return false;
  }
  // 30.11: при скрытой панели числа карточек (просмотры, контакты, избранное, «Осталось N дней», лимит) подгружаются позже названий —
  // ждать, пока у большинства карточек появится «Лимит контактов» или «Осталось», до 25 с
  const withNums = () => Object.keys(IDS).filter(id => /Лимит контактов|Осталось \d+ д/.test(((d.querySelector('[data-marker="item-snippet/' + id + '"]') || {}).innerText || ''))).length;
  const t1 = Date.now(); while (withNums() < 5 && Date.now() - t1 < 25000) await sleep(500);
  L('числа в карточках кабинета: у', withNums(), 'из 6, ждал', Date.now() - t1, 'мс');
  S('# ВХОД: да');
  S('# КАБИНЕТ (загружен: ' + ok + ') | вкладки: ' + [...d.querySelectorAll('[data-marker*="tab"],[role=tab]')].map(e => (e.innerText || '').trim().replace(/\s+/g, ' ')).filter(x => x && x.length < 40).slice(0, 6).join(' · ') + ' | ' + ((((d.body.innerText || '').match(/Кошел[её]к[^₽]{0,60}₽/) || [''])[0].replace(/\s+/g, ' ')) || 'кошелёк не виден'));
  for (const id of Object.keys(IDS)) {
    const a = d.querySelector('a[href*="' + id + '"]');
    if (!a) { S(IDS[id] + ' — в списке нет'); continue; }
    // 28.11: страница «Мои объявления» поменялась — прежний подъём «до блока длиннее 160 знаков» доходил до всего списка, у всех шести выходил один текст.
    // Теперь поднимаемся, пока в блоке нет ссылок на другие наши объявления: это и есть карточка одного объявления.
    // проверено 28.11 10:13: карточка объявления — DIV[data-marker="item-snippet/<номер>"]; запасной путь — подъём ниже
    let e = d.querySelector('[data-marker="item-snippet/' + id + '"]') || a;
    if (e === a) for (let i = 0; i < 16 && e.parentElement; i++) { const p = e.parentElement; if (Object.keys(IDS).some(x => x !== id && p.querySelector('a[href*="' + x + '"]'))) break; e = p; }
    const txt = (e.innerText || '').trim();
    S(IDS[id] + ' | ' + txt.replace(/\s+/g, ' ').replace(/−\d+% на продвижение.*$/, '').slice(0, 320));   // числа: просмотры всего[+из них сегодня] контакты избранное
  }
  return true;
}
async function fees() {   // 8.12: цены продления — только чтение (кнопку «Продолжить» не трогать)
  const fr = mk('/bbl/' + FEE_ID + '/period', 1400);
  await until(() => { const dd = fr.contentDocument; return dd && (dd.querySelector('[data-marker^="bbl-config"]') || blocked(dd)); }, 20000);
  await sleep(2500);
  let d = null; try { d = fr.contentDocument; } catch (e) {}
  let href = ''; try { href = fr.contentWindow.location.href.replace(/^https:\/\/www\.avito\.ru/, ''); } catch (e) {}
  if (!d) { S('# ЦЕНЫ РАЗМЕЩЕНИЯ: страница не прочиталась (' + href + ')'); return; }
  const rows = [...d.querySelectorAll('[data-marker]')].filter(e => /^bbl-config-\d+\/wrapper$/.test(e.getAttribute('data-marker'))).map(e => e.getAttribute('data-marker').replace('/wrapper', '') + ': ' + (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 100));
  const lim = ((d.querySelector('[data-marker="bbl-config/contacts-count"]') || {}).innerText || '').replace(/\s+/g, ' ').trim();
  S('\n# ЦЕНЫ РАЗМЕЩЕНИЯ (' + IDS[FEE_ID] + ', ' + href + ', только чтение): ' + (rows.join(' | ') || 'маркеров нет — текст: ' + ((d.body && d.body.innerText) || '').replace(/\s+/g, ' ').slice(0, 400)) + (lim ? ' | лимит: ' + lim : ''));
}
async function serpAnon(q) {   // тот же запрос «как посторонний»: насколько наш аккаунт завышает наши места
  if (!('credentialless' in HTMLIFrameElement.prototype)) { S('  · как посторонний: браузер не умеет фрейм без куки'); return false; }
  for (let attempt = 1; attempt <= 2; attempt++) {
    const fr = mk('/sankt-peterburg?q=' + encodeURIComponent(q), 900, true), t0 = Date.now();
    let dead = false;
    await until(() => { let dd = null; try { dd = fr.contentDocument; } catch (e) { dead = true; return true; } if (!dd) { if (Date.now() - t0 > 7000) { dead = true; return true; } return false; } return dd.querySelectorAll('[data-marker="item"]').length >= 30 || !!blocked(dd); }, 20000);
    await sleep(900);
    let d = null; try { d = fr.contentDocument; } catch (e) {}
    if (dead || !d) { S('  · как посторонний «' + q + '»: фрейм без куки не читается'); return false; }
    if (blocked(d)) { L('БЛОК на поиске без куки', q); S('  · как посторонний «' + q + '»: блок'); return false; }
    const cards = [...d.querySelectorAll('[data-marker="item"]')];
    if (cards.length < 30) {   // 16.11 один запрос из трёх пришёл пустым
      if (attempt === 1) { await pause(); continue; }
      S('  · как посторонний «' + q + '»: не загрузилось (карточек ' + cards.length + ')'); return true;
    }
    const ours = cards.map((c, i) => [idOf(c), i + 1]).filter(x => IDS[x[0]]).map(x => IDS[x[0]] + ' №' + x[1]);
    const guest = /Вход и регистрация/.test(((d.body && d.body.innerText) || '').slice(0, 1500));
    S('  · как посторонний' + (guest ? '' : ' (ВХОД ОСТАЛСЯ — не считать)') + ' «' + q + '»: ' + (ours.join(', ') || 'нет на 1-й стр.') + ' | карточек ' + cards.length + ' | продвинуто в десятке: ' + cards.slice(0, 10).filter(c => /Продвинуто/.test(c.innerText || '')).length);
    return true;
  }
  return true;
}
async function serp(q, wide, p, retry) {
  const fr = mk('/sankt-peterburg?q=' + encodeURIComponent(q) + (p > 1 ? '&p=' + p : ''));
  await until(() => { const dd = fr.contentDocument; return dd && (dd.querySelectorAll('[data-marker="item"]').length >= 30 || blocked(dd)); }, 20000);
  await sleep(900);
  let d = null; try { d = fr.contentDocument; } catch (e) {}
  if (!d && !retry) { L('фрейм поиска не читается, одна повторная попытка через 8 с:', q); await sleep(8000); return serp(q, wide, p, true); }   // 26.11: через 2 минуты после свежего входа фрейм ушёл на чужой адрес уже на втором запросе (22.11 — на пятом широком)
  if (!d) { L('фрейм поиска не читается', q); S('!! страница поиска не прочиталась на «' + q + '» (фрейм ушёл на другой адрес или пропал) — дальше не иду'); return false; }   // 22.11: на пятом широком запросе contentDocument оказался null, обход упал с ошибкой
  if (blocked(d)) { L('БЛОК на поиске', q); S('!! блок на «' + q + '»'); return false; }
  const cards = [...d.querySelectorAll('[data-marker="item"]')];   // все 50 карточек страницы, не блок catalog-serp
  const ours = cards.map((c, i) => [idOf(c), i + 1]).filter(x => IDS[x[0]]).map(x => IDS[x[0]] + ' №' + ((p > 1 ? (p - 1) * 50 : 0) + x[1]));
  if (p > 1) { S('  · стр. ' + p + ': ' + (ours.join(', ') || 'нас нет и в первых ' + p * 50)); return true; }
  const top = cards.slice(0, 15).map(c => {
    const full = (c.innerText || '').replace(/\s+/g, ' ');
    const t = ((c.querySelector('[itemprop="name"],[data-marker="item-title"]') || {}).innerText || '').trim();
    const pe = c.querySelector('[itemprop="price"]'), pr = pe ? (pe.getAttribute('content') || '') : '';
    const promo = /Продвинуто/.test(full);
    const sale = /−\d+\s?%|скидк/i.test(full);   // 1.12: распродажа — считаем карточки со скидкой
    const a = [...c.querySelectorAll('a[href]')].find(x => /\/(brands|user)\//.test(x.getAttribute('href') || ''));
    if (a && !IDS[idOf(c)]) {
      const href = (a.getAttribute('href') || '').split('?')[0], rt = (full.match(/\d,\d · \d+ отзыв\S*/) || [''])[0];
      const s = sellers[href] || (sellers[href] = { name: (a.innerText || '').trim().replace(/\s+/g, ' ').replace(/ \d,\d · .*$/, '').slice(0, 32), rt: '', n: 0, promo: 0, qs: new Set(), ex: t.slice(0, 36) + ' ' + pr, full: t });
      s.n++; if (promo) s.promo++; if (rt) s.rt = rt; s.qs.add(q);
    }
    return { t, pr, promo, sale };
  });
  const c910 = cards.find(c => IDS[idOf(c)] === 'A910');
  if (c910 && !a910card) a910card = q + ': ' + (c910.innerText || '').replace(/\s+/g, ' ').slice(0, 260);
  const cnt = ((d.querySelector('[data-marker="page-title/count"]') || {}).innerText || '').trim();
  S((wide ? '## ' : '- ') + q + ' | всего ' + cnt + ' | НАШИ: ' + (ours.join(', ') || 'нет на 1-й стр.') + ' | продвинуто в десятке: ' + top.slice(0, 10).filter(x => x.promo).length + ' | со скидкой в десятке: ' + top.slice(0, 10).filter(x => x.sale).length +
    (wide ? '\n   ' + top.slice(0, 6).map((x, i) => (i + 1) + ') ' + x.t.slice(0, 44) + ' ' + x.pr + (x.promo ? ' П' : '') + (x.sale ? ' С' : '')).join(' ; ') : ''));
  const names = ours.map(x => x.split(' №')[0]), w = WATCH[q];
  const need = NEED[q];
  return (!ours.length || (w && !w.some(a => names.includes(a))) || (need && need.some(a => !names.includes(a)))) ? 'none' : true;
}
async function profile(href, s) {
  const fr = mk(href, 2400);
  await until(() => { const dd = fr.contentDocument; return dd && dd.readyState === 'complete' && (itemLinks(dd).length >= 6 || blocked(dd)); }, 12000);
  await sleep(1200);
  let d = null; try { d = fr.contentDocument; } catch (e) {}
  if (!d) { L('профиль не читается', s.name); return true; }   // 23.11: та же защита, что в serp, — пропустить профиль и идти дальше
  if (blocked(d)) { L('БЛОК на профиле', s.name); return false; }
  const body = (d.body.innerText || ''), facts = [];
  [/\d,\d\s*\d+\s+отзыв\S*/, /\d+\s+подписчик\S*/, /На Авито с [а-я]+ \d{4}/, /Отвечает[^\n]{0,36}/, /Надёжный продавец/].forEach(re => { const m = body.match(re); if (m) facts.push(m[0].replace(/\s+/g, ' ').trim()); });
  const tabs = [...new Set([...d.querySelectorAll('[data-marker*="tab"],[role=tab],a')].map(e => (e.innerText || '').trim().replace(/\s+/g, ' ')).filter(x => /^(Активные|Завершённые|Объявления|Отзывы) \d/.test(x) && x.length < 24))].slice(0, 4);
  const by = {};
  for (const a of itemLinks(d)) {
    const id = ((a.getAttribute('href') || '').match(/_(\d{9,11})(\?|$)/) || [])[1]; if (!id) continue;
    let t = (a.getAttribute('title') || a.innerText || '').trim().replace(/\s+/g, ' ').replace(/^Объявление «|»( \d+ фотографи\S+)?$/g, '');
    if (/^Ещё \d+ фото/.test(t)) t = '';
    let e = a, txt = '';
    for (let i = 0; i < 7 && e.parentElement; i++) { e = e.parentElement; txt = (e.innerText || '').replace(/\s+/g, ' ').trim(); if (/₽/.test(txt) && txt.length > 12) break; }
    const pr = (txt.match(/(\d[\d\s]*)\s*₽/) || [])[1];
    const o = by[id] || (by[id] = { t: '', pr: '' });
    if (t.length > o.t.length) o.t = t;
    if (pr && !o.pr) o.pr = pr.replace(/\s/g, '');
  }
  const items = Object.values(by).filter(o => o.t).slice(0, 18).map(o => o.t.slice(0, 42) + ' — ' + (o.pr || '?'));
  S('\n### ' + s.name + ' | ' + s.rt + ' | ' + href + '\n' + [...new Set(facts)].join(' | ') + ' | ' + tabs.join(' | ') + '\nтовары: ' + items.join(' ; '));
  return true;
}
(async () => {
  try {
    L('старт, группа широких запросов', GROUP);
    const logged = await cabinet(); await pause();
    if (!logged && NEED_LOGIN) { S('# перемер остановлен: входа нет'); document.getElementById('nd_fr')?.remove(); L('ВСЁ'); return; }
    if (!logged) await pages();
    if (logged && FEE_ID) { await fees(); await pause(); }
    S('\n# ОСНОВНЫЕ ЗАПРОСЫ');
    let ok = true;
    for (const q of CORE.concat(EXTRA)) { ok = await serp(q, false); if (!ok) break; await pause(); if (ok === 'none') { ok = await serp(q, false, 2); if (!ok) break; await pause(); } }
    if (ok && logged && ANON.length) {
      S('\n# КАК ПОСТОРОННИЙ (фрейм без куки)');
      for (const q of ANON) { if (!(await serpAnon(q))) break; await pause(); }
    }
    if (ok && WIDE_ON) {
      S('\n# ШИРОКИЕ ЗАПРОСЫ, группа ' + GROUP + ' (П = продвинуто)');
      for (const q of WIDE[GROUP]) { ok = await serp(q, true); if (!ok) break; await pause(); }
    }
    const list = Object.entries(sellers).map(([h, s]) => ({ h, ...s })).sort((a, b) => b.n - a.n);
    S('\n# ПРОДАВЦЫ в первых 15 (мест / продвинуто / запросов), всего ' + list.length);
    Object.entries(WATCH_S).forEach(([h, nm]) => { const w = sellers[h]; S('- следим: ' + nm + ' | ' + (w ? w.n + ' / ' + w.promo + ' / ' + w.qs.size + ' | ' + w.ex : 'в первых 15 нет ни разу')); });
    list.filter(s => s.n >= 2).slice(0, 24).forEach(s => S('- ' + s.name + ' | ' + s.rt + ' | ' + s.n + ' / ' + s.promo + ' / ' + s.qs.size + ' | ' + s.ex + ' | ' + s.h + (SEEN.includes(s.h) ? '' : ' | НОВЫЙ')));
    if (ok && WATCH_PROF) {
      for (const [h, nm] of Object.entries(WATCH_S)) { S('\n# СЛЕДИМ — ПРОФИЛЬ ' + nm); if (!(await profile(h, { name: nm, rt: '' }))) { ok = false; break; } await pause(); }
    }
    if (ok && PROF_ON) {
      const fresh = list.filter(s => !SEEN.includes(s.h) && !SKIP.test(s.full) && !SKIP.test(s.name) && !CITY.test(s.full)).slice(0, NPROF);
      if (fresh.length) S('\n# ПРОФИЛИ НОВЫХ СОСЕДЕЙ');
      for (const s of fresh) { if (!(await profile(s.h, s))) break; await pause(); }
    }
    S('\n# КАРТОЧКА A910 В ВЫДАЧЕ: ' + (a910card || 'на первых страницах не встретилась'));
    document.getElementById('nd_fr')?.remove();
    L('ВСЁ');
  } catch (e) { L('ОШИБКА', String(e && e.stack || e).slice(0, 300)); }
})();
return 'запущено, группа ' + GROUP;
})();
// Чтение: (sessionStorage.getItem('nd_log15') || '') + '\n=====\n' + (sessionStorage.getItem('nd_day15') || '')
