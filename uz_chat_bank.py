"""«Oila chati» — банк переписок на узбекском (H60, 06.12.2026, Михаил: «на месяц хотя бы переписок, всякие топовые»).

Запись переписки:
    chat(key, who, avatar, color, title, msgs, ru, **доп)
  msgs — строки: «< текст» — пишет собеседник, «> текст» — «я», «<Имя> текст» — групповой чат (имя над пузырём);
  в узбекском тексте можно писать o' g' и a'zo — превращаются в oʻ gʻ и aʼzo;
  :smile: :eyes: :love: :sweat: :heart: :rofl: :photo: :angry: :think: :pray: :cake: :tree: :money: :ok: :laugh: — эмодзи.
  ru — перевод для описания (по строке на сообщение).
Очередь выкладки — ORDER (по 3 в день, с 07.12.2026).
"""
import re

CHATS = {}

COL = {"oyi": (214, 120, 120), "xotin": (196, 110, 160), "qaynona": (170, 110, 180), "dada": (96, 140, 190),
       "dost": (110, 150, 110), "buvi": (200, 150, 90), "guruh": (40, 140, 150), "boshliq": (120, 120, 130),
       "aka": (90, 130, 170), "opa": (210, 130, 150), "qoshni": (150, 130, 90), "taksi": (220, 165, 40),
       "sevgi": (220, 100, 120), "bobo": (140, 120, 100), "kelin": (190, 120, 150), "kuyov": (100, 120, 160)}
NAMES = {"Dadam": (60, 110, 180), "Oyim": (190, 80, 110), "Akam": (70, 150, 80), "Singlim": (200, 120, 60),
         "Opam": (170, 90, 170), "Buvim": (160, 120, 60), "Bobom": (120, 100, 80), "Ukam": (60, 140, 140),
         "Ustoz": (90, 90, 160), "Amakim": (110, 130, 60), "Xolam": (190, 90, 140), "Kelinoyim": (150, 100, 170)}


def uz(t):
    t = re.sub(r"([oOgG])'", lambda m: m.group(1) + "ʻ", t)
    return t.replace("'", "ʼ")


def chat(key, who, avatar, color, title, msgs, ru, **kw):
    out = []
    for line in msgs.strip().splitlines():
        line = line.strip()
        if line.startswith("> "):
            out.append(("me", uz(line[2:])))
        elif line.startswith("< "):
            out.append(("them", uz(line[2:])))
        else:
            m = re.match(r"<([^>]+)> (.+)", line)
            assert m, (key, line)
            out.append(("them", uz(m.group(2)), uz(m.group(1))))
    names = {n for m in out if len(m) > 2 for n in [m[2]]}
    d = dict(who=uz(who), avatar=avatar, color=COL.get(color, color), msgs=out, title=uz(title),
             ru=[r.strip() for r in ru.strip().splitlines()], **kw)
    if names:
        d["names"] = {n: NAMES.get(n, (60, 120, 170)) for n in names}
        d.setdefault("status", uz(f"{len(names) + 1} a'zo"))
    assert key not in CHATS, key
    CHATS[key] = d


# ───────────── партия 1: 07–16.12 ─────────────

chat("uz_oyi_seul", "Oyijon", "O", "oyi", "Oyijon: «Uyga kel, osh qildim» 😂 Yozishma · Переписка с мамой", """
< Bolam, ovqatlandingmi?
> Ha, oyi
< Nima yeding?
> Ramen :smile:
< Bu ovqat emas
< Uyga kel, osh qilib qo'ydim :love:
> Oyi, men Seulda ishlayman :sweat:
< Samolyotda 7 soat. Osh sovib ulgurmaydi :smile:
""", """
— Сынок, ты поел?
— Да, мам
— Что ел?
— Рамен 🙂
— Это не еда
— Приезжай домой, я плов сделала 😍
— Мам, я в Сеуле работаю 😅
— Самолётом 7 часов. Плов остыть не успеет 🙂
""")

