#!/usr/bin/env python3
"""Какие сторонние скрипты и запросы делает страница (компьютер и телефон).
Адреса — tools/urls.txt. Результат — status/report.md, status/html_*.html, status/js/*."""
import os, re, time, json, hashlib
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

OUT = 'status'; os.makedirs(OUT + '/js', exist_ok=True)
urls = [l.strip() for l in open('tools/urls.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
rep = ['# Скрипты и запросы — ' + time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), '']

def host(u):
    try: return urlparse(u).hostname or ''
    except Exception: return ''

with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome')
    for n, url in enumerate(urls):
        site = host(url).removeprefix('www.')
        for mode in ('desktop', 'mobile'):
            if mode == 'mobile':
                ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=3, is_mobile=True, has_touch=True, locale='ru-RU',
                                     timezone_id='Europe/Moscow',
                                     user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
            else:
                ctx = br.new_context(viewport={'width': 1280, 'height': 900}, locale='ru-RU', timezone_id='Europe/Moscow')
            pg = ctx.new_page()
            reqs = []
            pg.on('request', lambda q: reqs.append((q.resource_type, q.method, q.url, (q.post_data or '')[:300] if q.method == 'POST' else '')))
            saved = {}
            def on_resp(s):
                try:
                    u = s.url
                    if s.request.resource_type == 'script' and site not in (host(u) or ''):
                        body = s.body()
                        name = re.sub(r'[^A-Za-z0-9._-]', '_', host(u) + '_' + hashlib.md5(u.encode()).hexdigest()[:6]) + '.js'
                        open(f'{OUT}/js/{name}', 'wb').write(body[:400000]); saved[u] = name
                except Exception:
                    pass
            pg.on('response', on_resp)
            try:
                pg.goto(url, wait_until='networkidle', timeout=60000)
            except Exception as e:
                rep.append(f'- {mode}: ошибка загрузки {e}')
            # как живой человек: подвигать мышью, прокрутить вниз, подождать отложенные виджеты
            try:
                for y in range(0, 6000, 600):
                    pg.mouse.move(200 + y % 300, 300); pg.evaluate(f'window.scrollTo(0,{y})'); time.sleep(0.8)
                time.sleep(25)
            except Exception:
                pass
            html = pg.content()
            open(f'{OUT}/html_{n}_{mode}.html', 'w', encoding='utf-8').write(html)
            cookies = ctx.cookies()
            try: ls = pg.evaluate('Object.keys(localStorage)')
            except Exception: ls = []
            # итог
            hosts = {}
            for t, m, u, pd in reqs:
                h = host(u)
                if not h or h.endswith(site): continue
                hosts.setdefault(h, []).append((t, m, u, pd))
            rep += [f'## {url} — {mode}', '', f'Всего запросов: {len(reqs)}, к чужим адресам: {sum(len(v) for v in hosts.values())}', '']
            for h, lst in sorted(hosts.items(), key=lambda kv: -len(kv[1])):
                types = sorted({t for t, *_ in lst})
                rep.append(f'- **{h}** — {len(lst)} ({", ".join(types)})')
                for t, m, u, pd in lst[:4]:
                    rep.append(f'  - {m} {u[:220]}' + (f'  ⟵ POST: {pd[:200]}' if pd else ''))
            rep += ['', 'Скрипты в HTML (src):']
            for s in sorted(set(re.findall(r'<script[^>]+src=["\']([^"\']+)', html, re.I))):
                rep.append(f'- {s}')
            rep += ['', 'Куки: ' + ', '.join(sorted({f"{c['name']}@{c['domain']}" for c in cookies}))]
            rep += ['', 'localStorage: ' + ', '.join(ls), '']
            ctx.close()
    br.close()

# встроенные скрипты страницы (с компьютера) — коротко
try:
    html = open(f'{OUT}/html_0_desktop.html', encoding='utf-8').read()
    inl = re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>', html, re.S | re.I)
    rep += ['## Встроенные скрипты (компьютер)', '']
    for i, s in enumerate(inl):
        s = s.strip()
        if s: rep += [f'### #{i} ({len(s)} симв.)', '```', s[:1500], '```']
except Exception as e:
    rep.append(f'встроенные: {e}')

open(f'{OUT}/report.md', 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
print('\n'.join(rep)[:20000])
