# python3 mk_perevod.py <dub.zip сборки> <tr.py модуль-папка> <выход perevod/<серия>.json> <номер серии> <имя сборки>
import json, re, sys, os, zipfile, importlib.util
zp, trp, out, num, build = sys.argv[1:6]
spec = importlib.util.spec_from_file_location('tr', trp); tr = importlib.util.module_from_spec(spec); spec.loader.exec_module(tr)
norm = lambda s: re.sub(r'[^а-яё]', '', s.lower().replace('+', '').replace('́', ''))
T = {norm(x[0]): x for x in tr.T}
L = json.loads(zipfile.ZipFile(zp).read('dub/lines.json'))['lines']
# призыв в конце серии (движок сам добавляет) — перевод из 42c (8 языков)
P41 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '42c.json'), encoding='utf-8'))   # 02.12: призыв из 42c — там есть и японский (ja)
cta_i = [k for k, v in P41['ru'].items() if 'Понравился мультик' in v]
P48 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '48b.json'), encoding='utf-8'))   # 06.12: в 48b есть индонезийский
cta48 = [k for k, v in P48['ru'].items() if 'Понравился мультик' in v]
res = {'_': f'Серия {num} (сборка {build}): перевод реплик по номеру в dub/lines.json (смех и вздохи не переводятся). Имена не переводятся: Barsik, Ron, Pik, Topa, Filya. Языки: ' + ' '.join(tr.LANGS) + '; арабский — короче русского, без огласовок.',
       'ru': {}, 'who': {}}
for l in tr.LANGS: res[l] = {}
miss = []
for x in L:
    if x.get('vocal'): continue
    i = str(x['i']); k = norm(x['text'])
    res['ru'][i] = x['text']; res['who'][i] = x['name']
    if 'понравилсямультик' in k and cta_i:
        for l in tr.LANGS: res[l][i] = P41[l][cta_i[0]] if l in P41 else P48[l][cta48[0]]   # 06.12: id (и новые языки) — призыв из 48b
        continue
    if k not in T: miss.append((i, x['name'], x['text'])); continue
    for j, l in enumerate(tr.LANGS): res[l][i] = T[k][1 + j]
json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('реплик', len(res['ru']), 'без перевода', miss)
