# Вкладыш в заказ «Наш декор»: A6 (105×148 мм), две стороны + раскладка 4 на A4 для двусторонней печати.
# Запуск: python3 make.py  → vkladysh-A6.pdf, vkladysh-A4-4na1.pdf, preview-front.png, preview-back.png
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qr_svg import qr_svg
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REVIEW = 'https://reviews.yandex.ru/shop/nashdekor.ru?utm_source=message&utm_medium=mc&utm_campaign=default'
STATI = 'https://nashdekor.ru/stati/?utm_source=vkladysh&utm_medium=print&utm_campaign=stati'
VK = 'https://vk.ru/nashdekorspb'

logo = open(os.path.join(HERE, 'logo.svg')).read()
sym = re.search(r'<symbol id="logo" viewBox="([^"]+)">(.*)</symbol>', logo, re.S)
LOGO = f'<svg class="logo" viewBox="{sym.group(1)}" xmlns="http://www.w3.org/2000/svg">{sym.group(2)}</svg>'

def q(url):
    return qr_svg(url, level='M', border=0)[1]

FONT = os.path.join(HERE, 'fonts') + '/'
CSS = f"""
@font-face{{font-family:I;src:url(file://{FONT}inter-400.woff);font-weight:400}}
@font-face{{font-family:I;src:url(file://{FONT}inter-500.woff);font-weight:500}}
@font-face{{font-family:I;src:url(file://{FONT}inter-600.woff);font-weight:600}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:I,sans-serif;color:#26292E;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.card{{width:105mm;height:148mm;padding:9mm 8.5mm 8mm;background:#F8F8F6;position:relative;overflow:hidden;display:flex;flex-direction:column}}
.logo{{width:44mm;height:auto;color:#26292E;display:block}}
h1{{font-weight:600;font-size:17pt;line-height:1.12;letter-spacing:-.01em;margin:6.5mm 0 2mm}}
.lead{{font-size:9.4pt;line-height:1.38;color:#585E66;margin-bottom:3.5mm}}
ol{{list-style:none;counter-reset:s}}
ol li{{counter-increment:s;position:relative;padding-left:7mm;font-size:9.2pt;line-height:1.38;margin-bottom:3mm}}
ol li::before{{content:counter(s);position:absolute;left:0;top:.2mm;width:4.6mm;height:4.6mm;border:.35mm solid #7E97AD;color:#4F6A82;font-weight:600;font-size:7.4pt;line-height:4mm;text-align:center}}
b{{font-weight:600}}
.qrrow{{display:flex;align-items:center;gap:4mm;margin-top:auto;padding-top:3mm;border-top:.3mm solid #D9DEE3}}
.qr{{background:#fff;padding:1.6mm;border:.3mm solid #D9DEE3;flex:none}}
.qr svg{{display:block;width:100%;height:100%}}
.qrtext{{font-size:8.4pt;line-height:1.35}}
.qrtext small{{display:block;color:#585E66;font-size:7.4pt;margin-top:.8mm}}
.big{{width:36mm;height:36mm}}
.mid{{width:24mm;height:24mm}}
.sm{{width:22mm;height:22mm}}
.center{{display:flex;flex-direction:column;align-items:center;text-align:center}}
.foot{{font-size:7.2pt;line-height:1.4;color:#585E66;margin-top:auto;padding-top:2.6mm;border-top:.3mm solid #D9DEE3}}
.frame{{position:absolute;inset:3.2mm;border:.35mm solid #D9DEE3;pointer-events:none}}
.sheet{{width:210mm;height:297mm;display:grid;grid-template-columns:105mm 105mm;grid-template-rows:148mm 148mm;page-break-after:always}}
.sheet .card{{outline:.1mm dashed #C3CAD2;outline-offset:-.05mm}}
.a6{{page-break-after:always}}
"""

FRONT = f"""
<div class="card"><div class="frame"></div>
 {LOGO}
 <h1>Спасибо за заказ!</h1>
 <p class="lead">Четыре правила монтажа и покраски — чтобы стена получилась с&nbsp;первого раза.</p>
 <ol>
  <li>Занесите панели и плинтус в комнату <b>на несколько часов</b> — пусть примут температуру помещения.</li>
  <li>Клейте на <b>монтажный клей на водной (акриловой) основе</b> — «жидкие гвозди» для полистирола и декора. Старые обои снимите: клеить нужно к основанию.</li>
  <li><b>Через сутки</b> заполните стыки и углы акриловой шпаклёвкой.</li>
  <li>Красьте краской для стен на водной основе — <b>два тонких слоя</b> с перерывом 2–4 часа.</li>
 </ol>
 <div class="qrrow">
  <div class="qr sm">{q(STATI)}</div>
  <div class="qrtext"><b>Инструкции со схемами</b><small>монтаж, углы плинтуса, покраска — nashdekor.ru/stati</small></div>
 </div>
</div>"""

BACK = f"""
<div class="card"><div class="frame"></div>
 <h1 style="margin-top:0">Как вам у нас?</h1>
 <p class="lead">Расскажите в Яндексе, как всё прошло: что понравилось и что нам стоит исправить. По отзывам нас находят те, кто только выбирает.</p>
 <div class="center" style="margin:auto 0">
  <div class="qr big">{q(REVIEW)}</div>
  <div class="qrtext" style="margin-top:2mm"><b>Отзыв о «Наш декор» в Яндексе</b></div>
 </div>
 <div class="qrrow">
  <div class="qr sm">{q(VK)}</div>
  <div class="qrtext"><b>Покажите, что получилось</b><small>Пришлите фото стены в сообщения группы ВК — с вашего разрешения покажем её другим. Там же идеи и новые декоры.</small></div>
 </div>
 <div class="foot" style="margin-top:2.6mm;flex:none">Вопрос по заказу — бот @nashdekor_bot в Telegram и MAX · nashdekor.ru</div>
</div>"""

def page(body, size):
    return f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>@page{{size:{size};margin:0}}{CSS}</style></head><body>{body}</body></html>'

a6 = page(f'<div class="a6">{FRONT}</div><div class="a6">{BACK}</div>', '105mm 148mm')
# A4: 4 одинаковых вкладыша; оборот при печати «переворот по длинному краю» — столбцы те же (карточки одинаковые)
a4 = page(f'<div class="sheet">{FRONT*4}</div><div class="sheet">{BACK*4}</div>', 'A4')
open(os.path.join(HERE, 'a6.html'), 'w').write(a6)
open(os.path.join(HERE, 'a4.html'), 'w').write(a4)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto('file://' + os.path.join(HERE, 'a6.html')); pg.wait_for_timeout(300)
    pg.pdf(path=os.path.join(HERE, 'vkladysh-A6.pdf'), width='105mm', height='148mm', print_background=True)
    pg.goto('file://' + os.path.join(HERE, 'a4.html')); pg.wait_for_timeout(300)
    pg.pdf(path=os.path.join(HERE, 'vkladysh-A4-4na1.pdf'), format='A4', print_background=True)
    b.close()
print('ok')