chat("uz_guruh_tort", "Oila guruhi", "O", "guruh", "Oila guruhi: «Tortni kim yedi?» 😂 Yozishma · Семейный чат", """
<Oyim> Muzlatgichdagi tortni kim yedi? :angry:
<Akam> Men emas
<Singlim> Men ham emas
> Men kun bo'yi ishdaman
<Dadam> Mushuk yegandir :think:
<Oyim> Bizda mushuk yo'q
<Dadam> Endi bor :sweat:
""", """
Мама: — Кто съел торт из холодильника? 😠
Брат: — Не я
Сестрёнка: — И не я
Я: — Я весь день на работе
Папа: — Наверное, кошка 🤔
Мама: — У нас нет кошки
Папа: — Теперь есть 😅
""")

chat("uz_xotin_kun", "Xotinim", "X", "xotin", "Xotinim: «Bugun qanaqa kun?» 😂 Yozishma · Переписка с женой", """
< Bugun qanaqa kun, bilasanmi?
> Shanba :smile:
< Yana?
> Dam olish kuni
< Yaxshilab o'ylab ko'r :angry:
> Tug'ilgan kuning! Gul olib boryapman :love:
< Tug'ilgan kunim martda
> Unda… to'yimiz kuni? :sweat:
< Bugun oyimning tug'ilgan kuni :angry:
> Gulni oyingga olib boraman :sweat:
""", """
— Знаешь, какой сегодня день?
— Суббота 🙂
— А ещё?
— Выходной
— Подумай хорошенько 😠
— Твой день рождения! Везу цветы 😍
— Мой день рождения в марте
— Тогда… годовщина свадьбы? 😅
— Сегодня день рождения моей мамы 😠
— Цветы отвезу твоей маме 😅
""")

chat("uz_taksi", "Taksi", "T", "taksi", "Taksi: «Oq Cobalt, yetib keldim» 😂 Yozishma · Переписка с таксистом", """
< Yetib keldim
> Qayerdasiz? Ko'rmayapman
< Oq Cobalt
> Bu yerda 10 ta oq Cobalt turibdi :sweat:
< Men qo'l silkityapman
> Hammasi qo'l silkityapti :rofl:
""", """
— Я подъехал
— Где вы? Не вижу
— Белый Cobalt
— Тут стоят 10 белых Cobalt 😅
— Я машу рукой
— Все машут рукой 🤣
""")

chat("uz_buvi_ok", "Buvijon", "B", "buvi", "Buvijon: «Ok nima degani?» 😂 Yozishma · Переписка с бабушкой", """
< Nabiram, «ok» nima degani?
> «Xo'p» degani, buvijon
< Unda nega «xo'p» deb yozmaysan?
> Tezroq bo'lishi uchun :smile:
< Men senga 3 soat osh pishirdim. Sen 2 ta harfga erinasanmi? :angry:
> Xo'p, buvijon :heart:
< Ana endi ok :smile:
""", """
— Внучек, что значит «ок»?
— Значит «хорошо», бабуль
— Тогда почему не пишешь «хорошо»?
— Чтобы быстрее 🙂
— Я тебе 3 часа плов варила. А тебе 2 буквы лень? 😠
— Хорошо, бабуля ❤️
— Вот теперь ок 🙂
""")

chat("uz_xotin_hafta", "Xotinim", "X", "xotin", "Xotinim: «Oyim bir haftaga keladilar» 😂 Yozishma · Переписка с женой", """
< Oyim bir haftaga keladilar :smile:
> Bir hafta?! :eyes:
< Ha. Nima, xursand emasmisan?
> Juda xursandman :smile:
> Aytgancha, meni bir haftaga komandirovkaga yuborishyapti :sweat:
< Komandirovkang bekor bo'ldi
< Oyim boshlig'ingga qo'ng'iroq qildilar :smile:
""", """
— Мама приезжает на неделю 🙂
— На неделю?! 👀
— Да. Что, не рад?
— Очень рад 🙂
— Кстати, меня на неделю отправляют в командировку 😅
— Командировку отменили
— Мама позвонила твоему начальнику 🙂
""")

