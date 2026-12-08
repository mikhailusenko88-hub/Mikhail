#!/usr/bin/env python3
"""Обойти все страницы сайта и записать на каждой чужие запросы и запросы к своему серверу (кроме картинок/стилей).
Сайт — первая строка tools/urls.txt. Результат — status/crawl.md, status/own_js/*."""
import os, re, time
from urllib.parse import urlparse, urljoin
from playwright.sync_api import sync_playwright

OUT = 'status'; os.makedirs(OUT + '/own_js', exist_ok=True)
start = [l.strip() for l in open('tools/urls.txt', encoding='utf-8') if l.strip() and not l.startswith('#')][0]
site = urlparse(start).hostname.removeprefix('www.')
base = f'https://{urlparse(start).hostname}'
SKIP = re.compile(r'\.(jpe?g|png|webp|gif|svg|pdf|zip|mp4|ico)(\?|$)', re.I)
rep = [f'# Обход {site} — ' + time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), '']
allhosts = {}

def h(u):
    try: return (urlparse(u).hostname or '').removeprefix('www.')
    except Exception: return ''

with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome')
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True, locale='ru-RU',
                         timezone_id='Europe/Moscow',
                         user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
    pg = ctx.new_page()
    log = []
    pg.on('request', lambda q: log.append((q.resource_type, q.method, q.url, (q.post_data or '')[:300])))
    def save_js(s):
        try:
            if s.request.resource_type == 'script' and h(s.url).endswith(site):
                name = re.sub(r'[^A-Za-z0-9._-]', '_', urlparse(s.url).path.strip('/'))[:80] or 'root'
                open(f'{OUT}/own_js/{name}', 'wb').write(s.body()[:400000])
        except Exception:
            pass
    pg.on('response', save_js)

    # список страниц: sitemap + ссылки, найденные по ходу
    todo, seen = [start, base + '/'], set()
    try:
        r = ctx.request.get(base + '/sitemap.xml', timeout=30000)
        if r.ok: todo += re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', r.text())
    except Exception:
        pass
    # заход «из рекламы Яндекса» — отдельной строкой
    todo.insert(0, base + '/?utm_source=yandex&utm_medium=cpc&utm_campaign=mebel&yclid=8123456789012345678')
    n = 0
    while todo and n < 45:
        url = todo.pop(0).split('#')[0]
        if url in seen or h(url) != site or SKIP.search(url): continue
        seen.add(url); n += 1
        log.clear()
        try:
            pg.goto(url, wait_until='networkidle', timeout=45000)
            for y in range(0, 4000, 800):
                pg.evaluate(f'window.scrollTo(0,{y})'); time.sleep(0.4)
            time.sleep(4 if n > 2 else 25)
            for a in pg.eval_on_selector_all('a[href]', 'els => els.map(e => e.href)'):
                a = a.split('#')[0]
                if h(a) == site and a not in seen and not SKIP.search(a) and len(todo) < 200: todo.append(a)
        except Exception as e:
            rep.append(f'- {url} — ошибка {str(e)[:120]}'); continue
        foreign = sorted({h(u) for t, m, u, pd in log if h(u) and not h(u).endswith(site)})
        own = [(t, m, u, pd) for t, m, u, pd in log if h(u).endswith(site) and t in ('xhr', 'fetch', 'ping', 'websocket', 'eventsource', 'other') or (h(u).endswith(site) and m == 'POST')]
        for f in foreign: allhosts.setdefault(f, set()).add(urlparse(url).path or '/')
        rep.append(f'- {url} — чужие: {", ".join(foreign) or "нет"}' + (f'; к своему серверу: {[(m, u[:120], pd[:120]) for t, m, u, pd in own][:5]}' if own else ''))
    br.close()

rep[2:2] = ['## Итог: все чужие адреса за обход', ''] + [f'- **{k}** — на {len(v)} стр.' for k, v in sorted(allhosts.items())] + ['', f'Страниц обойдено: {n}', '', '## По страницам', '']
open(f'{OUT}/crawl.md', 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
print('\n'.join(rep)[:15000])
