# Японский перевод: не длиннее ли русской реплики (02.12.2026). Запуск из корня ветки golos-en:
#   python3 perevod/src/ja_dlina.py 45a
# Японский голос (Kokoro jf_alpha) читает ~6,7 мор в секунду. Если есть out_dub/<сборка>/report_en.json —
# сравнивает с окном реплики (длина русской ×1,15 + пауза), иначе — со слогами русской реплики.
# Строки из списка «сократить» переписать короче (выкинуть вторую мысль), иначе голос ускорится и вылезет за окно.
import json, re, sys, os
B = sys.argv[1]
d = json.load(open(f'perevod/{B}.json', encoding='utf-8'))
try:
    import pykakasi; KK = pykakasi.kakasi()
    def kana(t): return ''.join(x['hira'] for x in KK.convert(t))
except ImportError:
    KK = None
    def kana(t): return re.sub(r'[一-鿿]', 'ああ', t)   # без pykakasi: иероглиф ≈ 2 моры
def mora(t):
    k = kana(t)
    return len(re.findall(r'[ぁ-ゖァ-ヺー]', k)) - len(re.findall(r'[ゃゅょャュョァィゥェォぁぃぅぇぉ]', k))
def syl(ru): return len(re.findall(r'[аеёиоуыэюяАЕЁИОУЫЭЮЯ]', ru))
win = {}
p = f'out_dub/{B}/report_en.json'
rep = None
if os.path.exists(p): rep = json.load(open(p))
else:
    import subprocess   # частичный клон (sparse) — взять из git
    try: rep = json.loads(subprocess.check_output(['git', 'show', f'HEAD:{p}'], stderr=subprocess.DEVNULL))
    except Exception: pass
if rep:
    for r in rep['rows']:
        win[str(r['i'])] = r['ru_sec'] * 1.15 + 0.6 if r['window'] >= 9 else min(r['window'], r['ru_sec'] * 1.15 + 0.4)
bad, one = [], []
for k, t in d.get('ja', {}).items():
    m = mora(t)
    if k in win:
        sp = m / 6.66 / max(win[k], 0.3)
        if sp > 1.25: bad.append((k, f'ускорение ×{sp:.2f}', t))
    elif m > 2.0 * max(syl(d['ru'][k]), 1) + 2:
        bad.append((k, f'{m} мор на {syl(d["ru"][k])} слогов', t))
    if len(re.findall(r'[！？。、!?]', t.rstrip('！？。!?'))) == 0 and m <= 4:
        one.append((k, t))
print(f'{B}: реплик ja {len(d.get("ja", {}))} из {len(d["ru"])}; окна из report_en: {"да" if win else "нет"}; pykakasi: {"да" if KK else "нет (грубо)"}')
print('Сократить:' if bad else 'Длина — ок.')
for b in bad: print('  ', *b)
if one: print('Слишком короткие (одно слово — перекраска искажает, добавить второе):', *[f'{k} {t}' for k, t in one])
missing = [k for k in d['ru'] if k not in d.get('ja', {})]
if missing: print('Нет перевода:', missing)