chat("uz_sevgi_osh", "Sevgilim", "S", "sevgi", "Sevgilim: «Meni oshdan ham ko'proq sevasanmi?» 😂 Yozishma · Переписка с любимой", """
< Meni sevasanmi?
> Albatta :love:
< Qanchalik?
> Juda-juda
< Oshdan ham ko'proqmi?
> …
< Javob ber! :angry:
> O'ylayapman :sweat:
""", """
— Ты меня любишь?
— Конечно 😍
— Насколько?
— Очень-очень
— Больше, чем плов?
— …
— Отвечай! 😠
— Думаю 😅
""")

chat("uz_kelin_osh", "Qaynonam", "Q", "qaynona", "Qaynonam: «Osh qanday bo'ldi?» 😂 Yozishma · Свекровь и невестка", """
< Kelinjon, osh qanday bo'ldi?
> Zo'r chiqdi, oyijon!
< Zirasini soldingmi?
> Ha
< No'xatini?
> Ha
< Go'shtini?
> …Go'sht ham kerakmidi? :eyes:
< Hozir yetib boraman :angry:
""", """
— Невестушка, как получился плов?
— Отлично, мама!
— Зиру положила?
— Да
— Нут?
— Да
— Мясо?
— …А мясо тоже надо было? 👀
— Сейчас приеду 😠
""")

chat("uz_dada_pul", "Dadam", "D", "dada", "Dadam: «Qanaqa kitob?» 😂 Yozishma · Переписка с папой", """
> Dada, 200 ming kerak edi
< Nimaga?
> Kitob olishga
< Qanaqa kitob?
> …Matematika
< Yaxshi. Nomini yoz, o'zim olib beraman :smile:
> Aslida krossovka edi :sweat:
< Rost gapirganing uchun — 100 ming :rofl:
""", """
— Пап, нужно 200 тысяч
— Зачем?
— Книгу купить
— Какую книгу?
— …По математике
— Хорошо. Напиши название, сам куплю 🙂
— Вообще-то кроссовки 😅
— За честность — 100 тысяч 🤣
""")

chat("uz_oyi_direktor", "Oyijon", "O", "oyi", "Oyijon: «Direktoringga salom ayt» 😂 Yozishma · Переписка с мамой", """
< Nega telefonni olmayapsan?
> Yig'ilishdaman, oyi
< Muhim yig'ilishmi?
> Ha, direktor bilan
< Unga mendan salom ayt :smile:
> Oyi! :sweat:
< Yana ayt, seni bugun ertaroq qo'yib yuborsin. Osh qildim :love:
""", """
— Почему не берёшь трубку?
— Я на совещании, мам
— Важное совещание?
— Да, с директором
— Передай ему от меня привет 🙂
— Мам! 😅
— И скажи, пусть отпустит тебя сегодня пораньше. Я плов сделала 😍
""")

chat("uz_qoshni_tuz", "Qo'shni opa", "Q", "qoshni", "Qo'shni: «Sizlarda tuz bormi?» 😂 Yozishma · Переписка с соседкой", """
< Assalomu alaykum, qo'shni. Sizlarda tuz bormi?
> Vaalaykum assalom, bor. Olib chiqaman
< Yana ozgina guruch, sabzi, go'sht ham kerak edi :smile:
> Osh qilyapsizlarmi? :smile:
< Ha! Sizlarni ham chaqiramiz :love:
> Unda qozonni ham olib chiqaymi? :rofl:
""", """
— Здравствуйте, соседи. У вас соль есть?
— Здравствуйте, есть. Вынесу
— И ещё немного риса, морковки и мяса надо 🙂
— Плов готовите? 🙂
— Да! Вас тоже позовём 😍
— Тогда и казан вынести? 🤣
""")

chat("uz_xotin_chegirma", "Xotinim", "X", "xotin", "Xotinim: «50% chegirma!» 😂 Yozishma · Переписка с женой", """
< Do'konda 50% chegirma! :love:
> Yaxshi
< 3 ta ko'ylak oldim
> Qancha tejading?
< 1 million! :smile:
> Qancha sarflading?
< Bu haqida gaplashmaymiz :smile:
""", """
— В магазине скидка 50%! 😍
— Хорошо
— Купила 3 платья
— Сколько сэкономила?
— 1 миллион! 🙂
— А сколько потратила?
— Об этом мы не говорим 🙂
""")

