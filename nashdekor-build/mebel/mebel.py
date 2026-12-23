#!/usr/bin/env python3
"""Раздел «Мебель на заказ» — /mebel/ и страницы видов мебели. Запуск из корня репозитория: python3 nashdekor-build/mebel/mebel.py
Шапку и подвал берёт с готовой /oplata/ (их собирает build.py), цены — mebel-ceny.json, цены реек — каталог (index.html).
OPEN = False — раздел виден только по прямой ссылке: noindex, нет в меню и в sitemap. True — открыть всем (см. build.py, MEBEL)."""
import json, os, re, html, shutil, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.dirname(HERE); SITE = os.path.join(os.path.dirname(BUILD), "0f7s1eez"); BASE = "https://nashdekor.ru"
OPEN = False
VER = datetime.datetime.now().strftime("%Y%m%d%H%M")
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
TABS = {"kitchen": "t=kitchen&l=3000&fr=0&mat=%s", "corner": "t=kitchen&form=corner&l=2800&b=2200&fr=0&mat=%s", "wardrobe": "t=wardrobe&l=2000&mat=%s", "tv": "t=tv&l=3600&mat=%s"}
MD = model()
rng = lambda d: ("примерно %d–%d тыс. ₽" % (d["lo"] // 1000, d["hi"] // 1000)).replace(" ", "\u00a0")

PAGES = [
 {"slug": "", "menu": "Все виды", "type": "kitchen", "hub": 1, "ex": [e[0] for e in EX if e[0] not in ("g-stena",)],
  "h1": "Мебель на заказ: соберите свою в 3D", "lead": "Кухни, шкафы, гардеробные и ТВ-зоны по вашим размерам в Санкт-Петербурге. Стоимость показываем примерную, точную назовёт производство после замера.",
  "title": "Мебель на заказ в СПб — 3D-конструктор онлайн | Наш декор", "desc": "Кухни, шкафы, гардеробные и ТВ-зоны на заказ в Санкт-Петербурге. Соберите мебель в 3D по своим размерам, откройте двери, выберите цвет и оцените примерную стоимость. Точная цена после замера."},
 {"slug": "kuhni", "menu": "Кухни", "type": "kitchen", "ex": ["k-shalfey", "k-uglovaya", "k-studiya", "k-grafit"],
  "h1": "Кухни на заказ: соберите свою планировку в 3D", "lead": "Введите длину стены, выберите прямую или угловую форму. Конструктор сам расставит мойку, варку и холодильник так, чтобы готовить было удобно.",
  "title": "Кухни на заказ в СПб — 3D-проект и примерная цена | Наш декор", "desc": "Кухня на заказ в Санкт-Петербурге по вашим размерам: прямая или угловая, до потолка, без ручек. 3D-конструктор, примерная стоимость, цвета и материалы фасадов, доставка и установка."},
 {"slug": "shkafy", "menu": "Шкафы", "type": "wardrobe", "ex": ["s-nisha", "s-kupe"],
  "h1": "Шкафы на заказ: в нишу, до потолка, по вашим размерам", "lead": "Распашной, купе или без дверей. Откройте двери прямо на картинке и решите, где штанга, где полки, где ящики.",
  "title": "Шкафы на заказ в СПб — встроенные и купе, 3D-проект | Наш декор", "desc": "Шкаф на заказ в Санкт-Петербурге: встроенный в нишу, распашной или купе, до потолка. Задайте размеры и наполнение в 3D и оцените примерную стоимость."},
 {"slug": "garderobnye", "menu": "Гардеробные", "type": "closet", "ex": ["g-ugol", "g-stena"],
  "h1": "Гардеробные на заказ: каждой вещи своё место", "lead": "Угловая или вдоль стены. Нажмите на секцию и поменяйте штангу на полки, полки на ящики, ящики на место для обуви.",
  "title": "Гардеробная на заказ в СПб — 3D-проект по вашим размерам | Наш декор", "desc": "Гардеробная на заказ в Санкт-Петербурге: угловая или вдоль стены. Соберите наполнение по секциям в 3D и оцените примерную стоимость."},
 {"slug": "tv-zony", "menu": "ТВ-зоны", "type": "tv", "ex": ["t-dub", "t-oreh"],
  "h1": "ТВ-зона на заказ: тумба, пеналы и рейки одним проектом", "lead": "Мебель и реечные панели за телевизором подбираются вместе, по цвету и размеру. Включите вечерний свет и посмотрите, как работает подсветка.",
  "title": "ТВ-зона на заказ в СПб — мебель и рейки в одном проекте | Наш декор", "desc": "ТВ-зона на заказ в Санкт-Петербурге: подвесная тумба, пеналы, полка и реечные панели под дерево. Соберите стену под телевизор в 3D и оцените примерную стоимость."},
]
RULES = {
 "kitchen": [("Варка не стоит вплотную к пеналу.", "Между ними всегда столешница: стенка пенала не греется и не забрызгивается."), ("Мойка и плита разделены рабочим местом.", "Не меньше 30 см, а если стена позволяет, то 60 и больше."), ("Верхние шкафы на 60 см выше столешницы,", "низ у всех на одной линии."), ("В углу двери не бьются друг о друга.", "Конструктор оставляет для этого глухую часть."), ("Сушка для посуды стоит над мойкой,", "вода стекает в поддон, а мокрые тарелки не носят через кухню."), ("Высота столешницы зависит от роста", "того, кто готовит чаще.")],
 "wardrobe": [("Штанга не выше 190 см,", "до неё дотянется взрослый без стремянки."), ("Секции не шире 90 см,", "чтобы полки не прогибались под вещами."), ("Всё, что выше, отдано антресоли", "для сезонных вещей и чемоданов."), ("Ящики внутри шкафа отодвинуты от дверей,", "чтобы не задевать петли.")],
 "tv": [("Телевизор по центру реек,", "экран примерно на уровне глаз с дивана."), ("Рейки считаются целыми панелями,", "в цену входит запас на подрезку."), ("Тумба висит над полом,", "под ней легко мыть и помещается подсветка.")]}
RULES["closet"] = [RULES["wardrobe"][0], RULES["wardrobe"][1], ("В углу секции не перекрывают друг друга,", "к вещам можно подойти с обеих сторон."), ("Подсветка идёт по верху каждой секции,", "видно всё до задней стенки.")]
F_COM = [("Почему цена примерная?", "Точную цену считает производство после замера: на неё влияют неровные стены, трубы, выбранные материалы и фурнитура. В конструкторе показано, сколько похожая мебель стоит в Санкт-Петербурге (%s), итог может быть и выше, и ниже." % rate["date"]),
 ("Кто делает мебель?", "Мебель изготавливает производство в Санкт-Петербурге. Мы помогаем собрать проект и ведём заказ до установки."),
 ("Можно прислать свой эскиз или фото?", "Да. Напишите в чат на сайте или оставьте заявку: договоримся, куда удобнее прислать фото, план или эскиз, и посчитаем по нему."),
 ("Можно свой цвет?", "Да. В конструкторе есть «свой цвет», туда же можно вписать код RAL или NCS. Точнее всего в нужный цвет попадает эмаль, в плёнке и ЛДСП подбирают ближайший декор."),]
FAQ = {"kitchen": [("Сколько стоит кухня на заказ?", "Прямая кухня 3 метра с верхними шкафами до потолка: %s в ЛДСП, %s в плёнке, %s в эмали. Это для ориентира, с установкой, без техники и встроенного холодильника. Точная цена будет после замера." % tuple(rng(MD[TABS["kitchen"] % m]) for m in ("ldsp", "film", "enamel"))), ("Входит ли техника?", "Нет. На картинке показана техника стандартных размеров, чтобы проверить планировку. Её покупают отдельно, модели сверяем до изготовления.")],
 "wardrobe": [("Сколько стоит шкаф на заказ?", "Встроенный шкаф шириной 2 метра до потолка: %s в ЛДСП, %s в плёнке, %s в эмали, с ящиками, штангами и установкой. Точная цена будет после замера." % tuple(rng(MD[TABS["wardrobe"] % m]) for m in ("ldsp", "film", "enamel"))), ("Что лучше, распашные двери или купе?", "Распашные открывают шкаф целиком, но им нужно место перед шкафом. Купе берут в узкие прихожие: двери ездят, зато забирают около 9 см глубины.")],
 "closet": [("Какая глубина нужна?", "Для плечиков поперёк штанги нужно около 55–60 см. При 40–50 см вещи встанут под углом, а для полок и обуви такой глубины хватает.")],
 "tv": [("Рейки можно заказать без мебели?", "Да, панели продаём и отдельно, любым количеством. Все декоры и готовые раскладки есть на странице «ТВ-зона с рейками»."), ("Куда спрятать провода?", "За рейки или в тумбу. Розетки лучше вывести за телевизор до монтажа, место подскажем в проекте.")]}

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
    hd = fix(HEAD_H); hd = re.sub(r'<nav class="links">.*?</nav>', '<nav class="links">%s</nav>' % "".join('<a href="%s%s/">%s</a>' % (mr, q["slug"], q["menu"]) for q in PAGES if q["slug"]), hd, flags=re.S)
    hd = re.sub(r'<a class="cartlink".*?</a>', "", hd, flags=re.S).replace('href="#order">Заказать', 'href="#zayavka">Заявка')
    sw = '<div class="mb-sw"><nav class="wrap" aria-label="Разделы магазина"><a href="%s">Панели и плинтусы</a><a href="%s" aria-current="true">Мебель на заказ</a></nav></div>' % (root, mr)
    nav = '<nav class="mb-nav" aria-label="Виды мебели">%s</nav>' % "".join('<a href="%s%s"%s>%s</a>' % (mr, q["slug"] + "/" if q["slug"] else "", ' aria-current="page"' if q is p else "", q["menu"]) for q in PAGES)
    t = p["type"]; exs = [e for e in EX if e[0] in p["ex"]]; first = next(e for e in EX if e[1] == "t=" + t)
    types = "".join('<button type="button" data-type="%s" aria-pressed="%s">%s</button>' % (k, str(k == t).lower(), n) for k, n in (("kitchen", "Кухня"), ("wardrobe", "Шкаф"), ("closet", "Гардеробная"), ("tv", "ТВ-зона")))
    app = ('<section id="konstruktor" aria-label="Конструктор мебели"><div class="mb-app" id="mbApp"><div class="mb-left"><div class="mb-types" role="group" aria-label="Что собираем">%s</div>'
      '<div class="mb-stick"><div class="mb-stage" id="mbStage"><img src="%simg/mebel/%s.webp" width="1200" height="900" alt="%s — 3D-визуализация" fetchpriority="high"><canvas id="mbCv" aria-label="3D-модель мебели. Поворачивайте пальцем или мышью"></canvas><svg id="mbOver" aria-hidden="true"></svg>'
      '<div id="mbHint">Поворачивайте, нажмите на шкаф, чтобы открыть</div></div>'
      '<div class="mb-tools"><button type="button" id="mbOpen" aria-pressed="false">%s<span>Открыть</span></button><button type="button" id="mbEve" aria-pressed="false">%s<span>Вечер</span></button><button type="button" id="mbDims" aria-pressed="true">%s<span>Размеры</span></button><button type="button" id="mbAr" hidden>%s<span>В комнате</span></button></div>'
      '<div class="mb-card" id="mbCard" aria-live="polite" hidden></div></div>'
      '<div class="mb-buy"><p id="mbNote" hidden></p><div class="mb-price"><div class="v">Примерно <span id="mbLo">—</span>–<span id="mbHi">—</span> тыс. ₽<small>С установкой<span id="mbTech">, без техники</span>. Точную цену назовёт производство после замера</small></div></div>'
      '<div class="mb-act"><a class="btn" href="#zayavka">Оставить заявку</a><button type="button" class="btn ghost" id="mbShare">Поделиться проектом</button><button type="button" class="btn ghost" id="mbPic">Сохранить картинку</button></div>'
      '<details class="mb-det"><summary>Что влияет на цену</summary><p>Больше всего материал фасадов, количество ящиков, фурнитура и столешница. После замера добавляются особенности комнаты: неровные стены, трубы, короба. Показанная сумма взята по ценам Санкт-Петербурга, %s, и не является публичной офертой.</p></details></div></div>'
      '<div id="mbPanel" aria-label="Настройки"></div></div></section>'
      '<div class="mb-bar"><div><b>≈ <span id="bLo">—</span>–<span id="bHi">—</span> тыс. ₽</b><small>точная цена после замера</small></div><a class="btn" href="#zayavka">Заявка</a></div><div id="mbToast" role="status" hidden></div>') % (types, root, first[0], esc(first[2]), I["open"], I["eve"], I["dim"], I["ar"], rate["date"])
    def size(d): return ("%s × %s см" % (d["w"] // 10, d["b"] // 10)) if d["b"] else "%s см" % (d["w"] // 10)
    exh = ('<section class="mb-sec"><h2>Готовые проекты</h2><p>Нажмите на любой: он откроется в конструкторе, и его можно переделать под себя. Это 3D-визуализации.</p><div class="mb-ex">%s</div></section>' %
      "".join('<a href="%s#m&amp;%s" data-m="%s"><img src="%simg/mebel/%s.webp" width="1200" height="900" loading="lazy" alt="%s — 3D-визуализация"><b>%s</b><span>%s, %s</span></a>' % (url, esc(q), esc(q), root, c, esc(n), esc(n), size(MD[q]), rng(MD[q])) for c, q, n in exs))
    rows = [("kitchen", "Прямая кухня, 3 м"), ("corner", "Угловая кухня, 2,8 × 2,2 м"), ("wardrobe", "Встроенный шкаф, 2 м"), ("tv", "ТВ-зона с рейками, 3,6 м")]
    if not p.get("hub"): rows = [r for r in rows if r[0] == t or (t == "kitchen" and r[0] == "corner")]
    tab = '' if not rows else ('<section class="mb-sec"><h2>Примерные цены в разных материалах</h2><p>ЛДСП самая доступная и прочная. МДФ в плёнке мягче на вид и бывает с фрезеровкой. Эмаль дороже, зато красится в любой цвет RAL и NCS. Цены в тысячах рублей с установкой, для ориентира: точную назовёт производство после замера.</p><table class="mb-tab"><thead><tr><th>Что</th><th>ЛДСП</th><th>МДФ в плёнке</th><th>МДФ в эмали</th></tr></thead><tbody>%s</tbody></table></section>' %
      "".join("<tr><th>%s</th>%s</tr>" % (n, "".join("<td>%s</td>" % ("%d–%d" % (round(MD[TABS[k] % m]["lo"] / 1000), round(MD[TABS[k] % m]["hi"] / 1000))) for m in ("ldsp", "film", "enamel"))) for k, n in rows))
    how = ('<section class="mb-sec"><h2>Как заказать</h2><ol class="mb-how"><li><b>Соберите проект</b>Размеры можно взять рулеткой, на глаз тоже подойдёт: потом уточним.</li><li><b>Отправьте заявку</b>Проект приложится сам. Ответим в рабочее время, обсудим детали и бюджет.</li>'
      '<li><b>Замер и договор</b>Проверим стены, розетки и трубы. После этого производство назовёт точную цену и срок, их запишут в договор.</li><li><b>Изготовление и установка</b>Мебель делают в Санкт-Петербурге, привозят и собирают на месте.</li></ol></section>')
    rl = '<section class="mb-sec"><h2>Что конструктор проверяет за вас</h2><ul class="mb-rules">%s</ul></section>' % "".join("<li><b>%s</b> %s</li>" % r for r in RULES[t])
    faq = (FAQ["kitchen"][:1] + FAQ["wardrobe"][:1] if p.get("hub") else FAQ[t]) + F_COM
    fq = '<section class="faq"><h2>Вопросы и ответы</h2>%s</section>' % "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in faq)
    form = ('<section class="mb-form" id="zayavka"><div><h2>Заявка</h2><p>Ваш проект: <b id="mbSum" style="color:var(--ink)">—</b>.</p><p>Оставьте контакт, ответим в рабочее время. Сначала свяжемся сами: производству ваш номер передаём, только когда вы согласитесь на замер.</p></div>'
      '<div><form id="mForm" novalidate><label class="f">Имя<input type="text" id="mName" autocomplete="name"></label><label class="f">Телефон, мессенджер или почта<input type="text" id="mContact" autocomplete="tel" placeholder="+7"></label>'
      '<label class="f">Что важно учесть<textarea id="mMsg" rows="3" placeholder="Трубы, окно, когда нужна мебель, бюджет"></textarea></label><label class="chk"><input type="checkbox" id="mWith" checked> <span>Приложить мой проект из конструктора</span></label>'
      '<label class="chk"><input type="checkbox" id="mAgree"> <span>Я даю <a href="%sconsent.html">согласие на обработку персональных данных</a> и ознакомлен с <a href="%sprivacy.html">Политикой обработки персональных данных</a></span></label>'
      '<input type="text" id="mHp" class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="err" id="mErr" role="alert" hidden></div><button class="btn" id="mSend" type="submit">Отправить заявку</button></form><div id="mDone" role="status" hidden></div></div></section>') % (root, root)
    crumbs = [("Главная", BASE + "/"), ("Мебель на заказ", BASE + "/mebel/")] + ([(p["menu"], url)] if p["slug"] else [])
    J = lambda o: '<script type="application/ld+json">%s</script>' % json.dumps(o, ensure_ascii=False)
    ld = J({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
    ld += J({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld += J({"@context": "https://schema.org", "@type": "Service", "name": p["h1"].split(":")[0], "serviceType": "Мебель на заказ", "areaServed": ["Санкт-Петербург", "Ленинградская область"], "provider": {"@type": "Organization", "name": "Наш декор", "url": BASE + "/"}, "url": url, "description": p["desc"]})
    robots = "" if OPEN else '<meta name="robots" content="noindex,follow">'
    head = ('<!doctype html><html lang="ru"><head><meta charset="utf-8">' + MAXS.replace("%", "%%") + '<title>%s</title><meta name="description" content="%s">%s<link rel="canonical" href="%s"><link rel="icon" href="%sfavicon.ico" sizes="48x48"><link rel="icon" href="%sicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="%sapple-touch-icon.png">'
      '<meta property="og:type" content="website"><meta property="og:site_name" content="Наш декор"><meta property="og:locale" content="ru_RU"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s/img/mebel/og-%s.jpg"><meta name="twitter:card" content="summary_large_image">'
      '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">%s<style>%s</style><link rel="stylesheet" href="%sassets/p.css?v=%s"><link rel="stylesheet" href="%sassets/brand.css?v=%s"><link rel="stylesheet" href="%sassets/mebel/mebel.css?v=%s">'
      '<meta name="theme-color" content="#F8F8F6" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#26292E" media="(prefers-color-scheme: dark)"><link rel="preload" href="%sassets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin><link rel="preload" href="%sassets/fonts/inter-600.woff" as="font" type="font/woff" crossorigin></head><body>') % (
      esc(p["title"]), esc(p["desc"]), robots, url, root, root, root, esc(p["title"]), esc(p["desc"]), url, BASE, t, ld, RESET, root, AV, root, AV, root, VER, root, root)
    data = {"root": root, "type": t, "hub": p.get("hub", 0), "rate": RATE, "slat": slat, "v": VER}
    js = ('<script>window.P=%s;window.MB=%s;(function(){var h=document.querySelector("header.top"),f=function(){document.documentElement.style.setProperty("--hh",(getComputedStyle(h).position==="sticky"||getComputedStyle(h).position==="fixed"?h.offsetHeight:0)+"px")};f();addEventListener("resize",f)})()</script>'
      '<script src="%sassets/p.js?v=%s" defer></script>%s<script src="%sassets/chat.js?v=%s" defer></script></body></html>') % (
      json.dumps({"root": root, "list": True, "shop": {}}), json.dumps(data, ensure_ascii=False), root, AV, "".join('<script src="%sassets/mebel/%s.js?v=%s" defer></script>' % (root, f, VER) for f in ("engine", "model", "app")), root, AV)
    body = hd + sw + '<main><div class="wrap">' + nav + '<div class="mb-top"><h1>%s</h1><p>%s</p></div>' % (esc(p["h1"]), esc(p["lead"])) + app + exh + tab + rl + how + fq + form + "</div></main>" + fix(FOOT) + js
    return head + body

out = os.path.join(SITE, "mebel"); shutil.rmtree(out, ignore_errors=True); ad = os.path.join(SITE, "assets", "mebel"); os.makedirs(ad, exist_ok=True)
for f in ("engine.js", "model.js", "app.js", "usdz.js", "mebel.css"): shutil.copy(os.path.join(HERE, f), ad)
for p in PAGES:
    d = os.path.join(out, p["slug"]); os.makedirs(d, exist_ok=True); open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(p))
print("мебель: %d страниц, %s" % (len(PAGES), "открыт" if OPEN else "по прямой ссылке (noindex)"))
