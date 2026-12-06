#!/usr/bin/env python3
"""Призыв в конце Shorts (Михаил 06.12.2026: «шорты… чтобы в конце был призыв подписаться и поставить лайк — если пойдёт на 50 тысяч»).
К Shorts приклеивается заставка ~6 с: размытый последний кадр, большой лайк, красная кнопка «ПОДПИСАТЬСЯ» с колокольчиком,
смеющийся Барсик, а звук — призыв из конца самой серии («Понравился мультик? Попроси маму или папу поставить лайк
и подписаться на канал. До встречи в новой серии!» — реплика движка `MK.SUB_LINE`, время — из speech.json сборки).
  python3 shorts_cta.py <shorts.mp4> <серия.mp4 (полная или 540p)> <speech.json> <выход.mp4> [--ff=путь к ffmpeg]
Картинки — shorts/cta/ (like.png, button.png, barsik.png; нарисованы 06.12, шрифт Inter Black)."""
import json, math, os, re, subprocess, sys, tempfile
from PIL import Image, ImageFilter, ImageEnhance

args = [a for a in sys.argv[1:] if not a.startswith('--')]
FF = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--ff=')), os.environ.get('FF') or 'ffmpeg')
src, ep, speech, out = args[:4]
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, 'shorts', 'cta')
W, H, FPS = 1080, 1920, 25
tmp = tempfile.mkdtemp(prefix='cta_')

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit('ffmpeg: ' + r.stderr[-800:])
    return r

def dur_of(p):
    e = subprocess.run([FF, '-hide_banner', '-i', p], capture_output=True, text=True).stderr
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', e); return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])

# 1) звук призыва — из конца серии
S = json.load(open(speech, encoding='utf-8')); L = S.get('speech') or S.get('lines') or []
cta = next((x for x in L if 'Понравился мультик' in (x.get('text') or '')), None)
if cta:
    t0, dur = max(0.0, cta['t'] - 0.15), cta['dur'] + 0.65
    run([FF, '-y', '-loglevel', 'error', '-ss', f'{t0:.3f}', '-t', f'{dur:.3f}', '-i', ep, '-vn', '-ac', '2', '-ar', '44100', '-af', 'afade=t=in:d=0.08', os.path.join(tmp, 'cta.wav')])
else:   # нет реплики — тишина 3 с
    dur = 3.0; run([FF, '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', '3', os.path.join(tmp, 'cta.wav')])

# 2) фон — последний кадр Shorts, размытый и чуть темнее
run([FF, '-y', '-loglevel', 'error', '-sseof', '-0.1', '-i', src, '-frames:v', '1', os.path.join(tmp, 'last.png')])
bg = Image.open(os.path.join(tmp, 'last.png')).convert('RGB').resize((W, H))
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(0.82)
tint = Image.new('RGB', (W, H), (60, 110, 200)); bg = Image.blend(bg, tint, 0.22).convert('RGBA')
like, button, bars = (Image.open(os.path.join(A, f)).convert('RGBA') for f in ('like.png', 'button.png', 'barsik.png'))

def ease(k):   # выход с лёгким «прыжком»
    k = max(0.0, min(1.0, k)); c = 1.70158; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2

def put(cv, im, cx, cy, s):
    if s <= 0.02: return
    w, h = max(1, int(im.width * s)), max(1, int(im.height * s)); r = im.resize((w, h), Image.LANCZOS)
    cv.alpha_composite(r, (int(cx - w / 2), int(cy - h / 2)))

# 3) кадры заставки → ffmpeg (сырой поток), звук — призыв
N = int(round(dur * FPS)); end = os.path.join(tmp, 'end.mp4')
p = subprocess.Popen([FF, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-i', os.path.join(tmp, 'cta.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                      '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', end], stdin=subprocess.PIPE)
for i in range(N):
    t = i / FPS; cv = bg.copy()
    by = H - bars.height / 2 + (1 - ease(t / 0.45)) * bars.height * 0.8 + 4 * math.sin(2 * math.pi * 1.2 * t)
    put(cv, bars, W / 2, by, 1.0)
    pul = 1 + 0.06 * math.sin(2 * math.pi * 1.6 * t) if t > 0.7 else 1
    put(cv, like, W / 2, 400, ease(t / 0.35) * (2 - pul))
    put(cv, button, W / 2, 720, ease((t - 0.18) / 0.35) * pul)
    p.stdin.write(cv.convert('RGB').tobytes())
p.stdin.close(); p.wait()
if p.returncode: sys.exit('ffmpeg: заставка не записалась')

# 4) Shorts + заставка (звук Shorts гаснет за 0,25 с до стыка)
d0 = dur_of(src)
run([FF, '-y', '-loglevel', 'error', '-i', src, '-i', end, '-filter_complex',
     f'[0:v]scale={W}:{H},setsar=1,fps={FPS}[v0];[1:v]setsar=1,fps={FPS}[v1];'
     f'[0:a]aformat=sample_rates=44100:channel_layouts=stereo,afade=t=out:st={max(0, d0 - 0.25):.2f}:d=0.25[a0];'
     '[1:a]aformat=sample_rates=44100:channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
     '-movflags', '+faststart', out])
print(f'{out}: Shorts {d0:.1f} с + призыв {dur:.1f} с = {dur_of(out):.1f} с' + ('' if cta else ' (реплики-призыва нет — тишина)'))