chat("uz_buvi_video", "Buvijon", "B", "buvi", "Buvijon: «Ozib ketibsan» 😂 Yozishma · Переписка с бабушкой", """
< Nabiram, videoqo'ng'iroq qil
> Qildim, buvijon
< Seni ko'rmayapman, faqat shift ko'rinyapti
> Telefonni teskari ushlab turibsiz :smile:
< Ha, endi ko'rdim! Ozib ketibsan-ku :eyes:
> Buvijon, men 5 kilo semirdim :sweat:
< Baribir ozibsan. Kel, osh qildim :love:
""", """
— Внучек, позвони по видео
— Позвонил, бабуль
— Не вижу тебя, только потолок видно
— Вы телефон вверх ногами держите 🙂
— Да, теперь вижу! Похудел-то как 👀
— Бабуль, я на 5 кило поправился 😅
— Всё равно похудел. Приезжай, плов сделала 😍
""")

chat("uz_guruh_xabar", "Oila guruhi", "O", "guruh", "Oila guruhi: «Bu xabarni 10 kishiga yuboring» 😂 Yozishma · Семейный чат", """
<Dadam> Bu xabarni 10 kishiga yuboring, omad keladi :pray:
<Akam> Dada, bu yolg'on
<Dadam> Men yubordim. Bugun pensiyam keldi :smile:
<Oyim> Pensiya har oyning 5-sanasida keladi-ku
<Dadam> Baribir omad :smile:
> Dada, menga ham yuboring, maoshim kelsin :rofl:
""", """
Папа: — Перешлите это 10 людям — будет удача 🙏
Брат: — Пап, это неправда
Папа: — Я переслал. Сегодня пенсия пришла 🙂
Мама: — Пенсия приходит каждое 5-е число
Папа: — Всё равно удача 🙂
Я: — Пап, мне тоже перешли, пусть зарплата придёт 🤣
""")

chat("uz_kuyov", "Qaynonam", "Q", "qaynona", "Qaynonam: «Ozgina ish bor» 😂 Yozishma · Зять и тёща", """
< Kuyov bola, shanba kuni bizga kel
> Xo'p, oyijon
< Ozgina ish bor :smile:
> Qanaqa ish?
< Tom, devor, gilam, ariq :smile:
> Bu ozginami? :eyes:
< Osh ham bor :love:
> Unda juma kuni kelaman :rofl:
""", """
— Зятёк, в субботу приезжай к нам
— Хорошо, мама
— Есть немного работы 🙂
— Какой работы?
— Крыша, стена, ковёр, арык 🙂
— Это немного?! 👀
— И плов будет 😍
— Тогда приеду в пятницу 🤣
""")

chat("uz_dada_internet", "Dadam", "D", "dada", "Dadam: «Internet ishlamayapti» 😂 Yozishma · Папа и интернет", """
< Bolam, internet ishlamayapti
> Routerni o'chirib yoqing, dada
< Router qaysi biri?
> Chiroqlari yonib turadigan quti
< Topdim. Hammasini o'chirdim
< Endi televizor ham, muzlatgich ham ishlamayapti :sweat:
> Dada, siz elektrni o'chiribsiz :rofl:
""", """
— Сынок, интернет не работает
— Выключите и включите роутер, пап
— Который роутер?
— Коробка с лампочками
— Нашёл. Всё выключил
— Теперь и телевизор, и холодильник не работают 😅
— Пап, вы электричество выключили 🤣
""")

chat("uz_opa_soch", "Opam", "O", "opa", "Opam: «Oyimga aytma» 😂 Yozishma · Переписка с сестрой", """
< Ukajon, oyimga aytma
< Sochimni bo'yadim
> Qanaqa rangga?
< Pushti :love:
> Oyim ko'rsa…
< Shuning uchun ro'mol o'rab yuraman :sweat:
> Yozda ham?
< Yozgacha o'sib ketadi :smile:
""", """
— Братишка, маме не говори
— Я покрасила волосы
— В какой цвет?
— Розовый 😍
— Если мама увидит…
— Поэтому хожу в платке 😅
— И летом тоже?
— До лета отрастут 🙂
""")

