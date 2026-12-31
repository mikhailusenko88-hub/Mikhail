#!/usr/bin/env python3
"""Раздел «Мебель на заказ» — /mebel/ и страницы видов мебели. Запуск из корня репозитория: python3 nashdekor-build/mebel/mebel.py
Шапку и подвал берёт с готовой /oplata/ (их собирает build.py), цены — mebel-ceny.json, цены реек — каталог (index.html).
OPEN = False — раздел виден только по прямой ссылке: noindex, нет в меню и в sitemap. True — открыть всем (см. build.py, MEBEL)."""
import json, os, re, html, shutil, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.dirname(HERE); SITE = os.path.join(os.path.dirname(BUILD), "0f7s1eez"); BASE = "https://nashdekor.ru"
OPEN = True
VER = datetime.datetime.now().strftime("%Y%m%d%H%M")
def pic(c):   # адрес картинки меняется вместе с ней — старая не остаётся в памяти телефона
    import hashlib; f = os.path.join(SITE, "img", "mebel", c + ".webp"); return "%s.webp?v=%s" % (c, hashlib.md5(open(f, "rb").read()).hexdigest()[:8] if os.path.isfile(f) else VER)
esc = lambda s: html.escape(str(s), quote=True)
fmt = lambda n: "{:,}".format(int(n)).replace(",", " ")
rate = json.load(open(os.path.join(HERE, "mebel-ceny.json"), encoding="utf-8"))
src = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
def price_of(a):
    m = re.search(r'\{"a":"%s"[^{}]*?"r":(\d+)' % re.escape(a), src); return int(m.group(1)) if m else 0
slat = {a: price_of(a) for a in ("3-7", "5-10", "A910")}
RATE = {k: v for k, v in rate.items() if not k.startswith("_")}

# Готовые примеры: код, настройки (как в ссылке), название. Картинки — img/mebel/<код>.webp (рендер того же движка, render.py)
EX = [
 ("k-shalfey", "t=kitchen", "Прямая кухня, шалфей и дуб"),
 ("k-uglovaya", "t=kitchen&form=corner&l=3000&b=2400&c1=oak&c2=white&top=marble", "Угловая кухня, дуб и белый верх"),
 ("k-studiya", "t=kitchen&l=2100&fr=0&dw=0&up=h7&c1=white&c2=white&top=oak&apron=tile&hnd=black&mat=ldsp", "Кухня в студию, 2,1 метра"),
 ("k-grafit", "t=kitchen&l=4200&col=1&c1=graph&c2=oakl&top=marble&mat=enamel", "Кухня с колонной, графит и светлый дуб"),
 ("s-nisha", "t=wardrobe", "Шкаф в нишу, молочный"),
 ("s-kupe", "t=wardrobe&door=kupe&l=1800&c1=cash&c2=oakl&place=free&hc=2400&fill=rod.shoes", "Шкаф-купе в прихожую"),
 ("g-ugol", "t=closet", "Угловая гардеробная, дуб"),
 ("g-stena", "t=closet&form=line&l=2800&c1=walnut&c2=walnut", "Гардеробная вдоль стены, орех"),
 ("kp-grafit", "t=wardrobe&door=kupe&l=2400&c1=graph&c2=oakl&hnd=steel&fill=rod.shelves.rods", "Шкаф-купе в нишу, графит"),
 ("p-uzkaya", "t=wardrobe&l=1600&d=400&hc=2500&c1=sage&fill=shoes.rod", "Узкая прихожая глубиной 40 см"),
 ("p-otkr", "t=wardrobe&door=none&place=free&l=1800&d=450&hc=2300&c1=walnut&c2=walnut&fill=shoes.rod", "Открытая прихожая, орех"),
 ("v-potolok", "t=wardrobe&l=2700&hc=2800&c1=white&c2=oakl&hnd=gola&mat=enamel&fill=rod.drawers.rods.shelves", "Встроенный шкаф до потолка, без ручек"),
 ("u-belaya", "t=kitchen&form=corner&l=2700&b=2100&c1=white&c2=white&top=oak&hnd=gold&up=h7", "Небольшая угловая кухня, белая"),
 ("u-sinyaya", "t=kitchen&form=corner&l=3400&b=2300&c1=navy&c2=oakl&top=white&mir=1&col=1", "Угловая кухня с колонной, синий и дуб"),
 ("w-belyy", "t=wc", "Шкаф над инсталляцией, белый"),
 ("w-dub", "t=wc&l=1300&c1=oak", "Шкаф над инсталляцией, 130 см, под дуб"),
 ("t-dub", "t=tv", "ТВ-зона с рейками под дуб"),
 ("t-oreh", "t=tv&slat=5-10&c1=graph&c2=walnut&pen=two&l=4200", "ТВ-зона с двумя пеналами, орех"),
]
def model():   # цены примеров и таблиц считает тот же model.js, что и на сайте; нет node — берём прошлый расчёт
    cache = os.path.join(HERE, "primery.json")
    js = """const M=require(process.argv[1]),I=JSON.parse(process.argv[2]);const f=q=>{const u=new URLSearchParams(q),s=Object.assign({},M.DEF[u.get('t')]);for(const[k,v]of u)s[k]=isFinite(+v)&&v!==''?+v:v;const b=M.build(s,I.P);return{lo:b.price.lo,hi:b.price.hi,w:b.W,b:b.B,h:b.info.h,title:b.info.title}};const o={};for(const q of I.q)o[q]=f(q);console.log(JSON.stringify(o))"""
    qs = [q for _, q, _ in EX] + [t % m for t in TABS.values() for m in ("ldsp", "film", "enamel")]
    try:
        r = subprocess.run(["node", "-e", js, os.path.join(HERE, "model.js"), json.dumps({"P": {"rate": RATE, "slat": slat}, "q": qs})], capture_output=True, text=True, check=True)
        d = json.loads(r.stdout); json.dump(d, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=0); return d
    except (OSError, subprocess.CalledProcessError) as e:
        print("мебель: node недоступен, цены примеров — из прошлой сборки", e); return json.load(open(cache, encoding="utf-8"))
