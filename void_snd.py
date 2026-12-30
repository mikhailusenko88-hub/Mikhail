"""Звук «радужные кольца вокруг бездны» (void.py): каждый кирпичик — тихий «ток» о край и нота шкатулки (пентатоника по оттенку —
кольцо звучит как глиссандо арфы, каждое следующее кольцо выше), на отскоке — тише; на каждом собранном кольце — стеклянный аккорд
(до — ля минор — фа — соль), на нырке камеры — «вжух» и искорки вверх, в конце нырка — большой аккорд до мажор и мягкий низкий удар.
Звук кольцевой: всё, что звучит после конца петли (хвосты, зал), складывается в её начало — склейка не слышна.
python3 void_snd.py out/<часть>/events.json out.wav [glass]   (glass — стеклянные плитки: нота каждой плитки — стеклянный звон, «ток» звонче)"""
import json
import math
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve

SR = 44100
EV = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
KIND = sys.argv[3] if len(sys.argv) > 3 else "box"
FPS, T, R = EV["fps"], EV["loop"], EV["R"]
B1 = EV["b"][0]
TT = T / FPS
n = int(round(TT * SR))
L = np.zeros(n)
Rr = np.zeros(n)
rng = np.random.default_rng(29)
PENT = [48, 50, 52, 55, 57, 60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86, 88, 91, 93, 96]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def att(t, ms):
    return 0.5 - 0.5 * np.cos(np.pi * np.clip(t / (ms / 1000), 0, 1))


def put(sig, at, pan=0.0):
    """кольцевая вставка: что вылезло за конец — в начало"""
    i0 = int(round(at * SR)) % n
    gl, gr = math.cos((pan + 1) * math.pi / 4) * 1.41, math.sin((pan + 1) * math.pi / 4) * 1.41
    idx = (i0 + np.arange(len(sig))) % n
    np.add.at(L, idx, sig * gl)
    np.add.at(Rr, idx, sig * gr)


def note(m, vel, ring=1.2, kind="box"):
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    if kind == "glass":
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.0) + 0.25 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 10)
    else:                                            # шкатулка
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 4.0) + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 16)
    return vel * s * att(t, 2) * np.clip((ring - t) / 0.2, 0, 1)


def click(vel, f0=3000, dur=0.025):
    t = np.arange(int(dur * SR)) / SR
    s = np.sin(2 * np.pi * f0 * t) * np.exp(-t * 200) + 0.6 * np.sin(2 * np.pi * f0 * 1.7 * t + 1) * np.exp(-t * 280)
    return vel * s * att(t, 0.5)


def thud(vel, f0=70, dur=0.6):
    t = np.arange(int(dur * SR)) / SR
    fr = f0 * (1 + 0.8 * np.exp(-t * 18))
    return vel * np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 6) * att(t, 3)


# ---- кирпичики ----
for t, k, hue in EV["land"]:
    pan = 0.55 * math.sin(2 * math.pi * hue)
    put(click(0.11, (3400 if KIND == "glass" else 2500) + 700 * hue + 120 * (R - k)), t, pan)
    put(click(0.04, 3300 + 500 * hue), t + B1 / FPS, pan)
    deg = int(hue * 7.999) + 2 * (R - k)             # кольцо — глиссандо вверх по кругу, следующее кольцо выше
    put(note(PENT[min(deg + 5, len(PENT) - 1)], 0.07, ring=0.6 if KIND == "glass" else 0.45, kind=KIND),
        t + 0.004, pan * 0.7)
# ---- собранные кольца: до — ля минор — фа — соль ----
CH = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]
for r_, te in enumerate(EV["ring_end"]):
    ch = CH[r_ % len(CH)]
    for q, m in enumerate(ch):
        put(note(m + 12, 0.10 if q else 0.12, ring=1.6, kind="glass"), te + 0.08 + q * 0.012, (q - 1.5) * 0.25)
# ---- нырок: «вжух» по скорости зума, фильтр поднимается ----
zs, ze = EV["zs"], EV["ze"]
tt = np.arange(n) / SR
tau = np.clip((tt - zs) / (ze - zs), 0, 1)
inz = (tt >= zs) & (tt <= ze)
speed = np.where(inz, np.sin(np.pi * tau) ** 2, 0.0)
lo = sosfiltfilt(butter(2, [150, 900], btype="band", fs=SR, output="sos"), rng.normal(0, 1, n))
hi = sosfiltfilt(butter(2, [900, 5000], btype="band", fs=SR, output="sos"), rng.normal(0, 1, n))
lo /= np.abs(lo).max()
hi /= np.abs(hi).max()
wh = 0.22 * speed * ((1 - tau) * lo + (0.3 + 0.7 * tau) * hi)
L += wh
Rr += np.roll(wh, 250)
sw = np.where(inz, 0.05 * np.sin(np.pi * tau) * np.sin(2 * np.pi * np.cumsum(300 + 900 * tau ** 2) / SR), 0.0)   # тихий подъём
L += sw
Rr += sw
# ---- на нырке — искорки вверх, всё чаще (зум ускоряется, потом тормозит) ----
for q in range(12):
    tz = zs + (ze - zs) * math.acos(1 - 2 * (q + 0.5) / 12) / math.pi    # равные шаги приближения
    put(note(PENT[min(8 + q, len(PENT) - 1)] + 12, 0.05 + 0.004 * q, ring=0.7, kind="glass"), tz, 0.5 * math.sin(q * 2.1))
# ---- конец нырка = начало петли: большой аккорд и низкий удар ----
put(thud(0.22), ze - 0.05, 0.0)
for q, m in enumerate((48, 60, 64, 67, 72, 76, 79)):
    put(note(m + 12, 0.09 if q else 0.07, ring=2.2, kind="glass"), ze - 0.04 + q * 0.01, (q - 3) * 0.15)
st = np.stack([L, Rr], 1)
t_ = np.arange(int(1.0 * SR)) / SR                  # короткий зал, тоже по кругу
ir = rng.normal(0, 1, len(t_)) * np.exp(-t_ * 7)
ir = sosfiltfilt(butter(2, 5000, fs=SR, output="sos"), ir)
ir /= np.sqrt(np.sum(ir ** 2)) * 6
for c in range(2):
    wet = fftconvolve(st[:, c], ir)
    full = np.zeros(n)
    for a in range(0, len(wet), n):
        seg = wet[a:a + n]
        full[:len(seg)] += seg
    st[:, c] = st[:, c] + 0.5 * full
st *= 0.7 / (np.abs(st).max() + 1e-9)
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((st * 32767).astype(np.int16).tobytes())
print("ок", OUT, round(TT, 2), "с")
