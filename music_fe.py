"""Музыкальная шкатулка «К Элизе» (Л. ван Бетховен, ок. 1810 — общественное достояние; аранжировка своя): начало темы: 34 ноты (шары) + последнее «ля» — после последнего шара, вместе с ударом сердечка.
python3 music_fe.py out.wav DUR [LAND] [START]
  DUR — длина ролика, с; LAND — когда приходит последняя нота («hey!»), с (по умолчанию DUR − 1,15);
  START — первая нота (у ёлочных шаров — момент удара), до неё тихая дробь бубенцов.
Чистый звук: у каждого звука только нижние призвуки, бубенцы — синусы (не шум), без лимитера."""
import math
import sys
import wave

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter, sosfiltfilt, fftconvolve

SR = 44100
OUT = sys.argv[1]
DUR = float(sys.argv[2])
LAND = float(sys.argv[3]) if len(sys.argv) > 3 else DUR - 1.15
START = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
SIX = (LAND - START) / 43.0                         # шестнадцатая: последний шар («си») — через 43 шестнадцатых после первого
rng = np.random.default_rng(5)
n = int((DUR + 0.05) * SR)
L = np.zeros(n)
R = np.zeros(n)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def att(t, ms):
    return 0.5 - 0.5 * np.cos(np.pi * np.clip(t / (ms / 1000), 0, 1))


def tine(m, vel, ring=2.2):
    """язычок шкатулки: основной тон + высокий призвук 5,4× (быстро гаснет) + лёгкая октава"""
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.0)
    s += 0.18 * np.sin(2 * np.pi * 2 * f * t + 0.7) * np.exp(-t * 4.0)
    if f * 5.4 < 9500:
        s += 0.22 * np.sin(2 * np.pi * 5.4 * f * t + 1.3) * np.exp(-t * 14.0)
    s *= att(t, 3) * np.clip((ring - t) / 0.25, 0, 1)
    return vel * s


def pluck(m, vel):
    f = hz(m)
    t = np.arange(int(1.2 * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.35) + 0.25 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.15)
    return vel * s * att(t, 8)


def jingle(vel):
    """бубенец: пучок несвязанных высоких синусов, у каждого свой короткий спад и микросдвиг"""
    t = np.arange(int(0.22 * SR)) / SR
    s = np.zeros_like(t)
    for _ in range(9):
        f = rng.uniform(4200, 8200)
        d = rng.uniform(0, 0.012)
        tt = np.clip(t - d, 0, None)
        s += rng.uniform(0.4, 1) * np.sin(2 * np.pi * f * tt + rng.uniform(0, 6.28)) * np.exp(-tt / rng.uniform(0.02, 0.06)) * (t >= d)
    return vel * s / 9 * att(t, 2)


def put(sig, at, pan=0.0):
    i = int(at * SR)
    if i >= n:
        return
    m = min(len(sig), n - i)
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
    L[i:i + m] += sig[:m] * gl * 1.41
    R[i:i + m] += sig[:m] * gr * 1.41


# правая рука: 27 нот, моменты в шестнадцатых (затакт ми–ре#, такты 3/8)
mel = [(0, 76), (1, 75), (2, 76), (3, 75), (4, 76), (5, 71), (6, 74), (7, 72),
       (8, 69), (11, 60), (12, 64), (13, 69),
       (14, 71), (17, 64), (18, 68), (19, 71),
       (20, 72), (23, 64), (24, 76), (25, 75),
       (26, 76), (27, 75), (28, 76), (29, 71), (30, 74), (31, 72),
       (32, 69), (35, 60), (36, 64), (37, 69),
       (38, 71), (41, 64), (42, 72), (43, 71),
       (44, 69)]                                  # последнее «ля» — без шара, на ударе сердечка
for k, (b, m) in enumerate(mel):
    nxt = mel[k + 1][0] if k + 1 < len(mel) else b + 6
    dd = (nxt - b) * SIX
    v = 0.34 if b % 6 == 2 else 0.28
    put(tine(m + 12, v, ring=1.2 + dd), START + b * SIX + rng.uniform(0, 0.004), pan=0.15)
    put(tine(m, v * 0.42, ring=1.0 + dd), START + b * SIX + 0.003, pan=-0.1)
# левая рука: ля минор — ми мажор — ля минор (арпеджио на первые три шестнадцатые такта, когда правая держит ноту)
lh = [(8, (45, 52, 57)), (14, (40, 52, 56)), (20, (45, 52, 57)), (32, (45, 52, 57)), (38, (40, 52, 56)), (44, (45, 52, 57))]
for b, (a1, a2, a3) in lh:
    put(pluck(a1, 0.20), START + b * SIX, pan=-0.25)
    put(tine(a2 + 12, 0.07, ring=1.0), START + (b + 1) * SIX, pan=-0.15)
    put(tine(a3 + 12, 0.07, ring=1.0), START + (b + 2) * SIX, pan=-0.05)
# после последнего «ля» — мягкий ля-минорный аккорд вверх (сердечко бьётся)
END_C = START + 46.0 * SIX
for k, m in enumerate((69, 72, 76, 81)):
    put(tine(m + 12, 0.075, ring=2.2), END_C + 0.09 * k, pan=0.35 - 0.2 * k)
put(pluck(33, 0.16), END_C, pan=-0.2)

# тёплый зал: короткий хвост
t = np.arange(int(1.6 * SR)) / SR
ir = gaussian_filter1d(rng.normal(0, 1, len(t)), 2.0) * np.exp(-t * 6.9 / 1.1) * np.clip((t - 0.018) / 0.03, 0, 1)
ir /= np.sqrt(np.sum(ir ** 2))
wet = 0.22
L2 = L + wet * fftconvolve(L, ir)[:n]
R2 = R + wet * fftconvolve(R, np.roll(ir, int(0.009 * SR)))[:n]
hp = butter(2, 90, btype="high", fs=SR, output="sos")
L2, R2 = sosfiltfilt(hp, L2), sosfiltfilt(hp, R2)
fade = np.clip((DUR - np.arange(n) / SR) / 0.35, 0, 1)
L2, R2 = L2 * fade, R2 * fade
pk = max(np.abs(L2).max(), np.abs(R2).max()) + 1e-9
x = np.stack([L2, R2], 1) / pk * 0.8
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((x * 32767).astype(np.int16).tobytes())
print(f"музыка «К Элизе»: {DUR:.2f} с, шестнадцатая {SIX:.3f} с, последняя нота на {LAND:.2f} с")
