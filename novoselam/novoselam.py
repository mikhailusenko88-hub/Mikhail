# Предложение «Новосёлам» для партнёрских программ застройщиков (страницы «Скидки партнёров», клубы клиентов): одна страница A4.
# Запуск: python3 novoselam/novoselam.py [скидка, %]  → novoselam/novoselam-A4.pdf (по умолчанию 5 %)
# Шрифты, логотип и QR — из ../vkladysh (тот же стиль, что у вкладыша в заказ).
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, '..', 'vkladysh')
sys.path.insert(0, V)
from qr_svg import qr_svg
from playwright.sync_api import sync_playwright

PCT = sys.argv[1] if len(sys.argv) > 1 else '5'
CALC = 'https://nashdekor.ru/?utm_source=novosel&utm_medium=partner#calc'

logo = open(os.path.join(V, 'logo.svg')).read()
sym = re.search(r'<symbol id="logo" viewBox="([^"]+)">(.*)</symbol>', logo, re.S)
LOGO = f'<svg class="logo" viewBox="{sym.group(1)}" xmlns="http://www.w3.org/2000/svg">{sym.group(2)}</svg>'
QR = qr_svg(CALC, level='M', border=0)[1]
FONT = os.path.abspath(os.path.join(V, 'fonts')) + '/'

CSS = f"""
@font-face{{font-family:I;src:url(file://{FONT}inter-400.woff);font-weight:400}}
@font-face{{font-family:I;src:url(file://{FONT}inter-500.woff);font-weight:500}}
@font-face{{font-family:I;src:url(file://{FONT}inter-600.woff);font-weight:600}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:I,sans-serif;color:#26292E;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{width:210mm;height:297mm;padding:16mm 17mm 13mm;background:#F8F8F6;display:flex;flex-direction:column;position:relative}}
.frame{{position:absolute;inset:6mm;border:.35mm solid #D9DEE3}}
.top{{display:flex;justify-content:space-between;align-items:flex-start}}
.logo{{width:54mm;height:auto;color:#26292E;display:block}}
.tag{{font-size:9pt;color:#585E66;text-align:right;line-height:1.4}}
h1{{font-weight:600;font-size:25pt;line-height:1.1;letter-spacing:-.015em;margin:11mm 0 3mm}}
.lead{{font-size:11.5pt;line-height:1.45;color:#585E66;max-width:160mm}}
.offer{{margin:8mm 0 7mm;display:flex;align-items:center;gap:7mm;padding:6mm 7mm;background:#fff;border:.35mm solid #D9DEE3}}
.pct{{font-weight:600;font-size:40pt;line-height:1;color:#4F6A82;flex:none}}
.offer p{{font-size:11pt;line-height:1.45}}
h2{{font-weight:600;font-size:12.5pt;margin:0 0 3mm}}
ul{{list-style:none}}
li{{position:relative;padding-left:6mm;font-size:10.6pt;line-height:1.45;margin-bottom:2.3mm}}
li::before{{content:"";position:absolute;left:0;top:2.1mm;width:2.4mm;height:2.4mm;border:.35mm solid #7E97AD}}
b{{font-weight:600}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:9mm;margin-bottom:6mm}}
.line{{padding:4.5mm 6mm;border-left:1mm solid #7E97AD;background:#fff;font-size:10.6pt;line-height:1.45;margin-top:1mm}}
.line small{{display:block;color:#585E66;font-size:8.8pt;margin-bottom:1mm}}
.foot{{margin-top:auto;display:flex;align-items:center;gap:6mm;padding-top:5mm;border-top:.3mm solid #D9DEE3}}
.qr{{width:30mm;height:30mm;background:#fff;padding:1.8mm;border:.3mm solid #D9DEE3;flex:none}}
.qr svg{{display:block;width:100%;height:100%}}
.ft{{font-size:9.8pt;line-height:1.5}}
.ft small{{display:block;color:#585E66;font-size:8.6pt}}
"""

BODY = f"""
<div class="p"><div class="frame"></div>
 <div class="top">{LOGO}<div class="tag">Санкт-Петербург и Ленинградская область<br>nashdekor.ru</div></div>
 <h1>Стены для новой квартиры:<br>скидка вашим новосёлам</h1>
 <p class="lead">Предложение для партнёрской программы застройщика или клуба клиентов. Стеновые реечные панели, плинтусы, молдинги и потолочные плинтусы из дюрополимера (ударопрочного полистирола) — белые под покраску и с готовым декором под дерево и бетон.</p>
 <div class="offer"><div class="pct">{PCT}&nbsp;%</div><p><b>на весь заказ</b> — по карте клиента, акту приёма-передачи или ДДУ либо по коду программы в комментарии к заказу на сайте. Скидку даём сами, без платы за участие.</p></div>
 <div class="cols">
  <div><h2>Что получает новосёл</h2><ul>
   <li><b>Расчёт стены на сайте:</b> размеры — и сразу количество панелей, коробки и сумма; можно добавить плинтус.</li>
   <li><b>3D-визуализация</b> профиля до заказа.</li>
   <li><b>Любой цвет:</b> панели под покраску красятся вместе со стеной.</li>
   <li><b>Панели длиной 3 м</b> — стена от пола до потолка без стыков.</li>
   <li><b>Доставка</b> по Санкт-Петербургу и области — стоимость называем до оплаты.</li>
  </ul></div>
  <div><h2>Где это нужно</h2><ul>
   <li><b>Без отделки и white box:</b> плинтусы и молдинги на всю квартиру, реечная стена в гостиной или спальне.</li>
   <li><b>С отделкой от застройщика:</b> одна акцентная стена поверх готовой — за телевизором, у кровати, в прихожей.</li>
   <li><b>Вторичное жильё:</b> обновить стены без большого ремонта.</li>
  </ul></div>
 </div>
 <h2>Что нужно от вас</h2>
 <ul><li>Строка на странице партнёров или в приложении для жителей. Логотип и короткий текст пришлём.</li></ul>
 <div class="line"><small>Строка для страницы партнёров</small>Наш декор — скидка {PCT}&nbsp;% на стеновые панели, плинтусы и молдинги</div>
 <div class="foot"><div class="qr">{QR}</div><div class="ft"><b>Михаил, «Наш декор»</b> (ИП Усенко Ю. В.)<br>mikhail@nashdekor.ru · nashdekor.ru<small>QR — расчёт стены на сайте. Вопросы по заказу — бот @nashdekor_bot в Telegram и MAX.</small></div></div>
</div>"""

html = f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{BODY}</body></html>'
hp = os.path.join(HERE, 'novoselam.html')
open(hp, 'w', encoding='utf-8').write(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto('file://' + hp); pg.wait_for_timeout(400)
    pg.pdf(path=os.path.join(HERE, 'novoselam-A4.pdf'), format='A4', print_background=True)
    b.close()
os.remove(hp)
print('ok', PCT)