chat("uz_oyi_rasm", "Oyijon", "O", "oyi", "Oyijon: «Rasmini yuboraymi?» 😂 Yozishma · Переписка с мамой", """
< Bolam, Nodira opaning qizi bor. Juda odobli
> Oyi, men hozir uylanmayman
< Rasmini yuboraymi?
> Yo'q
< :photo:
> Oyi! :eyes:
< Yaxshi qiz-a? Shanba kuni mehmonga keladi :smile:
""", """
— Сынок, у тёти Нодиры есть дочка. Очень воспитанная
— Мам, я пока не женюсь
— Прислать фото?
— Нет
— 📷
— Мам! 👀
— Хорошая девушка, да? В субботу придёт в гости 🙂
""")

chat("uz_xotin_muzlatgich", "Xotinim", "X", "xotin", "Xotinim: «Muzlatgichga qara» 😂 Yozishma · Переписка с женой", """
> Uyda ovqat bormi?
< Muzlatgichga qara
> Faqat sabzi bilan tuxum bor
< Mana, ovqat :smile:
> Sabzi bilan tuxum ovqatmi?
< Unda kafega boramiz :love:
> …Gap qanday qilib shunga keldi? :sweat:
""", """
— Дома есть еда?
— Загляни в холодильник
— Там только морковь и яйца
— Вот и еда 🙂
— Морковь с яйцами — это еда?
— Тогда идём в кафе 😍
— …Как разговор до этого дошёл? 😅
""")

chat("uz_dada_baho", "Dadam", "D", "dada", "Dadam: «Necha baho olding?» 😂 Yozishma · Переписка с папой", """
< Imtihon qanday bo'ldi?
> Yaxshi
< Necha baho?
> 3
< 3?! :angry:
> Dada, siz ham maktabda 3 olgan ekansiz. Buvim aytdi :smile:
< Buving bilan alohida gaplashaman :sweat:
""", """
— Как экзамен?
— Хорошо
— Какая оценка?
— 3
— 3?! 😠
— Пап, вы в школе тоже тройки получали. Бабушка сказала 🙂
— С бабушкой поговорю отдельно 😅
""")

chat("uz_dost_kafe", "Do'stim", "D", "dost", "Do'stim: «Men to'layman» 😂 Yozishma · Переписка с другом", """
< Kafega boramizmi? Men to'layman
> Rostdanmi?! :love:
< Ha, o'rtoq
< …
< Hamyonimni uyda qoldiribman :sweat:
> Har safar shunday :angry:
< Keyingi safar albatta men to'layman :smile:
> Buni ham har safar aytasan :rofl:
""", """
— Пойдём в кафе? Я плачу
— Правда?! 😍
— Да, друг
— …
— Кошелёк дома забыл 😅
— Каждый раз так 😠
— В следующий раз точно я плачу 🙂
— Это ты тоже каждый раз говоришь 🤣
""")

chat("uz_kelin_tort", "Qaynonam", "Q", "qaynona", "Qaynonam: «Hammasini yedim» ❤️ Yozishma · Свекровь и невестка", """
> Oyijon, sizga tort pishirdim :cake:
< Rahmat, kelinjon
< Shakari ozgina ko'p bo'libdi
< Qaymog'i ham ozgina kam
> Keyingi safar yaxshiroq qilaman
< Lekin hammasini yedim :smile:
> Demak, zo'r chiqibdi :heart:
""", """
— Мама, я испекла вам торт 🎂
— Спасибо, невестушка
— Сахара немного многовато
— И крема маловато
— В следующий раз сделаю лучше
— Но я съела весь 🙂
— Значит, получился отличный ❤️
""")

