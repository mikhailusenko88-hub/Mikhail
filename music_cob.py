"""Музыкальная шкатулка «Щедрик» (М. Леонтович, 1916 — общественное достояние; аранжировка своя): 25 нот = 25 шаров —
остинато си♭–ля–си♭–соль 4 такта, 2 такта октавой выше, последнее «соль» — удар колокола «дон-н».
python3 music_cob.py out.wav DUR [LAND] [START]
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
QN = (LAND - START) / 18.0                          # четверть: последний шар — через 18 четвертей (6 тактов 3/4) после первого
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


hits = []
for bar in range(6):
    o = 12 if bar >= 4 else 0
    for d, m in ((0, 70), (1, 69), (1.5, 70), (2, 67)):
        hits.append((3 * bar + d, m + o))
hits.append((18, 79))
for b, m in hits:
    acc = 0.36 if b % 3 == 0 else 0.29
    put(tine(m + 12, acc, ring=1.0), START + b * QN + rng.uniform(0, 0.003), pan=0.18)
    put(tine(m, acc * 0.45, ring=0.9), START + b * QN + 0.003, pan=-0.08)
# бас: соль на каждую сильную долю, в тактах 3–6 — своя нисходящая подголоска ре–до–си♭–ля
for bar in range(6):
    put(pluck(43, 0.20 if bar < 4 else 0.24), START + 3 * bar * QN, pan=-0.25)
    put(tine(50 + 12, 0.06, ring=1.2), START + (3 * bar + 1) * QN, pan=-0.15)
for bar, m in ((2, 74), (3, 72), (4, 70), (5, 69)):
    put(tine(m + 12, 0.11, ring=2.4), START + 3 * bar * QN + 0.01, pan=-0.3)
# финал: «дон-н» — низкий колокол соль + аккорд соль минор
T_F = START + 18 * QN
for m, v, rg, pn in ((43, 0.30, 3.2, -0.1), (55, 0.20, 3.0, 0.05), (67, 0.12, 2.6, 0.2), (70, 0.10, 2.6, -0.2), (74, 0.09, 2.6, 0.3)):
    put(tine(m + 12, v, ring=rg), T_F + 0.005, pan=pn)
put(pluck(31, 0.22), T_F, pan=0.0)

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
print(f"музыка «Щедрик»: {DUR:.2f} с, четверть {QN:.3f} с, последний удар на {LAND:.2f} с")
