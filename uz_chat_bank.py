"""«Oila chati» — банк переписок на узбекском (H60, 06.12.2026, Михаил: «на месяц хотя бы переписок, всякие топовые»).

Запись переписки:
    chat(key, who, avatar, color, title, msgs, ru, **доп)
  msgs — строки: «< текст» — пишет собеседник, «> текст» — «я», «<Имя> текст» — групповой чат (имя над пузырём);
  в узбекском тексте можно писать o' g' и a'zo — превращаются в oʻ gʻ и aʼzo;
  :smile: :eyes: :love: :sweat: :heart: :rofl: :photo: :angry: :think: :pray: :cake: :tree: :money: :ok: :laugh: — эмодзи.
  ru — перевод для описания (по строке на сообщение).
  Время по сюжету (правило Михаила 11.12.2026): если в переписке проходят минуты/часы/день («1 soat o'tdi», «ertaga»,
  «soat 6») — ставить at=(ч, мин) и/или jumps={№ сообщения: минуты или (минуты, "Ertasi kuni")}; иначе время на
  сообщениях идёт подряд и зрители ловят ляп (11.12: «Kuryer keldi» — «завтра», а через минуту курьер у мамы).
Очередь выкладки — ORDER (по 3 в день, с 07.12.2026; 90 переписок — до 05.01.2027). Новые дописывать в конец.
"""
import re

CHATS = {}

COL = {"oyi": (214, 120, 120), "xotin": (196, 110, 160), "qaynona": (170, 110, 180), "dada": (96, 140, 190),
       "dost": (110, 150, 110), "buvi": (200, 150, 90), "guruh": (40, 140, 150), "boshliq": (120, 120, 130),
       "aka": (90, 130, 170), "opa": (210, 130, 150), "qoshni": (150, 130, 90), "taksi": (220, 165, 40),
       "sevgi": (220, 100, 120), "bobo": (140, 120, 100), "kelin": (190, 120, 150), "kuyov": (100, 120, 160)}
NAMES = {"Dadam": (60, 110, 180), "Oyim": (190, 80, 110), "Akam": (70, 150, 80), "Singlim": (200, 120, 60),
         "Opam": (170, 90, 170), "Buvim": (160, 120, 60), "Bobom": (120, 100, 80), "Ukam": (60, 140, 140),
         "Ustoz": (90, 90, 160), "Amakim": (110, 130, 60), "Xolam": (190, 90, 140), "Kelinoyim": (150, 100, 170),
         "Dilnoza opa": (190, 90, 140), "Bekzod aka": (60, 120, 90)}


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
    if "status" in kw:
        kw["status"] = uz(kw["status"])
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
< Bugun qanaqa kun, bilasizmi?
> Shanba :smile:
< Yana?
> Dam olish kuni
< Yaxshilab o'ylab ko'ring :angry:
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
< Ha. Nima, xursand emasmisiz?
> Juda xursandman :smile:
> Aytgancha, meni bir haftaga komandirovkaga yuborishyapti :sweat:
< Komandirovkangiz bekor bo'ldi
< Oyim boshlig'ingizga qo'ng'iroq qildilar :smile:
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
< Kuyov bola, shanba kuni bizga keling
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
""", hero="jasur")

chat("uz_dada_internet", "Dadam", "D", "dada", "Dadam: «Internet ishlamayapti» 😂 Yozishma · Папа и интернет", """
< Sardor, internet ishlamayapti
> Routerni o'chirib yoqing, dada
< Router qaysi biri?
> Chiroqlari yonib turadigan quti
< Topdim. Hammasini o'chirdim
< Endi televizor ham, muzlatgich ham ishlamayapti :sweat:
> Dada, siz svetni o'chiribsiz :rofl:
""", """
— Сардор, интернет не работает
— Выключите и включите роутер, пап
— Который роутер?
— Коробка с лампочками
— Нашёл. Всё выключил
— Теперь и телевизор, и холодильник не работают 😅
— Пап, вы электричество выключили 🤣
""", hero="sardor")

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
< Sardor, Nodira opaning qizi bor. Juda odobli
> Oyi, men hozir uylanmayman
< Rasmini yuboraymi?
> Yo'q
< :photo:
> Oyi! :eyes:
< Yaxshi qiz-a? Shanba kuni mehmonga keladi :smile:
""", """
— Сардор, у тёти Нодиры есть дочка. Очень воспитанная
— Мам, я пока не женюсь
— Прислать фото?
— Нет
— 📷
— Мам! 👀
— Хорошая девушка, да? В субботу придёт в гости 🙂
""", hero="sardor")

chat("uz_xotin_muzlatgich", "Xotinim", "X", "xotin", "Xotinim: «Muzlatgichga qarang» 😂 Yozishma · Переписка с женой", """
> Uyda ovqat bormi?
< Muzlatgichga qarang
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
""", hero="jasur")

chat("uz_dada_baho", "Dadam", "D", "dada", "Dadam: «Necha baho olding?» 😂 Yozishma · Переписка с папой", """
< Sardor, imtihon qanday bo'ldi?
> Yaxshi
< Necha baho?
> 3
< 3?! :angry:
> Dada, siz ham maktabda 3 olgan ekansiz. Buvim aytdi :smile:
< Buving bilan alohida gaplashaman :sweat:
""", """
— Сардор, как экзамен?
— Хорошо
— Какая оценка?
— 3
— 3?! 😠
— Пап, вы в школе тоже тройки получали. Бабушка сказала 🙂
— С бабушкой поговорю отдельно 😅
""", hero="sardor")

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
""", hero="jasur")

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
""", hero="madina")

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
""", hero="jasur")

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
""", hero="jasur")

chat("uz_xotin_dieta", "Xotinim", "X", "xotin", "Xotinim: «Bugundan dietadaman» 😂 Yozishma · Переписка с женой", """
< Bugundan boshlab dietadaman
> Barakalla :smile:
< Uyga kelayotganda somsa olib keling :love:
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
""", hero="jasur")