TABS = {"kitchen": "t=kitchen&l=3000&fr=0&mat=%s", "corner": "t=kitchen&form=corner&l=2800&b=2200&fr=0&mat=%s", "wardrobe": "t=wardrobe&l=2000&mat=%s", "tv": "t=tv&l=3600&mat=%s", "kupe": "t=wardrobe&door=kupe&l=2000&mat=%s", "hall": "t=wardrobe&l=1600&d=400&hc=2500&mat=%s", "vstr": "t=wardrobe&l=2400&hc=2700&mat=%s", "wc": "t=wc&l=900&mat=%s", "closet": "t=closet&mat=%s"}
MD = model()
rng = lambda d: ("примерно %d–%d тыс. ₽" % (d["lo"] // 1000, d["hi"] // 1000)).replace(" ", "\u00a0")

PAGES = [
 {"slug": "", "menu": "Все виды", "type": "kitchen", "hub": 1, "ex": [e[0] for e in EX if e[0] in ("k-shalfey", "k-uglovaya", "k-studiya", "s-nisha", "kp-grafit", "p-uzkaya", "g-ugol", "t-dub", "w-belyy")],
  "h1": "Мебель на заказ в Санкт-Петербурге: соберите свою в 3D", "lead": "Кухни, шкафы, гардеробные и ТВ-зоны по вашим размерам. Замер, изготовление, доставка и установка в Санкт-Петербурге. Примерную стоимость видно сразу, точную назовём после замера.",
  "title": "Мебель на заказ в СПб по индивидуальным размерам — 3D | Наш декор", "desc": "Кухни, шкафы, гардеробные и ТВ-зоны на заказ в Санкт-Петербурге. Соберите мебель в 3D по своим размерам, откройте двери, выберите цвет и оцените примерную стоимость. Точная цена после замера."},
 {"slug": "kuhni", "menu": "Кухни", "top": 1, "type": "kitchen", "ex": ["k-shalfey", "k-uglovaya", "k-studiya", "k-grafit"],
  "h1": "Кухни на заказ в Санкт-Петербурге: соберите свою в 3D", "lead": "Введите длину стены, выберите прямую или угловую форму. Конструктор сам расставит мойку, варку и холодильник так, чтобы готовить было удобно.",
  "title": "Кухни на заказ в СПб — 3D-проект и примерная цена | Наш декор", "desc": "Кухня на заказ в Санкт-Петербурге по вашим размерам: прямая или угловая, до потолка, без ручек. 3D-конструктор, примерная стоимость, цвета и материалы фасадов, доставка и установка."},
 {"slug": "shkafy", "menu": "Шкафы", "top": 1, "type": "wardrobe", "ex": ["s-nisha", "s-kupe"],
  "h1": "Шкафы на заказ в Санкт-Петербурге по вашим размерам", "lead": "Распашной, купе или без дверей. Откройте двери прямо на картинке и решите, где штанга, где полки, где ящики.",
  "title": "Шкафы на заказ в СПб — встроенные и купе, 3D-проект | Наш декор", "desc": "Шкаф на заказ в Санкт-Петербурге: встроенный в нишу, распашной или купе, до потолка. Задайте размеры и наполнение в 3D и оцените примерную стоимость."},
 {"slug": "uglovye-kuhni", "menu": "Угловые кухни", "type": "kitchen", "ex": ["k-uglovaya", "u-belaya", "u-sinyaya"], "rows": ["corner"],
  "h1": "Угловые кухни на заказ в Санкт-Петербурге", "lead": "Введите длину двух стен. Мойка и холодильник встанут на одной, варка на другой, а угол не пропадёт.",
  "title": "Угловая кухня на заказ в СПб — размеры, 3D-проект, цена | Наш декор", "desc": "Угловая кухня на заказ в Санкт-Петербурге по размерам двух стен. Соберите в 3D, поменяйте цвета и технику, оцените примерную стоимость. Точная цена после замера.",
  "faq": [("Какие стены нужны для угловой кухни?", "Удобно, когда одна стена от 2,5 метра, а вторая от 1,7. На меньшей площади конструктор сам уберёт то, что не помещается: например, поставит узкую посудомойку."), ("Как использовать угол?", "В углу стоит шкаф с широкой дверью, внутрь можно поставить поворотные полки. Глухая часть за соседними шкафами нужна, чтобы двери и ящики не бились друг о друга."), ("Где лучше поставить мойку и плиту?", "На разных стенах: между ними остаётся угловая столешница, на ней удобно готовить. Если вода с другой стороны, включите «Отразить зеркально».")]},
 {"slug": "shkafy-kupe", "menu": "Шкафы-купе", "type": "wardrobe", "ex": ["kp-grafit", "s-kupe"], "rows": ["kupe"],
  "h1": "Шкафы-купе на заказ в Санкт-Петербурге", "lead": "Встроенный или отдельный, от стены до стены. Двери ездят и не занимают место перед шкафом.",
  "title": "Шкаф-купе на заказ в СПб по размерам — 3D и примерная цена | Наш декор", "desc": "Шкаф-купе на заказ в Санкт-Петербурге по индивидуальным размерам: в нишу или у стены. Соберите в 3D, выберите цвет дверей и наполнение, оцените стоимость.",
  "faq": [("Сколько стоит шкаф-купе на заказ?", "@kupe"), ("Сколько дверей нужно?", "Одна дверь обычно не шире метра. До двух метров хватает двух дверей, до трёх ставят три. Чем двери уже, тем легче они ездят."), ("Какая нужна глубина?", "Двери и направляющие забирают около 9 см. Чтобы плечики висели поперёк, закладывайте 60–65 см общей глубины. При 45–50 см ставят выдвижную штангу."), ("Купе или распашной?", "Купе берут, когда перед шкафом тесно. Распашной открывается целиком, и в нём проще сделать узкие секции и дверь до потолка. По цене при одной ширине они близки, а разницу в начинке и материалах удобно сравнить в конструкторе."), ("Что дешевле — готовый шкаф или на заказ?", "Готовый шкаф того же размера обычно дешевле. На заказ платят за точный размер и начинку: шкаф встаёт от стены до стены и до потолка, без щелей и пустого места сверху, а внутри — те секции, которые нужны вам. Если ниша стандартная и под неё есть готовый шкаф, он может оказаться выгоднее.")]},   # 31.12.2026: вопросы из блока «Похожие вопросы» Google по «шкаф купе на заказ спб»
 {"slug": "vstroennye-shkafy", "menu": "Встроенные шкафы", "type": "wardrobe", "ex": ["s-nisha", "v-potolok", "kp-grafit"], "rows": ["vstr", "kupe"],
  "h1": "Встроенные шкафы на заказ в Санкт-Петербурге: в нишу и до потолка", "lead": "Шкаф занимает нишу целиком, от пола до потолка. Щели по бокам и сверху закрывают планками в цвет дверей.",
  "title": "Встроенный шкаф на заказ в СПб — в нишу и до потолка | Наш декор", "desc": "Встроенный шкаф в нишу или до потолка на заказ в Санкт-Петербурге. Введите ширину ниши и высоту, соберите наполнение в 3D и оцените примерную стоимость.",
  "faq": [("Сколько стоит встроенный шкаф?", "@vstr"), ("Как измерить нишу?", "Измерьте ширину внизу, посередине и вверху, высоту слева и справа, глубину. Впишите в конструктор наименьшие числа. Точные размеры снимут на замере."), ("Что если стены кривые?", "Для этого между шкафом и стеной оставляют зазор и закрывают его планкой, которую подрезают по месту. В конструкторе эти планки уже есть."), ("Нужна ли верхняя секция?", "При высоте больше 2,45 метра конструктор делит шкаф на две части: внизу основная, сверху антресоль с отдельными дверцами. Так двери не выходят слишком высокими и тяжёлыми.")]},
 {"slug": "prihozhie", "menu": "Прихожие", "top": 1, "type": "wardrobe", "ex": ["p-uzkaya", "s-kupe", "p-otkr"], "rows": ["hall", "kupe"],
  "h1": "Прихожие на заказ в Санкт-Петербурге, в том числе узкие", "lead": "Шкаф для верхней одежды, обуви и мелочей по размеру вашего коридора. Глубина от 35 см: проход останется свободным.",
  "title": "Прихожая на заказ в СПб — узкая, в коридор, по размерам | Наш декор", "desc": "Прихожая на заказ в Санкт-Петербурге по размерам коридора, глубина от 35 см. Соберите в 3D место для одежды и обуви, выберите цвет и оцените стоимость.",
  "faq": [("Сколько стоит прихожая на заказ?", "@hall"), ("Какая глубина нужна в узкий коридор?", "35–40 см. Обувь и полки помещаются, а одежда висит лицом к двери на выдвижной штанге. Если коридор позволяет, лучше взять 60 см: плечики встанут поперёк и вещей войдёт больше."), ("Распашные двери или купе?", "Проверьте проход: распашной двери шириной 40–50 см нужно столько же места перед шкафом. Если его нет, выбирайте купе или открытую прихожую."), ("Сколько пар обуви поместится?", "В секции шириной 80 см на одну полку встаёт три пары. Полок для обуви бывает до пяти, то есть около 15 пар в секции.")]},
 {"slug": "garderobnye", "menu": "Гардеробные", "top": 1, "type": "closet", "ex": ["g-ugol", "g-stena"],
  "h1": "Гардеробные на заказ в Санкт-Петербурге", "lead": "Угловая или вдоль стены. Нажмите на секцию и поменяйте штангу на полки, полки на ящики, ящики на место для обуви.",
  "title": "Гардеробная на заказ в СПб — 3D-проект по вашим размерам | Наш декор", "desc": "Гардеробная на заказ в Санкт-Петербурге: угловая или вдоль стены. Соберите наполнение по секциям в 3D и оцените примерную стоимость."},
 {"slug": "tv-zony", "menu": "ТВ-зоны", "top": 1, "type": "tv", "ex": ["t-dub", "t-oreh"],
  "h1": "ТВ-зоны на заказ в Санкт-Петербурге: мебель и рейки вместе", "lead": "Мебель и реечные панели за телевизором подбираются вместе, по цвету и размеру. Включите вечерний свет и посмотрите, как работает подсветка.",
  "title": "ТВ-зона на заказ в СПб — мебель и рейки в одном проекте | Наш декор", "desc": "ТВ-зона на заказ в Санкт-Петербурге: подвесная тумба, пеналы, полка и реечные панели под дерево. Соберите стену под телевизор в 3D и оцените примерную стоимость."},
 {"slug": "shkafy-v-tualet", "menu": "Шкафы над инсталляцией", "type": "wc", "ex": ["w-belyy", "w-dub"], "rows": ["wc"],
  "h1": "Шкафы над инсталляцией на заказ в Санкт-Петербурге", "lead": "Встроенный шкаф в туалете встаёт вровень с коробом инсталляции: ничего не выпирает, а место до потолка идёт в дело. Внутри бумага, бытовая химия, фильтры и счётчики.",
  "title": "Шкаф над инсталляцией в туалете на заказ в СПб | Наш декор", "desc": "Встроенный шкаф над инсталляцией на заказ в Санкт-Петербурге: вровень с коробом и до потолка. Введите размеры, выберите цвет, посмотрите в 3D и оцените стоимость.",
  "faq": [("Сколько стоит шкаф над инсталляцией?", "@wc"), ("Какая нужна глубина?", "Такая же, как у короба инсталляции, обычно 15–25 см. Тогда дверцы идут вровень с коробом и ничего не выпирает, а рулоны, бутылки и счётчики помещаются."), ("Останется ли доступ к трубам и счётчикам?", "Да, если предусмотреть его сразу: полки делают съёмными или с вырезом, а заднюю стенку в этом месте не ставят. Напишите в заявке, где у вас краны и счётчики."), ("А если инсталляции нет и нужен сантехнический шкаф за унитазом?", "Его тоже делают по размерам: шкаф закрывает стояки, краны и счётчики за обычным унитазом и обычно начинается над бачком. В конструкторе соберите шкаф над инсталляцией похожей ширины и высоты и напишите в заявке, что инсталляции нет. Где проходят трубы и как к ним подобраться, посмотрят на замере, там же назовём точную цену."), ("Как добраться до бачка инсталляции, если понадобится ремонт?", "У большинства инсталляций — через проём кнопки смыва: панель кнопки снимается, за ней механизм бачка. Шкаф стоит над коробом и этот проём не закрывает, кнопка смыва остаётся снаружи."), ("Не испортится ли от влажности?", "В туалете без душа воды мало. Важнее закрыть все торцы кромкой. Для совмещённого санузла скажите об этом заранее, материал подберут под влажность.")]},
 {"slug": "konstruktor-kuhni", "menu": "Конструктор кухни", "type": "kitchen", "ex": ["k-grafit", "k-shalfey", "k-studiya", "u-sinyaya"], "start": "t=kitchen", "rows": ["kitchen", "corner"],
  "h1": "Конструктор кухни онлайн: бесплатно и без регистрации", "lead": "Введите размеры стен, и кухня соберётся сама: мойка, варка, холодильник и шкафы встанут по правилам. Дальше меняйте цвета, технику и столешницу.",
  "title": "Конструктор кухни онлайн 3D — бесплатно, без регистрации | Наш декор", "desc": "Бесплатный 3D-конструктор кухни онлайн, без регистрации и программ. Прямая и угловая кухня по вашим размерам, цвета, техника, примерная стоимость в Санкт-Петербурге.",
  "faq": [("Конструктор правда бесплатный?", "Да. Регистрация не нужна, ничего скачивать тоже. Работает в браузере на телефоне и на компьютере."), ("Как начать?", "Выберите прямую или угловую форму и введите длину стен в сантиметрах. Потом цвета, верхние шкафы и техника. Нажмите на любой шкаф, чтобы открыть его и увидеть размеры."), ("Можно сохранить проект?", "Да. Кнопка «Поделиться проектом» даёт ссылку: по ней откроется та же кухня, на любом устройстве. «Сохранить картинку» делает изображение с размерами."), ("Можно пойти с этим проектом в другую фирму?", "Можно. На картинке есть размеры и расположение шкафов, этого хватит для разговора в любом салоне."), ("Почему нельзя поставить плиту рядом с пеналом?", "Стенка пенала будет греться и пачкаться, а сковородке не хватит места. Поэтому конструктор всегда оставляет между ними столешницу.")]},
 {"slug": "konstruktor-shkafa", "menu": "Конструктор шкафа", "type": "wardrobe", "ex": ["v-potolok", "kp-grafit", "p-uzkaya", "s-nisha"], "start": "t=wardrobe", "rows": ["wardrobe", "kupe"],
  "h1": "Конструктор шкафа онлайн: распашной, купе, в нишу", "lead": "Бесплатно и без регистрации. Введите размеры, выберите двери и разложите вещи по секциям: штанги, полки, ящики, обувь.",
  "title": "Конструктор шкафа онлайн 3D — бесплатно, распашной и купе | Наш декор", "desc": "Бесплатный 3D-конструктор шкафа онлайн без регистрации: распашной, купе, встроенный в нишу. Размеры, наполнение, цвета и примерная стоимость в Санкт-Петербурге.",
  "faq": [("Как поменять наполнение?", "Нажмите на секцию на картинке или найдите её в списке «Внутри». Выбрать можно штангу с ящиками, длинную штангу, две штанги, полки, полки с ящиками или место для обуви."), ("Можно ли собрать шкаф-купе?", "Да, в разделе «Двери» выберите «Купе». Конструктор сам посчитает, сколько нужно дверей."), ("Как сохранить шкаф?", "Нажмите «Поделиться проектом»: получите ссылку, по которой откроется ваш шкаф. Кнопка «Сохранить картинку» делает изображение с размерами."), ("Конструктор платный?", "Нет, и регистрация не нужна.")]},
]
# Что входит в примерную цену — то, что действительно считает model.js (pay); для страницы и для вопроса в FAQ. Живой вариант — incl() в app.js
INC = {"kitchen": ("шкафы с фасадами, столешница и фартук, фурнитура, доставка и установка", "техника, мойка и смеситель, подсветка"),
 "wardrobe": ("корпус, двери, полки, штанги и ящики, фурнитура, доставка и установка", "подсветка"),
 "closet": ("корпус, полки, штанги и ящики, фурнитура, доставка и установка", "подсветка"),
 "wc": ("корпус с полками, дверцы, фурнитура, доставка и установка", "инсталляция, сантехника и плитка"),
 "tv": ("тумба, пенал, полка, рейки за телевизором, доставка и установка", "телевизор, подсветка и электрика")}
# Вопросник: первый вопрос — что выбрать (название, картинка, настройки). Один вариант — вопрос не задаём
QV = {"kl": ("Прямая кухня", "k-shalfey", "t=kitchen"), "kc": ("Угловая кухня", "k-uglovaya", "t=kitchen&form=corner&l=3000"), "ws": ("Распашной шкаф", "s-nisha", "t=wardrobe"), "wk": ("Шкаф-купе", "kp-grafit", "t=wardrobe&door=kupe&hnd=steel"),
 "ph": ("Узкая прихожая", "p-uzkaya", "t=wardrobe&l=1600&d=400&hc=2500"), "po": ("Открытая прихожая", "p-otkr", "t=wardrobe&door=none&place=free&l=1800&d=450&hc=2300"), "gc": ("Угловая гардеробная", "g-ugol", "t=closet"), "gl": ("Гардеробная вдоль стены", "g-stena", "t=closet&form=line&l=2800"),
 "t1": ("ТВ-зона с одним пеналом", "t-dub", "t=tv"), "t2": ("ТВ-зона с двумя пеналами", "t-oreh", "t=tv&pen=two&l=4200"), "wc": ("Шкаф над инсталляцией", "w-belyy", "t=wc")}
QP = {"": "kl kc ws wk ph gc t1 wc", "kuhni": "kl kc", "konstruktor-kuhni": "kl kc", "uglovye-kuhni": "kc", "shkafy": "ws wk ph wc", "konstruktor-shkafa": "ws wk ph wc", "shkafy-kupe": "wk", "vstroennye-shkafy": "ws wk", "prihozhie": "ph wk po", "garderobnye": "gc gl", "tv-zony": "t1 t2", "shkafy-v-tualet": "wc"}
QN = {2: "два вопроса", 3: "3 вопроса", 4: "4 вопроса"}

RULES = {
 "kitchen": [("Варка не стоит вплотную к пеналу.", "Между ними всегда столешница: стенка пенала не греется и не забрызгивается."), ("Мойка и плита разделены рабочим местом.", "Не меньше 30 см, а если стена позволяет, то 60 и больше."), ("Верхние шкафы на 60 см выше столешницы,", "низ у всех на одной линии."), ("В углу двери не бьются друг о друга.", "Конструктор оставляет для этого глухую часть."), ("Сушка для посуды стоит над мойкой,", "вода стекает в поддон, а мокрые тарелки не носят через кухню."), ("Высота столешницы зависит от роста", "того, кто готовит чаще.")],
 "wardrobe": [("Штанга не выше 190 см,", "до неё дотянется взрослый без стремянки."), ("Секции не шире 90 см,", "чтобы полки не прогибались под вещами."), ("Всё, что выше, отдано антресоли", "для сезонных вещей и чемоданов."), ("Ящики внутри шкафа отодвинуты от дверей,", "чтобы не задевать петли.")],
 "tv": [("Телевизор по центру реек,", "экран примерно на уровне глаз с дивана."), ("Рейки считаются целыми панелями,", "в цену входит запас на подрезку."), ("Тумба висит над полом,", "под ней легко мыть и помещается подсветка.")]}
RULES["wc"] = [("Шкаф начинается над инсталляцией,", "кнопка смыва остаётся свободной."), ("Дверцы идут вровень с коробом инсталляции,", "шкаф не выпирает и не мешает."), ("Широкий шкаф делится на секции,", "полки не прогибаются."), ("Дверцы не шире 45 см,", "они открываются и в тесном туалете.")]
RULES["closet"] = [RULES["wardrobe"][0], RULES["wardrobe"][1], ("В углу секции не перекрывают друг друга,", "к вещам можно подойти с обеих сторон."), ("Подсветка идёт по верху каждой секции,", "видно всё до задней стенки.")]
F_COM = [("Почему цена примерная?", "Точную цену считают после замера: на неё влияют неровные стены, трубы, выбранные материалы и фурнитура. В конструкторе показано, сколько похожая мебель стоит в Санкт-Петербурге (%s), итог может быть и выше, и ниже." % rate["date"]),
 ("В каком городе можно заказать?", "В Санкт-Петербурге: замер, изготовление, доставка и установка."),
 ("Можно прислать свой эскиз или фото?", "Да. Напишите в чат на сайте или оставьте заявку: договоримся, куда удобнее прислать фото, план или эскиз, и посчитаем по нему."),
 ("Можно свой цвет?", "Да. В конструкторе есть «свой цвет», туда же можно вписать код RAL или NCS. Точнее всего в нужный цвет попадает эмаль, в плёнке и ЛДСП подбирают ближайший декор."),]
FAQ = {"kitchen": [("Сколько стоит кухня на заказ?", "Прямая кухня 3 метра с верхними шкафами до потолка: %s в ЛДСП, %s в плёнке, %s в эмали. Это для ориентира, с установкой, без техники и встроенного холодильника. Точная цена будет после замера." % tuple(rng(MD[TABS["kitchen"] % m]) for m in ("ldsp", "film", "enamel")))],
 "wardrobe": [("Сколько стоит шкаф на заказ?", "Встроенный шкаф шириной 2 метра до потолка: %s в ЛДСП, %s в плёнке, %s в эмали, с ящиками, штангами и установкой. Точная цена будет после замера." % tuple(rng(MD[TABS["wardrobe"] % m]) for m in ("ldsp", "film", "enamel"))), ("Что лучше, распашные двери или купе?", "Распашные открывают шкаф целиком, но им нужно место перед шкафом. Купе берут в узкие прихожие: двери ездят, зато забирают около 9 см глубины.")],
 "closet": [("Сколько стоит гардеробная на заказ?", "@closet"), ("Какая глубина нужна?", "Для плечиков поперёк штанги нужно около 55–60 см. При 50 см вещи встанут немного под углом, при 40–45 ставят выдвижную штангу. Для полок и обуви такой глубины хватает."), ("Сколько места оставить для прохода?", "Перед полками удобно, когда есть хотя бы 90 см: можно выдвинуть ящик и присесть к обуви. Если комната уже, полки ставят по одной стене."), ("Нужны ли двери внутри?", "Обычно нет: дверь закрывает только вход. Открытые полки дешевле, и всё видно сразу. Для вещей, которые боятся пыли, оставляют пару ящиков или коробки наверху."), ("Что дороже — гардеробная или шкаф?", "Цену задаёт не название, а то, что внутри. Двери, фасады и ящики стоят дороже открытых полок и штанг, поэтому гардеробная с открытым хранением может обойтись не дороже шкафа на ту же стену, а с ящиками, угловыми секциями и подсветкой — дороже. Оба варианта можно собрать в конструкторе и сравнить примерную цену."), ("Как сделать гардеробную дешевле?", "Оставить хранение открытым, без дверей внутри: фасадов почти нет, поэтому и материал влияет на цену меньше, чем у шкафа. Больше штанг и полок, меньше выдвижных ящиков — ящик с направляющими дороже полки. Скосы, ниши и радиусные полки добавляют работы, без них дешевле.")],   # 31.12.2026: два вопроса из «Похожих вопросов» Google по «гардеробная на заказ спб»
 "wc": [], "tv": [("Сколько стоит ТВ-зона на заказ?", "@tv"), ("На какой высоте вешать телевизор?", "Так, чтобы середина экрана была примерно на уровне глаз, когда вы сидите на диване: обычно 100–120 см от пола. В конструкторе он уже висит примерно так."), ("Рейки можно заказать без мебели?", "Да, панели продаём и отдельно, любым количеством. Все декоры и готовые раскладки есть на странице «ТВ-зона с рейками»."), ("Куда спрятать провода?", "За рейки или в тумбу. Розетки лучше вывести за телевизор до монтажа, место подскажем в проекте.")]}

oplata = open(os.path.join(SITE, "oplata", "index.html"), encoding="utf-8").read()
HEAD_H = re.search(r'<header class="top">.*?</header>', oplata, re.S).group(0); FOOT = re.search(r"<footer>.*?</footer>", oplata, re.S).group(0)
RESET = re.search(r"<style>(:root\{color-scheme.*?)</style>", oplata, re.S).group(1)
MAXS = (re.search(r'<script>/\*max-app\*/.*?</script>', oplata, re.S) or [""])[0]
AV = re.search(r'assets/p\.css\?v=(\d+)', oplata).group(1)
ic = lambda d: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % d
I = {"open": ic('<path d="M4 4h16v16H4zM12 4v16M9.5 11v2M14.5 11v2"/>'), "eve": ic('<path d="M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5z"/>'), "dim": ic('<path d="M3 8v8M21 8v8M3 12h18M6 9.5 3 12l3 2.5M18 9.5l3 2.5-3 2.5"/>'), "ar": ic('<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.500"/>')}

def page(p):
    root = "../" if not p["slug"] else "../../"; url = BASE + "/mebel/" + (p["slug"] + "/" if p["slug"] else ""); mr = root + "mebel/"
    fix = lambda h: h.replace('href="../', 'href="' + root)
    hd = fix(HEAD_H); hd = re.sub(r'<nav class="links">.*?</nav>', '<nav class="links">%s</nav>' % "".join('<a href="%s%s/">%s</a>' % (mr, q["slug"], q["menu"]) for q in PAGES if q.get("top")), hd, flags=re.S)
    hd = re.sub(r'<a class="cartlink".*?</a>', "", hd, flags=re.S).replace('href="#order">Заказать', 'href="#zayavka">Заявка')
    sw = '<div class="mb-sw"><nav class="wrap" aria-label="Разделы магазина"><a href="%s">Панели и плинтусы</a><a href="%s" aria-current="true">Мебель на заказ</a></nav></div>' % (root, mr)
    nav = '<nav class="mb-nav" aria-label="Виды мебели">%s</nav>' % "".join('<a href="%s%s"%s>%s</a>' % (mr, q["slug"] + "/" if q["slug"] else "", ' aria-current="page"' if q is p else "", q["menu"]) for q in PAGES)
    t = p["type"]; exs = [next(e for e in EX if e[0] == c) for c in p["ex"]]; start = p.get("start") or exs[0][1]; first = next(e for e in EX if e[1] == start)
    types = "".join('<button type="button" data-type="%s" aria-pressed="%s">%s</button>' % (k, str(k == t).lower(), n) for k, n in (("kitchen", "Кухня"), ("wardrobe", "Шкаф"), ("closet", "Гардеробная"), ("tv", "ТВ-зона"), ("wc", "Над инсталляцией")))
    app = ('<section id="konstruktor" aria-label="Конструктор мебели"><div class="mb-app" id="mbApp"><div class="mb-left"><div class="mb-types" role="group" aria-label="Что собираем">%s</div>'
      '<div class="mb-stick"><div class="mb-stage" id="mbStage"><img src="%simg/mebel/%s" width="1200" height="900" alt="%s — 3D-визуализация" fetchpriority="high"><canvas id="mbCv" aria-label="3D-модель мебели. Поворачивайте пальцем или мышью"></canvas><svg id="mbOver" aria-hidden="true"></svg>'
      '<div id="mbHint">Поворачивайте, нажмите на шкаф, чтобы открыть</div></div>'
      '<div class="mb-tools"><button type="button" id="mbOpen" aria-pressed="false">%s<span>Открыть</span></button><button type="button" id="mbEve" aria-pressed="false">%s<span>Вечер</span></button><button type="button" id="mbDims" aria-pressed="true">%s<span>Размеры</span></button><button type="button" id="mbAr" hidden>%s<span>В комнате</span></button></div>'
      '<div class="mb-card" id="mbCard" aria-live="polite" hidden></div></div>'
      '<div class="mb-buy"><p id="mbNote" hidden></p><div class="mb-price"><div class="v">Примерно <span id="mbLo">—</span>–<span id="mbHi">—</span> тыс. ₽<small>Точную цену назовём после замера</small></div></div>'
      '<div class="mb-inc"><p><b>Входит:</b> <span id="mbIn">%s</span>.</p><p><b>Не входит:</b> <span id="mbOut">%s</span>.</p></div>'
      '<div class="mb-act"><a class="btn" href="#zayavka">Оставить заявку</a><button type="button" class="btn ghost" id="mbShare">Поделиться проектом</button><button type="button" class="btn ghost" id="mbPic">Сохранить картинку</button></div>'
      '<details class="mb-det"><summary>Что влияет на цену</summary><p>Больше всего материал фасадов, количество ящиков, фурнитура и столешница. После замера добавляются особенности комнаты: неровные стены, трубы, короба. Показанная сумма взята по ценам Санкт-Петербурга, %s, и не является публичной офертой.</p></details></div></div>'
      '<div id="mbPanel" aria-label="Настройки"></div></div></section>'
      '<div class="mb-bar"><div><b>≈ <span id="bLo">—</span>–<span id="bHi">—</span> тыс. ₽</b><small>точная цена после замера</small></div><a class="btn" href="#zayavka">Заявка</a></div><div id="mbToast" role="status" hidden></div>') % (types, root, pic(first[0]), esc(first[2]), I["open"], I["eve"], I["dim"], I["ar"], INC[t][0], INC[t][1], rate["date"])
    def size(d): return ("%s × %s см" % (d["w"] // 10, d["b"] // 10)) if d["b"] else "%s см" % (d["w"] // 10)
    exh = ('<section class="mb-sec"><h2>Готовые проекты</h2><p>Нажмите на любой: он откроется в конструкторе, и его можно переделать под себя. Это 3D-визуализации.</p><div class="mb-ex">%s</div></section>' %
      "".join('<a href="%s#m&amp;%s" data-m="%s"><img src="%simg/mebel/%s" width="1200" height="900" loading="lazy" alt="%s — 3D-визуализация"><b>%s</b><span>%s, %s</span></a>' % (url, esc(q), esc(q), root, pic(c), esc(n), esc(n), size(MD[q]), rng(MD[q])) for c, q, n in exs))
    ROWN = rows = [("kitchen", "Прямая кухня, 3 м"), ("corner", "Угловая кухня, 2,8 × 2,2 м"), ("wardrobe", "Встроенный шкаф, 2 м"), ("tv", "ТВ-зона с рейками, 3,6 м"), ("kupe", "Шкаф-купе в нишу, 2 м"), ("hall", "Прихожая глубиной 40 см, 1,6 м"), ("vstr", "Встроенный шкаф 2,4 м, потолок 2,7 м"), ("wc", "Шкаф над инсталляцией, 0,9 м")]
    want = ["kitchen", "corner", "wardrobe", "kupe", "hall", "tv", "wc"] if p.get("hub") else p.get("rows") or [t] + (["corner"] if t == "kitchen" else []) + (["kupe"] if t == "wardrobe" else [])
    rows = [r for w in want for r in rows if r[0] == w]
    tab = '' if not rows else ('<section class="mb-sec"><h2>Примерные цены в разных материалах</h2><p>ЛДСП самая доступная и прочная. МДФ в плёнке мягче на вид и бывает с фрезеровкой. Эмаль дороже, зато красится в любой цвет RAL и NCS. Цены в тысячах рублей с установкой, для ориентира: точную назовём после замера.</p><table class="mb-tab"><thead><tr><th>Что</th><th>ЛДСП</th><th>МДФ в плёнке</th><th>МДФ в эмали</th></tr></thead><tbody>%s</tbody></table></section>' %
      "".join("<tr><th>%s</th>%s</tr>" % (n, "".join("<td>%s</td>" % ("%d–%d" % (round(MD[TABS[k] % m]["lo"] / 1000), round(MD[TABS[k] % m]["hi"] / 1000))) for m in ("ldsp", "film", "enamel"))) for k, n in rows))
    how = ('<section class="mb-sec"><h2>Как заказать</h2><ol class="mb-how"><li><b>Соберите проект</b>Размеры можно взять рулеткой, на глаз тоже подойдёт: потом уточним.</li><li><b>Отправьте заявку</b>Проект приложится сам. Ответим в рабочее время, обсудим детали и бюджет.</li>'
      '<li><b>Замер и договор</b>Замерщик проверит стены, розетки и трубы. После этого вы узнаете точную цену и срок, их фиксируют в договоре.</li><li><b>Изготовление и установка</b>Мебель делают по вашим размерам, привозят и собирают на месте.</li></ol></section>')
    rl = '<section class="mb-sec"><h2>Что конструктор проверяет за вас</h2><ul class="mb-rules">%s</ul></section>' % "".join("<li><b>%s</b> %s</li>" % r for r in RULES[t])
    faq = (FAQ["kitchen"][:1] + FAQ["wardrobe"][:1] if p.get("hub") else p["faq"] if p.get("faq") else FAQ[t]) + [("Что входит в примерную цену?", ("Для кухни входят " if p.get("hub") else "Входят ") + INC[t][0] + ". Не входит: " + INC[t][1] + "." + (" Техника на картинке стандартных размеров, чтобы проверить планировку: её покупают отдельно, модели сверяем до изготовления." if t == "kitchen" else ""))] + F_COM
    def ans(a): return a if a[:1] != "@" else "Угловая гардеробная 2,4 × 1,9 м из ЛДСП с полками, штангами и ящиками: %s. Это для ориентира, с установкой. Точная цена будет после замера." % rng(MD[TABS["closet"] % "ldsp"]) if a == "@closet" else "%s: %s в ЛДСП, %s в плёнке, %s в эмали. Это для ориентира, с установкой. Точная цена будет после замера." % ((next(n for k, n in ROWN if k == a[1:]),) + tuple(rng(MD[TABS[a[1:]] % m]) for m in ("ldsp", "film", "enamel")))
    faq = [(q, ans(a)) for q, a in faq]
    fq = '<section class="faq"><h2>Вопросы и ответы</h2>%s</section>' % "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in faq)
    form = ('<section class="mb-form" id="zayavka"><div><h2>Заявка</h2><p>Ваш проект: <b id="mbSum" style="color:var(--ink)">—</b>.</p><p>Нужен только телефон, ответим в рабочее время.</p></div>'
      '<div><form id="mForm" novalidate><label class="f">Телефон<input type="tel" id="mContact" autocomplete="tel" placeholder="+7"></label>'
      '<div class="mb-how2"><span id="mViaL">Как ответить</span><div class="mb-seg" id="mVia" role="group" aria-labelledby="mViaL"><button type="button" data-via="call" aria-pressed="true">Позвонить</button><button type="button" data-via="max" aria-pressed="false">Написать в MAX</button><button type="button" data-via="tg" aria-pressed="false">Написать в Telegram</button></div></div>'
      '<details class="mb-more2"><summary>Добавить имя и пожелания</summary><div><label class="f">Имя<input type="text" id="mName" autocomplete="name"></label>'
      '<label class="f">Что важно учесть<textarea id="mMsg" rows="3" placeholder="Трубы, окно, когда нужна мебель, бюджет"></textarea></label><label class="chk"><input type="checkbox" id="mWith" checked> <span>Приложить мой проект из конструктора</span></label></div></details>'
      '<label class="chk"><input type="checkbox" id="mAgree"> <span>Я даю <a href="%sconsent.html">согласие на обработку персональных данных</a> и ознакомлен с <a href="%sprivacy.html">Политикой обработки персональных данных</a></span></label>'
      '<label class="chk"><input type="checkbox" id="mMaster"> <span>Мастер может позвонить мне и договориться о замере: <a href="%ssoglasie-master.html">согласие на передачу контактов мастеру</a></span></label>'
      '<input type="text" id="mHp" class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="err" id="mErr" role="alert" hidden></div><button class="btn" id="mSend" type="submit">Отправить заявку</button></form><div id="mDone" role="status" hidden></div></div></section>') % (root, root, root)
    crumbs = [("Главная", BASE + "/"), ("Мебель на заказ", BASE + "/mebel/")] + ([(p["menu"], url)] if p["slug"] else [])
    J = lambda o: '<script type="application/ld+json">%s</script>' % json.dumps(o, ensure_ascii=False)
    ld = J({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    ld += J({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld += J({"@context": "https://schema.org", "@type": "Service", "name": p["h1"].split(":")[0], "serviceType": "Мебель на заказ", "areaServed": {"@type": "City", "name": "Санкт-Петербург"}, "provider": {"@type": "Organization", "name": "Наш декор", "url": BASE + "/"}, "url": url, "description": p["desc"]})
    robots = "" if OPEN else '<meta name="robots" content="noindex,follow">'
    head = ('<!doctype html><html lang="ru"><head><meta charset="utf-8">' + MAXS.replace("%", "%%") + '<title>%s</title><meta name="description" content="%s">%s<link rel="canonical" href="%s"><link rel="icon" href="%sfavicon.ico" sizes="48x48"><link rel="icon" href="%sicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="%sapple-touch-icon.png">'
      '<meta property="og:type" content="website"><meta property="og:site_name" content="Наш декор"><meta property="og:locale" content="ru_RU"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/img/mebel/og-%s.jpg"><meta name="twitter:card" content="summary_large_image">'
      '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">%s<style>%s</style><link rel="stylesheet" href="%sassets/p.css?v=%s"><link rel="stylesheet" href="%sassets/brand.css?v=%s"><link rel="stylesheet" href="%sassets/mebel/mebel.css?v=%s">'
      '<meta name="theme-color" content="#F8F8F6" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#26292E" media="(prefers-color-scheme: dark)"><link rel="preload" href="%sassets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin><link rel="preload" href="%sassets/fonts/inter-600.woff" as="font" type="font/woff" crossorigin></head><body>') % (
      esc(p["title"]), esc(p["desc"]), robots, url, root, root, root, esc(p["title"]), esc(p["desc"]), url, BASE, t, ld, RESET, root, AV, root, AV, root, VER, root, root)
    data = {"root": root, "quiz": [[QV[k][0], pic(QV[k][1]), QV[k][2]] for k in QP[p["slug"]].split()], "type": t, "hub": p.get("hub", 0), "rate": RATE, "slat": slat, "v": VER, "start": "" if start == "t=" + t else start}
    js = ('<script>window.P=%s;window.MB=%s;(function(){var h=document.querySelector("header.top"),f=function(){document.documentElement.style.setProperty("--hh",(getComputedStyle(h).position==="sticky"||getComputedStyle(h).position==="fixed"?h.offsetHeight:0)+"px")};f();addEventListener("resize",f)})()</script>'
      '<script src="%sassets/p.js?v=%s" defer></script>%s<script src="%sassets/chat.js?v=%s" defer></script></body></html>') % (
      json.dumps({"root": root, "list": True, "shop": {}}), json.dumps(data, ensure_ascii=False), root, AV, "".join('<script src="%sassets/mebel/%s.js?v=%s" defer></script>' % (root, f, VER) for f in ("engine", "model", "app")), root, AV)
    more = '<section class="mb-sec"><h2>Другая мебель на заказ</h2><ul class="mb-more">%s</ul></section>' % "".join('<li><a href="%s%s">%s</a></li>' % (mr, q["slug"] + "/" if q["slug"] else "", q["menu"] if q["slug"] else "Вся мебель на заказ") for q in PAGES if q is not p)
    body = hd + sw + '<main><div class="wrap">' + nav + '<div class="mb-top"><h1>%s</h1><p>%s</p><div class="mb-way"><button type="button" class="btn ghost" id="qOpen">Подобрать за %s</button><span>Или соберите сами с телефона, проект сохранится</span></div></div>' % (esc(p["h1"]), esc(p["lead"]), QN[(len(QP[p["slug"]].split()) > 1) + (2 if p["type"] == "closet" else 3)]) + app + exh + tab + rl + how + fq + more + form + '</div><dialog id="qz" aria-label="Подбор мебели"></dialog></main>' + fix(FOOT) + js
    return head + body

out = os.path.join(SITE, "mebel"); shutil.rmtree(out, ignore_errors=True); ad = os.path.join(SITE, "assets", "mebel"); os.makedirs(ad, exist_ok=True)
for f in ("engine.js", "model.js", "app.js", "usdz.js", "mebel.css"): shutil.copy(os.path.join(HERE, f), ad)
for p in PAGES:
    d = os.path.join(out, p["slug"]); os.makedirs(d, exist_ok=True); open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(p))
print("мебель: %d страниц, %s" % (len(PAGES), "открыт" if OPEN else "по прямой ссылке (noindex)"))
