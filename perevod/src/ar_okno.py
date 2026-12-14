# python3 ar_okno.py <dub.zip сборки> <perevod/<сборка>.json> [порог]
# 14.12.2026: заранее находит арабские реплики, которые уйдут «за окно» (голос уже на ×1,45 и всё равно длиннее русской).
# Признак из 61b: больше ~12,5 арабских букв на секунду русской реплики (за окно ушли 70, 118, 161, 167 — все у Пика, 14–18 букв/с).
# Такие реплики укоротить в perevod/<сборка>.json ДО прогона ar (dubp), а не после: второй проход ar — это ещё ~4 ч шести заданий.
# Частые: «Давайте вспомним, что мы узнали.» → «هيا نتذكر ما تعلمناه.», «Догадка Рона не подошла.» → «فكرة رون لم تنجح.»,
#         «А вы как думаете, ребята?» → «ما رأيكم يا أطفال؟». Правило «Пику 6–9 слов» — для реплик от ~2,5 с; короче — меньше слов.
import json, re, sys, zipfile
zp, pv = sys.argv[1:3]; thr = float(sys.argv[3]) if len(sys.argv) > 3 else 12.5
L = json.loads(zipfile.ZipFile(zp).read('dub/lines.json'))['lines']
P = json.load(open(pv, encoding='utf-8'))
out = []
for x in L:
    if x.get('vocal'): continue
    a = P.get('ar', {}).get(str(x['i']))
    if not a or not x.get('dur'): continue
    n = len(re.findall(r'[ء-ي]', a)); k = n / x['dur']
    if k >= thr: out.append((round(k, 1), x['i'], x['name'], round(x['dur'], 2), x['text'], a))
for o in sorted(out, reverse=True): print(*o, sep=' | ')
print('риск за окно:', len(out))