chat("uz_oyi_non", "Oyijon", "O", "oyi", "Oyijon: «Turdingmi?» ❤️ Yozishma · Переписка с мамой", """
< Sardor, turdingmi?
> Oyi, soat 6 :sweat:
< Men 5 da turib non yopdim :smile:
> Bugun dam olish kuni-ku
< Non dam olmaydi :smile:
< Kel, issiq non bilan choy ichamiz :heart:
> Yo'ldaman :love:
""", """
— Сардор, встал?
— Мам, 6 утра 😅
— Я в 5 встала и испекла лепёшки 🙂
— Сегодня же выходной
— Хлеб не отдыхает 🙂
— Приезжай, попьём чай с горячей лепёшкой ❤️
— Уже еду 😍
""", at=(6, 2))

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
""", hero="sardor")


# Михаил 08.12: «делайте, что приведёт лучше просмотры и реакции». Под «Tortni kim yedi?» (wfzNAMPRWmw) зрители
# спорят, кто съел торт («Singil yigan», «Dadam: Oʻzim», «Mushuk») — вторая часть с ответом, ссылка на первую.
chat("uz_guruh_tort_2", "Oila guruhi", "O", (40, 140, 150), "Oila guruhi: «Tortni kim yedi?» 2-qism 😂 Yozishma · Семейный чат", """
<Oyim> Yangi tort oldim. Bu safar hech kim tegmasin! :angry:
<Akam> Biz tegmaymiz
<Dadam> Mushukka ham aytib qoʻyinglar :smile:
> Ertalab qarasam, tortning yarmi yoʻq :eyes:
<Oyim> Oshxonaga kamera qoʻygan edim :think:
<Singlim> Kim ekan?
<Oyim> Mushuk… va dadalaring :angry:
<Dadam> Mushuk boshladi, men faqat yordam berdim :sweat:
""", """
Мама: — Купила новый торт. В этот раз чтобы никто не трогал! 😠
Брат: — Мы не тронем
Папа: — Кошке тоже скажите 🙂
Я: — Утром смотрю — половины торта нет 👀
Мама: — Я поставила на кухне камеру 🤔
Сестрёнка: — И кто это?
Мама: — Кошка… и ваш папа 😠
Папа: — Кошка начала, я только помог 😅
""", status="5 aʼzo", pre="1-qism: https://youtube.com/shorts/wfzNAMPRWmw")

ORDER = [
    # 07.12
    "uz_oyi_seul", "uz_guruh_tort", "uz_xotin_kun",
    # 08.12
    "uz_qaynona", "uz_taksi", "uz_guruh_tort_2", "uz_buvi_ok",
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

# ───────────── партия 2: 17–26.12 ─────────────

chat("uz_guruh_bayram", "Oila guruhi", "O", "guruh", "Oila guruhi: «Bayramni qayerda nishonlaymiz?» 😂 Yozishma · Семейный чат", """
<Oyim> Bu yil bayramni qayerda nishonlaymiz?
<Akam> Bizda
<Opam> Yo'q, bizda
<Dadam> Hammangiz bizga kelasizlar :smile:
> Oyi, bu yil hamma ishni biz qilamiz
<Oyim> O'tgan yili ham shunday deding. Idishni ham men yuvdim :sweat:
""", """
Мама: — Где в этом году отмечаем праздник?
Брат: — У нас
Сестра: — Нет, у нас
Папа: — Все приезжаете к нам 🙂
Я: — Мам, в этом году всю работу сделаем мы
Мама: — В прошлом году ты тоже так говорил. Посуду тоже я мыла 😅
""", hero="sardor")

chat("uz_oyi_moskva", "Oyijon", "O", "oyi", "Oyijon: «Paypog'ingni ikkita kiy» ❤️ Yozishma · Переписка с мамой", """
< Sardor, u yerda sovuqmi?
> Minus 20, oyi
< Kurtkangni kiy
> Kiydim
< Shapkangni-chi?
> Kiydim
< Paypog'ingni ikkita kiy
> Oyi, men 30 yoshdaman :sweat:
< Onang uchun sen doim bolasan :heart:
""", """
— Сардор, у тебя там холодно?
— Минус 20, мам
— Надень куртку
— Надел
— А шапку?
— Надел
— Носки надень двое
— Мам, мне 30 лет 😅
— Для мамы ты всегда ребёнок ❤️
""", hero="sardor")

chat("uz_xotin_parol", "Xotinim", "X", "xotin", "Xotinim: «Parol nima?» 😂 Yozishma · Переписка с женой", """
< Telefoningizning paroli nima?
> Sening tug'ilgan kuning :love:
< Ochilmayapti :angry:
> …
> Sen qachon tug'ilgansan, eslatib yubor :sweat:
""", """
— Какой пароль на твоём телефоне?
— Твой день рождения 😍
— Не открывается 😠
— …
— Напомни, когда ты родилась? 😅
""", hero="jasur")

chat("uz_sevgi_sovga", "Sevgilim", "S", "sevgi", "Sevgilim: «Hech narsa kerak emas» 😂 Yozishma · Переписка с любимой", """
> Bayramga senga nima sovg'a qilay?
< Hech narsa kerak emas :smile:
> Rostdanmi?
< Ha, rostdan
> Mayli :ok:
< Hech narsa olib kelmadingmi?! :angry:
> O'zing «hech narsa» deding-ku
< Qiz «hech narsa» desa — hamma narsa degani :angry:
""", """
— Что тебе подарить на праздник?
— Ничего не надо 🙂
— Правда?
— Да, правда
— Ладно 👌
— Ты ничего не принёс?! 😠
— Ты же сама сказала «ничего»
— Если девушка говорит «ничего» — значит «всё» 😠
""", hero="sardor")

chat("uz_qaynona_rang", "Qaynonam", "Q", "qaynona", "Qaynonam: «Oshxona qanday rangda bo'lsin?» 😂 Yozishma · Свекровь и невестка", """
< Madinajon, oshxonani ta'mirlaymiz
> Zo'r, oyijon!
< Qanaqa rang bo'lsin?
> Men yashil xohlardim :love:
< Yaxshi. Unda ko'k bo'ladi :smile:
> Bu savol emasmidi? :sweat:
< Maslahat edi :smile:
""", """
— Мадинаджон, будем ремонтировать кухню
— Отлично, мама!
— Какого цвета сделаем?
— Я бы хотела зелёный 😍
— Хорошо. Тогда будет синий 🙂
— Это разве был не вопрос? 😅
— Это был совет 🙂
""", hero="madina")

chat("uz_dada_pitsa", "Dadam", "D", "dada", "Dadam: «Bugun ovqatni men qilaman» 😂 Yozishma · Переписка с папой", """
< Onang mehmonga ketdi. Bugun ovqatni men qilaman :smile:
> Nima qilasiz, dada?
< Osh
< Guruch qayerda?
> Oshxonada
< Bu yerda 3 xil qop bor. Qaysi biri guruch? :think:
> Dada, pitsaga buyurtma beraylikmi? :sweat:
< Ha. Faqat onangga aytma :smile:
""", """
— Мама уехала в гости. Сегодня готовлю я 🙂
— Что будете готовить, пап?
— Плов
— Где рис?
— На кухне
— Тут 3 разных мешка. Какой из них рис? 🤔
— Пап, может, закажем пиццу? 😅
— Да. Только маме не говори 🙂
""", hero="sardor")

chat("uz_dost_sartarosh", "Do'stim", "D", "dost", "Do'stim: «Ozgina olib tashla dedim» 😂 Yozishma · Переписка с другом", """
< Sartaroshga borib, «ozgina olib tashla» dedim
> Xo'sh?
< :photo:
> Ozgina qolibdi-ku :rofl:
< To'yga 2 kun qoldi :sweat:
> Do'ppi kiyasan :smile:
""", """
— Пошёл к парикмахеру, сказал «сними немного»
— И?
— 📷
— Немного и осталось 🤣
— До свадьбы 2 дня 😅
— Наденешь тюбетейку 🙂
""", hero="jasur")

chat("uz_buvi_caps", "Buvijon", "B", "buvi", "Buvijon: «NEGA BAQIRYAPSAN?» 😂 Yozishma · Переписка с бабушкой", """
< NABIRAM, ASSALOMU ALAYKUM
> Buvi, nega baqiryapsiz? :sweat:
< BAQIRMAYAPMAN. KO'ZOYNAGIMSIZ HARFLAR KICHKINA
> Unda ko'zoynakni taqing :smile:
< KO'ZOYNAGIMNI TOPOLMAYAPMAN
> Buvi, ko'zoynak boshingizda :rofl:
""", """
— ВНУЧЕК, ЗДРАВСТВУЙ
— Бабуль, почему вы кричите? 😅
— НЕ КРИЧУ. БЕЗ ОЧКОВ БУКВЫ МАЛЕНЬКИЕ
— Тогда наденьте очки 🙂
— НЕ МОГУ НАЙТИ ОЧКИ
— Бабуль, очки у вас на голове 🤣
""", hero="sardor")

chat("uz_guruh_gul", "Oila guruhi", "O", "guruh", "Oila guruhi: «Qaysi gul chiroyli?» 😂 Yozishma · Семейный чат", """
<Dadam> :photo:
<Dadam> :photo:
<Dadam> :photo:
<Akam> Dada, bitta rasm yetardi :sweat:
<Dadam> Qaysi biri chiroyli? Tanlanglar
<Oyim> Hammasi bir xil-ku
<Dadam> Yo'q. Uchinchisida ari bor :smile:
""", """
Папа: — 📷
Папа: — 📷
Папа: — 📷
Брат: — Пап, хватило бы одной фотки 😅
Папа: — Какая красивее? Выбирайте
Мама: — Они же все одинаковые
Папа: — Нет. На третьей есть пчела 🙂
""")

chat("uz_kelin_dasturxon", "Qaynonam", "Q", "qaynona", "Qaynonam: «Yana nima bor?» 😂 Yozishma · Свекровь и невестка", """
< Madinajon, mehmonlarga nima tayyorlading?
> Osh, somsa, manti, chuchvara, salat, tort
< Yaxshi. Yana?
> Yana?! :eyes:
< Dasturxon to'la bo'lsin, mehmonlar uyalmasin :smile:
> Oyijon, stolda joy qolmadi
< Unda yana bitta stol qo'yamiz :smile:
""", """
— Мадинаджон, что приготовила для гостей?
— Плов, самсу, манты, чучвару, салат, торт
— Хорошо. А ещё?
— Ещё?! 👀
— Дастархан должен быть полным, чтобы гостям не было неловко 🙂
— Мама, на столе места не осталось
— Тогда поставим ещё один стол 🙂
""", hero="madina")

chat("uz_oyi_dieta", "Oyijon", "O", "oyi", "Oyijon: «Soat 5:50 da osh tayyor» 😂 Yozishma · Переписка с мамой", """
< Ozib ketibsan, bolam. Ovqat yeyapsanmi?
> Oyi, men dietadaman
< Nima?!
> Kechqurun soat 6 dan keyin ovqat yemayman
< Unda osh soat 5:50 da tayyor bo'ladi :smile:
""", """
— Похудел ты, сынок. Ешь вообще?
— Мам, я на диете
— Что?!
— После 6 вечера не ем
— Тогда плов будет готов в 5:50 🙂
""", hero="sardor")

chat("uz_aka_qarz", "Ukam", "U", "aka", "Ukam: «Aka, ozgina qarz berib turing» 😂 Yozishma · Переписка с братом", """
< Aka, 100 ming qarz berib turing
> Nimaga?
< Qizni kafega olib boraman :love:
> O'tgan oy ham shunday deding
< O'sha qiz bilan uylanmoqchiman-da :smile:
> Demak, to'yingga ham men pul beraman :sweat:
""", """
— Брат, одолжи 100 тысяч
— Зачем?
— Девушку в кафе поведу 😍
— В прошлом месяце ты то же самое говорил
— Так я на ней жениться хочу 🙂
— Значит, на свадьбу тоже я деньги дам 😅
""", hero="jasur")

chat("uz_xotin_dostlar", "Xotinim", "X", "xotin", "Xotinim: «Mehmonlar keladi, uyni yig'ishtiring» 😂 Yozishma · Переписка с женой", """
< 1 soatdan keyin mehmonlar keladi
> Xo'p
< Uyni yig'ishtiring, idishlarni yuving, gilamni changyutgichlang
> Mehmonlar kim?
< Sizning o'rtoqlaringiz :smile:
> Unda ular kelmasin :sweat:
""", """
— Через час придут гости
— Хорошо
— Убери дом, помой посуду, пропылесось ковёр
— А гости кто?
— Твои друзья 🙂
— Тогда пусть не приходят 😅
""", hero="jasur")

chat("uz_boshliq_kech", "Boshlig'im", "B", "boshliq", "Boshlig'im: «Bitta kichik iltimos» 😂 Yozishma · Переписка с начальником", """
< Uxlamadingmi?
> Yo'q hali
< Bitta kichik iltimos bor :smile:
> Eshitaman
< Ertaga ertalabgacha hisobot
> Necha bet?
< 50 bet :smile:
> Endi umuman uxlamayman :sweat:
""", """
— Не спишь?
— Ещё нет
— Есть одна маленькая просьба 🙂
— Слушаю
— Отчёт к утру
— Сколько страниц?
— 50 страниц 🙂
— Теперь вообще не усну 😅
""", hero="jasur")

chat("uz_qoshni_parma", "Qo'shni aka", "Q", "qoshni", "Qo'shni: «Ertaga ozgina shovqin bo'ladi» 😂 Yozishma · Переписка с соседом", """
< Assalomu alaykum. Ertaga ozgina shovqin bo'ladi
> Qachon?
< Ertalab soat 7 da. Ozgina parma
> Ertaga yakshanba-ku :eyes:
< Ish kunlari men ishdaman-da :smile:
> Unda biz ham chiqib yordam beramiz, tezroq tugaydi :sweat:
""", """
— Здравствуйте. Завтра будет немного шумно
— Во сколько?
— В 7 утра. Немного дрель
— Завтра же воскресенье 👀
— В будни я на работе 🙂
— Тогда мы выйдем помочь — быстрее закончим 😅
""")

chat("uz_dada_futbol", "Dadam", "D", "dada", "Dadam: «Bugun futbol, erta kel» 😂 Yozishma · Переписка с папой", """
< Bugun futbol bor, ertaroq kel
> Kim o'ynayapti?
< Paxtakor :smile:
> Dada, men Bunyodkorga muxlisman
< Unda televizor yo'q :smile:
> Hozirdan Paxtakorga muxlisman :sweat:
""", """
— Сегодня футбол, приходи пораньше
— Кто играет?
— «Пахтакор» 🙂
— Пап, я болею за «Бунёдкор»
— Тогда телевизора нет 🙂
— С этой минуты болею за «Пахтакор» 😅
""", hero="sardor")

chat("uz_sevgi_tanla", "Sevgilim", "S", "sevgi", "Sevgilim: «Sen tanla» 😂 Yozishma · Переписка с любимой", """
< Qayerda ovqatlanamiz?
> Sen tanla
< Yo'q, sen tanla
> Lag'mon?
< Yo'q
> Shashlik?
< Yo'q
> Unda sen tanla :sweat:
< Sen tanla dedim-ku! :angry:
""", """
— Где поедим?
— Выбирай ты
— Нет, ты выбирай
— Лагман?
— Нет
— Шашлык?
— Нет
— Тогда выбирай ты 😅
— Я же сказала: выбирай ты! 😠
""", hero="sardor")

chat("uz_xotin_vazifa", "Xotinim", "X", "xotin", "Xotinim: «Bolalarga uy vazifasini qilib bering» 😂 Yozishma · Переписка с женой", """
< O'g'lingizning uy vazifasini qilib bering
> Qaysi fan?
< Matematika, 5-sinf
> Oson :smile:
< Ustoz yozdi: ikkala javob ham xato :eyes:
> Men 5-sinfni 20 yil oldin bitirganman :sweat:
""", """
— Сделай с сыном домашку
— По какому предмету?
— Математика, 5 класс
— Легко 🙂
— Учительница написала: оба ответа неверные 👀
— Я 5 класс закончил 20 лет назад 😅
""", hero="jasur")

chat("uz_guruh_ustoz", "Ota-onalar guruhi", "O", "guruh", "Ota-onalar guruhi: «Uy vazifasi — oila daraxti» 😂 Yozishma · Родительский чат", """
<Ustoz> Hurmatli ota-onalar! Bugun bolalarga uy vazifasi berdim
<Dilnoza opa> Qanaqa vazifa?
<Ustoz> «Oila daraxti» — rasm va hikoya
<Bekzod aka> Ertagacha?
<Ustoz> Ha
> Buni yana biz qilamizmi? :sweat:
<Ustoz> Har doimgidek :smile:
""", """
Учительница: — Уважаемые родители! Сегодня задала детям домашнее задание
Дильноза: — Какое задание?
Учительница: — «Семейное древо» — рисунок и рассказ
Бекзод: — К завтра?
Учительница: — Да
Я: — Это опять мы делаем? 😅
Учительница: — Как всегда 🙂
""", status="28 a'zo")

chat("uz_dost_mashina", "Do'stim", "D", "dost", "Do'stim: «Mashinangni bir kunga ber» 😂 Yozishma · Переписка с другом", """
< Mashinangni bir kunga berib tur
> Nimaga?
< Sovchilikka boraman :love:
> Mayli. Ehtiyot bo'l
< Sovchilik zo'r o'tdi!
> Qiz rozi bo'ldimi?
< Qiz menga tegadi. Otasi mashinangni so'rayapti :sweat:
""", """
— Дай машину на один день
— Зачем?
— Еду свататься 😍
— Ладно. Аккуратно
— Сватовство прошло отлично!
— Девушка согласилась?
— Девушка выходит за меня. А её отец просит твою машину 😅
""", hero="jasur")

chat("uz_buvi_telegram", "Buvijon", "B", "buvi", "Buvijon: «Men Telegramga kirdim!» 😂 Yozishma · Переписка с бабушкой", """
< Sardorjon, men Telegramga kirdim! :smile:
> Zo'r, buvijon!
< Hamma qarindoshlarga yozib chiqdim
> Nima deb?
< «Nabiram hali uylanmagan, qiz qidiryapmiz»
> Buvi! :eyes:
< Allaqachon 3 ta javob keldi :love:
""", """
— Сардорджон, я зашла в Телеграм! 🙂
— Здорово, бабуль!
— Написала всем родственникам
— Что написала?
— «Внук ещё не женат, ищем невесту»
— Бабуль! 👀
— Уже пришло 3 ответа 😍
""", hero="sardor")

chat("uz_taksi_chorsu", "Taksi", "T", "taksi", "Taksi: «Boshqa yo'ldan boraymi?» 😂 Yozishma · Переписка с таксистом", """
< Yo'l tirband. Boshqa yo'ldan boraymi?
> Mayli, tezroq bo'lsa bo'ldi
< Yetib keldik :smile:
> Bu Chilonzor-ku
> Men Chorsuga degandim :eyes:
< Chorsu tomon tirband edi-da :smile:
""", """
— Пробка. Поехать другой дорогой?
— Давайте, лишь бы быстрее
— Приехали 🙂
— Это же Чиланзар
— Я говорил Чорсу 👀
— Так в сторону Чорсу пробка была 🙂
""")

chat("uz_opa_koylak", "Opam", "O", "opa", "Opam: «Ko'ylagingni olsam bo'ladimi?» 😂 Yozishma · Переписка с сестрой", """
< Ko'k ko'ylagingni olsam bo'ladimi?
> Yo'q, uni bugun o'zim kiyaman
< Kechirasan :sweat:
> Nima?
< Allaqachon kiyib chiqib ketdim :love:
""", """
— Можно взять твоё синее платье?
— Нет, я его сегодня сама надену
— Прости 😅
— Что?
— Я уже в нём ушла 😍
""")

chat("uz_xotin_qozon", "Xotinim", "X", "xotin", "Xotinim: «Bu sovg'ami?!» 😂 Yozishma · Переписка с женой", """
< Tug'ilgan kunimga nima sovg'a qilasiz?
> Sirligicha qolsin :smile:
< :photo:
< Qozon?! :angry:
> Osh qilishni yaxshi ko'rasan-ku :love:
< Mayli. Endi oshni siz qilasiz :angry:
""", """
— Что подаришь мне на день рождения?
— Пусть будет сюрприз 🙂
— 📷
— Казан?! 😠
— Ты же любишь готовить плов 😍
— Ладно. Теперь плов готовишь ты 😠
""", hero="jasur")

chat("uz_guruh_ovoz", "Oila guruhi", "O", "guruh", "Oila guruhi: «7 daqiqalik ovozli xabar» 😂 Yozishma · Семейный чат", """
<Oyim> [voice 7:12]
<Akam> Oyi, 7 daqiqa?! :eyes:
<Oyim> Qisqasini yozaymi?
<Akam> Ha, iltimos
<Oyim> Shanba kuni hamma bizga keladi
<Akam> Shu 7 daqiqami? :sweat:
<Oyim> Qolgani — kim nima olib kelishi :smile:
""", """
Мама: [голосовое 7:12]
Брат: — Мам, 7 минут?! 👀
Мама: — Написать коротко?
Брат: — Да, пожалуйста
Мама: — В субботу все приходят к нам
Брат: — И это 7 минут? 😅
Мама: — Остальное — кто что приносит 🙂
""")

chat("uz_dost_toylar", "Do'stim", "D", "dost", "Do'stim: «Shanba kuni 3 ta to'y» 😂 Yozishma · Переписка с другом", """
< Shanba kuni 3 ta to'y bor
> Hammasiga borasanmi?
< Ha. Birinchisida osh, ikkinchisida shashlik, uchinchisida tort :love:
> Sen to'yga emas, ovqatga boryapsan :rofl:
< Kuyovlarni ham tabriklayman :smile:
""", """
— В субботу 3 свадьбы
— На все пойдёшь?
— Да. На первой плов, на второй шашлык, на третьей торт 😍
— Ты не на свадьбу идёшь, а на еду 🤣
— Женихов тоже поздравлю 🙂
""", hero="jasur")

chat("uz_kelin_erta", "Qaynonam", "Q", "qaynona", "Qaynonam: «Soat necha bo'ldi, kelin?» 😂 Yozishma · Свекровь и невестка", """
< Madinajon, soat necha bo'ldi?
> 7 bo'ldi, oyijon
< Men 5 da turib hovlini supurdim
> Men ham turganman :smile:
< Unda nega nonushta yo'q?
> Hozir, 5 daqiqada :sweat:
""", """
— Мадинаджон, который час?
— 7, мама
— Я в 5 встала и подмела двор
— Я тоже уже встала 🙂
— Тогда почему нет завтрака?
— Сейчас, через 5 минут 😅
""", at=(7, 0))

chat("uz_oyi_instagram", "Oyijon", "O", "oyi", "Oyijon: «Instagramdagi qiz kim?» 😂 Yozishma · Переписка с мамой", """
< Instagramingdagi qiz kim?
> Qaysi qiz?
< Rasmda yoningda turgan
> Oyi, u hamkasbim
< Uni ham mehmonga chaqir :smile:
> Oyi, u turmushga chiqqan :sweat:
< Unda dugonasi bormi? :smile:
""", """
— Кто эта девушка в твоём Инстаграме?
— Какая девушка?
— Которая на фото рядом с тобой
— Мам, это коллега
— Её тоже позови в гости 🙂
— Мам, она замужем 😅
— Тогда, может, у неё есть подружка? 🙂
""", hero="madina")

chat("uz_dada_ish", "Dadam", "D", "dada", "Dadam: «Yaxshi» ❤️ Yozishma · Переписка с папой", """
> Dada, meni ishga olishdi!
< Yaxshi
> Katta kompaniya!
< Yaxshi
> Maoshi ham yaxshi :smile:
< Yaxshi
< …
< Bugun kechqurun hamma qarindoshlarni oshga chaqirdim :heart:
""", """
— Пап, меня взяли на работу!
— Хорошо
— Большая компания!
— Хорошо
— И зарплата хорошая 🙂
— Хорошо
— …
— Сегодня вечером позвал всех родственников на плов ❤️
""", hero="sardor")

chat("uz_guruh_kalit", "Oila guruhi", "O", "guruh", "Oila guruhi: «Mashina kalitini kim oldi?» 😂 Yozishma · Семейный чат", """
<Dadam> Mashina kalitini kim oldi?
<Oyim> Men emas
<Akam> Men ishdaman
<Ukam> Men… haydashni o'rganyapman :sweat:
<Dadam> Qayerdasan?!
<Ukam> Hovlida. Darvozaga ozgina tegib ketdim
<Ukam> Oyi, dadamga aytmang
<Dadam> Men ham shu guruhdaman :angry:
""", """
Папа: — Кто взял ключи от машины?
Мама: — Не я
Брат: — Я на работе
Младший: — Я… учусь водить 😅
Папа: — Где ты?!
Младший: — Во дворе. Немножко задел ворота
Младший: — Мам, папе не говорите
Папа: — Я тоже в этом чате 😠
""", hero="sardor")

ORDER += [
    # 17.12
    "uz_guruh_bayram", "uz_oyi_moskva", "uz_xotin_parol",
    # 18.12
    "uz_sevgi_sovga", "uz_qaynona_rang", "uz_dada_pitsa",
    # 19.12
    "uz_dost_sartarosh", "uz_buvi_caps", "uz_guruh_gul",
    # 20.12
    "uz_kelin_dasturxon", "uz_oyi_dieta", "uz_aka_qarz",
    # 21.12
    "uz_xotin_dostlar", "uz_boshliq_kech", "uz_qoshni_parma",
    # 22.12
    "uz_dada_futbol", "uz_sevgi_tanla", "uz_guruh_ustoz",
    # 23.12
    "uz_xotin_vazifa", "uz_dost_mashina", "uz_buvi_telegram",
    # 24.12
    "uz_taksi_chorsu", "uz_opa_koylak", "uz_xotin_qozon",
    # 25.12
    "uz_guruh_ovoz", "uz_dost_toylar", "uz_kelin_erta",
    # 26.12
    "uz_oyi_instagram", "uz_dada_ish", "uz_guruh_kalit",
]

# ───────────── партия 3: 27.12–05.01 (Новый год) ─────────────

chat("uz_oyi_shapka", "Oyijon", "O", "oyi", "Oyijon: «Shapkangni kiy» 😂 Yozishma · Переписка с мамой", """
< Bolam, shapkangni kiydingmi?
> Oyi, havo plyus 10
< Televizorda qor yog'yapti deyishdi
> Qayerda?
< Moskvada
> Oyi, men Toshkentdaman-ku :sweat:
< Baribir kiy, ehtiyot shart :smile:
""", """
— Сынок, шапку надел?
— Мам, на улице плюс 10
— По телевизору сказали, что идёт снег
— Где?
— В Москве
— Мам, я же в Ташкенте 😅
— Всё равно надень, на всякий случай 🙂
""")

chat("uz_dost_yoldaman", "Do'stim", "D", "dost", "Do'stim: «Yo'ldaman» 😂 Yozishma · Переписка с другом", """
> Qayerdasan?
< Yo'ldaman
> Qaysi yo'lda?
< Uydan chiqyapman
> Hali uydamisan?! :angry:
< Kurtkamni kiyyapman :sweat:
> Yarim soatdan beri «yo'ldaman» deysan
< Yo'l — bu holat :smile:
""", """
— Ты где?
— В пути
— На какой дороге?
— Выхожу из дома
— Ты ещё дома?! 😠
— Куртку надеваю 😅
— Ты уже полчаса пишешь «в пути»
— Путь — это состояние души 🙂
""", jumps={6: 30})

chat("uz_kelin_belgi", "Qaynonam", "Q", "qaynona", "Qaynonam: «Nega meni belgilamading?» 😂 Yozishma · Свекровь и невестка", """
< Madinajon, Instagramdagi rasmingni ko'rdim
> Yoqdimi, oyijon? :love:
< Yoqdi
< Lekin nega meni belgilamading?
> Siz rasmda yo'q edingiz-ku :sweat:
< Shuning uchun ham :angry:
""", """
— Мадинаджон, видела твою фотку в Инстаграме
— Понравилась, мама? 😍
— Понравилась
— Но почему ты меня не отметила?
— Так вас же нет на фото 😅
— Вот именно 😠
""", hero="jasur")

chat("uz_xotin_ok", "Xotinim", "X", "xotin", "Xotinim: «Ok?!» 😂 Yozishma · Переписка с женой", """
< Sizni sevaman :heart:
> Ok
< Ok?! :angry:
> Men ham seni sevaman :love: :love:
< Kech qoldingiz
> Gul olib kelaymi?
< Gul va tort :cake:
""", """
— Я тебя люблю ❤️
— Ок
— Ок?! 😠
— Я тоже тебя люблю 😍😍
— Поздно
— Принести цветы?
— Цветы и торт 🎂
""", hero="madina")

chat("uz_uka_ps", "Ukam", "U", "aka", "Ukam: «Yangi yilga PlayStation» 😂 Yozishma · Переписка с братом", """
< Aka, Yangi yilga menga PlayStation olib berasizmi?
> Baholaring qanday?
< …
< Yangi yildan keyin yaxshi bo'ladi :smile:
> Unda PlayStation ham Yangi yildan keyin :smile:
""", """
— Брат, купишь мне на Новый год PlayStation?
— Как оценки?
— …
— После Нового года станут хорошими 🙂
— Тогда и PlayStation после Нового года 🙂
""", hero="jasur")

chat("uz_qoshni_stul", "Qo'shni opa", "Q", "qoshni", "Qo'shni: «Ozgina stul kerak edi» 😂 Yozishma · Переписка с соседкой", """
< Qo'shnijon, to'yga 20 ta stul kerak edi
> Mayli, olib chiqamiz
< Yana dasturxon, qozon, piyolalar ham :smile:
> Xo'p
< Va o'zingiz ham keling
> Mehmonga? :love:
< Yo'q, ishlashga :smile:
""", """
— Соседушка, на свадьбу надо 20 стульев
— Хорошо, вынесем
— И ещё скатерть, казан и пиалы 🙂
— Хорошо
— И сами приходите
— В гости? 😍
— Нет, работать 🙂
""", hero="jasur")

chat("uz_dada_archa", "Dadam", "D", "dada", "Dadam: «Archa oldim» 😂 Yozishma · Переписка с папой", """
< Yangi yilga archa oldim :smile:
< :photo:
> Dada, bu juda kichkina-ku :eyes:
< Narxi katta edi :sweat:
""", """
— Купил ёлку к Новому году 🙂
— 📷
— Пап, она же совсем маленькая 👀
— Зато цена была большая 😅
""", hero="sardor")

chat("uz_oyi_bilet", "Oyijon", "O", "oyi", "Oyijon: «Yangi yilga kelasanmi?» ❤️ Yozishma · Переписка с мамой", """
< Yangi yilga kelasanmi, bolam?
> Oyi, ishim juda ko'p
< Qo'shnining o'g'li ham Koreyadan keladi
> …Mayli, men ham kelaman
< Biletingni allaqachon olib qo'ydim :heart:
""", """
— Приедешь на Новый год, сынок?
— Мам, у меня очень много работы
— Соседский сын тоже из Кореи приезжает
— …Ладно, я тоже приеду
— Я тебе уже купила билет ❤️
""")

chat("uz_qaynona_3kun", "Qaynonam", "Q", "qaynona", "Qaynonam: «Qaysi kuni kelasizlar?» 😂 Yozishma · Зять и тёща", """
< Kuyov bola, Yangi yilda qaysi kuni kelasizlar?
> 1-yanvarda, oyijon
< Yaxshi. 31-da ham kelinglar
> Ikkalasida ham?
< 2-sida ham :smile:
> Oyijon, bu 3 kun-ku :eyes:
< Uzoqdan kelasizlar, charchab qolasizlar-da :smile:
""", """
— Зятёк, в какой день на Новый год приедете?
— 1 января, мама
— Хорошо. И 31-го приезжайте
— И туда, и туда?
— И 2-го тоже 🙂
— Мама, это же 3 дня 👀
— Вы же издалека, устанете 🙂
""", hero="jasur")

chat("uz_xotin_olivye", "Xotinim", "X", "xotin", "Xotinim: «5 kilo kartoshka oling» 😂 Yozishma · Переписка с женой", """
< Olivye uchun 5 kilo kartoshka oling
> 5 kilo?! :eyes:
< Mehmonlar ko'p keladi
> Qancha mehmon?
< Sizning qarindoshlaringiz :smile:
> Unda 10 kilo olaman :sweat:
""", """
— Купи 5 кило картошки для оливье
— 5 кило?! 👀
— Гостей много придёт
— Сколько гостей?
— Твои родственники 🙂
— Тогда возьму 10 кило 😅
""", hero="jasur")

chat("uz_buvi_tabrik", "Buvijon", "B", "buvi", "Buvijon: «Yangi yil bilan!» ❤️ Yozishma · Переписка с бабушкой", """
< Sardorjon, Yangi yil bilan! :tree:
> Buvijon, bugun 30-dekabr-ku :smile:
< Bilaman
< Ertaga internet ishlamay qolsa-chi?
< Birinchi bo'lib men tabriklashim kerak :heart:
""", """
— Сардорджон, с Новым годом! 🌲
— Бабуль, сегодня же 30 декабря 🙂
— Знаю
— А вдруг завтра интернет не будет работать?
— Я должна поздравить первой ❤️
""", hero="sardor")

chat("uz_guruh_menyu", "Oila guruhi", "O", "guruh", "Oila guruhi: «Yangi yilda nima pishiramiz?» 😂 Yozishma · Семейный чат", """
<Oyim> Yangi yilda nima pishiramiz?
<Dadam> Osh
<Akam> Shashlik
<Singlim> Pitsa :love:
<Oyim> Yaxshi. Osh, shashlik va pitsa. Kim pishiradi?
<Oyim> …
<Oyim> Hammangiz jim bo'lib qoldingiz :smile:
""", """
Мама: — Что приготовим на Новый год?
Папа: — Плов
Брат: — Шашлык
Сестрёнка: — Пиццу 😍
Мама: — Хорошо. Плов, шашлык и пицца. Кто готовит?
Мама: — …
Мама: — Что-то вы все замолчали 🙂
""")

chat("uz_boshliq_sovga", "Boshlig'im", "B", "boshliq", "Boshlig'im: «Hammaga sovg'a bor» 😂 Yozishma · Переписка с начальником", """
< Hammangizni Yangi yil bilan tabriklayman! :tree:
> Rahmat, sizni ham!
< Hammaga sovg'a bor :smile:
> Qanaqa sovg'a? :love:
< 2-yanvarda ishga chiqasizlar :smile:
""", """
— Поздравляю всех с Новым годом! 🌲
— Спасибо, и вас!
— Всем есть подарок 🙂
— Какой подарок? 😍
— 2 января выходите на работу 🙂
""", hero="jasur")

chat("uz_guruh_31", "Oila guruhi", "O", "guruh", "Oila guruhi: «Soat 12 da hamma uyda bo'lsin» 😂 Yozishma · Семейный чат", """
<Oyim> Soat 12 da hamma uyda bo'lsin!
<Akam> Men 12:05 da kelaman
<Oyim> Nimaga?
<Akam> Soat 12 gacha taksi ikki baravar qimmat :sweat:
<Dadam> Men olib ketaman
<Akam> Dada, mashinada benzin yo'q
<Dadam> Unda piyoda kel :smile:
""", """
Мама: — В 12 все должны быть дома!
Брат: — Я приду в 12:05
Мама: — Почему?
Брат: — До 12 такси в два раза дороже 😅
Папа: — Я тебя заберу
Брат: — Пап, в машине нет бензина
Папа: — Тогда приходи пешком 🙂
""")

chat("uz_dost_kompaniya", "Do'stim", "D", "dost", "Do'stim: «Katta kompaniya bo'ladi» 😂 Yozishma · Переписка с другом", """
< Yangi yilni qayerda kutasan?
> Uyda, oilam bilan
< Bizga kel, katta kompaniya bo'ladi! :love:
> Qancha kishi?
< Hozircha 3 kishi
< Sen kelsang — 4 :smile:
""", """
— Где Новый год встречаешь?
— Дома, с семьёй
— Приходи к нам, будет большая компания! 😍
— Сколько человек?
— Пока трое
— Придёшь ты — будет четверо 🙂
""", hero="jasur")

chat("uz_dada_salyut", "Dadam", "D", "dada", "Dadam: «Ozgina salyut oldim» 😂 Yozishma · Переписка с папой", """
< Yangi yilga ozgina salyut oldim :smile:
> Qancha?
< :photo:
> Dada, bu butun do'kon-ku :eyes:
< Qo'shnilar ham ko'rib qolsin :smile:
""", """
— Купил на Новый год немного салюта 🙂
— Сколько?
— 📷
— Пап, это же целый магазин 👀
— Пусть и соседи посмотрят 🙂
""", hero="sardor")

chat("uz_sevgi_tilak", "Sevgilim", "S", "sevgi", "Sevgilim: «Qanday tilak qilding?» 😂 Yozishma · Переписка с любимой", """
< Yangi yilda qanday tilak qilding?
> Sen bilan birga bo'lishni :love:
< Rostdanmi? :heart:
> Ha
> Va yangi telefon :sweat:
""", """
— Какое желание загадал на Новый год?
— Быть с тобой 😍
— Правда? ❤️
— Да
— И новый телефон 😅
""", hero="sardor")

chat("uz_guruh_rasm", "Oila guruhi", "O", "guruh", "Oila guruhi: «Rasm chiroyli chiqibdi» 😂 Yozishma · Семейный чат", """
<Oyim> :photo:
<Oyim> Yangi yildagi rasm :heart:
<Akam> Men ko'zimni yumib qolibman :sweat:
<Singlim> Meni yarmim ko'rinyapti :angry:
<Dadam> Men chiroyli chiqibman :smile:
<Oyim> Unda shu rasmni devorga osamiz :smile:
""", """
Мама: — 📷
Мама: — Фото с Нового года ❤️
Брат: — Я тут с закрытыми глазами 😅
Сестрёнка: — Меня видно только наполовину 😠
Папа: — А я красиво вышел 🙂
Мама: — Тогда это фото и повесим на стену 🙂
""")

chat("uz_oyi_qoldi", "Oyijon", "O", "oyi", "Oyijon: «Ovqat qoldi, olib ket» 😂 Yozishma · Переписка с мамой", """
< Sardor, Yangi yildan osh qoldi. Kelib olib ket
> Oyi, 3 kundan beri osh yeyapman :sweat:
< Somsa, manti, salat ham bor :heart:
> Sizda doim ovqat ortib qoladi
< Chunki men doim ko'p qilaman :smile:
""", """
— Сардор, с Нового года остался плов. Приезжай, забери
— Мам, я уже 3 дня ем плов 😅
— Ещё самса, манты и салат есть ❤️
— У вас всегда еда остаётся
— Потому что я всегда готовлю много 🙂
""", hero="sardor")

chat("uz_taksi_2", "Taksi", "T", "taksi", "Taksi: «2 daqiqada yetib boraman» 😂 Yozishma · Переписка с таксистом", """
< 2 daqiqada yetib boraman
> Yaxshi
> Qayerdasiz? 20 daqiqa bo'ldi
< 2 daqiqada yetib boraman :smile:
> Buni 20 daqiqa oldin ham yozgandingiz :angry:
< Yo'l tirband-da :sweat:
""", """
— Буду через 2 минуты
— Хорошо
— Вы где? Прошло 20 минут
— Буду через 2 минуты 🙂
— Вы это писали 20 минут назад 😠
— Так пробки же 😅
""", jumps={2: 20})

chat("uz_xotin_idish", "Xotinim", "X", "xotin", "Xotinim: «Bugun idishni kim yuvadi?» 😂 Yozishma · Переписка с женой", """
> Bugun idishni kim yuvadi?
< Siz :smile:
> Kecha ham men yuvdim
< Kecha men ovqat qildim
> Bugun-chi?
< Bugun ham men qilaman. Siz yuvasiz :smile:
> Bu adolatdan emas :sweat:
< Unda ertaga ovqatni siz qilasiz :smile:
> Idishni yuvdim :ok:
""", """
— Кто сегодня моет посуду?
— Ты 🙂
— Вчера тоже я мыл
— Вчера я готовила
— А сегодня?
— И сегодня я готовлю. Ты моешь 🙂
— Это нечестно 😅
— Тогда завтра готовишь ты 🙂
— Посуду помыл 👌
""", hero="jasur")

chat("uz_kuyov_osh", "Qaynonam", "Q", "qaynona", "Qaynonam: «Osh sizga, kuyov bola» 😂 Yozishma · Зять и тёща", """
< Kuyov bola, shanba kuni mehmonlar keladi. Osh sizga :smile:
> Xo'p, oyijon. Necha kishi?
< Ozgina. 50 kishi
> 50?! :eyes:
< Qozon katta, siz ham katta yigitsiz :smile:
""", """
— Зятёк, в субботу гости придут. Плов на тебе 🙂
— Хорошо, мама. Сколько человек?
— Немного. 50 человек
— 50?! 👀
— Казан большой, и ты парень большой 🙂
""", hero="jasur")

chat("uz_buvi_retsept", "Buvijon", "B", "buvi", "Buvijon: «Oshning retsepti» ❤️ Yozishma · Переписка с бабушкой", """
> Buvijon, oshning retseptini yozib bering
< Go'shtni ol, ozgina
> Qancha?
< Ko'zing bilan chamala
> Guruch-chi?
< Yuraging bilan chamala :heart:
> Buvi, bu retsept emas :sweat:
< Osh retsept bilan emas, mehr bilan qilinadi :smile:
""", """
— Бабуль, напишите рецепт плова
— Бери мясо, немножко
— Сколько?
— На глаз
— А рис?
— На сердце ❤️
— Бабуль, это не рецепт 😅
— Плов делают не по рецепту, а с любовью 🙂
""", hero="sardor")

chat("uz_oyi_soat11", "Oyijon", "O", "oyi", "Oyijon: «Soat 11 bo'ldi!» 😂 Yozishma · Переписка с мамой", """
< Qayerdasan?
> Do'stlarim bilan, oyi
< Soat 11 bo'ldi!
> Oyi, men 35 yoshdaman :sweat:
< Bilaman. Uyga kel, ertaga ishing bor :smile:
""", """
— Ты где?
— С друзьями, мам
— Уже 11 часов!
— Мам, мне 35 лет 😅
— Знаю. Иди домой, завтра на работу 🙂
""", at=(23, 0))

chat("uz_dost_variant", "Do'stim", "D", "dost", "Do'stim: «Javoblarni yubor» 😂 Yozishma · Переписка с другом", """
< Imtihondaman. Javoblarni yubor! :pray:
> Mana: 1-B, 2-A, 3-D, 4-C
< Rahmat, do'stim! :love:
< …
< Sen A variantmiding? :eyes:
> Ha
< Men B variantman :sweat:
""", """
— Я на экзамене. Скинь ответы! 🙏
— Вот: 1-Б, 2-А, 3-Г, 4-В
— Спасибо, друг! 😍
— …
— А у тебя был вариант А? 👀
— Да
— А у меня вариант Б 😅
""", hero="sardor")

chat("uz_xotin_kuyov", "Xotinim", "X", "xotin", "Xotinim: «Oyim sizni maqtadilar» 😂 Yozishma · Переписка с женой", """
< Oyim aytdilar: siz yaxshi kuyov ekansiz :smile:
> Rostdanmi? :love:
< Ha
< Shuning uchun shanba kuni ularga yordamga borasiz :smile:
> Bilardim :sweat:
""", """
— Мама сказала, что ты хороший зять 🙂
— Правда? 😍
— Да
— Поэтому в субботу поедешь к ним помогать 🙂
— Так и знал 😅
""", hero="sardor")

chat("uz_buvi_internet", "Buvijon", "B", "buvi", "Buvijon: «Internet qachon keladi?» 😂 Yozishma · Переписка с бабушкой", """
< Sardorjon, internetga pul to'ladim
> Barakalla, buvijon :smile:
< Endi internet uyga qachon keladi?
> Allaqachon keldi
< Eshikni ochib qo'yibman, hech kim kelmadi-ku :think:
""", """
— Сардорджон, я заплатила за интернет
— Молодец, бабуль 🙂
— А когда интернет придёт домой?
— Он уже пришёл
— Я дверь открыла — никто не приходил 🤔
""", hero="jasur")

chat("uz_xotin_mashina", "Xotinim", "X", "xotin", "Xotinim: «Ustun o'zi keldi» 😂 Yozishma · Переписка с женой", """
> Mashinani kim tirnadi?
< Qaysi mashinani?
> Bizning mashinani
< Bizda boshqa mashina bormi?
> Yo'q
< Unda bilmayman :smile:
> Kecha mashinani sen hayding
< Ustun o'zi yaqinlashib keldi :sweat:
""", """
— Кто поцарапал машину?
— Какую машину?
— Нашу машину
— А у нас есть другая машина?
— Нет
— Тогда не знаю 🙂
— Вчера машину водила ты
— Столб сам подъехал 😅
""", hero="sardor")

chat("uz_oyi_sovchi", "Oyijon", "O", "oyi", "Oyijon: «Shanba kuni sovchilar keladi» 😂 Yozishma · Переписка с мамой", """
< Qizim, shanba kuni sovchilar keladi
> Kimga, oyi?
< Senga :smile:
> Oyi, men o'qishimni bitirmoqchiman
< Bitirasan. Kuyov ham o'qigan yigit
> Qayerda o'qigan?
< Bilmadim. Lekin rasmida ko'zoynak taqqan :smile:
""", """
— Доченька, в субботу придут сваты
— К кому, мам?
— К тебе 🙂
— Мам, я хочу закончить учёбу
— Закончишь. Жених тоже образованный
— Где он учился?
— Не знаю. Но на фото он в очках 🙂
""", hero="jasur")

chat("uz_sevgi_oylash", "Sevgilim", "S", "sevgi", "Sevgilim: «Nega 3 soat javob bermading?» 😂 Yozishma · Переписка с любимой", """
< Nima qilyapsan?
> Seni o'ylayapman :love:
< Rostdanmi?
> Ha
< Unda nega 3 soat javob bermading? :angry:
> Juda chuqur o'yladim :sweat:
""", """
— Что делаешь?
— Думаю о тебе 😍
— Правда?
— Да
— Тогда почему 3 часа не отвечал? 😠
— Очень глубоко задумался 😅
""", jumps={1: 180})

ORDER += [
    # 27.12
    "uz_oyi_shapka", "uz_dost_yoldaman", "uz_kelin_belgi",
    # 28.12
    "uz_xotin_ok", "uz_uka_ps", "uz_qoshni_stul",
    # 29.12
    "uz_dada_archa", "uz_oyi_bilet", "uz_qaynona_3kun",
    # 30.12
    "uz_xotin_olivye", "uz_buvi_tabrik", "uz_guruh_menyu",
    # 31.12
    "uz_boshliq_sovga", "uz_guruh_31", "uz_dost_kompaniya",
    # 01.01
    "uz_dada_salyut", "uz_sevgi_tilak", "uz_guruh_rasm",
    # 02.01
    "uz_oyi_qoldi", "uz_taksi_2", "uz_xotin_idish",
    # 03.01
    "uz_kuyov_osh", "uz_buvi_retsept", "uz_oyi_soat11",
    # 04.01
    "uz_dost_variant", "uz_xotin_kuyov", "uz_buvi_internet",
    # 05.01
    "uz_xotin_mashina", "uz_oyi_sovchi", "uz_sevgi_oylash",
]

# 08.12.2026 — окна дат: праздничные переписки выходят только в свои дни (4 в день очередь идёт быстрее, без окон
# новогодние вышли бы раньше 25.12). Ключ: (с "ММ-ДД", по "ММ-ДД"); окно через Новый год — «12-31»…«01-02».
# Вне окна переписка ждёт; окно прошло — пропускается. Остальные — в любой день, по порядку ORDER.
WIN = {
    "uz_guruh_bayram": ("12-08", "12-28"), "uz_sevgi_sovga": ("12-08", "12-30"), "uz_uka_ps": ("12-10", "12-30"),
    "uz_oyi_bilet": ("12-15", "12-29"), "uz_dada_archa": ("12-20", "12-30"), "uz_qaynona_3kun": ("12-22", "12-30"),
    "uz_boshliq_sovga": ("12-22", "12-30"), "uz_dost_kompaniya": ("12-24", "12-31"), "uz_guruh_menyu": ("12-25", "12-31"),
    "uz_xotin_olivye": ("12-27", "12-31"), "uz_guruh_31": ("12-30", "12-31"), "uz_dada_salyut": ("12-30", "01-02"),
    "uz_buvi_tabrik": ("12-30", "01-02"), "uz_sevgi_tilak": ("12-31", "01-03"), "uz_guruh_rasm": ("01-01", "01-05"),
    "uz_oyi_qoldi": ("01-01", "01-06"),
}


# ───────────── партия 4 (08.12.2026): голосовые, звонки, удалённые, стикеры, картинки; вежливое «Вы» ─────────────
# Правила обращения: жена → мужу «Вы»; тёща → зятю «Вы»; невестка → свекрови «Вы»; дети → родителям без «ты»;
# старшие → младшим «ты» можно. Картинки — brand/photos ветки quotes (нарисованные «скриншоты», людей нет).

chat("uz_oyi_ovozli", "Oyijon", "O", "oyi", "Oyijon: 3 ta ovozli xabar 😂 Yozishma · Мама и голосовые", """
< [voice 4:37]
< [voice 3:52]
< [voice 5:10]
> Oyi, men ishdaman. Yozib yuboring :pray:
< Yozish qiyin, bolam
< [voice 0:03]
> Bu nima edi?
< Ovqatlandingmi, dedim :smile:
""", """
[голосовое 4:37]
[голосовое 3:52]
[голосовое 5:10]
— Мам, я на работе. Напиши текстом 🙏
— Писать трудно, сынок
[голосовое 0:03]
— А это что было?
— Спросила, поел ли ты 🙂
""", hero="sardor")

chat("uz_xotin_restoran", "Xotinim", "X", "xotin", "Xotinim: «Karta sizdami?» 😂 Yozishma · Переписка с женой", """
< Restoranda yaxshi o'tirdingizmi? :smile:
> Ha, do'stlar bilan zo'r bo'ldi :love:
< Karta sizdami?
> Ha
< [photo:uz_balans_0]
< Endi oy oxirigacha non va choy :angry:
> Oylik 5 kunda tushadi :sweat:
< Bu 5 kun kechki ovqatni siz qilasiz :smile:
""", """
— Хорошо посидели в ресторане? 🙂
— Да, с друзьями было отлично 😍
— Карта у вас?
— Да
[скрин: баланс 0 сум]
— Теперь до конца месяца хлеб и чай 😠
— Зарплата через 5 дней 😅
— Эти 5 дней ужин готовите вы 🙂
""", hero="jasur")

chat("uz_dada_kundalik", "Dadam", "D", "dada", "Dadam kundalikni ko'rib qoldi 😂 Yozishma · Папа и дневник", """
< [photo:uz_kundalik_2]
< Bu nima?
> Dada, bu kundalikda xato :sweat:
< Qaysi biri xato?
> Matematikadan 5 bo'lishi kerak edi
< Ustozga qo'ng'iroq qildim. Xato yo'q :angry:
> Unda men bugun kech qaytaman :sweat:
""", """
[скрин: в дневнике «2» по математике]
— Это что?
— Пап, в дневнике ошибка 😅
— Какая именно?
— По математике должна быть 5
— Я позвонил учительнице. Ошибки нет 😠
— Тогда я сегодня приду поздно 😅
""")

chat("uz_buvi_ob_havo", "Buvijon", "B", "buvi", "Buvijon: «Bugun ishga borma» 😂 Yozishma · Переписка с бабушкой", """
< [photo:uz_ob_havo]
< Bugun ishga borma, uyda o'tir
> Buvijon, ishga bormasam maosh yo'q :sweat:
< Men senga pul beraman :heart:
> Qancha?
< Bir kunlik maoshing qancha?
> 300 ming
< Unda kiyinib ishga bor :smile:
""", """
[скрин: Ташкент −18°]
— Сегодня не ходи на работу, сиди дома
— Бабушка, не пойду — не будет зарплаты 😅
— Я тебе дам денег ❤️
— Сколько?
— А сколько ты получаешь за день?
— 300 тысяч
— Тогда одевайся и иди на работу 🙂
""")

chat("uz_kelin_qongiroq", "Qaynonam", "Q", "qaynona", "Qaynonam 3 marta qo'ng'iroq qildi 😂 Yozishma · Свекровь и невестка", """
< [call]
< [call]
< [call]
> Oyijon, kechirasiz, bolani uxlatayotgan edim :pray:
< Hammasi joyidami? Qo'rqib ketdim :eyes:
> Ha, hammasi yaxshi. Nima bo'ldi?
< Osh qanday damlanishini so'ramoqchi edim :smile:
""", """
[пропущенный звонок]
[пропущенный звонок]
[пропущенный звонок]
— Мама, простите, укладывала ребёнка 🙏
— Всё в порядке? Я испугалась 👀
— Да, всё хорошо. Что случилось?
— Хотела спросить, как правильно томить плов 🙂
""", hero="madina")

chat("uz_dost_ochirdi", "Do'stim", "D", "dost", "Do'stim xabarni o'chirib yubordi 😂 Yozishma · Переписка с другом", """
< Do'stim, senga muhim gap bor
< [deleted]
> Nima edi?
< Hech narsa, adashib yozdim
> Bildirishnomada ko'rindi: «100 ming qarz…» :eyes:
< Unda… 200 ming bera olasanmi? :sweat:
""", """
— Друг, есть важный разговор
[сообщение удалено]
— Что там было?
— Ничего, ошибся
— В уведомлении было видно: «100 тысяч в долг…» 👀
— Тогда… 200 тысяч сможешь дать? 😅
""", hero="jasur")

chat("uz_guruh_bobo_ovoz", "Oila guruhi", "G", "guruh", "Oila guruhi: bobomning ovozli xabari 😂 Yozishma · Семейный чат", """
<Bobom> [voice 0:01]
<Bobom> [voice 0:01]
<Bobom> [voice 0:02]
<Oyim> Dada, tugmani bosib turing :pray:
<Bobom> [voice 6:40]
<Akam> Endi to'xtatishni o'rgatamiz :sweat:
> Eshitdim. Bobom 6 daqiqa televizor ko'ribdilar :rofl:
""", """
Дедушка: [голосовое 0:01]
Дедушка: [голосовое 0:01]
Дедушка: [голосовое 0:02]
Мама: — Папа, держите кнопку 🙏
Дедушка: [голосовое 6:40]
Брат: — Теперь научим останавливать 😅
Я: — Послушал. Дедушка 6 минут смотрел телевизор 🤣
""")

chat("uz_xotin_chek", "Xotinim", "X", "xotin", "Xotinim bozordan chek yubordi 😂 Yozishma · Переписка с женой", """
< Bozordan qaytdim :smile:
> Nima olding?
< [photo:uz_chek]
> 487 ming?! :eyes:
< Tort ham oldim. Sizga :love:
> Tort 126 ming?
< Siz yaxshi ko'rasiz-ku :smile:
> Men shirinlik yemayman-ku :sweat:
< Unda men yeyman :smile:
""", """
— Вернулась с базара 🙂
— Что купила?
[скрин: чек на 487 000 сум]
— 487 тысяч?! 👀
— Ещё торт взяла. Вам 😍
— Торт за 126 тысяч?
— Вы же любите 🙂
— Я же не ем сладкое 😅
— Тогда я съем 🙂
""")

chat("uz_taksi_probka", "Taksi", "T", "taksi", "Taksi: «Probka edi» 😂 Yozishma · Переписка с таксистом", """
> Assalomu alaykum, Chilonzordan Yunusobodga qancha?
< 30 ming
> Kelishdik
< [photo:uz_taksi_narx]
> 145 ming?! 62 km?! :eyes:
< Probka edi. Aylanib o'tdik :smile:
> Samarqand orqali aylanib o'tdikmi? :angry:
""", """
— Здравствуйте, от Чиланзара до Юнусабада сколько?
— 30 тысяч
— Договорились
[скрин: поездка 62 км, 145 000 сум]
— 145 тысяч?! 62 км?! 👀
— Была пробка. Объехали 🙂
— Через Самарканд объезжали? 😠
""")

chat("uz_oyi_batareya", "Oyijon", "O", "oyi", "Oyijon: «Telefonim o'chib qoladi» 😂 Yozishma · Переписка с мамой", """
< Bolam, qayerdasan?
> Yo'ldaman, oyi
< [photo:uz_batareya]
< Telefonim o'chib qolsa, qo'rqma
> Zaryadlang, oyi
< Zaryadlovchini sen olib ketgansan :angry:
> …Hozir olib boraman :sweat:
""", """
— Сынок, ты где?
— В дороге, мам
[скрин: батарея 1%]
— Если телефон выключится, не пугайся
— Поставьте на зарядку, мам
— Зарядку ты увёз 😠
— …Сейчас привезу 😅
""")

chat("uz_dada_qadam", "Dadam", "D", "dada", "Dadam: «Bugun 312 qadam yurdim» 😂 Yozishma · Переписка с папой", """
< [photo:uz_qadam]
< Bugun 312 qadam yuribman
> Dada, shifokor kuniga 10 000 dedi-ku
< Qolganini ertaga yuraman :smile:
> Ertaga 19 688 qadam bo'ladi :eyes:
< Unda indinga ham :sweat:
""", """
[скрин: 312 шагов за день]
— Сегодня прошёл 312 шагов
— Пап, врач же сказал 10 000 в день
— Остальное пройду завтра 🙂
— Завтра это будет 19 688 шагов 👀
— Тогда и послезавтра 😅
""")

chat("uz_xotin_oylik", "Xotinim", "X", "xotin", "Oylik tushdi! 😂 Xotinim bilan yozishma · Переписка с женой", """
> [photo:uz_balans_oylik]
> Oylik tushdi! :money:
< Zo'r! :love:
< Menga yangi palto, bolalarga etik, oyimga sovg'a…
> To'xta, men hali o'zimga hech narsa olmadim
< Sizga… choy olaman :smile:
""", """
[скрин: на карте 8 450 000 сум]
— Зарплата пришла! 💰
— Отлично! 😍
— Мне новое пальто, детям сапоги, маме подарок…
— Стой, я себе ещё ничего не купил
— Вам… куплю чай 🙂
""")

chat("uz_uka_stiker", "Ukam", "U", "aka", "Ukam faqat stiker yuboradi 😂 Yozishma · Переписка с братом", """
> Ukam, darsingni qildingmi?
< [sticker:laugh]
> Bu javob emas
< [sticker:think]
> Hozir dadamga aytaman :angry:
< Qildim! Qildim! :sweat:
> Ko'rsat
< [photo:uz_kundalik_2]
""", """
— Братишка, уроки сделал?
[стикер 😂]
— Это не ответ
[стикер 🤔]
— Сейчас скажу папе 😠
— Сделал! Сделал! 😅
— Покажи
[скрин: в дневнике «2» по математике]
""")

chat("uz_qoshni_wifi", "Qo'shni opa", "Q", "qoshni", "Qo'shni Wi-Fi parolini so'radi 😂 Yozishma · Переписка с соседкой", """
< Assalomu alaykum, qo'shni. Wi-Fi parolingiz nima? :pray:
> Vaalaykum assalom. Nega so'rayapsiz?
< Bizda internet o'chib qoldi
> Parol: «Qo'shniniki emas»
< Rahmat! :smile:
< Ishlamayapti :angry:
> Chunki parol shu emas :sweat:
""", """
— Здравствуйте, соседи. Какой у вас пароль от Wi-Fi? 🙏
— Здравствуйте. А зачем?
— У нас интернет пропал
— Пароль: «Не для соседей»
— Спасибо! 🙂
— Не подходит 😠
— Потому что пароль не такой 😅
""")

chat("uz_boshliq_shanba", "Boshlig'im", "B", "boshliq", "Boshlig'im: «Ertaga shanba» 😂 Yozishma · Переписка с начальником", """
< Ertaga shanba. Ishga chiqa olasizmi? :pray:
> Ertaga qizimning tug'ilgan kuni :sweat:
< O'tgan oy ham qizingizning tug'ilgan kuni edi
> Ha, egizaklar :sweat:
< Bitta qizingiz bor-ku :eyes:
> …Soat nechada kelay?
""", """
— Завтра суббота. Сможете выйти на работу? 🙏
— Завтра день рождения дочки 😅
— В прошлом месяце тоже был день рождения дочки
— Да, близнецы 😅
— У вас же одна дочь 👀
— …Во сколько приходить?
""", hero="jasur")

chat("uz_guruh_qor", "Oila guruhi", "G", "guruh", "Oila guruhi: «Qorni kim kuraydi?» 😂 Yozishma · Семейный чат", """
<Dadam> Hovlida qor ko'p. Kim kuraydi?
<Akam> Men ishdaman
<Singlim> Men darsdaman
> Men kasalman :sweat:
<Oyim> Kurab bo'lgan odam palov yeydi :love:
<Akam> Yo'lga chiqdim
<Singlim> Men ham
> Kasallik o'tib ketdi :rofl:
""", """
Папа: — Во дворе много снега. Кто почистит?
Брат: — Я на работе
Сестрёнка: — Я на уроках
Я: — Я болею 😅
Мама: — Кто почистит — тот ест плов 😍
Брат: — Выехал
Сестрёнка: — Я тоже
Я: — Болезнь прошла 🤣
""")

chat("uz_xotin_ochirdi", "Xotinim", "X", "xotin", "Xotinim xabarni o'chirdi 😂 Yozishma · Переписка с женой", """
< [deleted]
> Nima yozgan eding?
< Hech narsa :smile:
> Bildirishnomada ko'rindi: «Oyim bir oyga…» :eyes:
< Unda… xursandmisiz? :love:
> Juda :sweat:
""", """
[сообщение удалено]
— Что ты написала?
— Ничего 🙂
— В уведомлении было видно: «Мама на месяц…» 👀
— Тогда… вы рады? 😍
— Очень 😅
""", hero="jasur")

chat("uz_oyi_telefon", "Oyijon", "O", "oyi", "Oyijon yangi telefon oldi 😂 Yozishma · Переписка с мамой", """
< Sardor, yangi telefon oldim :smile:
< [voice 0:58]
> Nima dedingiz?
< Hech narsa, tugmani bilmay bosib yubordim
< [voice 1:24]
< Yana bosib yubordim :sweat:
> Oyi, men kelib o'rgataman :pray:
""", """
— Сардор, купила новый телефон 🙂
[голосовое 0:58]
— Что вы сказали?
— Ничего, случайно нажала кнопку
[голосовое 1:24]
— Опять нажала 😅
— Мам, я приеду и научу 🙏
""", hero="sardor")

chat("uz_kuyov_mashina", "Qaynonam", "Q", "qaynona", "Qaynonam: «Mashinangiz bo'shmi?» 😂 Yozishma · Зять и тёща", """
< Kuyov bola, mashinangiz bo'shmi? :pray:
> Ha, oyijon. Nima kerak?
< Bozorga olib borib kelsangiz
> Albatta. Qachon?
< Hozir. Qo'shnilar ham boradi
> Nechta qo'shni?
< To'rtta. Va ularning sumkalari :smile:
""", """
— Зятёк, ваша машина свободна? 🙏
— Да, мама. Что нужно?
— Отвезти на базар и обратно
— Конечно. Когда?
— Сейчас. Соседки тоже поедут
— Сколько соседок?
— Четыре. И их сумки 🙂
""", hero="jasur")

chat("uz_buvi_stiker", "Buvijon", "B", "buvi", "Buvijon stiker yuborishni o'rgandi 😂 Yozishma · Переписка с бабушкой", """
< [sticker:love]
< [sticker:laugh]
< [sticker:angry]
< [sticker:pray]
> Buvijon, nima bo'ldi? :eyes:
< Nevaram o'rgatdi. Chiroyli-a? :smile:
> Juda chiroyli :love:
< [sticker:cake]
""", """
[стикер 😍]
[стикер 😂]
[стикер 😠]
[стикер 🙏]
— Бабушка, что случилось? 👀
— Внучка научила. Красиво, да? 🙂
— Очень красиво 😍
[стикер 🎂]
""", hero="sardor")

chat("uz_dost_kino", "Do'stim", "D", "dost", "Do'stim: «Kinoga ikkita bilet oldim» 😂 Yozishma · Переписка с другом", """
< Do'stim, kinoga ikkita bilet oldim :smile:
> Zo'r! Kim bilan borasan?
< Sen bilan :love:
> Rahmat! Qachon?
< Bugun soat 20:00 da. Bilet puli 120 ming :smile:
> …Sovg'a emasmidi? :eyes:
< Sovg'a — sening kompaniyang :rofl:
""", """
— Друг, купил два билета в кино 🙂
— Круто! С кем идёшь?
— С тобой 😍
— Спасибо! Когда?
— Сегодня в 20:00. С тебя 120 тысяч за билет 🙂
— …Разве это не подарок? 👀
— Подарок — моя компания 🤣
""", hero="jasur")

chat("uz_singil_akajon", "Singlim", "S", "opa", "Singlim: «Akajon» 😂 Yozishma · Переписка с сестрой", """
< Akajon :love:
> Qancha kerak?
< Nega darrov pul deysiz? :angry:
> Unda nima?
< …200 ming :sweat:
""", """
— Братик 😍
— Сколько нужно?
— Почему сразу деньги? 😠
— А что тогда?
— …200 тысяч 😅
""")

chat("uz_xotin_ovoz", "Xotinim", "X", "xotin", "Xotinim: «Ovozli yubormang!» 😂 Yozishma · Переписка с женой", """
> [voice 0:12]
< Ovozli yubormang, majlisdaman :angry:
> Uzr
> [voice 0:06]
< :angry:
> Yozaman: non olib kelaymi?
< Ha. Shuni 12 soniya gapirdingizmi? :smile:
""", """
[голосовое 0:12]
— Не присылайте голосовые, я на совещании 😠
— Извини
[голосовое 0:06]
— 😠
— Пишу: хлеб купить?
— Да. Вы это 12 секунд говорили? 🙂
""", hero="jasur")

chat("uz_dada_ochirdi", "Dadam", "D", "dada", "Dadam 3 ta xabarni o'chirdi 😂 Yozishma · Переписка с папой", """
< [deleted]
< [deleted]
< [deleted]
> Dada, nima bo'lyapti? :eyes:
< Oyingga yozmoqchi edim
> Nima deb?
< Mashinani biroz urib oldim :sweat:
> Oyim hozir yonimda :eyes:
< [deleted]
""", """
[сообщение удалено]
[сообщение удалено]
[сообщение удалено]
— Пап, что происходит? 👀
— Хотел написать маме
— Что?
— Немного стукнул машину 😅
— Мама сейчас рядом со мной 👀
[сообщение удалено]
""", hero="jasur")

chat("uz_kelin_mastava", "Qaynonam", "Q", "kelin", "Qaynonamdan retsept so'radim 😂 Yozishma · Свекровь и невестка", """
> Oyijon, mastavani qanday qilasiz? :pray:
< [voice 7:15]
> Rahmat! Qisqasi-chi?
< Qisqasi: o'zim kelib qilib beraman :smile:
> Qachon?
< Hozir yo'lga chiqdim :love:
""", """
— Мама, как вы готовите маставу? 🙏
[голосовое 7:15]
— Спасибо! А если коротко?
— Коротко: сама приеду и приготовлю 🙂
— Когда?
— Уже выехала 😍
""", hero="madina")

chat("uz_guruh_dada_sovga", "Oila guruhi", "G", "guruh", "Oila guruhi: dadamga sovg'a 😂 Yozishma · Семейный чат", """
<Oyim> Ertaga dadangizning tug'ilgan kuni. Nima sovg'a qilamiz?
<Akam> Telefon
<Singlim> Soat
> Paypoq :smile:
<Oyim> Har yili paypoq olasan
> Dadam har yili xursand bo'ladilar-ku :love:
<Dadam> Men ham shu guruhdaman :sweat:
""", """
Мама: — Завтра у папы день рождения. Что подарим?
Брат: — Телефон
Сестрёнка: — Часы
Я: — Носки 🙂
Мама: — Ты каждый год даришь носки
Я: — Папа же каждый год радуется 😍
Папа: — Я тоже в этом чате 😅
""")

chat("uz_taksi_darvoza", "Taksi", "T", "taksi", "Taksi: «Darvozangiz oldidaman» 😂 Yozishma · Переписка с таксистом", """
< [voice 1:45]
> Kechirasiz, yozib bera olasizmi?
< [voice 2:30]
> Qayerdasiz?
< Darvozangiz oldidaman :smile:
> Bizda darvoza yo'q, 9-qavatda yashayman :eyes:
""", """
[голосовое 1:45]
— Извините, можете написать?
[голосовое 2:30]
— Где вы?
— У ваших ворот 🙂
— У нас нет ворот, я живу на 9-м этаже 👀
""")

chat("uz_buvi_zanjir", "Buvijon", "B", "buvi", "Buvijon: «Bu xabarni 10 kishiga yubor» 😂 Yozishma · Переписка с бабушкой", """
< Sardorjon, bu xabarni 10 kishiga yubor, bo'lmasa omad ketadi :eyes:
> Buvijon, bu yolg'on xabar :smile:
< Men yubordim. 10 kishiga
> Kimlarga?
< Senga. 10 marta :love:
""", """
— Сардорджон, отправь это сообщение 10 людям, иначе уйдёт удача 👀
— Бабушка, это неправда 🙂
— Я уже отправила. 10 людям
— Кому?
— Тебе. 10 раз 😍
""", hero="sardor")

chat("uz_xotin_layk", "Xotinim", "X", "xotin", "Xotinim: «Kimga layk bosdingiz?» 😂 Yozishma · Переписка с женой", """
< Kimning rasmiga layk bosdingiz? :angry:
> Qaysi rasm?
< Dilnozaning rasmiga
> Dilnoza — mening opam :sweat:
< Bilaman. Mening rasmimga nega bosmadingiz? :angry:
> Hozir bosaman :love:
< Kech qoldingiz :angry:
""", """
— Чьё фото вы лайкнули? 😠
— Какое фото?
— Фото Дильнозы
— Дильноза — моя сестра 😅
— Знаю. А моё почему не лайкнули? 😠
— Сейчас лайкну 😍
— Поздно 😠
""", hero="jasur")

chat("uz_aka_mashina", "Akam", "A", "aka", "Akam: «Mashinamni kim urdi?» 😂 Yozishma · Переписка с братом", """
< Ukajon, mening mashinamni kim urdi? :angry:
> Qaysi mashina? :eyes:
< Bizda bitta mashina bor
> [deleted]
< Nima yozding?
> Hech narsa. Hozir kelaman, gaplashamiz :sweat:
""", """
— Братишка, кто стукнул мою машину? 😠
— Какую машину? 👀
— У нас одна машина
[сообщение удалено]
— Что ты написал?
— Ничего. Сейчас приеду, поговорим 😅
""", hero="sardor")

ORDER += [
    "uz_oyi_ovozli",
    "uz_kelin_qongiroq", "uz_dost_ochirdi", "uz_guruh_bobo_ovoz",
    "uz_qoshni_wifi", "uz_boshliq_shanba", "uz_guruh_qor",
    "uz_xotin_ochirdi", "uz_oyi_telefon", "uz_kuyov_mashina", "uz_buvi_stiker",
    "uz_dost_kino", "uz_singil_akajon", "uz_xotin_ovoz", "uz_dada_ochirdi",
    "uz_kelin_mastava", "uz_guruh_dada_sovga", "uz_taksi_darvoza", "uz_buvi_zanjir",
    "uz_xotin_layk", "uz_aka_mashina",
]

# Михаил 08.12.2026: «картинки пока не будем добавлять… оставим на потом как идею». Переписки с [photo:] лежат
# в банке, но в очередь не идут; включить — дописать их в ORDER (картинки — brand/photos/uz_* ветки quotes).
PHOTO_LATER = ["uz_xotin_restoran", "uz_dada_kundalik", "uz_buvi_ob_havo", "uz_xotin_chek", "uz_taksi_probka",
               "uz_oyi_batareya", "uz_dada_qadam", "uz_xotin_oylik", "uz_uka_stiker"]
assert not set(PHOTO_LATER) & set(ORDER) and all(k in CHATS for k in PHOTO_LATER)
assert not [k for k in ORDER if k in CHATS and any(str(m[1]).startswith("[photo") for m in CHATS[k]["msgs"])], "картинка в очереди"


# ───────────── партия 5 (10.12.2026): по разбору 9.12 — жена, свекровь/невестка, мама; такси и продолжений нет ─────────────
# Разбор Studio 9.12: лучшие — про жену, свекровь, маму. Жена → мужу «Вы» (замечание зрителя Бахтиёра); тёща → зятю
# «Вы»; невестка → свекрови «Вы»; старшие → младшим «ты». Голосовые/звонки — да, картинок нет.

chat("uz_xotin_sumka", "Xotinim", "X", "xotin", "Xotinim: «Bitta sumka ko'rdim» 😂 Yozishma · Переписка с женой", """
< Bitta sumka ko'rdim :love:
> Qancha turadi?
< Arzon :smile:
> Qanchalik arzon?
< Oyligingizdan arzon
> Qanchaga arzon? :eyes:
< 10 ming so'mga :smile:
""", """
— Я увидела одну сумку 😍
— Сколько стоит?
— Недорого 🙂
— Насколько недорого?
— Дешевле твоей зарплаты
— На сколько дешевле? 👀
— На 10 тысяч сумов 🙂
""")

chat("uz_xotin_onam", "Xotinim", "X", "xotin", "Xotinim: «Kimga yozyapsiz?» 😂 Yozishma · Переписка с женой", """
< Kimga yozyapsiz? :eyes:
> Oyimga
< Rostdanmi?
> Ha, oyim bilan gaplashyapman :smile:
< Oyingiz yonimda o'tiribdilar :eyes:
> Assalomu alaykum, oyijon! :sweat:
""", """
— Кому пишешь? 👀
— Маме
— Правда?
— Да, с мамой переписываюсь 🙂
— Твоя мама сидит рядом со мной 👀
— Здравствуйте, мама! 😅
""")

chat("uz_xotin_choyxona", "Xotinim", "X", "xotin", "Xotinim: «Qachon kelasiz?» 😂 Yozishma · Переписка с женой", """
< Qachon kelasiz?
> 10 daqiqada
< 1 soat o'tdi :angry:
> Yo'ldaman, probka :sweat:
< Qaysi yo'lda?
> Katta yo'lda
< Mashinangiz choyxona oldida turibdi. Men ham shu yerdaman :angry:
""", """
— Когда придёшь?
— Через 10 минут
— Прошёл час 😠
— Я в пути, пробка 😅
— На какой дороге?
— На большой
— Твоя машина стоит у чайханы. Я тоже здесь 😠
""", jumps={2: 60})

chat("uz_xotin_qarz", "Xotinim", "X", "xotin", "Xotinim: «Bugun oyim keladilar» 😂 Yozishma · Переписка с женой", """
< Bugun kechqurun oyim keladilar
> Afsus, bugun ishda kech qolaman :sweat:
< Oyim qarzni qaytarish uchun keladilar
> Ishdan erta chiqyapman! :smile:
< :angry:
""", """
— Сегодня вечером приедет моя мама
— Жаль, сегодня задержусь на работе 😅
— Мама едет вернуть долг
— Ухожу с работы пораньше! 🙂
— 😠
""", hero="jasur")

chat("uz_xotin_ovqat", "Xotinim", "X", "xotin", "Xotinim: «Kechki ovqatga nima qilay?» 😂 Yozishma · Переписка с женой", """
< Kechki ovqatga nima qilay?
> Farqi yo'q
< Mastavami?
> Yo'q
< Manti?
> Kecha yedik-ku
< Lag'mon?
> Yoqmaydi
< Unda o'zingiz qiling :angry:
> Mastava juda zo'r-da :smile:
""", """
— Что приготовить на ужин?
— Без разницы
— Маставу?
— Нет
— Манты?
— Вчера же ели
— Лагман?
— Не люблю
— Тогда готовь сам 😠
— Мастава — это же отлично 🙂
""", hero="jasur")

chat("uz_xotin_rasm", "Xotinim", "X", "xotin", "Xotinim: «Qanday chiqibman?» 😂 Yozishma · Переписка с женой", """
< :photo:
< Shu rasmda qanday chiqibman?
> Chiroyli
< Faqat chiroylimi? :angry:
> Juda chiroyli! Malikadek! :love:
< 2 daqiqa o'ylab yozdingiz :angry:
""", """
— 📷
— Как я на этой фотке?
— Красиво
— Просто красиво? 😠
— Очень красиво! Как королева! 😍
— Ты 2 минуты думал, прежде чем написать 😠
""", jumps={4: 2})

chat("uz_xotin_gol", "Xotinim", "X", "xotin", "Xotinim: «Qayerdasiz?» 😂 Yozishma · Переписка с женой", """
< Qayerdasiz?
> Majlisdaman :pray:
< [call]
> [voice 0:06]
< Ovozli xabaringizda «GOL!» deb baqirishyapti :angry:
> Majlis qizg'in o'tyapti :sweat:
""", """
— Где ты?
— На совещании 🙏
[пропущенный звонок]
[голосовое 0:06]
— В твоём голосовом кричат «ГОЛ!» 😠
— Совещание проходит бурно 😅
""", hero="jasur")

chat("uz_xotin_shkaf", "Xotinim", "X", "xotin", "Xotinim: «Shkafni surib qo'ying» 😂 Yozishma · Переписка с женой", """
< Shkafni deraza yoniga surib qo'ying
> Surdim :ok:
< Yo'q, eski joyi chiroyli ekan
> Qaytardim :sweat:
< Endi divanni ko'ramiz :smile:
> Ertaga ishim ko'p :sweat:
< Ertaga dam olish kuni :smile:
""", """
— Передвинь шкаф к окну
— Передвинул 👌
— Нет, на старом месте было красивее
— Вернул 😅
— Теперь посмотрим диван 🙂
— Завтра у меня много работы 😅
— Завтра выходной 🙂
""", hero="jasur")

chat("uz_xotin_ozdim", "Xotinim", "X", "xotin", "Xotinim: «2 kilo ozdim!» 😂 Yozishma · Переписка с женой", """
< Bugun 2 kilo ozdim! :love:
> Qoyil, Madina! Dietami?
< Yo'q
> Sportmi?
< Yo'q
< Tarozining batareyasini almashtirdim :smile:
""", """
— Сегодня похудела на 2 кило! 😍
— Молодец, Мадина! Диета?
— Нет
— Спорт?
— Нет
— Поменяла батарейку в весах 🙂
""", hero="jasur")

chat("uz_xotin_taom", "Xotinim", "X", "xotin", "Xotinim: «Yangi taom pishirdim!» 😂 Yozishma · Переписка с женой", """
< Bugun yangi taom pishirdim! :love:
> Zo'r! Qanaqa taom?
< Nomini bilmayman, internetda ko'rdim
> Mazasi qanday?
< Mushuk ham yemadi :sweat:
< Kelayotganda non va kolbasa olib keling
""", """
— Сегодня приготовила новое блюдо! 😍
— Отлично! Какое?
— Не знаю названия, в интернете увидела
— А на вкус как?
— Даже кошка не стала есть 😅
— По дороге купи хлеба и колбасы
""", hero="jasur")

chat("uz_xotin_qaynona_tel", "Xotinim", "X", "xotin", "Xotinim: «Oyingiz qo'ng'iroq qildilar» 😂 Yozishma · Переписка с женой", """
< Oyingiz qo'ng'iroq qildilar
> Nima dedilar?
< «O'g'lim ozib ketibdi, ovqat bermaysanmi?» dedilar :angry:
> Men hech narsa demadim! :sweat:
< Unda nega oyingizga qorningizni ichga tortib rasm yubordingiz? :eyes:
""", """
— Звонила твоя мама
— Что сказала?
— «Сын похудел, ты его не кормишь?» 😠
— Я ничего не говорил! 😅
— Тогда зачем ты отправил маме фото, втянув живот? 👀
""", hero="jasur")

chat("uz_xotin_tugilgan", "Xotinim", "X", "xotin", "Xotinim: «Ertaga kimning tug'ilgan kuni?» 😂 Yozishma · Переписка с женой", """
< Ertaga kimning tug'ilgan kuni?
> Bilaman, bilaman :smile:
< Kimning?
> Sening! :love:
< Oyimning :angry:
> Gul ikkita bo'ladi :sweat:
""", """
— Завтра чей день рождения?
— Знаю, знаю 🙂
— Чей?
— Твой! 😍
— Моей мамы 😠
— Цветов будет два букета 😅
""", hero="jasur")

chat("uz_kelin_maqtov", "Qaynonam", "Q", "qaynona", "Qaynonam 2 ta ovozli xabar yubordi ❤️ Yozishma · Свекровь и невестка", """
< [voice 2:14]
< [voice 3:40]
> Oyijon, tushundim. Ertaga tuzni kamroq solaman :pray:
< Men tuz haqida gapirmadim
< Seni maqtadim, qizim :heart:
> :love:
""", """
[голосовое 2:14]
[голосовое 3:40]
— Мама, поняла. Завтра положу меньше соли 🙏
— Я не про соль говорила
— Я тебя хвалила, доченька ❤️
— 😍
""", hero="jasur")

chat("uz_kelin_eshik", "Qaynonam", "Q", "qaynona", "Qaynonam: «Uydamisan?» 😂 Yozishma · Свекровь и невестка", """
< Kelin, uydamisan?
> Ha, oyijon
< Uy tozami?
> Ha, albatta :smile:
< Yaxshi. Eshik oldidaman :smile:
> 5 daqiqa kuting, oyijon! :sweat:
""", """
— Невестушка, ты дома?
— Да, мама
— В доме чисто?
— Да, конечно 🙂
— Хорошо. Я у двери 🙂
— Подождите 5 минут, мама! 😅
""")

chat("uz_kelin_somsa", "Qaynonam", "Q", "qaynona", "Qaynonamdan somsaning sirini so'radim 😂 Yozishma · Свекровь и невестка", """
> Oyijon, somsangizning siri nima? :love:
< Siri yo'q, Madinajon
> Unda nega meniki bunaqa chiqmaydi? :sweat:
< Bozordagi Dilnoza opadan olaman :smile:
< Faqat o'g'limga aytma :sweat:
""", """
— Мама, в чём секрет вашей самсы? 😍
— Никакого секрета, Мадинаджон
— Тогда почему у меня так не получается? 😅
— Я беру у Дильнозы-опы на базаре 🙂
— Только сыну не говори 😅
""", hero="madina")

chat("uz_kelin_sir", "Qaynonam", "Q", "qaynona", "Qaynonam: «Seni olib kelmasin» ❤️ Yozishma · Свекровь и невестка", """
< Madinajon, o'g'lim telefonni olmayapti
> Ishda, oyijon
< Kechqurun bizga kelsin, sen aytib qo'y
> Aytaman :ok:
< Seni olib kelmasin, yolg'iz kelsin
> :eyes:
< Tug'ilgan kuningga sovg'a tanlaymiz. Sir! :heart:
""", """
— Мадинаджон, сын не берёт трубку
— Он на работе, мама
— Пусть вечером заедет к нам, передай
— Передам 👌
— Тебя пусть не берёт, пусть едет один
— 👀
— Будем выбирать тебе подарок на день рождения. Секрет! ❤️
""", hero="madina")

chat("uz_kelin_nevara", "Qaynonam", "Q", "qaynona", "Qaynonam: «Nevaramning rasmini yubor» 😂 Yozishma · Свекровь и невестка", """
< Nevaram nima qilyapti?
> Uxlayapti, oyijon
< Rasmini yubor
> :photo:
< Voy, juda ozib ketibdi! Ovqat bermayapsizlarmi? :eyes:
> Oyijon, bu mushugimiz :sweat:
""", """
— Что делает внучек?
— Спит, мама
— Пришли фото
— 📷
— Ой, как похудел! Вы его не кормите? 👀
— Мама, это наша кошка 😅
""", hero="madina")

chat("uz_kuyov_shanba", "Qaynonam", "Q", "qaynona", "Qaynonam: «Shanba kuni bo'shmisiz?» 😂 Yozishma · Тёща и зять", """
< Jasurjon, yaxshimisiz?
> Yaxshi, oyijon. O'zingiz yaxshimisiz?
< Rahmat. Shanba kuni bo'shmisiz?
> Afsus, shanba kuni ishdaman :sweat:
< Sizga osh qilmoqchi edim :smile:
> Ish bekor bo'ldi! :smile:
< Yaxshi. Avval gilamlarni qoqib berasiz :smile:
""", """
— Жасуржон, как вы?
— Хорошо, мама. А вы как?
— Спасибо. В субботу свободны?
— Жаль, в субботу я работаю 😅
— Хотела вам плов сделать 🙂
— Работу отменили! 🙂
— Хорошо. Сначала выбьете ковры 🙂
""", hero="jasur")

chat("uz_kelin_guruh", "Qaynonam", "Q", "qaynona", "Qaynonam meni «Kelinlar» guruhiga qo'shdi 😂 Yozishma · Свекровь и невестка", """
< Madinajon, seni «Kelinlar» guruhiga qo'shdim
> Rahmat, oyijon. Bu qanaqa guruh?
< Har kuni kelinlar nima pishirganini rasmga olib tashlaydi
> :eyes:
< Bugun sening navbating :smile:
< Hamma kutyapti :smile:
""", """
— Мадинаджон, добавила тебя в группу «Невестки»
— Спасибо, мама. Что за группа?
— Каждый день невестки выкладывают фото того, что приготовили
— 👀
— Сегодня твоя очередь 🙂
— Все ждут 🙂
""", hero="madina")

chat("uz_kelin_bozor", "Qaynonam", "Q", "qaynona", "Qaynonam: «Qayerdasan?» 😂 Yozishma · Свекровь и невестка", """
< [call]
< [call]
< Madinajon, qayerdasan?
> Bozordaman, oyijon
< Unda 1 kilo olma ol
< 2 kilo kartoshka, 3 kilo piyoz, go'sht, guruch, sabzi, yog'…
> Oyijon, taksi chaqiraymi? :sweat:
""", """
[пропущенный звонок]
[пропущенный звонок]
— Мадинаджон, ты где?
— На базаре, мама
— Тогда купи 1 кило яблок
— 2 кило картошки, 3 кило лука, мясо, рис, морковь, масло…
— Мама, может, такси вызвать? 😅
""", hero="madina")

chat("uz_kelin_romol", "Qaynonam", "Q", "qaynona", "Qaynonamga ro'mol oldim ❤️ Yozishma · Свекровь и невестка", """
> Oyijon, sizga ro'mol oldim :heart:
< Rahmat, qizim! Qanaqa rangda?
> Qizil
< Voy, men qizilni yoqtirmayman…
< Lekin sen olganing uchun har kuni o'rayman :heart:
""", """
— Мама, купила вам платок ❤️
— Спасибо, доченька! Какого цвета?
— Красного
— Ой, я не люблю красный…
— Но раз ты купила, буду носить каждый день ❤️
""", hero="madina")

chat("uz_kuyov_televizor", "Qaynonam", "Q", "qaynona", "Qaynonam: «Televizor ishlamayapti» 😂 Yozishma · Тёща и зять", """
< Kuyov bola, televizor ishlamayapti
> Rozetkaga ulanganmi, oyijon?
< Ha
> Pultda batareya bormi?
< Bor
< Voy, kechirasiz, pultni teskari ushlab turgan ekanman :sweat:
< Rahmat, kuyov bola! Siz bo'lmasangiz nima qilardim :heart:
""", """
— Зятёк, телевизор не работает
— В розетку включён, мама?
— Да
— В пульте батарейки есть?
— Есть
— Ой, простите, я пульт вверх ногами держала 😅
— Спасибо, зятёк! Что бы я без вас делала ❤️
""")

chat("uz_kelin_chang", "Qaynonam", "Q", "qaynona", "Qaynonam: «Uyingda bir narsani ko'rmadim» ❤️ Yozishma · Свекровь и невестка", """
< Madinajon, kecha uyingda bir narsani ko'rmadim
> Nimani, oyijon? :eyes:
< Changni :smile:
< Barakalla, qizim :heart:
""", """
— Мадинаджон, вчера у тебя дома я кое-чего не увидела
— Чего, мама? 👀
— Пыли 🙂
— Молодец, доченька ❤️
""", hero="madina")

chat("uz_oyi_wifi", "Oyijon", "O", "oyi", "Oyijon: «Wi-Fi parolini ayt» 😂 Yozishma · Переписка с мамой", """
< Bolam, Wi-Fi parolini ayt
> Routerning ostida yozilgan, oyi
< Routerni topolmayapman
> Oq quti, chiroqlari yonib turadi
< Muzlatgichning ostida hech narsa yozilmagan :think:
""", """
— Сынок, скажи пароль от Wi‑Fi
— Он написан снизу на роутере, мам
— Не могу найти роутер
— Белая коробка, на ней горят лампочки
— Под холодильником ничего не написано 🤔
""", hero="sardor")

chat("uz_oyi_qarz", "Oyijon", "O", "oyi", "Oyijon: «Endi qarzingni qaytar» 😂 Yozishma · Переписка с мамой", """
> Oyi, oylik tushdi! :money:
< Barakali bo'lsin, bolam! :heart:
< Endi qarzingni qaytar :smile:
> Qanaqa qarz? :eyes:
< 4 yil o'qiganingda yegan oshlaring :smile:
""", """
— Мам, пришла зарплата! 💰
— Пусть будет с достатком, сынок! ❤️
— Теперь верни долг 🙂
— Какой долг? 👀
— Плов, который ты ел 4 года, пока учился 🙂
""", hero="jasur")

chat("uz_oyi_kuryer", "Oyijon", "O", "oyi", "Oyijon: «Kuryer keldi» 😂 Yozishma · Переписка с мамой", """
> Oyi, sizga sovg'a buyurtma qildim. Ertaga kuryer olib keladi :heart:
< Rahmat, bolam!
< Kuryer keldi. Choy damladim :smile:
> Oyi, unga choy shart emas
< Osh ham suzdim
< 2 soatdan beri o'tiribdi :smile:
> Oyi, uni qo'yib yuboring, boshqa buyurtmalari bor :sweat:
< Uchinchi likopcha oshni yeyapti :smile:
""", """
— Мам, заказал вам подарок. Завтра курьер привезёт ❤️
— Спасибо, сынок!
— Курьер пришёл. Заварила чай 🙂
— Мам, чай ему не обязателен
— И плов положила
— Сидит уже 2 часа 🙂
— Мам, отпустите его, у него другие заказы 😅
— Доедает третью тарелку 🙂
""", jumps={2: (900, "Ertasi kuni"), 5: 115})

chat("uz_oyi_video", "Oyijon", "O", "oyi", "Oyijon: «Yuzingni ko'rsat» 😂 Yozishma · Переписка с мамой", """
< [call]
< [call]
< Nega olmayapsan? Yuzingni ko'rsat
> Oyi, men ishdaman :pray:
< Unda ishxonangni ko'rsat :smile:
> Boshlig'im yonimda :sweat:
< Uni ham ko'rsat. Salom beraman :smile:
""", """
[пропущенный звонок]
[пропущенный звонок]
— Почему не берёшь? Покажи лицо
— Мам, я на работе 🙏
— Тогда покажи работу 🙂
— Начальник рядом 😅
— И его покажи. Поздороваюсь 🙂
""", hero="jasur")

chat("uz_oyi_onlayn", "Oyijon", "O", "oyi", "Oyijon: «Soat 3 da onlayn eding» 😂 Yozishma · Переписка с мамой", """
< Kecha soat 3 da onlayn eding. Nega uxlamading? :angry:
> Oyi, siz ham soat 3 da onlayn ekansiz :eyes:
< Seni kuzatib o'tirgandim :smile:
""", """
— Вчера в 3 ночи ты был онлайн. Почему не спал? 😠
— Мам, вы тоже были онлайн в 3 ночи 👀
— Я за тобой следила 🙂
""", at=(8, 14))

chat("uz_oyi_telefon_qidir", "Oyijon", "O", "oyi", "Oyijon: «Telefonimni topolmayapman» 😂 Yozishma · Переписка с мамой", """
< Sardor, telefonimni topolmayapman
< Qo'ng'iroq qilib ko'r
> Oyi, siz menga telefoningizdan yozyapsiz :sweat:
< Voy… :eyes:
< Topdim, qo'limda ekan :smile:
""", """
— Сардор, не могу найти свой телефон
— Позвони на него
— Мам, вы пишете мне со своего телефона 😅
— Ой… 👀
— Нашла, он у меня в руке 🙂
""", hero="sardor")

chat("uz_oyi_shamollash", "Oyijon", "O", "oyi", "Oyijon: «Hozir yetib boraman!» ❤️ Yozishma · Переписка с мамой", """
> Oyi, ozgina shamollabman :sweat:
< Voy! Asal bilan issiq choy ich
< Hozir yetib boraman!
> Oyi, siz Samarqanddasiz, men Toshkentdaman :sweat:
< Poyezddaman :smile:
""", """
— Мам, я немного простыл 😅
— Ой! Пей горячий чай с мёдом
— Сейчас приеду!
— Мам, вы в Самарканде, я в Ташкенте 😅
— Я уже в поезде 🙂
""", hero="sardor")

chat("uz_guruh_dada_rasm", "Oila guruhi", "O", "guruh", "Oila guruhi: «Yangi rasm qo'ydim» 😂 Yozishma · Семейный чат", """
<Dadam> Hammaga salom! Profilimga yangi rasm qo'ydim
<Oyim> Juda chiroyli :love:
<Akam> Dada, bu 1995-yilgi rasm-ku :rofl:
<Dadam> O'shanda chiroyliroq edim :smile:
> Hozir ham chiroylisiz, dada :heart:
<Dadam> Rahmat, bolam. Senga 50 ming tashladim :money:
<Akam> Dada, siz dunyodagi eng chiroyli odamsiz!!! :love:
""", """
Папа: — Всем привет! Поставил новое фото в профиль
Мама: — Очень красиво 😍
Брат: — Пап, это же фото 1995 года 🤣
Папа: — Тогда я был красивее 🙂
Я: — Вы и сейчас красивый, пап ❤️
Папа: — Спасибо, сынок. Скинул тебе 50 тысяч 💰
Брат: — Пап, вы самый красивый человек на свете!!! 😍
""")

chat("uz_guruh_bobo_sovga", "Oila guruhi", "O", "guruh", "Oila guruhi: «Bobomga nima olamiz?» ❤️ Yozishma · Семейный чат", """
<Opam> Bobomning tug'ilgan kuniga nima sovg'a qilamiz?
<Akam> Telefon
<Ukam> Planshet
> Aqlli soat :smile:
<Bobom> Men ham shu guruhdaman :smile:
<Bobom> Menga nevaralarim kelsa bo'ldi :heart:
""", """
Сестра: — Что подарим дедушке на день рождения?
Брат: — Телефон
Младший брат: — Планшет
Я: — Умные часы 🙂
Дедушка: — Я тоже в этой группе 🙂
Дедушка: — Мне главное, чтобы внуки приехали ❤️
""")

chat("uz_guruh_navbat", "Oila guruhi", "O", "guruh", "Oila guruhi: «Bugun navbatchi kim?» 😂 Yozishma · Семейный чат", """
<Oyim> Bugun idishni kim yuvadi?
<Akam> Men ishdaman
<Singlim> Ertaga imtihonim bor
<Ukam> Men kasalman :sweat:
<Oyim> Yaxshi. Unda tortni yolg'iz o'zim yeyman :cake:
<Ukam> Tuzalib qoldim! :smile:
<Akam> Ishdan chiqdim! :smile:
""", """
Мама: — Кто сегодня моет посуду?
Брат: — Я на работе
Сестрёнка: — У меня завтра экзамен
Младший брат: — Я болею 😅
Мама: — Хорошо. Тогда торт съем одна 🎂
Младший брат: — Я выздоровел! 🙂
Брат: — Ушёл с работы! 🙂
""")

chat("uz_guruh_dada_adashdi", "Oila guruhi", "O", "guruh", "Oila guruhi: dadam adashib yozdi 😂 Yozishma · Семейный чат", """
<Dadam> Jonim, bugun kechqurun restoranga boramizmi? :love:
<Akam> :eyes:
<Singlim> :eyes:
> :eyes:
<Oyim> Dadasi, bu oila guruhi :sweat:
<Dadam> Bilaman. Bolalar, bugun kechki ovqatni o'zlaringiz qilasizlar :smile:
""", """
Папа: — Дорогая, сходим сегодня вечером в ресторан? 😍
Брат: 👀
Сестрёнка: 👀
Я: 👀
Мама: — Отец, это семейная группа 😅
Папа: — Знаю. Дети, ужин сегодня готовите сами 🙂
""")

chat("uz_guruh_internet", "Oila guruhi", "O", "guruh", "Oila guruhi: «Internet nega sekin?» 😂 Yozishma · Семейный чат", """
<Akam> Internet nega sekin?
<Ukam> Men emas
<Singlim> Men faqat bitta serial yuklayapman
> Men umuman ishlatmayapman
<Bobom> Men YouTube ko'ryapman. 4K da :smile:
""", """
Брат: — Почему интернет медленный?
Младший брат: — Не я
Сестрёнка: — Я только один сериал качаю
Я: — Я вообще не пользуюсь
Дедушка: — Я смотрю YouTube. В 4K 🙂
""")

chat("uz_buvi_navbat", "Buvijon", "B", "buvi", "Buvijon: «Soat 7 da boramiz» 😂 Yozishma · Переписка с бабушкой", """
< Sardorjon, ertaga poliklinikaga olib borasanmi?
> Albatta, buvijon. Soat nechada?
< Soat 7 da
> Navbatingiz soat 10 da-ku
< 7 da borsak, birinchi bo'lamiz :smile:
> :sweat:
""", """
— Сардорджон, завтра отвезёшь в поликлинику?
— Конечно, бабуль. Во сколько?
— В 7
— Так ваша очередь в 10
— Если в 7 приедем, будем первыми 🙂
— 😅
""", hero="sardor")

chat("uz_buvi_uylanaman", "Buvijon", "B", "buvi", "Buvijon: «Osh qila oladimi?» 😂 Yozishma · Переписка с бабушкой", """
> Buvijon, men uylanaman! :love:
< Voy, bolam! Qizning ismi nima?
> Madina
< Otasi kim? Onasi kim? Necha yoshda? Osh qila oladimi?
> Buvijon, sekinroq :sweat:
< Ertaga olib kel. O'zim imtihon olaman :smile:
""", """
— Бабуль, я женюсь! 😍
— Ой, сынок! Как зовут девушку?
— Мадина
— Кто отец? Кто мать? Сколько лет? Плов готовить умеет?
— Бабуль, помедленнее 😅
— Завтра приводи. Сама устрою экзамен 🙂
""", hero="jasur")

chat("uz_dada_probeg", "Dadam", "D", "dada", "Dadam: «Mashinamni olding-a?» 😂 Yozishma · Переписка с папой", """
< Kecha mashinamni olding-a?
> Ha, dada. Yuvdirib ham qo'ydim :smile:
< Rahmat, bolam
< Probeg 300 km oshibdi :eyes:
> Yuvish joyi uzoqroq ekan :sweat:
""", """
— Ты вчера брал мою машину?
— Да, пап. Ещё и помыл 🙂
— Спасибо, сынок
— Пробег вырос на 300 км 👀
— Мойка оказалась далековато 😅
""", hero="jasur")

chat("uz_dada_tanishuv", "Dadam", "D", "dada", "Dadam: «Oyimga qanday uylangansiz?» 😂 Yozishma · Переписка с папой", """
> Dada, oyimga qanday uylangansiz?
< Uzoq gap…
< [voice 6:12]
> Qisqasi-chi?
< Buvingning oshini maqtadim :smile:
""", """
— Пап, как вы женились на маме?
— Долгая история…
[голосовое 6:12]
— А если коротко?
— Похвалил бабушкин плов 🙂
""", hero="sardor")

chat("uz_bobo_shrift", "Bobojon", "B", "bobo", "Bobojon: «Yozuvlar juda mayda» 😂 Yozishma · Переписка с дедушкой", """
< Nevaram, telefonimda yozuvlar juda mayda
> Sozlamalarga kiring, bobojon
< Kirdim
> «Shrift»ni toping
< Topdim. Bosdim
< Endi hammasi arabcha :eyes:
""", """
— Внучек, в телефоне буквы очень мелкие
— Зайдите в настройки, дедушка
— Зашёл
— Найдите «Шрифт»
— Нашёл. Нажал
— Теперь всё по-арабски 👀
""")

# Очередь: новые (по темам-лидерам) вперемешку с ещё не вышедшими — «старый, новый», начиная с первой невышедшей
# на 10.12 (вышли по uz_kelin_osh включительно). Праздничные держит WIN.
NEW_1012 = [
    "uz_xotin_onam", "uz_kelin_eshik", "uz_oyi_kuryer", "uz_xotin_sumka",
    "uz_kelin_maqtov", "uz_oyi_onlayn", "uz_xotin_choyxona", "uz_guruh_navbat",
    "uz_kuyov_shanba", "uz_xotin_ozdim", "uz_oyi_wifi", "uz_kelin_somsa",
    "uz_xotin_qaynona_tel", "uz_buvi_uylanaman", "uz_kelin_nevara", "uz_oyi_shamollash",
    "uz_xotin_qarz", "uz_guruh_dada_adashdi", "uz_kelin_sir", "uz_xotin_gol",
    "uz_oyi_telefon_qidir", "uz_kelin_bozor", "uz_xotin_ovqat", "uz_guruh_dada_rasm",
    "uz_kuyov_televizor", "uz_xotin_taom", "uz_oyi_qarz", "uz_kelin_guruh",
    "uz_xotin_shkaf", "uz_buvi_navbat", "uz_kelin_romol", "uz_xotin_rasm",
    "uz_oyi_video", "uz_guruh_internet", "uz_kelin_chang", "uz_xotin_tugilgan",
    "uz_dada_tanishuv", "uz_guruh_bobo_sovga", "uz_dada_probeg", "uz_bobo_shrift",
]
_cut = ORDER.index("uz_kelin_osh") + 1
# Праздничные ставим по номеру места к своей дате: 10.12 — ещё 3 слота, дальше по 4 в день (вне окна WIN ждут).
WIN_AT = {"uz_guruh_bayram": "12-16", "uz_sevgi_sovga": "12-17", "uz_oyi_bilet": "12-20", "uz_qaynona_3kun": "12-23",
          "uz_uka_ps": "12-24", "uz_dada_archa": "12-25", "uz_boshliq_sovga": "12-26", "uz_dost_kompaniya": "12-27",
          "uz_guruh_menyu": "12-28", "uz_xotin_olivye": "12-29", "uz_guruh_31": "12-30", "uz_dada_salyut": "12-31",
          "uz_buvi_tabrik": "12-30", "uz_sevgi_tilak": "01-01", "uz_guruh_rasm": "01-01", "uz_oyi_qoldi": "01-02"}
assert set(WIN_AT) == set(WIN) and all(k in ORDER[_cut:] for k in WIN_AT)
_old = [k for k in ORDER[_cut:] if k not in WIN_AT]
_new = list(NEW_1012)
_mixed = []
while _old or _new:
    if _old:
        _mixed.append(_old.pop(0))
    if _new:
        _mixed.append(_new.pop(0))


def _slot_of(mmdd):
    import datetime as _dt
    m, d = map(int, mmdd.split("-"))
    day = _dt.date(2027 if m == 1 else 2026, m, d)
    return 3 + (day - _dt.date(2026, 12, 11)).days * 4


for _k, _d in sorted(WIN_AT.items(), key=lambda kv: (_slot_of(kv[1]), kv[0])):
    _i = _slot_of(_d) + 1
    while _i < len(_mixed) and _mixed[_i] in WIN_AT:
        _i += 1
    _mixed.insert(min(_i, len(_mixed)), _k)
ORDER = ORDER[:_cut] + _mixed
assert len(ORDER) == len(set(ORDER)) and all(k in CHATS for k in NEW_1012)
assert not set(PHOTO_LATER) & set(ORDER)

# ───────────── 10.12.2026: тренд дня — Жавохир Синдаров чемпион мира по шахматам (ничья в 13-й партии, 7,5:5,5) ─────
# Михаил: «завтра какую-то шутку… чтобы трендовая новость в ролике отразилась». Выходит первым 11.12, окно до 13.12.
chat("uz_oyi_sindarov", "Oyijon", "O", "oyi", "Oyijon: «Sindarov jahon chempioni, sen-chi?» ♟😂 Yozishma · Переписка с мамой", """
< Bolam, eshitdingmi? Javohir Sindarov jahon chempioni bo'ldi! :eyes:
> Ha, oyi, ko'rdim! Butun O'zbekiston xursand :heart:
< 21 yoshda jahon chempioni! Sen 21 yoshingda nima qilding?
> Oyi, men ham shaxmat o'ynayman-ku :smile:
< Qachon o'ynading?
> Kecha dadamni yutdim! :laugh:
< Dadang 3-yurishda uxlab qolgan edi :sweat:
> Baribir g'alaba :ok:
< Mayli, chempion. Avval xonangni yig'ishtir :smile:
""", """
— Сынок, слышал? Жавохир Синдаров стал чемпионом мира!
— Да, мам, видел! Весь Узбекистан радуется ❤️
— В 21 год чемпион мира! А ты что сделал в свои 21?
— Мам, я тоже играю в шахматы 🙂
— Когда играл?
— Вчера папу обыграл! 😆
— Папа на 3-м ходу уснул 😅
— Всё равно победа 👌
— Ладно, чемпион. Сначала комнату свою убери 🙂
""", tags_x=["Sindarov", "Javohir Sindarov", "shaxmat", "jahon chempioni", "Синдаров"],
     hash="#Sindarov #shaxmat")
ORDER.insert(ORDER.index("uz_oyi_direktor") + 1, "uz_oyi_sindarov")
WIN["uz_oyi_sindarov"] = ("12-10", "12-13")
assert len(ORDER) == len(set(ORDER))

# ───────────── 13.12.2026: узбекская кухня — не только плов (Михаил: «скоро начнут думать, что только плов едят,
# а у них разнообразная еда»). 10 переписок о разных блюдах. Ставятся заменой обычных переписок (их — в конец), чтобы
# даты праздничных (WIN/WIN_AT) не сдвинулись: с позиции 30 через каждые 8 (≈ раз в 2 дня при 4 роликах в день).
chat("uz_oyi_chuchvara", "Oyijon", "O", "oyi", "Oyijon: «Bugun chuchvara tugamiz!» 😂 Yozishma · Переписка с мамой", """
< Jasur, bugun chuchvara tugamiz. Kech qolma!
> Oyi, men ishdaman :sweat:
< 500 tasini tugish kerak
> 500?! Kim uchun?
< Hammamiz uchun. Muzlatgichga ham
> Oyi, do'kondan tayyorini olsa bo'ladi-ku
< Do'konniki chuchvara emas :angry:
> Xo'p, soat 6 da boraman
< Barmoqlaringni ham olib kel, ko'p kerak bo'ladi :smile:
""", """
— Жасур, сегодня лепим чучвару. Не опаздывай!
— Мам, я на работе 😅
— Надо слепить 500 штук
— 500?! Для кого?
— Для всех нас. И в морозилку
— Мам, можно же в магазине готовую купить
— Магазинная — это не чучвара 😠
— Ладно, приду в 6
— И пальцы прихвати, много понадобится 🙂
""", hero="jasur")
chat("uz_buvi_somsa", "Buvijon", "B", "buvi", "Buvijon: «Tandirda somsa yopdim!» 😂 Yozishma · Переписка с бабушкой", """
< Sardorjon, tandirda somsa yopdim. Kel!
> Buvi, men dietadaman :sweat:
< Dieta nima degani?
> Kam yeyish
< Unda bitta ye. Kichkinasini :smile:
> Mayli, bitta
< 12 ta tayyorlab qo'ydim. Hammasi kichkina :love:
""", """
— Сардоржон, испекла самсу в тандыре. Приходи!
— Бабуль, я на диете 😅
— Диета — это что?
— Есть мало
— Тогда съешь одну. Маленькую 🙂
— Ладно, одну
— Я приготовила 12. Все маленькие 😍
""", hero="sardor")
chat("uz_xotin_norin", "Xotinim", "X", "xotin", "Xotinim: «Bizga ham norin olib keling» 😂 Yozishma · Переписка с женой", """
< To'ydan qachon qaytasiz?
> Hozir, norin tortishdi
< Bizga ham olib keling
> To'ydan norin olib ketish uyat-ku :sweat:
< Unda o'zingiz ko'proq yeng, uyda kechki ovqat yo'q :smile:
> Allaqachon uch likopcha yedim :laugh:
""", """
— Когда вернёшься со свадьбы?
— Сейчас, нарын подали
— И нам принеси
— Со свадьбы нарын уносить неудобно 😅
— Тогда сам ешь побольше, ужина дома нет 🙂
— Я уже три тарелки съел 😆
""", hero="jasur")
chat("uz_dada_kabob", "Dadam", "D", "dada", "Dadam: «Shanba kuni qozon kabob qilamiz» 😂 Yozishma · Переписка с папой", """
< Shanba kuni qozon kabob qilamiz
> Zo'r! Kimlar keladi?
< Amakilaring, tog'alaring, qo'shnilar
> Qancha go'sht oldingiz?
< 5 kilo
> Dada, bu hammaga yetmaydi-ku :eyes:
< Yetadi. Sen kartoshka arching :smile:
> 5 kilo kartoshkami?
< 15 :sweat:
""", """
— В субботу делаем казан-кабоб
— Класс! Кто придёт?
— Твои дяди, родня мамы, соседи
— Сколько мяса взял?
— 5 кило
— Пап, это же на всех не хватит 👀
— Хватит. Ты картошку почисти 🙂
— 5 кило картошки?
— 15 😅
""", hero="sardor")
chat("uz_qaynona_manti", "Qaynonam", "Q", "qaynona", "Qaynonam: «Bugun manti qilasanmi?» 😂 Yozishma · Переписка со свекровью", """
< Madinajon, bugun manti qilasanmi?
> Ha, oyi, qilaman
< Xamirini yupqa yoy
> Xo'p
< Piyozni ko'p sol, go'shtni mayda to'gra
> Xo'p, oyi
< Bir soat bug'da tursin. 40 daqiqa emas
> Xo'p :sweat:
< Yaxshisi, men o'zim boraman :smile:
""", """
— Мадинаджон, сегодня манты будешь делать?
— Да, мама, сделаю
— Тесто раскатай тонко
— Хорошо
— Лука клади побольше, мясо мелко режь
— Хорошо, мама
— Пусть час стоят на пару. Не 40 минут
— Хорошо 😅
— Лучше я сама приеду 🙂
""", hero="madina")
chat("uz_dost_lagmon", "Do'stim", "D", "dost", "Do'stim: «Qovurma lag'monmi, suyuqmi?» 😂 Yozishma · Переписка с другом", """
< Tushlikka lag'monga boramizmi?
> Boramiz. Qovurma lag'monmi, suyuqmi?
< Albatta qovurma
> Yo'q, suyuq lag'mon zo'r
< Unda alohida-alohida boramiz :angry:
> Do'stlik lag'mongacha ekan-da :sweat:
< Mayli, kel. Men qovurma, sen suyuq. Hisobni sen to'laysan :smile:
""", """
— На обед на лагман пойдём?
— Пойдём. Жареный лагман или с бульоном?
— Конечно, жареный
— Нет, лагман с бульоном лучше
— Тогда пойдём по отдельности 😠
— Значит, дружба до лагмана 😅
— Ладно, приходи. Я жареный, ты с бульоном. Счёт платишь ты 🙂
""", hero="jasur")
chat("uz_oyi_shorva", "Oyijon", "O", "oyi", "Oyijon: «Dori — dori, sho'rva — davo» ❤️ Yozishma · Переписка с мамой", """
< Jasur, ovozing nega xirillab qoldi?
> Shamollabman, oyi
< Hozir sho'rva qilib olib boraman
> Oyi, dori ichdim, yaxshiman
< Dori — dori. Sho'rva — davo :heart:
> Mayli, keling :smile:
< Qalampirni ko'p solaman. Ertaga sakrab yurasan :laugh:
""", """
— Жасур, почему голос охрип?
— Простыл, мам
— Сейчас сварю шурпу и привезу
— Мам, я выпил лекарство, мне лучше
— Лекарство — это лекарство. А шурпа — исцеление ❤️
— Ладно, приезжайте 🙂
— Перца побольше положу. Завтра будешь прыгать 😆
""", hero="jasur")
chat("uz_buvi_halim", "Buvijon", "B", "buvi", "Buvijon: «Halim shoshilishni yoqtirmaydi» 😂 Yozishma · Переписка с бабушкой", """
< Kecha tun bo'yi halim qaynatdim
> Buvi, nega tun bo'yi?
< Halim shoshilishni yoqtirmaydi
> Men ham :smile: Ertalab kelaman
< Ertalab soat 7 da kel. Keyin qolmaydi
> Kimga ketadi?
< Butun mahallaga :laugh:
""", """
— Вчера всю ночь варила халим
— Бабуль, почему всю ночь?
— Халим не любит спешки
— Я тоже 🙂 Утром приду
— Приходи утром в 7. Потом не останется
— А кому уйдёт?
— Всей махалле 😆
""", hero="sardor")
chat("uz_xotin_dimlama", "Xotinim", "X", "xotin", "Xotinim: «Kechki ovqatga dimlama qildim» 😂 Yozishma · Переписка с женой", """
< Kechki ovqatga dimlama qildim
> Zo'r! Nima solding?
< Go'sht, kartoshka, karam, sabzi, bulg'or qalampiri, pomidor...
> Hammasi bormidi?
< Muzlatgichda nima bo'lsa, hammasi :smile:
> Unda kechagi pitsa ham ichidami? :eyes:
< Yangi retsept :laugh:
""", """
— На ужин сделала димламу
— Класс! Что положила?
— Мясо, картошку, капусту, морковь, болгарский перец, помидоры...
— Всё было?
— Всё, что было в холодильнике 🙂
— Тогда и вчерашняя пицца внутри? 👀
— Новый рецепт 😆
""", hero="jasur")
chat("uz_qoshni_mastava", "Qo'shni", "Q", "qoshni", "Qo'shni: «Kosamni bo'sh qaytarmang!» 😂 Yozishma · Переписка с соседкой", """
< Qo'shni, mastava pishirdim, bir kosa chiqardim :smile:
> Rahmat, opa! Juda mazali
< Kosamni qachon qaytarasiz?
> Hozir yuvib beraman
< Bo'sh qaytarmang-a, odat shunaqa :eyes:
> Ichiga nima solay?
< Nima pishirgan bo'lsangiz :smile:
> Men faqat makaron qaynatdim :sweat:
< Mayli, makaron ham ovqat :laugh:
""", """
— Соседка, сварила маставу, вынесла вам пиалу 🙂
— Спасибо, опа! Очень вкусно
— Когда пиалу вернёте?
— Сейчас помою и отдам
— Только пустой не возвращайте, обычай такой 👀
— А что положить?
— Что приготовили 🙂
— Я только макароны сварила 😅
— Ладно, макароны тоже еда 😆
""")
FOOD_1312 = ["uz_oyi_chuchvara", "uz_buvi_somsa", "uz_dada_kabob", "uz_oyi_shorva", "uz_qoshni_mastava",
             "uz_dost_lagmon", "uz_xotin_dimlama", "uz_buvi_halim", "uz_qaynona_manti", "uz_xotin_norin"]
_dated = set(WIN) | set(WIN_AT)
_p = 30
for _k in FOOD_1312:
    while ORDER[_p] in _dated:
        _p += 1
    ORDER.append(ORDER[_p])
    ORDER[_p] = _k
    _p += 8
assert len(ORDER) == len(set(ORDER)) and all(k in CHATS for k in FOOD_1312)

# 13.12.2026: постоянные герои (claude/oila-qahramonlar.md) — две переписки про них; бабушка пишет кириллицей (uz_chats.with_kiril)
chat("uz_buvi_lotin", "Buvijon", "B", "buvi", "Buvijon: «Endi lotinchada yozaman» 😂 Yozishma · Переписка с бабушкой", """
< Sardorjon, kecha nega telefonni ko'tarmading?
> Buvi, darsda edim. Iltimos, lotinchada yozing, kirillchani sekin o'qiyman :sweat:
< Men maktabda shunday o'qiganman
> Hozir hamma lotinchada yozadi-ku
< Yaxshi, endi lotinchada yozaman
> Buvi, bu ham kirillcha :rofl:
< Mayli, sekinroq o'qi :smile:
""", """
— Сардорджон, почему вчера не взял трубку?
— Бабуль, был на паре. Пожалуйста, пишите латиницей, кириллицу я читаю медленно 😅
— Я так в школе училась
— Сейчас же все пишут латиницей
— Хорошо, теперь буду писать латиницей
— Бабуль, это тоже кириллица 🤣
— Ничего, читай помедленнее 🙂
""", hero="sardor")

chat("uz_qaynim_mehmon", "Qaynim", "Q", "aka", "Qaynim: «Faqat 5 kishi» 😂 Yozishma · Невестка и деверь", """
< Kelinoyi, bugun uyda nima ovqat?
> Mastava. Nima edi?
< Kechqurun do'stlarim bilan kiramiz :smile:
> Necha kishi?
< Faqat 5 kishi
> O'tgan safar ham «5 kishi» degandingiz, 12 kishi keldi :sweat:
< Bu safar rostdan 5 kishi. Qolgani ertaga keladi :smile:
""", """
— Невестушка, что сегодня дома на ужин?
— Мастава. А что?
— Вечером зайдём с друзьями 🙂
— Сколько человек?
— Всего 5
— В прошлый раз тоже говорили «5 человек», а пришло 12 😅
— В этот раз правда 5. Остальные придут завтра 🙂
""", hero="madina")

for _new, _at in [("uz_buvi_lotin", "uz_dost_kafe"), ("uz_qaynim_mehmon", "uz_xotin_qarz")]:
    _i = ORDER.index(_at)
    ORDER.append(ORDER[_i])
    ORDER[_i] = _new
assert len(ORDER) == len(set(ORDER)) and {"uz_buvi_lotin", "uz_qaynim_mehmon"} <= set(CHATS)

# 22.12.2026: +20 переписок (запас был на 26 дней — до месяца), зимние темы, без Нового года (выйдут после 17.01)

chat("uz_oyi_dubay_qor", "Oyijon", "O", "oyi", "Oyijon: «Qor yog'yapti, ehtiyot bo'l» ❤️ Yozishma · Переписка с мамой", """
< Jasurjon, Toshkentda qor yog'yapti, ehtiyot bo'l
> Oyi, men Dubaydaman, ishda
< Bilaman
< Baribir ehtiyot bo'l. Issiqdan :love:
""", """
— Джасур, в Ташкенте снег, будь осторожен
— Мам, я в Дубае, по работе
— Знаю
— Всё равно береги себя. От жары 😍
""", hero="jasur")

chat("uz_xotin_kiyim", "Xotinim", "X", "xotin", "Xotinim: «To'yga kiyadigan narsam yo'q» 😅 Yozishma · Переписка с женой", """
< To'yga kiyadigan narsam yo'q
> Shkafda 30 ta ko'ylak bor-ku
< Hammasini hamma ko'rgan :angry:
> Unda men ham yangi kostyum olaymi?
< Sen o'sha kostyumda yaxshisan :smile:
""", """
— Мне нечего надеть на свадьбу
— В шкафу же 30 платьев
— Их все уже все видели 😠
— Тогда и мне новый костюм купить?
— Тебе и в том костюме хорошо 🙂
""", hero="jasur")

chat("uz_buvi_xotira", "Buvijon", "B", "buvi", "Buvijon: «Telefonim to'lib qoldi» ❤️ Yozishma · Переписка с бабушкой", """
< Sardorjon, telefonim «xotira to'ldi» deyapti
> Buvi, eski videolarni o'chiring
< O'chira olmayman
> Nega?
< Hammasi seni videolaring :love:
""", """
— Сардорджон, телефон пишет «память заполнена»
— Бабуль, удалите старые видео
— Не могу удалить
— Почему?
— Там все видео про тебя 😍
""", hero="sardor")

chat("uz_qaynona_non", "Qaynonam", "Q", "qaynona", "Qaynonam: «Non yopdingmi?» 🙈 Yozishma · Свекровь и невестка", """
< Madina, bugun non yopdingmi?
> Ha, oyijon :smile:
< Suratini yubor
> :photo:
< Orqada do'konning paketi turibdi :eyes:
> Oyijon, paket ham uyda yopilgan :sweat:
""", """
— Мадина, сегодня лепёшки пекла?
— Да, мама 🙂
— Пришли фото
— 📷 Фото
— Сзади пакет из магазина стоит 👀
— Мама, пакет тоже домашний 😅
""", hero="madina")

chat("uz_dost_futbol_qor", "Do'stim", "D", "dost", "Do'stim: «Qor bo'lsa ham futbol» 😂 Yozishma · Переписка с другом", """
< Bugun futbol, qor bo'lsa ham
> Maydon qor bilan qoplangan
< Hech gap yo'q
> To'p oq-ku, yo'qotib qo'yamiz :sweat:
< To'pni bo'yab olamiz :smile:
""", """
— Сегодня футбол, даже если снег
— Поле всё в снегу
— Ничего страшного
— Мяч же белый, потеряем 😅
— Покрасим мяч 🙂
""", hero="jasur")

chat("uz_boshliq_korporativ", "Boshliq", "B", "boshliq", "Boshliq: «Har kim bitta taom olib keladi» 😅 Yozishma · Переписка с начальником", """
< Jasur, korporativda har kim bitta taom olib keladi
> Yaxshi, men salat olib kelaman
< Salatni Dilnoza opa oladi
> Unda nima olib kelay?
< Osh. 40 kishiga :smile:
""", """
— Джасур, на корпоратив каждый приносит по блюду
— Хорошо, я принесу салат
— Салат несёт Дильноза-опа
— Тогда что мне принести?
— Плов. На 40 человек 🙂
""", hero="jasur")

chat("uz_opa_ot", "Opajon", "O", "opa", "Opajon: «Bolam ot so'radi» 😂 Yozishma · Переписка с сестрой", """
< Ertaga Alisherning tug'ilgan kuni, kel
> Albatta! Nima sovg'a qilay?
< U haqiqiy ot so'radi
> Opa...
< O'yinchoq ot olib kel, lekin u farqini biladi :sweat:
""", """
— Завтра день рождения Алишера, приходи
— Конечно! Что подарить?
— Он попросил настоящую лошадь
— Сестра...
— Принеси игрушечную, но он разницу знает 😅
""", hero="jasur")

chat("uz_qoshni_qor", "Qo'shni", "Q", "qoshni", "Qo'shni: «Darvozam oldini tozaladingizmi?» 😂 Yozishma · Переписка с соседом", """
< Jasur, darvozam oldidagi qorni siz tozaladingizmi? Rahmat!
> Yo'q, aka
< Unda kim?
> Men o'z qorimni sizning darvozangizga surdim :sweat:
""", """
— Джасур, это вы почистили снег у моих ворот? Спасибо!
— Нет, ака
— А кто тогда?
— Я свой снег к вашим воротам сдвинул 😅
""", hero="jasur")

chat("uz_taksi_qor", "Taksi", "T", "taksi", "Taksi: «Qor yog'di — narx ikki barobar» 😂 Yozishma · Переписка с таксистом", """
< Qor yog'di, narx ikki barobar
> Nega?
< Dvorniklar ikki barobar ishlayapti :smile:
""", """
— Снег пошёл, цена в два раза выше
— Почему?
— Дворники в два раза больше работают 🙂
""")

chat("uz_guruh_non", "Oila guruhi", "O", "guruh", "Oila guruhi: «Sovuqda kim non olib keladi?» 😂 Yozishma · Семейный чат", """
<Oyim> Uyda non qolmadi. Kim chiqadi?
<Akam> Men ishdaman
<Singlim> Men darsdaman
> Men ham bandman
<Bobom> Men allaqachon qaytdim. Non ham, somsa ham :smile:
""", """
Мама: Дома хлеба нет. Кто сходит?
Брат: Я на работе
Сестра: Я на занятиях
— Я тоже занят
Дедушка: Я уже вернулся. И хлеб, и самса 🙂
""", hero="sardor")

chat("uz_dada_yangilik", "Dadam", "D", "dada", "Dadam: «Internetda yozibdi…» 😂 Yozishma · Переписка с папой", """
< Sardor, internetda yozibdi: «Ertaga quyosh chiqmaydi»
> Dada, bu shunchaki bulutli bo'ladi degani
< Men allaqachon sham sotib oldim :sweat:
""", """
— Сардор, в интернете написано: «Завтра солнце не взойдёт»
— Пап, это просто значит, что будет облачно
— А я уже свечи купил 😅
""", hero="sardor")

chat("uz_qaynona_gilam", "Qaynonam", "Q", "qaynona", "Qaynonam: «Gilamni qor bilan tozalaymiz» 🙈 Yozishma · Свекровь и невестка", """
< Madina, gilamlarni qachon tozalaymiz?
> Bahorda, oyijon
< Qor bilan tozalasak bo'ladi. Biz yoshligimizda shunday qilardik
> Oyijon, biz 9-qavatda turamiz :sweat:
< Lift bor-ku :smile:
""", """
— Мадина, когда будем чистить ковры?
— Весной, мама
— Можно снегом почистить. Мы в молодости так делали
— Мама, мы живём на 9 этаже 😅
— Лифт же есть 🙂
""", hero="madina")

chat("uz_boshliq_masofaviy", "Boshliq", "B", "boshliq", "Boshliq: «Ertaga ofisga kelmang» 😅 Yozishma · Переписка с начальником", """
< Jasur, ertaga ofisga kelish shart emas
> Ura! :love:
< Uydan ishlaysiz
< Kamera soat 8:00 dan yoqiq bo'lsin :smile:
""", """
— Джасур, завтра в офис приходить не нужно
— Ура! 😍
— Работаете из дома
— Камера включена с 8:00 🙂
""", hero="jasur")

chat("uz_oyi_uy_vazifa", "Oyijon", "O", "oyi", "Oyijon: «Jiyaningga yordam ber» 😂 Yozishma · Переписка с мамой", """
< Sardor, jiyaningga matematikadan yordam ber
> Oyi, men ham bilmayman
< Men ustoziga qo'ng'iroq qildim
> U nima dedi?
< U ham bilmas ekan :sweat:
""", """
— Сардор, помоги племяннику с математикой
— Мам, я тоже не знаю
— Я позвонила его учительнице
— И что она сказала?
— Она тоже не знает 😅
""", hero="sardor")

chat("uz_xotin_qorbobo", "Xotinim", "X", "xotin", "Xotinim: «Bolalar bilan qorbobo yasadik» 😂 Yozishma · Переписка с женой", """
< Bolalar bilan qorbobo yasadik :photo:
> Zo'r! Lekin unda mening shapkam-ku
< Sening shapkang issiqroq :smile:
> Sharfim ham? :angry:
< Qorbobo ham sovqotadi-da :love:
""", """
— Мы с детьми слепили снеговика 📷
— Классно! Но на нём моя шапка
— Твоя шапка теплее 🙂
— И мой шарф тоже? 😠
— Снеговик тоже мёрзнет 😍
""", hero="jasur")

chat("uz_dost_yugurish", "Do'stim", "D", "dost", "Do'stim: «Ertalab yuguramiz» 😂 Yozishma · Переписка с другом", """
< Ertaga ertalab yuguramiz!
> Tashqarida -15
< Mayli
< Unda kafegacha yuguramiz :smile:
""", """
— Завтра утром бегаем!
— На улице -15
— Ладно
— Тогда бежим до кафе 🙂
""", hero="jasur")

chat("uz_qoshni_mashina", "Qo'shni", "Q", "qoshni", "Qo'shni: «Mashinangiz 40 daqiqa o't olib turibdi» 😂 Yozishma · Переписка с соседом", """
< Mashinangiz 40 daqiqadan beri o't olib turibdi
> Bilaman, isitayapman
< Qachon ketasiz?
> Choyimni ichib bo'lay, keyin :smile:
""", """
— Ваша машина уже 40 минут заведена
— Знаю, прогреваю
— Когда уедете?
— Чай допью — и поеду 🙂
""", hero="jasur")

chat("uz_bobo_radio", "Bobojon", "B", "bobo", "Bobojon: «Radioda seni aytishdi!» ❤️ Yozishma · Переписка с дедушкой", """
< Jasur, radioda seni aytishdi!
> Meni? Nima deyishdi?
< «Jasur ismli yigit sovrin yutdi»
> Bobo, bu men emasman
< Bilaman. Lekin baribir faxrlanaman :love:
""", """
— Джасур, по радио тебя назвали!
— Меня? Что сказали?
— «Парень по имени Джасур выиграл приз»
— Дедушка, это не я
— Знаю. Но всё равно горжусь 😍
""", hero="jasur")

chat("uz_ukam_oshxona", "Ukam", "U", "aka", "Ukam: «Telefonimga 10 ming tashla» 😂 Yozishma · Переписка с братом", """
< Aka, telefonimga 10 ming tashla
> Nimaga?
< Oshxonada navbatdaman
> Ovqatgami?
< Yo'q. Oldimda bir qiz turibdi, unga choy olib bermoqchiman :love:
""", """
— Брат, кинь мне на телефон 10 тысяч
— Зачем?
— Я в столовой в очереди
— На еду?
— Нет. Передо мной стоит девушка, хочу угостить её чаем 😍
""", hero="jasur")

chat("uz_guruh_surat", "Oila guruhi", "O", "guruh", "Oila guruhi: «Soat 7 da surat uchun yig'ilamiz» 😂 Yozishma · Семейный чат", """
<Oyim> Ertaga soat 7 da hamma surat uchun yig'ilsin
<Akam> Kelaman
<Singlim> Kelaman
> :photo:
<Oyim> Sardor, bu suratda sen yotoqdasan :eyes:
""", """
Мама: Завтра в 7 все собираемся на фото
Брат: Приду
Сестра: Приду
— 📷 Фото
Мама: Сардор, на этом фото ты в кровати 👀
""", hero="sardor")


ORDER += ['uz_oyi_dubay_qor', 'uz_xotin_kiyim', 'uz_buvi_xotira', 'uz_qaynona_non', 'uz_dost_futbol_qor', 'uz_boshliq_korporativ', 'uz_opa_ot', 'uz_qoshni_qor', 'uz_taksi_qor', 'uz_guruh_non', 'uz_dada_yangilik', 'uz_qaynona_gilam', 'uz_boshliq_masofaviy', 'uz_oyi_uy_vazifa', 'uz_xotin_qorbobo', 'uz_dost_yugurish', 'uz_qoshni_mashina', 'uz_bobo_radio', 'uz_ukam_oshxona', 'uz_guruh_surat']
assert len(ORDER) == len(set(ORDER)) and all(k in CHATS for k in ORDER[-20:])


# ───────────── 23.12.2026: сериалы — слот 16:35 Ташкента (Михаил: «одну, самую слабую… под одну в день, чтобы
# продолжалась на следующий… когда на 2, когда на 3»; «прям сильные истории, которые цепляют… юмор оставь»).
# Слот 2 (16:35) за 14–21.12 самый слабый: медиана ≈46 тыс., один ролик больше 100 тыс. (у остальных по три).
# Часть 1…N-1 кончается на интересном месте и призывом «Davomi ertaga — obuna boʻling»; последняя — «Ertaga — yangi hikoya».
# Бот (uz_run.next_chat) в слот SERIES_SLOT берёт следующую часть из SERIES, в описание части 2+ кладёт ссылку на прошлую.
DAVOMI = ("Davomi ertaga — obuna boʻling, oʻtkazib yubormang!", "Продолжение завтра — подпишитесь, чтобы не пропустить!")
OXIRI = ("Ertaga — yangi hikoya! Obuna boʻling", "Завтра — новая история! Подписывайтесь")

# 1. Тёща с кошкой (3 части) — Жасур и жена
chat("uz_s_mushuk_1", "Xotinim", "X", "xotin", "Xotinim: «Oyim 2 kunga keladilar» 1-qism 🙈 Yozishma · Переписка с женой", """
< Jasur, oyim ertaga keladilar. 2 kunga
> Yaxshi, kutib olamiz :smile:
< Faqat… 3 ta chamadon bilan :sweat:
> 2 kunga 3 ta chamadon?
< Bittasida sovg'alar, bittasida idishlar
> Uchinchisida-chi?
< Mushuk :eyes:
> Qanaqa mushuk?!
< Oyim mushuksiz uxlay olmaydilar :love:
> Bizda-ku 30 kilolik it bor… :sweat:
""", """
— Джасур, мама завтра приезжает. На 2 дня
— Хорошо, встретим 🙂
— Только… с 3 чемоданами 😅
— На 2 дня 3 чемодана?
— В одном подарки, в другом посуда
— А в третьем?
— Кошка 👀
— Какая кошка?!
— Мама без кошки не может спать 😍
— У нас же пёс на 30 килограммов… 😅
""", hero="jasur", theme="mint", ask=DAVOMI)

chat("uz_s_mushuk_2", "Xotinim", "X", "xotin", "Xotinim: «Tezroq uyga kel!» 2-qism 😂 Yozishma · Переписка с женой", """
< Jasur, tezroq uyga kel!
> Nima bo'ldi?
< Mushuk itni oshxonadan haydab chiqardi :eyes:
> Itimiz 30 kilo-ku!
< Mushuk 3 kilo. Lekin xarakteri oyimnikiga o'xshaydi :sweat:
> Hozir it qayerda?
< Sening ko'rpangda yotibdi, qo'rqib ketgan
> Men qayerda yotaman?
< Oyim aytdilar: «Jasur divanda yotsin, u yosh» :smile:
> Oyingiz necha kunga keldilar edi? :think:
< Ikki kunga… Lekin chamadonlarni ochib bo'ldilar :sweat:
""", """
— Джасур, быстрее домой!
— Что случилось?
— Кошка выгнала собаку с кухни 👀
— Наш пёс же 30 кило!
— Кошка — 3 кило. Но характер как у мамы 😅
— А пёс сейчас где?
— Лежит на твоём одеяле, напуганный
— А я где буду спать?
— Мама сказала: «Пусть Джасур спит на диване, он молодой» 🙂
— А мама на сколько дней приехала? 🤔
— На два дня… Но чемоданы она уже распаковала 😅
""", hero="jasur", theme="mint", ask=DAVOMI, prev="uz_s_mushuk_1")

chat("uz_s_mushuk_3", "Xotinim", "X", "xotin", "Xotinim: «Oyim ketyaptilar» 3-qism 😅 Yozishma · Переписка с женой", """
< Jasur, xursand bo'l! Oyim bugun ketyaptilar :love:
> Bir haftadan keyin-a :sweat:
< 2 kun dedilar, 7 kun bo'ldi xolos
> Mushuk ham ketyaptimi?
< Yo'q, mushuk qoladi :eyes:
> Nega?!
< Mushuk bilan it do'st bo'lib qolishibdi. Ajratib bo'lmaydi :love:
> Mayli. Men ham divandan ko'rpamga qaytsam bo'ladimi?
< U yerda endi ikkalasi yotishadi :rofl:
""", """
— Джасур, радуйся! Мама сегодня уезжает 😍
— Через неделю-то 😅
— Сказала 2 дня, а прошло всего 7
— А кошка тоже уезжает?
— Нет, кошка остаётся 👀
— Почему?!
— Кошка с собакой подружились. Их не разлучить 😍
— Ладно. А мне с дивана можно вернуться на своё одеяло?
— Там теперь спят они оба 🤣
""", hero="jasur", theme="mint", ask=OXIRI, prev="uz_s_mushuk_2")


# 26.12.2026 (Михаил: «поработай над сценариями — чтобы смешно и охота было смотреть», по аналитике): части сериалов
# сжаты до 5–7 сообщений (~15–20 с, как лучшие ролики канала; «Tezroq uyga kel!» 2-qism на 31 с досматривали хуже всех),
# в каждой части — своя развязка, часть 2+ понятна без первой; темы — еда, соседи, папа и телефон (лидеры канала).
# 2. Соседский Wi-Fi (2 части) — Жасур и соседка
chat("uz_s_wifi_1", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Wi-Fi parolingizni bering» 1-qism 😅 Yozishma · Переписка с соседкой", """
< Jasur, Wi-Fi parolingizni bir oyga bering. O'zimiznikini o'rnatguncha
> Mayli, opa: jasur2026
> Opa, bir oy o'tdi. O'zingiznikini o'rnatdingizmi?
< Ha! Kuchaytirgich o'rnatdik :smile:
< Endi sizning internet 3-qavatda ham ushlayapti :love:
> …Mayli, opa. Men ham bir narsa o'rnataman :think:
""", """
— Жасур, дай пароль от Wi-Fi на месяц. Пока свой не проведём
— Хорошо, апа: jasur2026
— Апа, месяц прошёл. Провели свой?
— Да! Поставили усилитель 🙂
— Теперь ваш интернет ловит даже на 3-м этаже 😍
— …Ладно, апа. Я тоже кое-что поставлю 🤔
""", hero="jasur", theme="light", ask=DAVOMI, jumps={2: (43200, "Bir oydan keyin")})

chat("uz_s_wifi_2", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Wi-Fi nomi nega o'zgardi?» 2-qism 😂 Yozishma · Переписка с соседкой", """
< Jasur, Wi-Fi'ingizning nomi o'zgaribdi :eyes:
< «Qo'shni opa, oyiga 50 ming» ?!
> Qo'shnilarga chegirma. Boshqalarga 100 ming :smile:
< Pul o'rniga har juma osh olib chiqsam-chi? :think:
> Yangi parol: oshjuma :love:
""", """
— Жасур, у вашего Wi-Fi поменялось название 👀
— «Апа-соседка, 50 тысяч в месяц» ?!
— Соседям скидка. Остальным 100 тысяч 🙂
— А если вместо денег по пятницам буду приносить плов? 🤔
— Новый пароль: oshjuma 😍
""", hero="jasur", theme="light", ask=OXIRI, prev="uz_s_wifi_1")

# 3. Сватовство (3 части) — Сардор, мама, Нилуфар
chat("uz_s_sovchi_1", "Oyijon", "O", "oyi", "Oyijon: «Bugun sovchilikka boramiz» 1-qism 🙈 Yozishma · Переписка с мамой", """
< Sardor, kechqurun uyda bo'l. Sovchilikka boramiz
> Kimga?
< Senga-da! Qiz qo'shni mahalladan, ismi Nilufar
> Qaysi Nilufar? :eyes:
< Nega birdan qiziqib qolding? :think:
> Oyi… kecha internetda bir Nilufar bilan tanishgandim :sweat:
< Hozir uning onasi menga yozdi… :eyes:
""", """
— Сардор, вечером будь дома. Идём свататься
— К кому?
— За тебя же! Девушка из соседней махалли, зовут Нилуфар
— Какая Нилуфар? 👀
— А что это ты вдруг заинтересовался? 🤔
— Мам… вчера я в интернете познакомился с одной Нилуфар 😅
— Сейчас её мама мне написала… 👀
""", hero="sardor", theme="ornament", ask=DAVOMI)

chat("uz_s_sovchi_2", "Oyijon", "O", "oyi", "Oyijon: «Qizning onasi savol berdi» 2-qism 😅 Yozishma · Переписка с мамой", """
< Nilufarning onasi so'radi: «Yigit nima ish qiladi?»
> Dasturchi deng
< Aytdim. «Kun bo'yi o'yin o'ynaydimi?» dedi :sweat:
> Oyi!
< Dadang «Ha, kechasi ham» dedi :rofl:
> Dadam ham o'sha yerdami?!
< Ha. «Osh qachon bo'ladi?» deb so'rayapti :eyes:
""", """
— Мама Нилуфар спросила: «Чем занимается жених?»
— Скажите — программист
— Сказала. «Это весь день в игры играет?» — спросила 😅
— Мам!
— Папа твой сказал: «Да, и ночью тоже» 🤣
— Папа тоже там?!
— Да. Спрашивает: «А плов когда будет?» 👀
""", hero="sardor", theme="ornament", ask=DAVOMI, prev="uz_s_sovchi_1")

chat("uz_s_sovchi_3", "Nilufar", "N", "sevgi", "Nilufar: «Kun bo'yi o'yin o'ynaysizmi?» 3-qism 😂 Yozishma · Переписка с Нилуфар", """
< Salom, Sardor. Siz kun bo'yi o'yin o'ynarkansiz :eyes:
> Yo'q! Dadam o'ynaydi. Men faqat yutaman :smile:
< :laugh: Bitta savol: osh qila olasizmi?
> Yo'q…
< Yaxshi. Men ham qila olmayman :love:
> Unda kim qiladi?
< Ikkala onamiz :rofl:
""", """
— Привет, Сардор. Говорят, вы весь день в игры играете 👀
— Нет! Играет папа. Я только выигрываю 🙂
— 😂 Один вопрос: плов готовить умеете?
— Нет…
— Отлично. Я тоже не умею 😍
— А кто тогда будет готовить?
— Обе наши мамы 🤣
""", hero="sardor", theme="ornament", ask=OXIRI, prev="uz_s_sovchi_2")

# 4. Папин новый телефон (2 части) — семейный чат, новогодний подарок
chat("uz_s_tel_1", "Oila guruhi", "O", "guruh", "Oila guruhi: «Dadam yangi telefon oldi» 1-qism 😂 Yozishma · Семейный чат", """
<Dadam> Hammaga salom! Yangi telefon oldim :ok:
<Oyim> Tabriklaymiz! Faqat ovozli xabar yubormang
<Dadam> [voice 0:47]
<Singlim> Dada, kamerangiz yonib turibdi :eyes:
<Dadam> Qayerda?
> Dada, siz jonli efirdasiz. 300 kishi ko'ryapti :sweat:
""", """
Папа: Всем привет! Купил новый телефон 👌
Мама: Поздравляем! Только голосовые не присылайте
Папа: 🎤 Голосовое 0:47
Сестрёнка: Пап, у вас камера горит 👀
Папа: Где?
Я: Пап, вы в прямом эфире. Смотрят 300 человек 😅
""", hero="sardor", theme="night", ask=DAVOMI, latin=True)   # latin: «[voice 0:47]» не переводить в кириллицу

chat("uz_s_tel_2", "Oila guruhi", "O", "guruh", "Oila guruhi: «Dadam mashhur bo'ldi» 2-qism 😂 Yozishma · Семейный чат", """
<Singlim> Dadamning videosini 50 ming kishi ko'ribdi! :eyes:
<Akam> Kechagi efir. Dadam 1 soat «Alo? Alo?» degan :rofl:
<Dadam> Men sizlarga qo'ng'iroq qilgandim-ku
> Dada, sizga 2 ming kishi obuna bo'libdi :laugh:
<Oyim> Hech narsa demang!
<Dadam> Kech. Bugun soat 8 da yana efir: «Alo, alo — 2-qism» :rofl:
""", """
Сестрёнка: Папино видео посмотрели 50 тысяч человек! 👀
Брат: Вчерашний эфир. Папа целый час говорил в телефон «Алло? Алло?» 🤣
Папа: Я же вам звонил
Я: Пап, на вас подписались 2 тысячи человек 😂
Мама: Ничего им не говорите!
Папа: Поздно. Сегодня в 8 снова эфир: «Алло, алло — 2-я часть» 🤣
""", hero="sardor", theme="night", ask=OXIRI, prev="uz_s_tel_1")

# 5. Соседская миска (3 части) — Мадина и соседка; тема лучшего ролика канала («Kosamni boʻsh qaytarmang!»)
chat("uz_s_kosa_1", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Osh qildim, bir kosa chiqardim» 1-qism 😁 Yozishma · Переписка с соседкой", """
< Madina, osh qildim, bir kosa chiqardim :love:
> Rahmat, opa! Kosangizni ertaga qaytaraman
< Shoshilmang. Faqat bo'sh qaytarmang :smile:
> Opa, kosangizga chuchvara solib chiqdim :love:
< Voy, rahmat! Endi men qarzdor bo'ldim :sweat:
< Ertaga somsa bilan qaytaraman :eyes:
> Opa… bu kosa bizdan chiqmay qoladi-ku :rofl:
""", """
— Мадина, сделала плов, вынесла вам миску 😍
— Спасибо, апа! Миску завтра верну
— Не спешите. Только пустой не возвращайте 🙂
— Апа, положила в вашу миску чучвару 😍
— Ой, спасибо! Теперь я в долгу 😅
— Завтра верну с самсой 👀
— Апа… так эта миска от нас никогда не уйдёт 🤣
""", hero="madina", theme="paper", ask=DAVOMI, jumps={3: (1440, "Ertasiga")})

chat("uz_s_kosa_2", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Endi bu obro' masalasi» 2-qism 😂 Yozishma · Переписка с соседкой", """
< Madina, kosangizni somsa bilan qaytardim :love:
> Rahmat! Ichiga manti solib yubordim :smile:
< Manti uchun endi palov qilishim kerak :sweat:
> Opa, biz shunchaki kosani qaytaryapmiz-ku
< Endi bu kosa emas, obro' masalasi :angry:
< Jasur ham qo'shilsin: qozon kabob qilsin! :eyes:
""", """
— Мадина, вернула вашу миску с самсой 😍
— Спасибо! Положила вам туда манты 🙂
— За манты мне теперь придётся плов варить 😅
— Апа, мы же просто миску возвращаем
— Это уже не миска, это дело чести 😠
— Пусть и Жасур подключится: сделает казан-кабоб! 👀
""", hero="madina", theme="paper", ask=DAVOMI, prev="uz_s_kosa_1")

chat("uz_s_kosa_3", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Qozonni chiqaring» 3-qism 🤣 Yozishma · Переписка с соседкой", """
> Opa, Jasur qozon kabob qildi. Kosaga sig'madi :sweat:
< Unda qozonni chiqaring :smile:
> Qozonni qaytarasizmi?
< Albatta! Bo'sh emas :love:
> Ichida nima bo'ladi?
< Butun mahalla. Ertaga hammamiz sizlarnikida osh yeymiz :rofl:
""", """
— Апа, Жасур сделал казан-кабоб. В миску не влез 😅
— Тогда выносите казан 🙂
— А казан вернёте?
— Конечно! И не пустым 😍
— А что в нём будет?
— Вся махалля. Завтра все едим плов у вас 🤣
""", hero="madina", theme="paper", ask=OXIRI, prev="uz_s_kosa_2")

# 6. Папа ошибся группой (2 части) — тема «Oila guruhi: dadam adashib yozdi» (его пересматривают)
chat("uz_s_dadam_1", "Oila guruhi", "O", "guruh", "Oila guruhi: «Dadam mahalla guruhiga yozdi» 1-qism 😂 Yozishma · Семейный чат", """
<Dadam> Kalbasa, non, 2 kilo piyoz. Kechqurun olib kelaman
<Oyim> Bu guruh-ku :sweat:
<Dadam> Bilaman. Sizlarga ham aytdim
<Akam> Dada, bu guruhda 47 kishi bor :eyes:
<Dadam> Qanaqa 47?
> Dada, bu mahalla guruhi :rofl:
""", """
Папа: Колбаса, хлеб, 2 кило лука. Вечером принесу
Мама: Это же группа 😅
Папа: Знаю. Вам тоже сказал
Брат: Пап, в этой группе 47 человек 👀
Папа: Какие 47?
Я: Пап, это группа махалли 🤣
""", hero="sardor", theme="mint", ask=DAVOMI)

chat("uz_s_dadam_2", "Oila guruhi", "O", "guruh", "Oila guruhi: «Dadam biznes ochdi» 2-qism 😂 Yozishma · Семейный чат", """
<Dadam> Mahalladan 12 kishi menga pul yubordi :eyes:
<Oyim> Nimaga?!
<Dadam> Hammasi «menga ham 2 kilo piyoz» deyapti :sweat:
> Dada, endi siz mahallaning yetkazib beruvchisisiz :laugh:
<Dadam> Ertaga yana yozaman: «Go'sht kerakmi?» :smile:
<Oyim> Dadang biznes ochdi :rofl:
""", """
Папа: Мне 12 человек из махалли прислали деньги 👀
Мама: За что?!
Папа: Все пишут: «и мне 2 кило лука» 😅
Я: Пап, теперь вы доставщик всей махалли 😂
Папа: Завтра снова напишу: «Мясо кому нужно?» 🙂
Мама: Папа открыл бизнес 🤣
""", hero="sardor", theme="mint", ask=OXIRI, prev="uz_s_dadam_1")

# 27.12.2026 (Михаил «да»): «Qoʻshnining kosasi» — продолжение самого сильного ролика канала («Kosamni boʻsh
# qaytarmang!») — сразу после «Wi-Fi», пока зрители его помнят; остальные сериалы сдвинуты на его место.
SERIES = [["uz_s_mushuk_1", "uz_s_mushuk_2", "uz_s_mushuk_3"], ["uz_s_wifi_1", "uz_s_wifi_2"],
          ["uz_s_kosa_1", "uz_s_kosa_2", "uz_s_kosa_3"],
          ["uz_s_sovchi_1", "uz_s_sovchi_2", "uz_s_sovchi_3"], ["uz_s_tel_1", "uz_s_tel_2"],
          ["uz_s_dadam_1", "uz_s_dadam_2"]]
SERIES_KEYS = [k for s in SERIES for k in s]
# 24.12.2026 (Михаил: «сериалы в отдельный лист, чтобы люди быстрее первую серию нашли»): плейлист на каждый сериал,
# части добавляются по порядку (uz_run.series_playlists)
SERIES_NAMES = ["Qaynona va mushuk · Serial", "Qoʻshnining Wi-Fi'i · Serial", "Qoʻshnining kosasi · Serial",
                "Sovchilik · Serial", "Dadamning yangi telefoni · Serial", "Dadam va mahalla guruhi · Serial"]
assert len(SERIES_NAMES) == len(SERIES)
assert all(k in CHATS for k in SERIES_KEYS) and not set(SERIES_KEYS) & set(ORDER)
for _s in SERIES:
    assert all(len(CHATS[k]["msgs"]) == len(CHATS[k]["ru"]) for k in _s), _s

# 29.12.2026 (Михаил: «новогодние темы 30–31 погонять — интересно, как у них зайдут»): по две новогодние в день
# 30 и 31.12 — утро (09:35) и вечер (19:35), днём (13:35) обычная; 01.01 утром — «Buvijon: Yangi yil bilan!»,
# 02.01 утром — «Oyijon: Ovqat qoldi, olib ket». Без этого очередь успевала только по одной в день, а «Soat 12 da
# hamma uyda bo'lsin» (окно 30–31.12) пропускалась. Откат — удалить этот блок.
_NY_SEQ = ["uz_xotin_rasm", "uz_guruh_menyu", "uz_qoshni_parma", "uz_xotin_olivye", "uz_guruh_31",
           "uz_buvi_halim", "uz_dada_salyut", "uz_buvi_tabrik", "uz_dada_futbol", "uz_guruh_internet", "uz_oyi_qoldi"]
_pos = min(ORDER.index(_k) for _k in _NY_SEQ)
for _k in _NY_SEQ:
    ORDER.remove(_k)
ORDER[_pos:_pos] = _NY_SEQ
assert len(ORDER) == len(set(ORDER))

# ───────── партия 31.12.2026 (Михаил: «пополни на 30 дней»): +90 обычных и 12 сериалов (30 частей) ─────────
# Разбор: лучше всех — соседка и миска («Kosamni boʻsh qaytarmang!» 1,15M), мама и еда (чучвара 1,0M), жена
# «Non olib kel», папа «Qanaqa kitob?», семейный чат «dadam adashib yozdi», свекровь просит/зовёт.
# Роли героев строго: Jasur — муж Madina, старший брат; Madina — жена Jasur, невестка; Sardor — младший брат,
# студент, не женат. Время суток — по тексту (рендер сам ставит утро/ночь), где важно — at=.
chat("uz3_qoshni_somsa", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Somsa yopdim, issiqqina» 😁 Yozishma · Переписка с соседкой", """
< Madina, somsa yopdim, issiqqina, chiqarib beraymi?
> Rahmat, opa! :love:
< Faqat laganni bo'sh qaytarmang :smile:
> Opa, laganingizga palov solib chiqdim
< Voy! Endi men manti qilishim kerak :sweat:
> Opa, bu lagan ham bizdan chiqmay qoladi :rofl:
""", """
— Мадина, напекла самсы, горяченькая, вынести вам?
— Спасибо, апа! 😍
— Только поднос пустым не возвращайте 🙂
— Апа, положила вам на поднос плов
— Ой! Теперь мне надо делать манты 😅
— Апа, этот поднос тоже от нас не уйдёт 🤣
""", hero="madina")

chat("uz3_oyi_manti", "Oyijon", "O", "oyi", "Oyijon: «Ertaga manti tugamiz!» 😁 Yozishma · Переписка с мамой", """
< Bolam, ertaga manti tugamiz, kelasanmi?
> Albatta, oyijon :love:
< Ertalab soat 7 da kel
> 7 da?!
< Ha, 300 ta manti, kechgacha ulgurmaymiz :smile:
> Oyi, bizda 6 kishi-ku :sweat:
< Qo'shnilar ham bor :love:
""", """
— Сынок, завтра будем лепить манты, придёшь?
— Конечно, мама 😍
— Приходи к 7 утра
— К 7?!
— Да, 300 мантов, до вечера не успеем 🙂
— Мам, нас же 6 человек 😅
— Ещё соседи есть 😍
""", hero="jasur")

chat("uz3_xotin_non", "Xotinim", "X", "xotin", "Xotinim: «Non olib keling, faqat issig'idan» 😂 Yozishma · Переписка с женой", """
< Non olib keling, faqat issig'idan
> Xo'p
< Va ko'k choy
< Va qatiq
< Va bitta tort, mehmon keladi
> Kim keladi?
< Oyim. Yana olma, uzum, va gul :love:
""", """
— Купите хлеба, только горячего
— Хорошо
— И зелёного чая
— И катыка
— И торт, гости придут
— Кто придёт?
— Моя мама. Ещё яблоки, виноград и цветы 😍
""", hero="jasur")

chat("uz3_dada_qanaqa_film", "Dadam", "D", "dada", "Dadam: «Qanaqa kino ko'rayapsan?» 😂 Yozishma · Переписка с папой", """
< O'g'lim, nimaga xonangda chiroq yonib turibdi?
> Dars qilyapman, dada
< Qaysi darsda «GOOL!» deb baqirishadi? :eyes:
> Fizika… harakat haqida :sweat:
< Ertaga fizikadan baho ko'rsatasan :angry:
""", """
— Сынок, почему у тебя в комнате горит свет?
— Делаю уроки, пап
— На каком уроке кричат «ГОЛ!»? 👀
— Физика… про движение 😅
— Завтра покажешь оценку по физике 😠
""", hero="sardor")

chat("uz3_guruh_dada_adashdi", "Oila guruhi", "O", "guruh", "Oila guruhi: dadam yana adashib yozdi 😂 Yozishma · Семейный чат", """
<Dadam> Seni sog'indim, ertaga choyxonaga kel :love:
<Oyim> Kimga yozdingiz?
<Dadam> Rustam akamga
<Oyim> Bu oila guruhi :eyes:
<Akam> Dada, biz ham choyxonaga boraylikmi? :rofl:
<Dadam> Hammangiz kelinglar, osh menga :smile:
""", """
Папа: Скучаю по тебе, завтра приходи в чайхану 😍
Мама: Кому вы написали?
Папа: Рустам-аке
Мама: Это семейная группа 👀
Брат: Пап, нам тоже идти в чайхану? 🤣
Папа: Приходите все, плов за мной 🙂
""", hero="sardor")

chat("uz3_qaynona_shanba", "Qaynonam", "Q", "qaynona", "Qaynonam: «Shanba kuni ozgina ish bor» 😆 Yozishma · Свекровь и невестка", """
< Madina, shanba kuni kelasizlarmi? Ozgina ish bor
> Albatta, oyijon. Qanaqa ish?
< Gilam yuvish, deraza artish, somsa yopish
> Bu ozginami?
< Ha, ko'pi yakshanbaga :smile:
""", """
— Мадина, в субботу приедете? Есть немного работы
— Конечно, мама. Какая работа?
— Постирать ковры, помыть окна, испечь самсу
— Это немного?
— Да, основное — на воскресенье 🙂
""", hero="madina")

chat("uz3_qoshni_tuz", "Qo'shni", "Q", "qoshni", "Qo'shni: «Sizlarda guruch bormi?» 😂 Yozishma · Переписка с соседкой", """
< Assalomu alaykum, sizlarda bir piyola guruch bormi?
> Ha, bor
< Bitta sabzi ham?
> Bor
< Ozgina go'sht, piyoz va yog' ham? :smile:
> Opa, kelib biz bilan osh yeya qoling :sweat:
""", """
— Здравствуйте, у вас есть пиала риса?
— Да, есть
— И одна морковка?
— Есть
— И немного мяса, лука и масла? 🙂
— Апа, приходите к нам, поешьте плова 😅
""", hero="madina")

chat("uz3_oyi_paypoq", "Oyijon", "O", "oyi", "Oyijon: «Qalin kiyindingmi?» ❤️ Yozishma · Переписка с мамой", """
< Bolam, qalin kiyindingmi? Tashqarida sovuq
> Ha, oyijon
< Shapka?
> Ha
< Jun paypoq?
> Oyi, men 30 yoshdaman :sweat:
< 30 yoshdagilar ham shamollaydi :love:
""", """
— Сынок, тепло оделся? На улице холодно
— Да, мама
— Шапку?
— Да
— Шерстяные носки?
— Мам, мне 30 лет 😅
— 30-летние тоже простужаются 😍
""", hero="jasur")

chat("uz3_sevgi_hech_narsa", "Sevgilim", "S", "sevgi", "Sevgilim: «Menga hech narsa kerak emas» 🙈 Переписка с любимой", """
> Tug'ilgan kuningga nima olib beray?
< Hech narsa kerak emas
> Rostdanmi?
< Ha
> Xo'p
< «Xo'p» nima degani? Rostdan hech narsa olmaysanmi? :angry:
""", """
— Что подарить тебе на день рождения?
— Ничего не надо
— Правда?
— Да
— Хорошо
— Что значит «хорошо»? Ты правда ничего не купишь? 😠
""", hero="sardor")

chat("uz3_qaynona_olib_kelma", "Qaynonam", "Q", "qaynona", "Qaynonam: «Jasurni olib kelmang» 🙈 Свекровь и невестка", """
< Madina, ertaga bizga kel, palov qildim
> Xo'p, oyijon. Jasur ham keladi
< Jasurni olib kelma
> Nimaga?
< U kelsa, palovning yarmini yeydi :smile:
""", """
— Мадина, приходи завтра к нам, я сделала плов
— Хорошо, мама. Жасур тоже придёт
— Жасура не бери
— Почему?
— Если он придёт, полплова съест 🙂
""", hero="madina")

chat("uz3_dada_telefon_yangi", "Dadam", "D", "dada", "Dadam yangi telefon oldi 😂 Yozishma · Переписка с папой", """
< O'g'lim, yangi telefon oldim
> Tabriklayman, dada!
< Nimaga hamma rasmlar teskari chiqyapti?
> Telefonni teskari ushlab turibsiz :sweat:
< Xo'p, to'g'irladim. Endi o'zim teskari bo'lib qoldim :rofl:
""", """
— Сынок, купил новый телефон
— Поздравляю, пап!
— Почему все фото получаются вверх ногами?
— Вы держите телефон вверх ногами 😅
— Ладно, перевернул. Теперь я сам вверх ногами 🤣
""", hero="jasur")

chat("uz3_buvi_tandir", "Buvijon", "B", "buvi", "Buvijon: «Tandirda non yopdim» 😆 Yozishma · Переписка с бабушкой", """
< Bolajonim, tandirda non yopdim, issiqqina
> Rahmat, buvijon! Hozir boraman
< Ertalab soat 6 da yopdim
> Hozir soat 9 :sweat:
< Hech narsa qolmadi. Mahalla hammasini olib ketdi :smile:
""", """
— Внучек, испекла в тандыре лепёшки, горячие
— Спасибо, бабушка! Сейчас приду
— Испекла в 6 утра
— Сейчас уже 9 😅
— Ничего не осталось. Махалля всё разобрала 🙂
""", hero="sardor", at=(9, 2))

chat("uz3_xotin_bugun", "Xotinim", "X", "xotin", "Xotinim: «Bugun qanaqa kun?» 😂 Yozishma · Переписка с женой", """
< Bugun qanaqa kun?
> Juma
< Yana?
> Maosh kuni :money:
< To'yimizga 5 yil to'ldi :angry:
> Hazillashdim, sovg'a tayyor :love:
< Qanaqa sovg'a?
> …hozir olaman :sweat:
""", """
— Какой сегодня день?
— Пятница
— Ещё?
— День зарплаты 💰
— 5 лет нашей свадьбе 😠
— Шучу, подарок готов 😍
— Какой подарок?
— …сейчас куплю 😅
""", hero="jasur")

chat("uz3_qaynim_mehmon", "Qaynim", "Q", "kuyov", "Qaynim: «Faqat 3 kishi kelamiz» 🙈 Невестка и деверь", """
< Kelinoyi, bugun kechqurun boramiz, faqat 3 kishi
> Xo'p, Sardor. Nima pishiray?
< Do'stlarim ham keladi
> Necha kishi?
< 12 :sweat:
> Sardor, bizda 2 xonali uy :sweat:
""", """
— Невестка, сегодня вечером придём, всего 3 человека
— Хорошо, Сардор. Что приготовить?
— Ещё друзья придут
— Сколько человек?
— 12 😅
— Сардор, у нас двухкомнатная квартира 😅
""", hero="madina")

chat("uz3_oyi_kuyov", "Oyijon", "O", "oyi", "Oyijon: «Qo'shnining qizini ko'rdingmi?» 🙈 Переписка с мамой", """
< Sardor, to'yda qo'shnining qizini ko'rdingmi?
> Ha, oyi
< Yoqdimi?
> Oyi, men hali talabaman :sweat:
< Talabalar ham uylanadi :love:
> Oyi, menda stipendiya 500 ming :sweat:
< Qizlar puldan emas, oshdan xursand bo'ladi. Men o'rgataman :smile:
""", """
— Сардор, видел на свадьбе соседскую дочку?
— Да, мам
— Понравилась?
— Мам, я ещё студент 😅
— Студенты тоже женятся 😍
— Мам, у меня стипендия 500 тысяч 😅
— Девушки радуются не деньгам, а плову. Я научу 🙂
""", hero="sardor")

chat("uz3_qoshni_qozon", "Qo'shni", "Q", "qoshni", "Qo'shni: «Qozoningizni berib turasizmi?» 😂 Yozishma · Переписка с соседкой", """
< Madina, katta qozoningizni bir kunga berib turasizmi?
> Albatta, oling
< Rahmat! Bir hafta bo'ldi, qaytaraymi?
> Ha, iltimos
< Xo'p. Ertaga osh qilay, keyin :smile:
""", """
— Мадина, дадите ваш большой казан на день?
— Конечно, берите
— Спасибо! Уже неделя прошла, вернуть?
— Да, пожалуйста
— Хорошо. Завтра сварю плов, потом 🙂
""", hero="madina")

chat("uz3_dada_navigator", "Dadam", "D", "dada", "Dadam: «Navigator Samarqandga olib ketyapti» 😂 Переписка с папой", """
< Navigator meni boshqa joyga olib ketyapti
> Qayerga ketyapsiz, dada?
< Bozorga, non olgani
> Navigator qayer deyapti?
< Samarqandga. 4 soat :sweat:
""", """
— Навигатор ведёт меня не туда
— Куда вы едете, пап?
— На базар, за хлебом
— А навигатор куда?
— В Самарканд. 4 часа 😅
""", hero="jasur")

chat("uz3_akam_mashina", "Akam", "A", "aka", "Akam: «Mashinamni kim haydadi?» 😂 Yozishma · Переписка с братом", """
< Mashinamni kim haydadi?
> Men emas
< Benzin tugagan, o'rindiqda sening ko'zoyneging
> Balki ko'zoynagim o'zi haydagandir :sweat:
""", """
— Кто брал мою машину?
— Не я
— Бензин закончился, на сиденье твои очки
— Может, очки сами поехали 😅
""", hero="sardor")

chat("uz3_qaynona_kalit", "Qaynonam", "Q", "qaynona", "Qaynonam: «Uyingizning kalitini bering» 🙈 Свекровь и невестка", """
< Madina, uyingizning bitta kalitini menga ber
> Nimaga, oyijon?
< Biror narsa bo'lib qolsa
> Masalan?
< Masalan, kelib uyni yig'ishtirdingmi, ko'rgim kelsa :smile:
""", """
— Мадина, дай мне один ключ от вашей квартиры
— Зачем, мама?
— Мало ли что
— Например?
— Например, захочу прийти посмотреть, убралась ли ты 🙂
""", hero="madina")

chat("uz3_oyi_instagram", "Oyijon", "O", "oyi", "Oyijon rasmimga izoh yozdi 😳 Yozishma · Переписка с мамой", """
< Bolam, rasmingga izoh yozdim
> Nima deb yozdingiz, oyi?
< «Bolam, ovqatlandingmi? Ozib ketibsan»
> Hamma do'stlarim o'qishdi :sweat:
< Ular ham ovqatlansin :love:
""", """
— Сынок, я написала комментарий под твоим фото
— Что написали, мам?
— «Сынок, ты поел? Похудел»
— Все мои друзья прочитали 😅
— Пусть и они поедят 😍
""", hero="sardor")

chat("uz3_xotin_kiyim", "Xotinim", "X", "xotin", "Xotinim: «Qaysi biri chiroyli?» 😅 Yozishma · Переписка с женой", """
< Ikkita ko'ylagim bor: qizil va qizil. Qaysi biri?
> Ikkalasi bir xil-ku
< Yo'q! Biri qizil, biri olcha rang :angry:
> Qizili :sweat:
< Men olcha rangini kiyaman :smile:
""", """
— У меня два платья: красное и красное. Какое?
— Они же одинаковые
— Нет! Одно красное, другое вишнёвое 😠
— Красное 😅
— Я надену вишнёвое 🙂
""", hero="jasur")

chat("uz3_buvi_video", "Buvijon", "B", "buvi", "Buvijon: «Nimaga seni ko'rmayapman?» 😂 Переписка с бабушкой", """
< Bolam, video qo'ng'iroq qildim, seni ko'rmayapman
> Buvi, kamerani barmog'ingiz bilan yopib qo'ydingiz
< Endi-chi?
> Endi faqat burningizni ko'ryapman :rofl:
< Mayli, shu ham yetadi :love:
""", """
— Внучок, позвонила по видео, тебя не вижу
— Бабушка, вы закрыли камеру пальцем
— А сейчас?
— Сейчас вижу только ваш нос 🤣
— Ну и этого хватит 😍
""", hero="sardor")

chat("uz3_dada_mashina_yuvish", "Dadam", "D", "dada", "Dadam: «Mashinani kim yuvdi?» 😂 Yozishma · Переписка с папой", """
< Mashinani kim yuvdi?
> Men, dada :smile:
< Barakalla! Lekin nimaga oyingning shampuni bilan?
> Eshik oldida turgan edi :sweat:
< Oying u shampunga 200 ming bergan :angry:
""", """
— Кто помыл машину?
— Я, пап 🙂
— Молодец! Но почему маминым шампунем?
— Он стоял у двери 😅
— Мама за этот шампунь 200 тысяч отдала 😠
""", hero="sardor")

chat("uz3_qaynona_osh", "Qaynonam", "Q", "qaynona", "Qaynonam: «Oshing yaxshi, lekin…» 🙈 Свекровь и невестка", """
< Madina, oshing yaxshi bo'libdi
> Rahmat, oyijon :love:
< Faqat tuzi kam edi
< Go'shti ham kam edi
< Sabzisi ko'p edi
> Unda nimasi yaxshi, oyijon?
< Men o'rgatganim :smile:
""", """
— Мадина, плов у тебя получился хороший
— Спасибо, мама 😍
— Только соли мало
— И мяса мало
— И моркови много
— Тогда что в нём хорошего, мама?
— То, что я научила 🙂
""", hero="madina")

chat("uz3_oyi_mehmon_keldi", "Oyijon", "O", "oyi", "Oyijon: «Tez kel, mehmon kelyapti!» 😂 Переписка с мамой", """
< Jasur, tez uyga kel, mehmon kelyapti!
> Kim?
< Xolang
> Qachon?
< 10 daqiqada. Yo'lda non, shirinlik, meva va bitta parda olib kel :sweat:
""", """
— Жасур, скорее домой, гости едут!
— Кто?
— Твоя тётя
— Когда?
— Через 10 минут. По дороге купи хлеб, сладости, фрукты и одну штору 😅
""", hero="jasur")

chat("uz3_guruh_tort", "Oila guruhi", "O", "guruh", "Oila guruhi: «Tortimni kim yedi?» 😂 Yozishma · Семейный чат", """
<Singlim> Muzlatgichdagi tortimni kim yedi?
<Akam> Men emas
<Dadam> Men emas
> Men ham emas
<Oyim> Men yedim. Men onangizman, menga mumkin :smile:
""", """
Сестрёнка: Кто съел мой торт из холодильника?
Брат: Не я
Папа: Не я
Я: И не я
Мама: Я съела. Я ваша мама, мне можно 🙂
""", hero="sardor")

chat("uz3_xotin_ovqat", "Xotinim", "X", "xotin", "Erim birinchi marta ovqat qildi 😂 Yozishma · Переписка с женой", """
> Bugun kechki ovqatni men qilaman :love:
< Rostdanmi? Nima qilasiz?
> Palov
< Barakalla!
> 30 daqiqadan keyin: pitsa buyurtma qilib qo'ying :sweat:
""", """
— Сегодня ужин готовлю я 😍
— Правда? Что приготовите?
— Плов
— Молодец!
— Через 30 минут: закажите пиццу 😅
""", hero="jasur")

chat("uz3_dada_pensiya", "Dadam", "D", "dada", "Dadam: «Pensiya keldi!» 😂 Yozishma · Переписка с папой", """
< O'g'lim, pensiya keldi!
> Tabriklayman, dada!
< Faqat oyingga aytma
> Nimaga?
< U bilmasidan qarmoq olib olay :smile:
""", """
— Сынок, пенсия пришла!
— Поздравляю, пап!
— Только маме не говори
— Почему?
— Пока она не узнала, куплю удочку 🙂
""", hero="jasur")

chat("uz3_qoshni_mushuk", "Qo'shni", "Q", "qoshni", "Qo'shni: «Mushugingiz bizning balkonda» 😂 Переписка с соседкой", """
< Oq mushugingiz 3 kundan beri bizning balkonda
> Ha, yo'qotib qo'ygan edik! Ovqat beryapsizmi?
< Ha, har kuni go'sht beryapmiz
> Unda u endi sizning mushugingiz :rofl:
""", """
— Ваш белый кот уже 3 дня у нас на балконе
— Да, мы его потеряли! Вы его кормите?
— Да, каждый день мясом
— Тогда он теперь ваш 🤣
""", hero="madina")

chat("uz3_oyi_dori", "Oyijon", "O", "oyi", "Oyijon doktordan yaxshi biladi ❤️ Yozishma · Переписка с мамой", """
> Oyi, boshim og'riyapti
< Asal bilan choy ich
> Qornim ham
< Asal bilan choy ich
> Oyog'im ham
< Asal bilan choy ich :love:
""", """
— Мам, у меня болит голова
— Пей чай с мёдом
— И живот
— Пей чай с мёдом
— И нога тоже
— Пей чай с мёдом 😍
""", hero="sardor")

chat("uz3_qaynona_video_6", "Qaynonam", "Q", "qaynona", "Qaynonam ertalab soat 6 da video qo'ng'iroq qildi 🙈", """
< Xayrli tong, Madina! Video qo'ng'iroq qilyapman
> Oyijon, soat 6 :sweat:
< Men allaqachon turdim, non yopdim
> Biz uxlayotgan edik, oyijon :sweat:
< Ko'ryapman. Nimaga oshxona yig'ishtirilmagan? :eyes:
""", """
— Доброе утро, Мадина! Звоню по видео
— Мама, 6 часов 😅
— Я давно встала, лепёшки испекла
— Мы спали, мама 😅
— Вижу. Почему на кухне не убрано? 👀
""", hero="madina", at=(6, 2))

chat("uz3_ukam_pul", "Ukam", "U", "aka", "Ukam: «Aka, 100 ming berib turasizmi?» 😂 Переписка с братом", """
< Aka, 100 ming berib turasizmi?
> Nimaga?
< Kitobga
> Qaysi kitob?
< …matematika :sweat:
> O'qituvching aytdi: kitoblar tekin :eyes:
""", """
— Брат, одолжишь 100 тысяч?
— Зачем?
— На книгу
— Какую книгу?
— …по математике 😅
— Твоя учительница сказала: учебники бесплатные 👀
""", hero="jasur")

chat("uz3_xotin_royxat", "Xotinim", "X", "xotin", "Xotinim: «Bitta non oling» — va ro'yxat uzayapti 😂", """
< Do'kondan bitta non oling
> Xo'p
< Sut ham
< Tuxum ham
< Bitta tort ham
< Bitta ko'ylak ko'rdim, uni ham :love:
> Men oziq-ovqat do'koniga keldim-ku :sweat:
""", """
— Купите в магазине хлеб
— Хорошо
— И молоко
— И яйца
— И торт
— Ещё я видела платье, его тоже 😍
— Я вообще-то в продуктовый пришёл 😅
""", hero="jasur")

chat("uz3_bobom_tiktok", "Bobojon", "B", "bobo", "Bobojon TikTokda mashhur bo'ldi 😂 Переписка с дедушкой", """
< Nevaram, videomni 10 ming kishi ko'ribdi
> Qaysi video, bobo?
< Telefonga 10 daqiqa «allo, allo» deganim
> Uni siz suratga oldingizmi?
< Yo'q, buving olgan :rofl:
""", """
— Внучок, моё видео посмотрели 10 тысяч человек
— Какое видео, дедушка?
— Где я 10 минут говорю в телефон «алло, алло»
— Это вы записали?
— Нет, бабушка записала 🤣
""", hero="sardor")

chat("uz3_qaynona_nevara", "Qaynonam", "Q", "qaynona", "Qaynonam: «Nevaramning rasmini yubor» 😅 Свекровь и невестка", """
< Madina, nevaramning rasmlarini yubor
> Hozir, oyijon :love:
< Nimaga faqat 3 ta?
> Kecha 50 ta yubordim
< U kecha edi, men bugungisini xohlayman :love:
""", """
— Мадина, пришли фото внука
— Сейчас, мама 😍
— Почему всего 3?
— Вчера отправила 50
— То было вчера, я хочу сегодняшние 😍
""", hero="madina")

chat("uz3_dada_wifi", "Dadam", "D", "dada", "Dadam Wi-Fi parolini o'zgartirdi 😂 Yozishma · Переписка с папой", """
< Wi-Fi parolini o'zgartirdim
> Nimaga, dada?
< Yangi parol: «avvaldarsqil»
> Katta harf bilanmi?
< Yo'q. Hozir katta harfning vaqti emas, dars qil :angry:
""", """
— Я поменял пароль от Wi-Fi
— Почему, пап?
— Новый пароль: «сначаладелайуроки»
— С большой буквы?
— Нет. Сейчас не время для больших букв, делай уроки 😠
""", hero="sardor")

chat("uz3_oyi_tort_yashirdi", "Oyijon", "O", "oyi", "Oyijon tortni yashirgan edi 😂 Yozishma · Переписка с мамой", """
< Tortni kim yedi?
> Qaysi tort?
< Men uni qayerga yashirganimni aytmagan edim
> …kir yuvish mashinasidami?
< Ana ko'rdingmi! :angry:
""", """
— Кто съел торт?
— Какой торт?
— Я не говорила, где его спрятала
— …в стиральной машине?
— Вот видишь! 😠
""", hero="sardor")

chat("uz3_xotin_oyingiz_qachon", "Xotinim", "X", "xotin", "Xotinim: «Oyingiz qachon ketadilar?» 🙈 Переписка с женой", """
< Oyingiz qachon uylariga qaytadilar?
> Bir hafta turaman dedilar
< Bu uchinchi hafta :eyes:
> «Yana bir hafta» dedilar :sweat:
""", """
— Когда ваша мама вернётся домой?
— Сказала, побудет неделю
— Это уже третья неделя 👀
— Сказала «ещё одну неделю» 😅
""", hero="jasur")

chat("uz3_qoshni_musiqa", "Qo'shni", "Q", "qoshni", "Qo'shni: «Musiqani pasaytiring» 😂 Yozishma · Переписка с соседом", """
< Aka, musiqani pasaytiring, soat 23
> Biz musiqa qo'ymadik
< Unda bu qanaqa ovoz?
> Buvim uxlab qoldilar :sweat:
""", """
— Ака, сделайте музыку тише, 23 часа
— Мы музыку не включали
— Тогда что это за звук?
— Бабушка уснула и храпит 😅
""", hero="jasur", at=(23, 2))

chat("uz3_guruh_toy", "Oila guruhi", "O", "guruh", "Oila guruhi: «To'yga kim boradi?» 😂 Yozishma · Семейный чат", """
<Dadam> Shanba kuni to'y. Kim boradi?
<Singlim> Men! Lekin kiyimim yo'q
<Oyim> Menga ham yangi ko'ylak kerak
> Menda pul yo'q :sweat:
<Dadam> Unda hammangiz uyda qolasiz, o'zim boraman :smile:
""", """
Папа: В субботу свадьба. Кто идёт?
Сестрёнка: Я! Но мне нечего надеть
Мама: Мне тоже нужно новое платье
Я: У меня нет денег 😅
Папа: Тогда все остаются дома, пойду сам 🙂
""", hero="sardor")

chat("uz3_dada_bozor", "Dadam", "D", "dada", "Dadam bozorda savdolashdi 😂 Yozishma · Переписка с папой", """
< Tarvuz oldim, narxini 30 mingdan 25 mingga tushirdim
> Barakalla, dada!
< Lekin 50 ming berdim
> Qaytimi-chi?
< Unutibman. Lekin savdolashdim-ku :smile:
""", """
— Купил арбуз, сбил цену с 30 до 25 тысяч
— Молодец, пап!
— Но я дал 50 тысяч
— А сдача?
— Забыл взять. Но поторговался же 🙂
""", hero="jasur")

chat("uz3_qaynona_sovga", "Qaynonam", "Q", "qaynona", "Qaynonam sovg'amni qo'shniga berib yubordi 🙈", """
< Madina, sen bergan ro'molni qo'shniga berdim
> Nimaga, oyijon? Yoqmadimi?
< Yoqdi. Qo'shniga ham yoqdi :smile:
> Keyin-chi?
< Keyin «Oling, kelinim yana oladi» dedim :love:
""", """
— Мадина, платок, который ты подарила, я отдала соседке
— Почему, мама? Не понравился?
— Понравился. Соседке тоже понравился 🙂
— И?
— И я сказала: «Берите, невестка ещё купит» 😍
""", hero="madina")

chat("uz3_oyi_telefon_3", "Oyijon", "O", "oyi", "Oyijon: «Telefonim o'chib qolyapti» 😂 Переписка с мамой", """
< Jasur, telefonim o'chib qolyapti
> Zaryad qildingizmi?
< Ha, har kuni
> Necha foiz?
< 3 foiz. Uzoqqa yetsin deb doim 3 foizda ushlayman :smile:
""", """
— Жасур, у меня телефон выключается
— Заряжали?
— Да, каждый день
— Сколько процентов?
— 3 процента. Всегда держу на 3 процентах, чтобы дольше хватало 🙂
""", hero="jasur")

chat("uz3_sevgi_kim_bilan", "Sevgilim", "S", "sevgi", "Sevgilim: «Nimaga onlaynsan?» 🤣 Переписка с любимой", """
< Nimaga soat 2 gacha onlayn bo'lding?
> Dars qildim
< Qanaqa dars?
> Ingliz tili
< Ingliz tilida «GOOL» deb yozishadimi? :eyes:
""", """
— Почему ты был онлайн до 2 ночи?
— Делал уроки
— Какие уроки?
— Английский
— На английском пишут «ГОЛ»? 👀
""", hero="sardor")

chat("uz3_kelinoyi_ukam", "Kelinoyim", "K", "kelin", "Kelinoyim: «Sardor, bolalarga 2 soat qarab tur» 😅", """
< Sardor, bolalarga 2 soat qarab tur
> Xo'p, kelinoyi
< 5 soat bo'ldi, yo'ldaman
> Kelinoyi, ular devorni bo'yashdi :sweat:
< Nima bilan?
> Siz olgan bo'yoqlar bilan :rofl:
""", """
— Сардор, присмотри за детьми 2 часа
— Хорошо, невестка
— Уже 5 часов прошло, я в пути
— Невестка, они разрисовали стену 😅
— Чем?
— Теми красками, которые вы купили 🤣
""", hero="sardor")

chat("uz3_dada_doktor", "Dadam", "D", "dada", "Dadam doktorning gapini qildi 😂 Переписка с папой", """
> Dada, doktor nima dedi?
< Kuniga 10 ming qadam yur dedi
> Yuryapsizmi?
< Ha, muzlatgichgacha va qaytib, 200 marta :smile:
""", """
— Пап, что сказал врач?
— Сказал проходить 10 тысяч шагов в день
— Проходите?
— Да, до холодильника и обратно, 200 раз 🙂
""", hero="jasur")

chat("uz3_qoshni_suv", "Qo'shni", "Q", "qoshni", "Qo'shni: «Shiftimizdan suv tomyapti» 😠 Переписка с соседкой", """
< Shiftimizdan suv tomyapti!
> Bizdan emas, hozir uyda yo'qmiz
< Unda qayerdan?
> Jo'mrakni yopishni unutibman :sweat:
""", """
— У нас с потолка капает вода!
— Это не от нас, нас сейчас нет дома
— Тогда откуда?
— Я забыла закрыть кран 😅
""", hero="madina")

chat("uz3_oyi_qachon_uylanasan", "Oyijon", "O", "oyi", "Oyijon: «Qachon uylanasan?» 🙈 Yozishma · Переписка с мамой", """
< Sardor, qachon uylanasan?
> Oyi, hali o'qiyapman
< O'qish keyin. Kelin avval
> Kelinni nima bilan boqaman?
< Men bilan. Men hammasini bilaman :love:
""", """
— Сардор, когда женишься?
— Мам, я ещё учусь
— Учёба потом. Невестка сначала
— А на что я буду её содержать?
— На меня. Я всё знаю 😍
""", hero="sardor")

chat("uz3_xotin_sport", "Xotinim", "X", "xotin", "Xotinim sport zaliga bordi 😂 Yozishma · Переписка с женой", """
< Bugun sport zaliga bordim!
> Barakalla! Nima qilding?
< Murabbiy bilan tanishdim, rasmga tushdim, choy ichdim :love:
> Mashg'ulot-chi?
< Mashg'ulot ertaga :smile:
""", """
— Сегодня ходила в спортзал!
— Молодец! Что делала?
— Познакомилась с тренером, сфоткалась, выпила чай 😍
— А тренировка?
— Тренировка завтра 🙂
""", hero="jasur")

chat("uz3_buvi_parol", "Buvijon", "B", "buvi", "Buvijon parolni devorga yozib qo'ydi 😂 Переписка с бабушкой", """
< Bolam, Wi-Fi parolini unutmay deb devorga yozdim
> Yaxshi qilibsiz, buvi
< Qo'shni ham o'qidi
> Balki u ham foydalanar :sweat:
< Yo'q, u «Men bu paroldan 5 yildan beri foydalanaman» dedi :rofl:
""", """
— Внучок, чтобы не забыть пароль от Wi-Fi, написала его на стене
— Хорошо придумали, бабушка
— Соседка тоже прочитала
— Может, она тоже будет пользоваться 😅
— Нет, она сказала: «Я этим паролем уже 5 лет пользуюсь» 🤣
""", hero="sardor")

chat("uz3_guruh_kalit", "Oila guruhi", "O", "guruh", "Oila guruhi: «Mashinaning kaliti qayerda?» 😂 Семейный чат", """
<Dadam> Mashinaning kaliti qayerda?
<Singlim> Sardorning cho'ntagida
> Yo'q, menda emas
<Oyim> Sardor, rasmingda mashinada o'tiribsan :eyes:
> Bu eski rasm
<Dadam> Bu rasm 5 daqiqa oldin chiqdi :angry:
""", """
Папа: Где ключ от машины?
Сестрёнка: У Сардора в кармане
Я: Нет, у меня нет
Мама: Сардор, на твоём фото ты сидишь в машине 👀
Я: Это старое фото
Папа: Его выложили 5 минут назад 😠
""", hero="sardor")

chat("uz3_qaynona_semiz", "Qaynonam", "Q", "qaynona", "Qaynonam: «O'g'lim ozib ketibdi» 🙈 Свекровь и невестка", """
< Madina, o'g'lim ozib ketibdi
> Oyijon, u 5 kilo semirdi :sweat:
< Bu qayg'udan
> Qanaqa qayg'udan?
< Sening uyingda osh kamligidan :smile:
""", """
— Мадина, мой сын похудел
— Мама, он набрал 5 кило 😅
— Это от переживаний
— От каких переживаний?
— Что у тебя дома мало плова 🙂
""", hero="madina")

chat("uz3_dada_svet", "Dadam", "D", "dada", "Dadam svet pulini ko'rdi 😂 Yozishma · Переписка с папой", """
< Svet puli 3 barobar oshib ketdi!
> Nimaga, dada?
< Sen kechasi bilan kompyuter o'ynading
> Men dars uchun ishlataman
< Dars «piu-piu» ovozi bilan bo'ladimi? :angry:
""", """
— Счёт за свет вырос в 3 раза!
— Почему, пап?
— Ты всю ночь играл в компьютер
— Я его для учёбы использую
— Учёба бывает со звуком «пиу-пиу»? 😠
""", hero="sardor")

chat("uz3_xotin_mehmon_14", "Xotinim", "X", "xotin", "Xotinim: «Bugun necha kishi keladi?» 🙈 Переписка с женой", """
< Bugun kechqurun necha kishi keladi?
> 3 ta do'stim
< Xo'p, ovqat qilaman
> Ular xotinlari va bolalari bilan kelishadi
< Necha kishi bo'ldi?
> 14 :sweat:
""", """
— Сколько человек придёт сегодня вечером?
— 3 моих друга
— Хорошо, приготовлю ужин
— Они придут с жёнами и детьми
— Сколько получается?
— 14 😅
""", hero="jasur")

chat("uz3_oyi_smaylik", "Oyijon", "O", "oyi", "Oyijon smayliklarni boshqacha tushunadi 😂 Переписка с мамой", """
< Bolam 😭😭😭
> Oyi, nima bo'ldi?!
< Hech narsa. Bu smaylik kulyapti deb o'ylabman :smile:
> Ishdan yugurib keldim :sweat:
< Kelding-ku, endi o'tir, ovqatlan :love:
""", """
— Сынок 😭😭😭
— Мама, что случилось?!
— Ничего. Я думала, этот смайлик смеётся 🙂
— Я с работы прибежал 😅
— Ну раз пришёл, садись поешь 😍
""", hero="jasur")

chat("uz3_qaynona_guruh", "Qaynonam", "Q", "qaynona", "Qaynonam «Kelinlar» guruhini topdi 🙈 Свекровь и невестка", """
< Madina, «Kelinlar» degan guruhni topdim
> Qaysi guruh, oyijon?
< Sen men haqimda yozgan guruh :eyes:
> Men doim yaxshi yozganman :sweat:
< Ha, «Qaynonam eng zo'ri». O'qidim :love:
""", """
— Мадина, я нашла группу «Невестки»
— Какую группу, мама?
— Ту, где ты писала про меня 👀
— Я всегда писала хорошее 😅
— Да, «Моя свекровь самая лучшая». Прочитала 😍
""", hero="madina")

chat("uz3_akam_kurtka", "Akam", "A", "aka", "Akam: «Kurtkamni kim kiydi?» 😂 Yozishma · Переписка с братом", """
< Yangi kurtkamni kim kiydi?
> Men emas
< Cho'ntagida kino chiptasi va sening chekingdan
> Balki kurtka o'zi kinoga borgandir :sweat:
""", """
— Кто надевал мою новую куртку?
— Не я
— В кармане билет в кино и твой чек
— Может, куртка сама сходила в кино 😅
""", hero="sardor")

chat("uz3_dada_kalit", "Dadam", "D", "dada", "Dadam uyning kalitini yo'qotdi 😂 Переписка с папой", """
< O'g'lim, uyning kalitini yo'qotdim
> Cho'ntagingizga qarang
< Yo'q
> Mashinada-chi?
< Yo'q
> Dada, eshikda qoldiribsiz, qo'shni rasm yubordi :rofl:
""", """
— Сынок, потерял ключ от дома
— Посмотрите в кармане
— Нет
— В машине?
— Нет
— Пап, вы оставили его в двери, сосед прислал фото 🤣
""", hero="jasur")

chat("uz3_xotin_parol", "Xotinim", "X", "xotin", "Xotinim: «Telefoningiz parolini nimaga o'zgartirdingiz?» 👀", """
< Telefoningiz parolini nimaga o'zgartirdingiz?
> Xavfsizlik uchun
< Kimdan?
> Bu… sizga syurpriz :sweat:
< Xo'p. Ertaga syurprizni kutaman :love:
> Endi syurpriz topishim kerak :sweat:
""", """
— Почему вы сменили пароль на телефоне?
— Для безопасности
— От кого?
— Это… сюрприз для вас 😅
— Хорошо. Завтра жду сюрприз 😍
— Теперь придётся найти сюрприз 😅
""", hero="jasur")

chat("uz3_buvi_ob_havo", "Buvijon", "B", "buvi", "Buvijon ob-havoni telefondan yaxshi biladi 😂 Переписка с бабушкой", """
< Bolam, ertaga yomg'ir yog'adi
> Telefonda quyoshli deyapti
< Tizzam og'riyapti, demak yomg'ir
> Buvi, siz telefondan yaxshi bilasizmi?
< 70 yildan beri adashmagan :love:
""", """
— Внучок, завтра будет дождь
— В телефоне написано, что солнечно
— У меня колено болит, значит дождь
— Бабушка, вы лучше телефона знаете?
— 70 лет ни разу не ошиблось 😍
""", hero="sardor")

chat("uz3_qoshni_mashina", "Qo'shni", "Q", "qoshni", "Qo'shni: «Mashinangizni olib qo'ying» 😠 Переписка с соседом", """
< Aka, mashinangiz yo'limni to'sib qo'ydi
> Hozir olaman
< 30 daqiqa bo'ldi
> Kalitni topolmayapman :sweat:
< Kalit mashinada. Derazadan ko'rib turibman :angry:
""", """
— Ака, ваша машина перегородила мне дорогу
— Сейчас уберу
— Уже 30 минут прошло
— Не могу найти ключ 😅
— Ключ в машине. Я вижу через окно 😠
""", hero="jasur", jumps={2: 28})

chat("uz3_oyi_muzlatgich", "Oyijon", "O", "oyi", "Oyijon: «Muzlatgichdan hech narsa olma» 😂 Переписка с мамой", """
< Muzlatgichdan hech narsa olma
> Nimaga?
< Hammasi mehmonlar uchun
> Biz nima yeymiz?
< Kechagi nonni :love:
""", """
— Ничего не бери из холодильника
— Почему?
— Всё для гостей
— А мы что будем есть?
— Вчерашний хлеб 😍
""", hero="sardor")

chat("uz3_guruh_buvi_tugilgan", "Oila guruhi", "O", "guruh", "Buvimning tug'ilgan kunini unutdik 😳 Семейный чат", """
<Buvim> Bugun mening tug'ilgan kunim edi
<Dadam> Tug'ilgan kuningiz bilan, oyi!
<Singlim> Tabriklayman, buvijon!
> Tabriklayman!
<Buvim> Hozir soat 23 :angry:
""", """
Бабушка: Сегодня был мой день рождения
Папа: С днём рождения, мама!
Сестрёнка: Поздравляю, бабушка!
Я: Поздравляю!
Бабушка: Сейчас 23 часа 😠
""", hero="sardor", at=(22, 58))

chat("uz3_xotin_mebel", "Xotinim", "X", "xotin", "Xotinim: «Shunchaki mebel ko'ramiz» 😂 Переписка с женой", """
< Dam olish kuni shunchaki mebel ko'rib kelaylik
> Shunchaki ko'ramizmi?
< Ha, hech narsa olmaymiz
> Rostdanmi?
< Rost. Faqat oshxona, shkaf va divan :love:
""", """
— На выходных просто посмотрим мебель
— Просто посмотрим?
— Да, ничего не покупаем
— Правда?
— Правда. Только кухню, шкаф и диван 😍
""", hero="jasur")

chat("uz3_qaynona_retsept", "Qaynonam", "Q", "qaynona", "Qaynonam chuchvara retseptini yubordi 🙈 Свекровь и невестка", """
< Madina, senga chuchvara retseptini yuboraman
> Rahmat, oyijon :love:
< Go'sht, piyoz, xamir
> Necha gramm?
< Chamalab
> Kimning chamasi?
< Mening chamam :smile:
""", """
— Мадина, пришлю тебе рецепт чучвары
— Спасибо, мама 😍
— Мясо, лук, тесто
— Сколько грамм?
— На глаз
— На чей глаз?
— На мой 🙂
""", hero="madina")

chat("uz3_ukam_oyin", "Ukam", "U", "aka", "Ukam: «Faqat 30 daqiqa o'ynadim» 😂 Переписка с братом", """
> Bugun qancha o'ynading?
< Faqat 30 daqiqa
> Pristavka «5 soat 12 daqiqa» deyapti
< Pristavka yolg'on gapiryapti :sweat:
""", """
— Сколько сегодня играл?
— Всего 30 минут
— Приставка показывает «5 часов 12 минут»
— Приставка врёт 😅
""", hero="jasur")

chat("uz3_oyi_kelin_qongiroq", "Oyijon", "O", "oyi", "Oyijon: «Qo'shnining kelini har kuni qo'ng'iroq qiladi» 🙈", """
< Jasur, qo'shnining kelini qaynonasiga har kuni qo'ng'iroq qiladi
> Yaxshi
< Madina menga qo'ng'iroq qilmadi
> Kecha qildi-ku, oyi
< Kecha — kecha edi :love:
""", """
— Жасур, невестка соседей звонит свекрови каждый день
— Хорошо
— А Мадина мне не позвонила
— Она же вчера звонила, мам
— Вчера — это было вчера 😍
""", hero="jasur")

chat("uz3_dada_qarmoq", "Dadam", "D", "dada", "Dadam: «Baliq oviga ketdim» 😂 Yozishma · Переписка с папой", """
< Baliq oviga ketdim :fish:
> Nechta tutdingiz?
< Hozircha hech narsa
> Unda nimaga rasmda kabob pishiryapsiz? :eyes:
< Baliqni kutyapman :sweat:
""", """
— Уехал на рыбалку 🐟
— Сколько поймали?
— Пока ничего
— Тогда почему на фото вы жарите шашлык? 👀
— Жду рыбу 😅
""", hero="jasur")

chat("uz3_qoshni_somsa_hisob", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Kosangiz qayerda?» 😂 Переписка с соседкой", """
< Madina, kecha kosada chuchvara chiqargan edim
> Ha, opa, juda mazali bo'ldi :love:
< Kosam qayerda?
> Ichiga somsa solib, ertaga chiqaraman
< Yo'q, bugun chiqaring. Somsani ertaga ham yeymiz :smile:
""", """
— Мадина, вчера я выносила вам чучвару в миске
— Да, апа, очень вкусно было 😍
— А где моя миска?
— Положу в неё самсу и завтра вынесу
— Нет, выносите сегодня. Самсу съедим и завтра 🙂
""", hero="madina")

chat("uz3_sevgi_rasm", "Sevgilim", "S", "sevgi", "Sevgilim: «Men qanday chiqibman?» 😅 Переписка с любимой", """
< Yangi rasmni ko'rdingmi? Men qanday chiqibman?
> Yaxshi
< Faqat yaxshimi? :angry:
> Juda yaxshi
< Nimaga avval aytmading?
> Internet sekin edi :sweat:
""", """
— Видел новое фото? Как я получилась?
— Хорошо
— Просто хорошо? 😠
— Очень хорошо
— Почему сразу не сказал?
— Интернет был медленный 😅
""", hero="sardor")

chat("uz3_bobom_kozoynak", "Bobojon", "B", "bobo", "Bobojon ko'zoynagini qidiryapti 😂 Переписка с дедушкой", """
< Nevaram, ko'zoynagimni topolmayapman
> Qayerga qo'ygan edingiz?
< Bilsam so'ramasdim :angry:
> Bobo, boshingizda turibdi
< Qayerdan bilasan?
> Video qo'ng'iroqda ko'zoynak bilan o'tiribsiz :rofl:
""", """
— Внучок, не могу найти очки
— Куда вы их положили?
— Если бы знал, не спрашивал бы 😠
— Дедушка, они у вас на голове
— Откуда знаешь?
— Вы на видеозвонке в очках 🤣
""", hero="sardor")

chat("uz3_xotin_vazn", "Xotinim", "X", "xotin", "Xotinim: «Men semirdimmi?» 😅 Yozishma · Переписка с женой", """
< Men semirdimmi?
> Yo'q, siz chiroyli
< Rostini ayting
> Ozgina :sweat:
< Nima?! :angry:
> Ozgina chiroyliroq bo'libsiz dedim :love:
""", """
— Я поправилась?
— Нет, вы красивая
— Скажите честно
— Немного 😅
— Что?! 😠
— Я сказал, немного красивее стали 😍
""", hero="jasur")

chat("uz3_qaynona_shkaf", "Qaynonam", "Q", "qaynona", "Qaynonam shkafimni yig'ishtirib qo'ydi 🙈", """
< Madina, shkafingni tartibga keltirdim
> Rahmat, oyijon… lekin nimaga?
< Kiyimlaring sochilib yotgan edi
> Endi hech narsani topolmayapman :sweat:
< Hammasi o'z joyida. Mening joyimda :smile:
""", """
— Мадина, я навела порядок в твоём шкафу
— Спасибо, мама… но зачем?
— Одежда лежала как попало
— Теперь ничего не могу найти 😅
— Всё на своих местах. На моих местах 🙂
""", hero="madina")

chat("uz3_dada_mehmonxona", "Dadam", "D", "dada", "Dadam pultni topolmayapti 😂 Yozishma · Переписка с папой", """
< O'g'lim, televizor pulti qayerda?
> Oyimda
< Futbol boshlandi!
> Oyim serial ko'ryaptilar
< Bu o'yinni 4 yil kutdim :angry:
> Oyim bu serialni 4 yildan beri ko'ryaptilar :rofl:
""", """
— Сынок, где пульт от телевизора?
— У мамы
— Футбол начался!
— Мама смотрит сериал
— Я этот матч 4 года ждал 😠
— А мама этот сериал 4 года смотрит 🤣
""", hero="sardor")

chat("uz3_oyi_tarozi", "Oyijon", "O", "oyi", "Oyijon yangi tarozini yoqtirmadi 😂 Переписка с мамой", """
< Yangi tarozi oldim
> Yaxshi, oyi
< Noto'g'ri ko'rsatyapti
> Nimaga?
< Kecha 2 kilo ortiq ko'rsatdi. Oshxonaga olib bordim, endi go'sht tortaman :smile:
""", """
— Купила новые весы
— Хорошо, мам
— Неправильно показывают
— Почему?
— Вчера показали на 2 кило больше. Унесла на кухню, теперь взвешиваю мясо 🙂
""", hero="sardor")

chat("uz3_qaynona_kelmayman", "Qaynonam", "Q", "qaynona", "Qaynonam: «Bu hafta kelmayman» — keyin… 🙈", """
< Madina, bu hafta sizlarga kelmayman
> Xo'p, oyijon
< Nimaga xursand bo'lding? :eyes:
> Xursand bo'lmadim :sweat:
< Xo'p. Unda ertaga kelaman :smile:
""", """
— Мадина, на этой неделе к вам не приеду
— Хорошо, мама
— Почему обрадовалась? 👀
— Я не обрадовалась 😅
— Хорошо. Тогда приеду завтра 🙂
""", hero="madina")

chat("uz3_ukam_wifi", "Ukam", "U", "aka", "Ukam: «Aka, Wi-Fi parolini ayting» 😂 Переписка с братом", """
< Aka, Wi-Fi parolini ayting
> Avval axlatni chiqar
< Bu parolmi?
> Yo'q, bu shart :smile:
< Chiqardim. Parol?
> «axlatnichiqar» kichik harf bilan :rofl:
""", """
— Брат, скажи пароль от Wi-Fi
— Сначала вынеси мусор
— Это пароль?
— Нет, это условие 🙂
— Вынес. Пароль?
— «вынесимусор» с маленькой буквы 🤣
""", hero="jasur")

chat("uz3_xotin_serial", "Xotinim", "X", "xotin", "Xotinim: «Faqat bitta qism» 😅 Переписка с женой", """
< Bitta qism ko'raman, keyin uxlayman
> Xo'p
> Soat tungi 2 bo'ldi
< Bitta qism dedim-ku
> Har bir qism «faqat bitta qism» bo'ldi :sweat:
""", """
— Посмотрю одну серию и спать
— Хорошо
— Уже 2 часа ночи
— Я же сказала одну серию
— Каждая серия была «всего одной» 😅
""", hero="jasur", at=(23, 15), jumps={2: 150})

chat("uz3_oyi_soat", "Oyijon", "O", "oyi", "Oyijon: «Uyga soat nechada kelasan?» 😂 Переписка с мамой", """
< Uyga soat nechada kelasan?
> 10 daqiqada
< Bir soat bo'ldi
> Tirbandlik
< Sen piyoda edingku :eyes:
""", """
— Во сколько будешь дома?
— Через 10 минут
— Уже час прошёл
— Пробки
— Ты же пешком шёл 👀
""", hero="sardor", jumps={2: 55})

chat("uz3_dada_sms", "Dadam", "D", "dada", "Dadamga bankdan SMS keldi 😳 Yozishma · Переписка с папой", """
< 200 ming qayerga ketdi?
> Qaysi?
< Hisobimdan. SMS keldi: «O'yinlar do'koni»
> Bu… o'quv o'yini, dada
< Qaysi darsda otishni o'rgatishadi? :angry:
""", """
— Куда делись 200 тысяч?
— Какие?
— С моего счёта. Пришло SMS: «Магазин игр»
— Это… обучающая игра, пап
— На каком уроке учат стрелять? 😠
""", hero="sardor")

chat("uz3_qoshni_guruh", "Mahalla guruhi", "M", "guruh", "Oyim xabarni mahalla guruhiga yozib yubordi 😳", """
<Oyim> Sardor, qalin paypog'ingni kiy
<Bekzod aka> Rahmat, kiydim :smile:
<Dilnoza opa> Menga ham eslatib turing
<Oyim> Voy, boshqa guruhga yozibman :sweat:
<Bekzod aka> Yo'q-yo'q, davom eting, guruh birinchi marta shunaqa iliq :love:
""", """
Мама: Сардор, надень тёплые носки
Бекзод-ака: Спасибо, надел 🙂
Дильноза-опа: И мне напоминайте
Мама: Ой, не в ту группу написала 😅
Бекзод-ака: Нет-нет, продолжайте, в группе впервые так тепло 😍
""", hero="sardor")

chat("uz3_xotin_vaza", "Xotinim", "X", "xotin", "Xotinim oyimga sovg'a oldi 😅 Переписка с женой", """
< Oyingizga sovg'a oldim
> Nima oldingiz?
< O'tgan yili menga bergan vazasini :smile:
> Taniydilar-ku!
< Yo'q, yangi lenta bog'ladim :love:
""", """
— Купила вашей маме подарок
— Что купили?
— Ту вазу, которую она мне подарила в прошлом году 🙂
— Она же узнает!
— Нет, я повязала новую ленту 😍
""", hero="jasur")

chat("uz3_buvi_whatsapp", "Buvijon", "B", "buvi", "Buvijon dugonalarini WhatsAppdan topdi 😂 Переписка с бабушкой", """
< Bolam, dugonalarimni WhatsAppdan topdim!
> Barakalla, buvi!
< Endi guruhimiz bor, 15 kishi
> Nima yozishasizlar?
< Har kuni ertalab gul bilan «Xayrli tong», 15 ta :love:
""", """
— Внучок, нашла своих подружек в WhatsApp!
— Молодец, бабушка!
— Теперь у нас группа, 15 человек
— Что пишете?
— Каждое утро «Доброе утро» с цветами, 15 штук 😍
""", hero="sardor")

chat("uz3_akam_qarz", "Akam", "A", "aka", "Akam: «Keyingi haftada qaytaraman» 😂 Переписка с братом", """
> Aka, qarzingizni qachon qaytarasiz?
< Keyingi haftada
> Buni 3 oydan beri aytyapsiz :angry:
< Ha, keyingi hafta har doim keladi :smile:
""", """
— Брат, когда вернёшь долг?
— На следующей неделе
— Ты это говоришь уже 3 месяца 😠
— Ну да, следующая неделя всегда наступает 🙂
""", hero="sardor")

chat("uz3_qaynona_ism", "Qaynonam", "Q", "qaynona", "Qaynonam nevarasiga ism topdi 🙈 Свекровь и невестка", """
< Madina, nevaramga ism topdim
> Qanaqa ism, oyijon?
< Bobosining ismi
> Biz ism qo'yib bo'ldik :smile:
< Xo'p, men uyda uni bobosining ismi bilan chaqiraman :smile:
""", """
— Мадина, я нашла имя для внука
— Какое, мама?
— Имя дедушки
— Мы уже дали имя 🙂
— Хорошо, дома я буду звать его именем дедушки 🙂
""", hero="madina")

chat("uz3_dada_ishdan", "Dadam", "D", "dada", "Dadam pensiyaga chiqdi 😂 Yozishma · Переписка с папой", """
< O'g'lim, bugun pensiyaga chiqdim
> Tabriklayman, dada! Endi dam olasiz
< Yo'q. Oying ishlar ro'yxatini yozib qo'yibdi
> Nechta ish?
< 3 bet. Ikki tomonlama :sweat:
""", """
— Сынок, сегодня вышел на пенсию
— Поздравляю, пап! Теперь отдохнёте
— Нет. Мама уже написала список дел
— Сколько дел?
— 3 страницы. С двух сторон 😅
""", hero="jasur")

chat("uz3_oyi_nevara", "Oyijon", "O", "oyi", "Oyijon: «Nevaralarni olib kel» ❤️ Переписка с мамой", """
< Jasur, nevaralarni bir haftaga olib kel, sog'indim
> Oyi, ular uyni buzib tashlashadi
< Buzishsin
> Rostdanmi?
< Ha, baribir ta'mirlamoqchi edim :love:
""", """
— Жасур, привези внуков на неделю, соскучилась
— Мам, они разнесут весь дом
— Пусть разносят
— Серьёзно?
— Да, я всё равно хотела ремонт 😍
""", hero="jasur")

chat("uz3_qoshni_kalit", "Qo'shni", "Q", "qoshni", "Qo'shni: «Kalitingiz eshikda qolibdi» 😂 Переписка с соседкой", """
< Madina, kalitingiz eshikda qolibdi
> Voy, rahmat! Olib qo'ying, iltimos
< Oldim. Eshik ochiq ekan, choyni ham damlab qo'ydim :smile:
> Opa…
< Somsangiz ham mazali ekan :love:
""", """
— Мадина, ваш ключ остался в двери
— Ой, спасибо! Заберите, пожалуйста
— Забрала. Дверь была открыта, я ещё и чай заварила 🙂
— Апа…
— И самса у вас вкусная 😍
""", hero="madina")

chat("uz3_sevgi_tugilgan", "Sevgilim", "S", "sevgi", "Sevgilim: «Ertaga qanaqa kun?» 😅 Переписка с любимой", """
< Ertaga qanaqa kun?
> Shanba
< Yana?
> Futbol? :eyes:
< Biz tanishganimizga 1 yil :angry:
> Bilaman, gul tayyor :love:
< Qanaqa gul?
> …hozir olaman :sweat:
""", """
— Какой завтра день?
— Суббота
— Ещё?
— Футбол? 👀
— Год, как мы познакомились 😠
— Знаю, цветы готовы 😍
— Какие цветы?
— …сейчас куплю 😅
""", hero="sardor")

chat("uz3_guruh_bayram", "Oila guruhi", "O", "guruh", "Oila guruhi: «Xolangiz soat 5 da keladi» 😂 Семейный чат", """
<Oyim> Xolangiz soat 5 da keladi, hamma uyda bo'lsin
<Singlim> Men 7 da kelaman
<Akam> Men 9 da
> Men o'qishdaman
<Oyim> Unda xolangizni o'zim kutib olaman, men ham sizlarga o'xshab «ishdaman» deyman :angry:
""", """
Мама: Тётя приедет в 5, все будьте дома
Сестрёнка: Я приду в 7
Брат: Я в 9
Я: Я на учёбе
Мама: Тогда я встречу тётю сама и тоже скажу, как вы, «я на работе» 😠
""", hero="sardor")

# ───────── 12 сериалов на слот 16:35 (08.01–06.02): по 2–3 части, в каждой своя развязка ─────────
# 1. Свекровь на неделю (тема лучших роликов: «Qaynonam: Shanba kuni bo'shmisiz?», «Seni olib kelmasin»)
chat("uz3_s_hafta_1", "Qaynonam", "Q", "qaynona", "Qaynonam: «Bir haftaga kelaman» 1-qism 🙈 Yozishma · Свекровь и невестка", """
< Madina, ertaga bir haftaga kelaman :smile:
> Xush kelibsiz, oyijon :smile:
< Jasurga ayt, meni vokzaldan olsin
> Jasur ertaga ishda ekan :sweat:
< Jasurga ayt, men uni 9 oy ko'targanman :angry:
> Jasur so'rayapti: «Soat nechada?» :sweat:
""", """
— Мадина, завтра приеду на неделю 🙂
— Добро пожаловать, мама 🙂
— Скажи Жасуру, пусть встретит меня на вокзале
— Жасур, говорит, завтра на работе 😅
— Скажи Жасуру, что я его 9 месяцев носила 😠
— Жасур спрашивает: «Во сколько?» 😅
""", hero="madina", theme="mint", ask=DAVOMI)

chat("uz3_s_hafta_2", "Qaynonam", "Q", "qaynona", "Qaynonam: «Oshxonangizni o'zgartirdim» 2-qism 🙈 Yozishma · Свекровь и невестка", """
< Madina, ishdan kelguningcha oshxonani tartibga keltirdim
> Rahmat, oyijon… nimani o'zgartirdingiz?
< Hammasini
> Endi tuz qayerda?
< Tuz kerak emas. Bugun men pishiraman :smile:
""", """
— Мадина, пока ты была на работе, я навела порядок на кухне
— Спасибо, мама… что поменяли?
— Всё
— А где теперь соль?
— Соль не нужна. Сегодня готовлю я 🙂
""", hero="madina", theme="mint", ask=DAVOMI, prev="uz3_s_hafta_1")

chat("uz3_s_hafta_3", "Qaynonam", "Q", "qaynona", "Qaynonam: «Yana bir hafta qolaman» 3-qism 😂 Yozishma · Свекровь и невестка", """
< Madina, bir hafta tez o'tib ketdi
> Ha, oyijon :smile:
< Shuning uchun yana bir hafta qolaman
> …
< Nimaga jim bo'lib qolding? :eyes:
> Xursand bo'lganimdan, oyijon :sweat:
""", """
— Мадина, неделя пролетела быстро
— Да, мама 🙂
— Поэтому останусь ещё на неделю
— …
— Почему замолчала? 👀
— От радости, мама 😅
""", hero="madina", theme="mint", ask=OXIRI, prev="uz3_s_hafta_2")

# 2. Соседская соль (продолжение темы «миски» — лучший ролик канала)
chat("uz3_s_tuz_1", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Bir chimdim tuz bering» 1-qism 😁 Yozishma · Переписка с соседкой", """
< Madina, bir chimdim tuz berib turasizmi?
> Albatta, opa
< Rahmat! Tuzni bo'sh qaytarmayman :smile:
> Opa, bu shunchaki tuz-ku
< Yo'q, men ertaga somsa bilan qaytaraman :love:
> Opa, tuz uchun somsa?! :sweat:
""", """
— Мадина, дадите щепотку соли?
— Конечно, апа
— Спасибо! Соль пустой не верну 🙂
— Апа, это же просто соль
— Нет, завтра верну с самсой 😍
— Апа, за соль — самсу?! 😅
""", hero="madina", theme="paper", ask=DAVOMI)

chat("uz3_s_tuz_2", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «Somsa uchun palov» 2-qism 😂 Yozishma · Переписка с соседкой", """
< Madina, somsa chiqardim :love:
> Rahmat, opa! Laganga palov solib qaytardim
< Voy! Endi manti qilishim kerak :sweat:
> Opa, hammasi bir chimdim tuzdan boshlandi
< Endi bu obro' masalasi :smile:
""", """
— Мадина, вынесла самсу 😍
— Спасибо, апа! Вернула поднос с пловом
— Ой! Теперь мне надо делать манты 😅
— Апа, всё началось со щепотки соли
— Теперь это вопрос чести 🙂
""", hero="madina", theme="paper", ask=DAVOMI, prev="uz3_s_tuz_1")

chat("uz3_s_tuz_3", "Qo'shni opa", "Q", "qoshni", "Qo'shni opa: «To'y qilamizmi?» 3-qism 🤣 Yozishma · Переписка с соседкой", """
< Madina, manti chiqardim
> Rahmat! Biz endi qozon kabob qilyapmiz
< Unda men qo'y so'yaman :sweat:
> Opa, to'xtaylik!
< To'xtamaymiz. Shanba kuni ikki oila osh qilamiz, hamma tuzni o'zim olib kelaman :rofl:
""", """
— Мадина, вынесла манты
— Спасибо! Мы теперь делаем казан-кебаб
— Тогда я зарежу барана 😅
— Апа, давайте остановимся!
— Не остановимся. В субботу две семьи варят плов, всю соль принесу я 🤣
""", hero="madina", theme="paper", ask=OXIRI, prev="uz3_s_tuz_2")

# 3. Папин Instagram (тема «Qanaqa kitob?» — папа и телефон)
chat("uz3_s_insta_1", "Dadam", "D", "dada", "Dadam Instagram ochdi 1-qism 😂 Yozishma · Переписка с папой", """
< O'g'lim, Instagram ochdim
> Tabriklayman, dada!
< Birinchi rasmimni qo'ydim
> Qanaqa rasm?
< Pasportim :smile:
> Dada, tezda o'chiring! :sweat:
""", """
— Сынок, открыл Инстаграм
— Поздравляю, пап!
— Выложил первое фото
— Какое фото?
— Свой паспорт 🙂
— Пап, срочно удалите! 😅
""", hero="sardor", theme="light", ask=DAVOMI)

chat("uz3_s_insta_2", "Dadam", "D", "dada", "Dadam Instagramda mashhur bo'ldi 2-qism 😂 Yozishma · Переписка с папой", """
< O'g'lim, menga 3 ming kishi obuna bo'libdi
> Qanday qilib?!
< Oyingning palovini har kuni qo'yyapman
> Oyim bilarmilar?
< Endi biladi. Hamma retsept so'rayapti, oying 3 kundan beri telefonda :rofl:
""", """
— Сынок, на меня подписались 3 тысячи человек
— Как?!
— Каждый день выкладываю мамин плов
— А мама знает?
— Теперь знает. Все просят рецепт, мама уже 3 дня на телефоне 🤣
""", hero="sardor", theme="light", ask=OXIRI, prev="uz3_s_insta_1")

# 4. 300 мантов (тема «Bugun chuchvara tugamiz!» — 1,0M)
chat("uz3_s_manti_1", "Oyijon", "O", "oyi", "Oyijon: «300 ta manti tugamiz» 1-qism 😁 Yozishma · Переписка с мамой", """
< Jasur, shanba kuni manti tugamiz
> Xo'p, oyi. Nechta?
< 300 ta
> Kim yeydi 300 ta?
< Sen kelsang, 290 tasini :smile:
""", """
— Жасур, в субботу лепим манты
— Хорошо, мам. Сколько?
— 300 штук
— Кто съест 300 штук?
— Если ты придёшь, 290 из них 🙂
""", hero="jasur", theme="paper", ask=DAVOMI)

chat("uz3_s_manti_2", "Oyijon", "O", "oyi", "Oyijon: «Qo'shnilar ham keldi» 2-qism 😂 Yozishma · Переписка с мамой", """
< Jasur, qayerdasan? Qo'shnilar ham manti tugishga keldi
> Yo'ldaman, oyi
< Tezroq kel, 50 tasi qoldi
> Qanday qilib 50 ta? 300 ta edi-ku
< Qo'shnilar tugib-tugib yeb ketishyapti :sweat:
""", """
— Жасур, где ты? Соседи тоже пришли лепить манты
— Я в пути, мам
— Быстрее, осталось 50
— Как 50? Было же 300
— Соседи лепят и сразу съедают 😅
""", hero="jasur", theme="paper", ask=DAVOMI, prev="uz3_s_manti_1")

chat("uz3_s_manti_3", "Oyijon", "O", "oyi", "Oyijon: «Senga qoldirdim» 3-qism ❤️ Yozishma · Переписка с мамой", """
> Oyi, keldim. Manti qoldimi?
< Hammasini yeyishdi :sweat:
> Hammasini?!
< Hammasini. Faqat bittasi qoldi
> Bitta?
< Ha. Uni men senga atab, ichiga 3 ta go'sht solib tugib qo'ydim :love:
""", """
— Мам, я пришёл. Манты остались?
— Всё съели 😅
— Всё?!
— Всё. Осталась только одна
— Одна?
— Да. Её я слепила специально для тебя, положила внутрь тройную порцию мяса 😍
""", hero="jasur", theme="paper", ask=OXIRI, prev="uz3_s_manti_2")

# 5. Сватовство Сардора (тема «Qo'shnining qizini ko'rdingmi?»)
chat("uz3_s_sovchi2_1", "Oyijon", "O", "oyi", "Oyijon: «Sovchilikka boramiz» 1-qism 🙈 Yozishma · Переписка с мамой", """
< Sardor, yakshanba kuni sovchilikka boramiz
> Kimga, oyi?!
< Bilmaysan, chiroyli qiz
> Men uni ko'rmaganman-ku
< Men ko'rganman. Yetadi :love:
""", """
— Сардор, в воскресенье идём сватать
— Кого, мам?!
— Ты не знаешь, красивая девушка
— Я же её не видел
— Я видела. Этого достаточно 😍
""", hero="sardor", theme="light", ask=DAVOMI)

chat("uz3_s_sovchi2_2", "Oyijon", "O", "oyi", "Oyijon: «Qizning oyisi rozimas» 2-qism 😂 Yozishma · Переписка с мамой", """
< Sardor, qizning oyisi hozircha rozimas ekan
> Nimaga?
< «Kuyov palov qila oladimi?» deb so'radi
> Men qila olmayman-ku
< Shuning uchun shanba kuni palov o'rganasan, dadang o'rgatadi :smile:
""", """
— Сардор, мама девушки пока не согласна
— Почему?
— Спросила: «Жених умеет варить плов?»
— Я же не умею
— Поэтому в субботу учишься варить плов, папа научит 🙂
""", hero="sardor", theme="light", ask=DAVOMI, prev="uz3_s_sovchi2_1")

chat("uz3_s_sovchi2_3", "Oyijon", "O", "oyi", "Oyijon: «Palov qanday chiqdi?» 3-qism 🤣 Yozishma · Переписка с мамой", """
< Sardor, palov qanday chiqdi?
> Dadam yeb ko'rib, jim bo'lib qoldilar
< Yaxshi jimmi, yomon jimmi?
> Hozir sovchilikka o'zlari ketyaptilar
< Nimaga?
> «Bunaqa palov bilan sen uylanmaysan, men gaplashaman» dedilar :rofl:
""", """
— Сардор, как получился плов?
— Папа попробовал и замолчал
— Хорошо замолчал или плохо?
— Сейчас сам идёт свататься
— Зачем?
— Сказал: «С таким пловом ты не женишься, я сам поговорю» 🤣
""", hero="sardor", theme="light", ask=OXIRI, prev="uz3_s_sovchi2_2")

# 6. Новая машина Жасура (семейный чат)
chat("uz3_s_mashina_1", "Oila guruhi", "O", "guruh", "Oila guruhi: «Yangi mashina oldim!» 1-qism 😂 Yozishma · Семейный чат", """
> Yangi mashina oldim! :love:
<Dadam> Barakalla! Qanaqa?
> Oq Cobalt
<Oyim> Ertaga meni bozorga olib borasan
<Ukam> Meni universitetga
<Singlim> Meni to'yga :smile:
> Men o'zim haydashga ham ulgurmadim :sweat:
""", """
Я: Купил новую машину! 😍
Папа: Молодец! Какую?
Я: Белый Cobalt
Мама: Завтра отвезёшь меня на базар
Брат: Меня в универ
Сестрёнка: Меня на свадьбу 🙂
Я: Я сам ещё не успел покататься 😅
""", hero="jasur", theme="mint", ask=DAVOMI)

chat("uz3_s_mashina_2", "Oila guruhi", "O", "guruh", "Oila guruhi: «Mashinam qayerda?» 2-qism 🤣 Yozishma · Семейный чат", """
> Mashinam qayerda?!
<Dadam> Men oldim, baliq oviga keldim
<Oyim> Dadang meni bozorga tashlab ketdi
<Ukam> Bozordan meni universitetga olib keldi
> Unda dada qayerda?
<Dadam> Benzin tugadi. Kelib olib ket :sweat:
""", """
Я: Где моя машина?!
Папа: Я взял, приехал на рыбалку
Мама: Папа завёз меня на базар
Брат: С базара довёз меня до универа
Я: А сейчас папа где?
Папа: Бензин закончился. Приезжай, забери 😅
""", hero="jasur", theme="mint", ask=OXIRI, prev="uz3_s_mashina_1")

# 7. Бабушка в городе
chat("uz3_s_buvi_1", "Buvijon", "B", "buvi", "Buvijon shaharga keldi 1-qism 😁 Yozishma · Переписка с бабушкой", """
< Bolam, shaharga keldim, vokzaldaman
> Buvi, nimaga oldindan aytmadingiz?!
< Syurpriz :smile:
> Hozir boraman. Nima olib keldingiz?
< Ozgina: 2 qop kartoshka, bitta qo'y va tandirda yopilgan 40 ta non :love:
""", """
— Внучок, я приехала в город, я на вокзале
— Бабушка, почему заранее не сказали?!
— Сюрприз 🙂
— Сейчас приеду. Что привезли?
— Немного: 2 мешка картошки, одного барана и 40 тандырных лепёшек 😍
""", hero="sardor", theme="paper", ask=DAVOMI)

chat("uz3_s_buvi_2", "Buvijon", "B", "buvi", "Buvijon liftda qoldi 2-qism 😂 Yozishma · Переписка с бабушкой", """
< Bolam, bu temir xona yurmayapti
> Buvi, siz liftdasiz! Tugmani bosing
< Qaysi birini? 9 ta tugma bor
> 7 ni bosing
< Bosdim. Endi eshik ochildi, lekin bu yerda boshqa odamlar yashaydi :sweat:
> Buvi, siz 9-qavatga chiqibsiz :rofl:
""", """
— Внучок, эта железная комната не едет
— Бабушка, вы в лифте! Нажмите кнопку
— Какую? Тут 9 кнопок
— Нажмите 7
— Нажала. Дверь открылась, но тут живут другие люди 😅
— Бабушка, вы поднялись на 9-й этаж 🤣
""", hero="sardor", theme="paper", ask=OXIRI, prev="uz3_s_buvi_1")

# 8. Новый телефон свекрови
chat("uz3_s_qtel_1", "Qaynonam", "Q", "qaynona", "Qaynonamning yangi telefoni 1-qism 🙈 Yozishma · Свекровь и невестка", """
< Madina, yangi telefon oldim
> Tabriklayman, oyijon!
< Endi senga har kuni video qo'ng'iroq qilaman :smile:
> …har kuni?
< Ha. Ertalab va kechqurun :love:
""", """
— Мадина, я купила новый телефон
— Поздравляю, мама!
— Теперь буду звонить тебе по видео каждый день 🙂
— …каждый день?
— Да. Утром и вечером 😍
""", hero="madina", theme="light", ask=DAVOMI)

chat("uz3_s_qtel_2", "Qaynonam", "Q", "qaynona", "Qaynonam «Kelinlar» guruhiga qo'shildi 2-qism 😳 Yozishma · Свекровь и невестка", """
< Madina, meni qandaydir guruhga qo'shishdi
> Qaysi guruh, oyijon?
< «Kelinlar — faqat bizlar uchun»
> Oyijon, u yerda hamma qaynonasi haqida yozadi :sweat:
< Bilaman. Kecha sen ham yozibsan :eyes:
""", """
— Мадина, меня добавили в какую-то группу
— Какую группу, мама?
— «Невестки — только для своих»
— Мама, там все пишут про своих свекровей 😅
— Знаю. Вчера и ты написала 👀
""", hero="madina", theme="light", ask=DAVOMI, prev="uz3_s_qtel_1")

chat("uz3_s_qtel_3", "Qaynonam", "Q", "qaynona", "Qaynonam guruhda javob yozdi 3-qism 🤣 Yozishma · Свекровь и невестка", """
< Madina, guruhga javob yozdim
> Voy… nima deb yozdingiz?
< «Mening kelinim — eng yaxshi kelin. Faqat tuzni kam soladi»
> Oyijon :love:
< Endi 30 ta qaynona menga qo'shilmoqchi. Guruh endi «Qaynonalar» :rofl:
""", """
— Мадина, я ответила в группе
— Ой… что вы написали?
— «Моя невестка — лучшая невестка. Только соли кладёт мало»
— Мама 😍
— Теперь 30 свекровей хотят ко мне присоединиться. Группа теперь «Свекрови» 🤣
""", hero="madina", theme="light", ask=OXIRI, prev="uz3_s_qtel_2")

# 9. Кто съел торт (семейный чат — «Tortni kim yedi?» досматривают)
chat("uz3_s_tort_1", "Oila guruhi", "O", "guruh", "Oila guruhi: «Tortni kim yedi?» 1-qism 😂 Yozishma · Семейный чат", """
<Singlim> Tug'ilgan kunimga olgan tortim qani?!
<Akam> Men bilmayman
<Dadam> Men ham
> Men ham :eyes:
<Oyim> Muzlatgichda yarmi qolibdi, ustida tishlarning izi bor
<Singlim> Ertaga hammangizni tekshiraman :angry:
""", """
Сестрёнка: Где мой торт, который я купила на день рождения?!
Брат: Я не знаю
Папа: Я тоже
Я: И я 👀
Мама: В холодильнике половина, на ней следы зубов
Сестрёнка: Завтра всех проверю 😠
""", hero="sardor", theme="mint", ask=DAVOMI)

chat("uz3_s_tort_2", "Oila guruhi", "O", "guruh", "Oila guruhi: «Tishlarning izi» 2-qism 🤣 Yozishma · Семейный чат", """
<Singlim> Tishlarning izini solishtirdim
<Akam> Va?
<Singlim> Kattasi — dadamniki, kichigi — Sardorniki
<Dadam> Men faqat ta'mini ko'rdim :sweat:
> Men dadamning ta'mini ko'rdim :sweat:
<Oyim> Ikkalangiz ertaga yangi tort olib kelasiz :angry:
""", """
Сестрёнка: Я сравнила следы зубов
Брат: И?
Сестрёнка: Большие — папины, маленькие — Сардора
Папа: Я только попробовал 😅
Я: А я попробовал после папы 😅
Мама: Завтра вы оба приносите новый торт 😠
""", hero="sardor", theme="mint", ask=OXIRI, prev="uz3_s_tort_1")

# 10. Диета Жасура
chat("uz3_s_dieta_1", "Xotinim", "X", "xotin", "Xotinim: «Bugundan parhez» 1-qism 😂 Yozishma · Переписка с женой", """
< Bugundan parhez qilasiz
> Nimaga?
< Shimingiz yopilmayapti :eyes:
> Kir yuvish mashinasi kichraytirdi
< Shim emas, siz kattalashgansiz :smile:
""", """
— С сегодняшнего дня вы на диете
— Почему?
— Брюки не застёгиваются 👀
— Стиральная машина их уменьшила
— Не брюки уменьшились, это вы увеличились 🙂
""", hero="jasur", theme="light", ask=DAVOMI)

chat("uz3_s_dieta_2", "Xotinim", "X", "xotin", "Xotinim: «Parhez qanday ketyapti?» 2-qism 🤣 Yozishma · Переписка с женой", """
< Parhez qanday ketyapti?
> Zo'r. Tushlikka faqat salat yedim
< Rostdanmi?
> Ha
< Unda nimaga oyingiz «Jasur 2 likopcha palov yedi» deb yozdilar? :eyes:
> Salatdan keyin… salat yolg'iz qolmasin deb :sweat:
""", """
— Как идёт диета?
— Отлично. На обед съел только салат
— Правда?
— Да
— Тогда почему ваша мама написала «Жасур съел 2 тарелки плова»? 👀
— После салата… чтобы салату не было одиноко 😅
""", hero="jasur", theme="light", ask=OXIRI, prev="uz3_s_dieta_1")

# 11. Ждём гостей
chat("uz3_s_mehmon_1", "Oyijon", "O", "oyi", "Oyijon: «Kechqurun mehmon keladi» 1-qism 😁 Yozishma · Переписка с мамой", """
< Sardor, kechqurun xolang oilasi bilan keladi
> Necha kishi, oyi?
< 6 kishi
> Xo'p
< Va amakingning oilasi, 8 kishi. Va qo'shnilar :smile:
> Oyi, bizning uyga 30 kishi sig'maydi :sweat:
""", """
— Сардор, вечером придёт тётя с семьёй
— Сколько человек, мам?
— 6 человек
— Хорошо
— И семья дяди, 8 человек. И соседи 🙂
— Мам, у нас 30 человек не поместятся 😅
""", hero="sardor", theme="paper", ask=DAVOMI)

chat("uz3_s_mehmon_2", "Oyijon", "O", "oyi", "Oyijon: «Stul yetmayapti» 2-qism 🤣 Yozishma · Переписка с мамой", """
< Sardor, stul yetmayapti
> Qo'shnidan olib kelaymi?
< Qo'shnilarning o'zi ham shu yerda, stullari bilan keldi :sweat:
> Unda hammasi joyida-ku
< Yo'q. Endi dasturxon yetmayapti :rofl:
""", """
— Сардор, стульев не хватает
— Принести у соседей?
— Соседи сами здесь, пришли со своими стульями 😅
— Тогда всё в порядке
— Нет. Теперь не хватает дастархана 🤣
""", hero="sardor", theme="paper", ask=OXIRI, prev="uz3_s_mehmon_1")

# 12. Папа на рыбалке
chat("uz3_s_baliq_1", "Dadam", "D", "dada", "Dadam: «Katta baliq tutaman» 1-qism 😂 Yozishma · Переписка с папой", """
< O'g'lim, ertaga baliq oviga ketaman
> Omad, dada!
< Bu safar katta baliq tutaman :fish:
> Qanchalik katta?
< Oying uchun kabob bo'ladigan :smile:
""", """
— Сынок, завтра еду на рыбалку
— Удачи, пап!
— На этот раз поймаю большую рыбу 🐟
— Насколько большую?
— Чтобы маме на кебаб хватило 🙂
""", hero="jasur", theme="mint", ask=DAVOMI)

chat("uz3_s_baliq_2", "Dadam", "D", "dada", "Dadam: «Baliq meni tutdi» 2-qism 🤣 Yozishma · Переписка с папой", """
< O'g'lim, katta baliq tutdim!
> Rasmini yuboring!
< Yubora olmayman
> Nimaga?
< Telefonim baliq bilan birga suvga tushib ketdi :sweat:
""", """
— Сынок, поймал большую рыбу!
— Пришлите фото!
— Не могу
— Почему?
— Телефон упал в воду вместе с рыбой 😅
""", hero="jasur", theme="mint", ask=DAVOMI, prev="uz3_s_baliq_1")

chat("uz3_s_baliq_3", "Dadam", "D", "dada", "Dadam baliq olib keldi 3-qism 😂 Yozishma · Переписка с папой", """
< O'g'lim, baliq olib keldim
> Tutdingizmi?!
< Ha
> Nimaga ustida bozorning cheki yopishgan? :eyes:
< Baliq bozorga ham borib keldi :smile:
""", """
— Сынок, привёз рыбу
— Поймали?!
— Да
— Тогда почему на ней наклеен чек с базара? 👀
— Рыба и на базар успела сходить 🙂
""", hero="jasur", theme="mint", ask=OXIRI, prev="uz3_s_baliq_2")

SERIES += [["uz3_s_hafta_1", "uz3_s_hafta_2", "uz3_s_hafta_3"], ["uz3_s_tuz_1", "uz3_s_tuz_2", "uz3_s_tuz_3"],
           ["uz3_s_insta_1", "uz3_s_insta_2"], ["uz3_s_manti_1", "uz3_s_manti_2", "uz3_s_manti_3"],
           ["uz3_s_sovchi2_1", "uz3_s_sovchi2_2", "uz3_s_sovchi2_3"], ["uz3_s_mashina_1", "uz3_s_mashina_2"],
           ["uz3_s_buvi_1", "uz3_s_buvi_2"], ["uz3_s_qtel_1", "uz3_s_qtel_2", "uz3_s_qtel_3"],
           ["uz3_s_tort_1", "uz3_s_tort_2"], ["uz3_s_dieta_1", "uz3_s_dieta_2"],
           ["uz3_s_mehmon_1", "uz3_s_mehmon_2"], ["uz3_s_baliq_1", "uz3_s_baliq_2", "uz3_s_baliq_3"]]
SERIES_NAMES += [uz(_n) for _n in ["Qaynonam bir haftaga keldi · Serial", "Qo'shnining tuzi · Serial", "Dadamning Instagrami · Serial",
                 "Oyimning 300 ta mantisi · Serial", "Sardorning sovchilari · Serial", "Yangi mashina · Serial",
                 "Buvim shaharda · Serial", "Qaynonamning telefoni · Serial", "Tortni kim yedi? · Serial",
                 "Jasurning parhezi · Serial", "Mehmonlar kelyapti · Serial", "Dadamning baliq ovi · Serial"]]
SERIES_KEYS = [k for s in SERIES for k in s]
assert len(SERIES_NAMES) == len(SERIES) and all(k in CHATS for k in SERIES_KEYS)

# обычные — в конец очереди; роли героев: Sardor не женат, у Madina нет «Xotinim», Jasur — старший
ORDER += [k for k in CHATS if k.startswith("uz3_") and not k.startswith("uz3_s_") and k not in ORDER]
for _k in ("uz_xotin_kuyov", "uz_xotin_mashina", "uz_xotin_ok"):     # было: Sardor/Madina пишут «Xotinim»
    CHATS[_k]["hero"] = "jasur"
for _k in [k for k in CHATS if k.startswith("uz3_")]:
    _c = CHATS[_k]
    assert not (_c.get("hero") == "sardor" and any(w in _c["who"] for w in ("Xotinim", "Qaynonam"))), _k
    assert not (_c.get("hero") == "madina" and "Xotinim" in _c["who"]), _k
    assert not (_c.get("hero") == "jasur" and _c["who"] in ("Akam", "Kelinoyim")), _k
    assert len(_c["msgs"]) == len(_c["ru"]), _k
assert len(ORDER) == len(set(ORDER)) and not set(SERIES_KEYS) & set(ORDER)
