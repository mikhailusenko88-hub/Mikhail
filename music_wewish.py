"""Музыкальная шкатулка «We Wish You a Merry Christmas» (английская народная, общественное достояние; аранжировка своя).
python3 music_wewish.py out.wav DUR [LAND] [START]
  DUR — длина ролика, с; LAND — когда приходит последняя нота («year»), с (по умолчанию DUR − 1,15);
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
BEAT = (LAND - START) / 22.0                        # затакт + 7 тактов по 3 доли до «year»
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


# до мажор, 3/4: G | C C-D C-B | A A A | D D-E D-C | B G G | E E-F E-D | C A G-G | A D B | C——
mel = [(0, 67, 1),
       (1, 72, 1), (2, 72, .5), (2.5, 74, .5), (3, 72, .5), (3.5, 71, .5),
       (4, 69, 1), (5, 69, 1), (6, 69, 1),
       (7, 74, 1), (8, 74, .5), (8.5, 76, .5), (9, 74, .5), (9.5, 72, .5),
       (10, 71, 1), (11, 67, 1), (12, 67, 1),
       (13, 76, 1), (14, 76, .5), (14.5, 77, .5), (15, 76, .5), (15.5, 74, .5),
       (16, 72, 1), (17, 69, 1), (18, 67, .5), (18.5, 67, .5),
       (19, 69, 1), (20, 74, 1), (21, 71, 1),
       (22, 72, 3)]
for b, m, dd in mel:
    v = 0.36 if (b - 1) % 3 == 0 else (0.27 if b % 1 else 0.31)
    put(tine(m + 12, v, ring=1.4 + dd * BEAT), START + b * BEAT + rng.uniform(0, 0.004), pan=0.15)
    put(tine(m, v * 0.45, ring=1.2 + dd * BEAT), START + b * BEAT + 0.003, pan=-0.1)        # октавой ниже — тело
# бас на сильную долю и аккорды на 2-ю и 3-ю (вальс шкатулки): C | F | D7 | G | E7 | Am F | F G | C
bars = [(1, 48, (60, 64, 67)), (4, 41, (60, 65, 69)), (7, 50, (60, 66, 69)), (10, 43, (59, 62, 67)),
        (13, 52, (59, 62, 68)), (16, 45, (60, 64, 69)), (19, 41, (60, 65, 69)), (20, 43, (59, 62, 65))]
for b, bs, ch in bars:
    put(pluck(bs, 0.20), START + b * BEAT, pan=-0.2)
    for off in ((1, 2) if b != 19 else (0.5,)):
        if b == 20:
            off = 0.5
        for k, m in enumerate(ch):
            put(tine(m + 12, 0.06, ring=1.0), START + (b + off) * BEAT + k * 0.012, pan=0.35 - 0.2 * k)
        if b == 20:
            break
put(pluck(36, 0.24), LAND, pan=-0.2)
for k, m in enumerate((72, 76, 79, 84)):
    put(tine(m + 12, 0.07, ring=1.8), LAND + 0.012 * k, pan=0.35 - 0.2 * k)
# финальное арпеджио после «year»
for k, m in enumerate((84, 88, 91, 96)):
    put(tine(m, 0.10 - 0.015 * k, ring=1.6), LAND + 1.0 * BEAT + k * BEAT / 3, pan=0.4 - 0.25 * k)
# бубенцы на каждую долю (сильная громче); до первой ноты — короткая дробь
for at in (START * 0.3, START * 0.55, START * 0.75, START * 0.9):
    if START > 0.15:
        put(jingle(0.025 + 0.02 * at / START), at, pan=rng.uniform(-0.4, 0.4))
for k in range(0, 23):
    at = START + k * BEAT
    put(jingle(0.045 if (k - 1) % 3 == 0 else 0.022), at + rng.uniform(0, 0.006), pan=rng.uniform(-0.6, 0.6))
put(jingle(0.08), LAND, pan=0.0)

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
print(f"музыка: {DUR:.2f} с, темп {60 / BEAT:.0f} уд/мин, «year» на {LAND:.2f} с")