chat("uz_uka_komp", "Ukam", "U", "aka", "Ukam: «Uy vazifasi uchun» 😂 Yozishma · Переписка с братом", """
< Aka, kompyuteringni olsam bo'ladimi?
> Nimaga?
< Uy vazifasi
> Qaysi fan?
< Fizika
> Fizikadan kompyuterda nima qilasan? :think:
< Futbol o'yinida ham fizika bor-ku :smile:
""", """
— Брат, можно взять твой компьютер?
— Зачем?
— Домашнее задание
— По какому предмету?
— Физика
— Что ты по физике на компьютере делать будешь? 🤔
— В футбольной игре тоже есть физика 🙂
""")

chat("uz_boshliq", "Boshlig'im", "B", "boshliq", "Boshlig'im: «Ertaga dam olish kuni» 😂 Yozishma · Переписка с начальником", """
< Ertaga dam olish kuni
> Rahmat! :love:
< Lekin soat 9 da hammangiz ishda bo'linglar
> Bu qanaqa dam olish?
< Faol dam olish :smile:
""", """
— Завтра выходной
— Спасибо! 😍
— Но в 9 утра все должны быть на работе
— Это какой же выходной?
— Активный отдых 🙂
""")

chat("uz_xotin_dieta", "Xotinim", "X", "xotin", "Xotinim: «Bugundan dietadaman» 😂 Yozishma · Переписка с женой", """
< Bugundan boshlab dietadaman
> Barakalla :smile:
< Uyga kelayotganda somsa olib kel :love:
> Dieta-chi?
< Dieta ertalab edi :smile:
> 5 ta olaymi?
< 6 ta :sweat:
""", """
— С сегодняшнего дня я на диете
— Молодец 🙂
— По дороге домой купи самсу 😍
— А диета?
— Диета была утром 🙂
— Взять 5 штук?
— 6 😅
""")

chat("uz_oyi_non", "Oyijon", "O", "oyi", "Oyijon: «Turdingmi?» ❤️ Yozishma · Переписка с мамой", """
< Bolam, turdingmi?
> Oyi, soat 6 :sweat:
< Men 5 da turib non yopdim :smile:
> Bugun dam olish kuni-ku
< Non dam olmaydi :smile:
< Kel, issiq non bilan choy ichamiz :heart:
> Yo'ldaman :love:
""", """
— Сынок, встал?
— Мам, 6 утра 😅
— Я в 5 встала и испекла лепёшки 🙂
— Сегодня же выходной
— Хлеб не отдыхает 🙂
— Приезжай, попьём чай с горячей лепёшкой ❤️
— Уже еду 😍
""")

chat("uz_sevgi_rashk", "Sevgilim", "S", "sevgi", "Sevgilim: «Kim bilan yozishyapsan?» 😂 Yozishma · Переписка с любимой", """
< Kim bilan yozishyapsan?
> Hech kim bilan
< Unda nega onlaynsan? :angry:
> Video ko'ryapman
< Qanaqa video?
> Yozishmalar haqida :sweat:
< Menga ham yubor :smile:
""", """
— С кем переписываешься?
— Ни с кем
— Тогда почему ты онлайн? 😠
— Видео смотрю
— Какое видео?
— Про переписки 😅
— Мне тоже скинь 🙂
""")

ORDER = [
    # 07.12
    "uz_oyi_seul", "uz_guruh_tort", "uz_xotin_kun",
    # 08.12
    "uz_qaynona", "uz_taksi", "uz_buvi_ok",
    # 09.12
    "uz_dada", "uz_xotin_hafta", "uz_sevgi_osh",
    # 10.12
    "uz_kelin_osh", "uz_dada_pul", "uz_oyi_direktor",
    # 11.12
    "uz_toy", "uz_qoshni_tuz", "uz_xotin_chegirma",
    # 12.12
    "uz_buvi_video", "uz_guruh_xabar", "uz_kuyov",
    # 13.12
    "uz_dada_internet", "uz_opa_soch", "uz_oyi_rasm",
    # 14.12
    "uz_xotin_muzlatgich", "uz_dada_baho", "uz_dost_kafe",
    # 15.12
    "uz_kelin_tort", "uz_uka_komp", "uz_boshliq",
    # 16.12
    "uz_xotin_dieta", "uz_oyi_non", "uz_sevgi_rashk",
]
