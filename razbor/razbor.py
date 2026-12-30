# Шпаргалка A4 «Рейки и молдинги без щелей: 8 узлов» — раздаётся на бесплатном разборе для дизайнеров
# (библиотеки материалов «Практика», КУБАТУРА и др.). Все правила — из статей nashdekor.ru (ветка mebel, 0f7s1eez/stati/, 29.12.2026).
# Запуск: python3 razbor/razbor.py  → razbor/razbor-A4.pdf
# Шрифты, логотип и QR — из ../vkladysh (тот же стиль, что у вкладыша и листа «Новосёлам»).
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, '..', 'vkladysh')
sys.path.insert(0, V)
from qr_svg import qr_svg
from playwright.sync_api import sync_playwright

URL = 'https://nashdekor.ru/stati/?utm_source=razbor'

logo = open(os.path.join(V, 'logo.svg')).read()
sym = re.search(r'<symbol id="logo" viewBox="([^"]+)">(.*)</symbol>', logo, re.S)
LOGO = f'<svg class="logo" viewBox="{sym.group(1)}" xmlns="http://www.w3.org/2000/svg">{sym.group(2)}</svg>'
QR = qr_svg(URL, level='M', border=0)[1]
FONT = os.path.abspath(os.path.join(V, 'fonts')) + '/'

NODES = [
 ('Основание', 'Стена ровная, сухая, загрунтованная; перепад до 3&nbsp;мм на метр скроет клей. Обои на участке снять: панель клеится к основанию, а не к бумаге.'),
 ('Первая панель', 'По уровню, а не по углу. Уровень — на каждой третьей панели. Лучше подрезать по кусочку с обеих сторон, чем оставить узкую полоску у одного угла.'),
 ('Расчёт и высота', 'Панели 120&nbsp;мм заходят одна под другую замком — шаг 116&nbsp;мм, плюс 10&nbsp;% на подрезку. Панель 3&nbsp;м закрывает стену одним куском при потолке до 3&nbsp;м; высоту мерят в трёх местах.'),
 ('Углы и торцы', 'Внешний угол — уголок A116 (22×22&nbsp;мм) или A06 (30×30&nbsp;мм). Открытый край панелей под дерево и бетон — молдинг A611 в тон. Внутренний угол — подрезка и акриловая шпаклёвка.'),
 ('Верх и низ', 'Низ — напольный плинтус, верх — потолочный: его клеят поверх панели. Щели — акриловой шпаклёвкой или белым акриловым герметиком, не силиконом: по нему не ложится краска.'),
 ('Натяжной потолок', 'Потолочный плинтус клеят только к стене, к полотну — нет. Ставит его отделочник, а не монтажник потолка: договориться заранее. При покраске — лист бумаги между плинтусом и полотном.'),
 ('Подсветка', 'A503 с нишей под ленту: зазор до потолка 5–10&nbsp;см, ленту не видно снизу. По полу — A11-80, A11-100, A12-100 с пазом. Блок питания и выключатель продумать до монтажа.'),
 ('ТВ и розетки', 'Розетку и антенну — за телевизор до монтажа. Кабель по стене — в молдинг A35/2 с каналом. Дюбели кронштейна длиннее на толщину панели: 12&nbsp;мм, у серии 2 — 17&nbsp;мм.'),
]

