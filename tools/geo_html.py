#!/usr/bin/env python3
"""Отдаёт ли сайт российским посетителям другой HTML (скрытый код)? Globalping HTTP GET с точек в России и, для сравнения, в Европе.
Сайт и пути — tools/urls.txt (полные адреса). Результат — status/geo.md."""
import json, time, re, urllib.request
from urllib.parse import urlparse
API = 'https://api.globalping.io/v1'
def req(url, data=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data else None,
                               headers={'Content-Type': 'application/json', 'User-Agent': 'site-scripts'})
    with urllib.request.urlopen(r, timeout=40) as f:
        return json.loads(f.read().decode())

urls = [l.strip() for l in open('tools/urls.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
LOC = [{'magic': 'Saint Petersburg', 'limit': 3}, {'magic': 'Moscow', 'limit': 3}, {'magic': 'Germany', 'limit': 1}]
rep = ['# Что сайт отдаёт из России и из Европы — ' + time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), '']
for u in urls:
    p = urlparse(u)
    body = {'type': 'http', 'target': p.hostname, 'locations': LOC,
            'measurementOptions': {'protocol': 'HTTPS', 'port': 443,
                                   'request': {'method': 'GET', 'host': p.hostname, 'path': p.path or '/', 'query': p.query or None}}}
    if not p.query: body['measurementOptions']['request'].pop('query')
    try:
        mid = req(API + '/measurements', body)['id']
    except Exception as e:
        rep.append(f'## {u}: Globalping не принял ({e})'); continue
    res = {}
    for _ in range(30):
        time.sleep(3)
        res = req(f'{API}/measurements/{mid}')
        if res.get('status') == 'finished': break
    rep += [f'## {u}', '']
    for r in res.get('results', []):
        pr, rr = r['probe'], r['result']
        raw = rr.get('rawBody') or ''
        srcs = sorted(set(re.findall(r'<script[^>]+src=["\']([^"\']+)', raw, re.I)))
        inline = re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>', raw, re.S | re.I)
        hosts = sorted(set(re.findall(r'https?://([a-z0-9.-]+)', raw, re.I)))
        rep.append(f"- {pr.get('country')} {pr.get('city')} ({pr.get('network')}): код {rr.get('statusCode')}, тело {len(raw)} симв.{' (обрезано)' if rr.get('truncated') else ''}")
        rep.append(f"  - скрипты src: {srcs}")
        short = [re.sub(r'\s+', ' ', s)[:90] for s in inline]
        rep.append(f"  - встроенных скриптов: {len(inline)}; в них: {short}")
        rep.append(f"  - все домены в HTML: {hosts}")
    rep.append('')
open('status/geo.md', 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
print('\n'.join(rep))
