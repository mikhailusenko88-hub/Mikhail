# 16.12.2026: python3 yazyki.py <серия> <сборка> [языки…] — обложки v6 на языках одной командой: строка свитка — первая часть названия из golos-en/perevod/src/yt<N>.py
import importlib.util, os, re, subprocess, sys
N, B = sys.argv[1:3]; LN = sys.argv[3:] or 'en es pt hi de fr ar ja tr id'.split(); YT = os.environ.get('YT', '/home/claude/w/golos-en/perevod/src')
s = importlib.util.spec_from_file_location('y', f'{YT}/yt{N}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
EP = dict(en='EPISODE %s', es='EPISODIO %s', pt='EPISÓDIO %s', hi='एपिसोड %s', de='FOLGE %s', fr='ÉPISODE %s', ar='الحلقة %s', ja='第%s話', tr='BÖLÜM %s', id='EPISODE %s')
os.makedirs(f'out/v6_{N}', exist_ok=True); from concurrent.futures import ThreadPoolExecutor
def one(l):
    t = re.sub(r'^[^\w¿¡؀-ۿऀ-ॿ぀-ヿ]+', '', m.YT[l]['title'].split(' | ')[0]).strip(); e = dict(os.environ)
    if l == 'ar': e['AR_FONT'] = 'DejaVuSans-Bold.ttf'
    r = subprocess.run(['python3', 'oblozhka_lang.py', 'v6.py', 'x.jpg', EP[l] % N, t, l, N, f'el/{B}', f'out/v6_{N}/cover_{l}.jpg'], env=e, capture_output=True, text=True)
    return f"{l} {r.returncode} {t}" + ('' if not r.returncode else '\n' + r.stderr[-400:])
with ThreadPoolExecutor(3) as p:
    for x in p.map(one, LN): print(x, flush=True)