CSS = f"""
@font-face{{font-family:I;src:url(file://{FONT}inter-400.woff);font-weight:400}}
@font-face{{font-family:I;src:url(file://{FONT}inter-500.woff);font-weight:500}}
@font-face{{font-family:I;src:url(file://{FONT}inter-600.woff);font-weight:600}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:I,sans-serif;color:#26292E;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{width:210mm;height:297mm;padding:13mm 16mm 11mm;background:#F8F8F6;display:flex;flex-direction:column;position:relative}}
.frame{{position:absolute;inset:6mm;border:.35mm solid #D9DEE3}}
.top{{display:flex;justify-content:space-between;align-items:flex-start}}
.logo{{width:50mm;height:auto;color:#26292E;display:block}}
.tag{{font-size:8.8pt;color:#585E66;text-align:right;line-height:1.4}}
h1{{font-weight:600;font-size:21pt;line-height:1.1;letter-spacing:-.015em;margin:7mm 0 2.2mm}}
.lead{{font-size:10.6pt;line-height:1.45;color:#585E66;max-width:170mm;margin-bottom:4.5mm}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:2.6mm 5mm}}
.n{{background:#fff;border:.3mm solid #D9DEE3;padding:3mm 4.2mm 3.2mm;display:flex;gap:3.2mm}}
.num{{flex:none;width:7mm;height:7mm;border:.35mm solid #7E97AD;color:#4F6A82;font-weight:600;font-size:10.5pt;display:flex;align-items:center;justify-content:center}}
.n h3{{font-weight:600;font-size:10.8pt;margin:.4mm 0 1.2mm}}
.n p{{font-size:9.3pt;line-height:1.38}}
.band{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:3.5mm}}
.line{{padding:3.6mm 4.6mm;border-left:1mm solid #7E97AD;background:#fff;font-size:9.3pt;line-height:1.42}}
.line b{{display:block;font-size:10.4pt;margin-bottom:1mm}}
b{{font-weight:600}}
.foot{{margin-top:auto;display:flex;align-items:center;gap:6mm;padding-top:4mm;border-top:.3mm solid #D9DEE3}}
.qr{{width:30mm;height:30mm;background:#fff;padding:1.8mm;border:.3mm solid #D9DEE3;flex:none}}
.qr svg{{display:block;width:100%;height:100%}}
.ft{{font-size:9.6pt;line-height:1.5}}
.ft small{{display:block;color:#585E66;font-size:8.5pt}}
"""

cells = ''.join(f'<div class="n"><div class="num">{i}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(NODES, 1))
BODY = f"""
<div class="p"><div class="frame"></div>
 <div class="top">{LOGO}<div class="tag">Шпаргалка для дизайнеров и прорабов<br>nashdekor.ru</div></div>
 <h1>Рейки и молдинги без щелей:<br>8 узлов, которые видно после покраски</h1>
 <p class="lead">Реечные панели, плинтусы и молдинги из дюрополимера (ударопрочного полистирола).</p>
 <div class="grid">{cells}</div>
 <div class="band">
  <div class="line"><b>Клей и краска</b>Клей на водной (акриловой) основе или MS-полимерный, с растворителем — нельзя. Шпаклёвка — через сутки. Краска для стен на водной основе, два тонких слоя; алкидные и нитроэмали — нет.</div>
  <div class="line"><b>Рамки из молдингов</b>Отступы одинаковые — 10–15&nbsp;см при потолке 2,5–2,7&nbsp;м, ширина рамок одна. Стена 3,6&nbsp;м: три рамки по 100&nbsp;см и четыре отступа по 15&nbsp;см — 11 молдингов по 2&nbsp;м.</div>
 </div>
 <div class="foot"><div class="qr">{QR}</div><div class="ft"><b>«Наш декор»</b> (ИП Усенко Ю. В.), Санкт-Петербург<br>mikhail@nashdekor.ru · nashdekor.ru<small>QR — статьи с подробными схемами монтажа. 3D-модели профилей и сечения пришлём по запросу. Вопросы — бот @nashdekor_bot в Telegram и MAX.</small></div></div>
</div>"""

html = f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}</body></html>'
hp = os.path.join(HERE, 'razbor.html')
open(hp, 'w', encoding='utf-8').write(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto('file://' + hp); pg.wait_for_timeout(400)
    h = pg.evaluate("document.querySelector('.p').scrollHeight")
    pg.pdf(path=os.path.join(HERE, 'razbor-A4.pdf'), format='A4', print_background=True)
    b.close()
os.remove(hp)
print('ok, высота содержимого', h, 'px (A4 = 1123)')
