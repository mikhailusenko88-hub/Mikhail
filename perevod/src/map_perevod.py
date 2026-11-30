# Перевод новой сборки по тексту реплик из перевода старой: python3 map_perevod.py <старый perevod.json> <dub.zip новой сборки> <выход.json> <имя сборки> [доп. переводы .py с T и LANGS]
import json, re, sys, zipfile, importlib.util
old, zp, out, build = sys.argv[1:5]
norm = lambda s: re.sub(r'[^а-яё]', '', (s or '').lower().replace('+', '').replace('́', ''))
P = json.load(open(old, encoding='utf-8'))
LANGS = ['en', 'es', 'pt', 'hi', 'de', 'fr', 'ar']
by = {}
for i, ru in P['ru'].items():
    by.setdefault(norm(ru), {l: P[l].get(i) for l in LANGS if P.get(l, {}).get(i)})
if len(sys.argv) > 5:
    spec = importlib.util.spec_from_file_location('tr', sys.argv[5]); tr = importlib.util.module_from_spec(spec); spec.loader.exec_module(tr)
    for x in tr.T: by[norm(x[0])] = {l: x[1 + j] for j, l in enumerate(tr.LANGS)}
L = json.loads(zipfile.ZipFile(zp).read('dub/lines.json'))['lines']
res = {'_': P.get('_', '').split('(сборка')[0] + f'(сборка {build}): перевод реплик по номеру в dub/lines.json; перенесён по тексту из {old.split("/")[-1]}.', 'ru': {}, 'who': {}}
for l in LANGS: res[l] = {}
if 'yt' in P: res['yt'] = P['yt']
miss = []
for x in L:
    if x.get('vocal'): continue
    i = str(x['i']); k = norm(x['text']); res['ru'][i] = x['text']; res['who'][i] = x['name']
    t = by.get(k)
    if not t or len(t) < 7: miss.append((i, x['name'], x['text'])); continue
    for l in LANGS: res[l][i] = t[l]
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('реплик', len(res['ru']), 'без перевода', miss)
