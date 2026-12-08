#!/usr/bin/env python3
"""Обойти свой сайт и найти всё, что выдаёт телефон: tel:-ссылки, номера в тексте и в HTML (в т.ч. JSON-LD «telephone»),
ссылки на мессенджеры; заодно — чужие адреса на каждой странице (нет ли у нас самих лишних счётчиков).
Сайт — первая строка tools/urls.txt. Результат — status/phones.md."""
import os, re, time
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

os.makedirs('status', exist_ok=True)
start = [l.strip() for l in open('tools/urls.txt', encoding='utf-8') if l.strip() and not l.startswith('#')][0]
host = urlparse(start).hostname
site = host.removeprefix('www.')
base = f'https://{host}'
SKIP = re.compile(r'\.(jpe?g|png|webp|gif|svg|pdf|zip|mp4|ico|glb|xml|txt|json)(\?|$)', re.I)
# российские номера: +7/8, 10 цифр, с любыми разделителями
PH = re.compile(r'(?<!\d)(?:\+7|8)[\s\-\(\) ]*\d{3}[\s\-\) ]*\d{3}[\s\- ]*\d{2}[\s\- ]*\d{2}(?!\d)')
def norm(p):
    d = re.sub(r'\D', '', p)
    return '+7' + d[-10:] if len(d) >= 10 else p
def h(u):
    try: return (urlparse(u).hostname or '').removeprefix('www.')
    except Exception: return ''

found = {}      # номер -> set(страниц)
msgr = {}       # ссылка мессенджера -> set(страниц)
foreign = {}    # чужой хост -> set(страниц)
errors = []
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome')
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ru-RU',
                         user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
    pg = ctx.new_page()
    reqs = []
    pg.on('request', lambda q: reqs.append(q.url))
    todo, seen = [base + '/'], set()
    try:
        r = ctx.request.get(base + '/sitemap.xml', timeout=30000)
        if r.ok:
            locs = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', r.text())
            for l in locs:
                if l.endswith('.xml'):
                    try:
                        r2 = ctx.request.get(l, timeout=30000)
                        if r2.ok: todo += re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', r2.text())
                    except Exception: pass
                else:
                    todo.append(l)
    except Exception as e:
        errors.append(f'sitemap: {e}')
    n = 0
    while todo and n < 220:
        url = todo.pop(0).split('#')[0]
        if url in seen or h(url) != site or SKIP.search(url): continue
        seen.add(url); n += 1; reqs.clear()
        try:
            pg.goto(url, wait_until='load', timeout=40000); time.sleep(1.5)
            html = pg.content(); text = pg.inner_text('body')
            path = urlparse(url).path or '/'
            for m in set(PH.findall(text) + PH.findall(html)):
                found.setdefault(norm(m), set()).add(path)
            for a in pg.eval_on_selector_all('a[href]', 'els => els.map(e => e.href)'):
                if a.startswith('tel:'): found.setdefault(norm(a[4:]) + ' (tel:-ссылка)', set()).add(path)
                elif re.search(r'(wa\.me|whatsapp|t\.me|telegram|max\.ru|vk\.com|viber)', a, re.I):
                    msgr.setdefault(a.split('?')[0][:80], set()).add(path)
                a = a.split('#')[0]
                if h(a) == site and a not in seen and not SKIP.search(a) and len(todo) < 600: todo.append(a)
            for u in reqs:
                x = h(u)
                if x and not x.endswith(site): foreign.setdefault(x, set()).add(path)
        except Exception as e:
            errors.append(f'{url}: {str(e)[:100]}')
    br.close()

def ex(s): s = sorted(s); return ', '.join(s[:6]) + (f' … и ещё {len(s)-6}' if len(s) > 6 else '')
rep = [f'# Телефоны и мессенджеры на {site} — ' + time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), '',
       f'Страниц обойдено: {n}', '', '## Номера телефонов', '']
rep += [f'- **{k}** — на {len(v)} стр.: {ex(v)}' for k, v in sorted(found.items())] or ['- не найдено']
rep += ['', '## Ссылки на мессенджеры и соцсети', '']
rep += [f'- {k} — на {len(v)} стр.' for k, v in sorted(msgr.items())] or ['- нет']
rep += ['', '## Чужие адреса, к которым обращаются страницы', '']
rep += [f'- {k} — на {len(v)} стр.' for k, v in sorted(foreign.items())] or ['- нет']
if errors: rep += ['', '## Ошибки', ''] + [f'- {e}' for e in errors[:20]]
open('status/phones.md', 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
print('\n'.join(rep))
