"""Звук матрёшки из кирпичиков (nest.py, H95): каждое удвоение счётчика — тихий щелчок кирпичика и нота шкатулки (пентатоника вверх,
каждая следующая картинка на тон выше), на быстром отъезде — «вжух» ветра, на каждой собранной картинке — аккорд, в конце — большой аккорд и искорки.
python3 nest_snd.py out/<часть>/events.json out.wav"""
import json
import math
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve

SR = 44100
EV = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
FPS = EV["fps"]
SEG, HOLD = EV["seg"], EV["hold"]
TT = sum(SEG) + HOLD
n = int(TT * SR) + SR
L = np.zeros(n)
R = np.zeros(n)
rng = np.random.default_rng(95)
SCALE = [60, 62, 64, 67, 69, 72, 74, 76, 79]       # до мажор пентатоника


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def att(t, ms):
    return 0.5 - 0.5 * np.cos(np.pi * np.clip(t / (ms / 1000), 0, 1))


def put(sig, at, pan=0.0):
    i = int(at * SR)
    if i < 0 or i >= n:
        return
    m = min(len(sig), n - i)
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
    L[i:i + m] += sig[:m] * gl * 1.41
    R[i:i + m] += sig[:m] * gr * 1.41


def note(m, vel, ring=1.2, kind="box"):
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    if kind == "glass":
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.0) + 0.25 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 10)
    else:                                            # шкатулка
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.4) + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 14)
    return vel * s * att(t, 2) * np.clip((ring - t) / 0.25, 0, 1)


def click(vel, f0=3000, dur=0.025):
    t = np.arange(int(dur * SR)) / SR
    s = np.sin(2 * np.pi * f0 * t) * np.exp(-t * 200) + 0.6 * np.sin(2 * np.pi * f0 * 1.7 * t + 1) * np.exp(-t * 280)
    return vel * s * att(t, 0.5)


def thud(vel, f0=120, dur=0.2):
    t = np.arange(int(dur * SR)) / SR
    fr = f0 * (1 + 0.6 * np.exp(-t * 40))
    return vel * np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 20) * att(t, 1)


# ---- удвоения: u = 0.5 − 0.5·cos(πτ) = k/8 → τ = acos(1 − k/4)/π ----
t0 = 0.0
for j, d in enumerate(SEG):
    for k in range(1, 9):
        tau = math.acos(1 - 2 * k / 8) / math.pi
        t = t0 + tau * d
        m = SCALE[k] + 2 * j                         # каждая картинка — на тон выше
        pan = 0.3 * math.sin(k * 1.7 + j)
        last = k == 8
        put(click(0.10 if not last else 0.22, 2600 + 120 * k), t, pan)
        put(note(m + 12, 0.13 if not last else 0.0, ring=0.8), t + 0.003, pan * 0.6)
        if last:                                     # картинка собрана: «щёлк» и аккорд
            put(thud(0.18, 140), t, 0)
            big = j == len(SEG) - 1
            for dm, v in ((0, 0.16), (4, 0.13), (7, 0.13), (12, 0.11)) + (((16, 0.08), (19, 0.07)) if big else ()):
                put(note(60 + 2 * j + 12 + dm, v * (1.5 if big else 1.0), ring=2.4 if big else 1.6, kind="glass"), t + 0.02 + dm * 0.004, 0.0)
    t0 += d
# ---- «вжух» отъезда: шум, громкость по скорости зума ----
SOS_LO = butter(2, [180, 1400], btype="band", fs=SR, output="sos")
SOS_HI = butter(2, [1400, 6000], btype="band", fs=SR, output="sos")
nz_lo = sosfiltfilt(SOS_LO, rng.normal(0, 1, n))
nz_hi = sosfiltfilt(SOS_HI, rng.normal(0, 1, n))
nz_lo /= np.abs(nz_lo).max()
nz_hi /= np.abs(nz_hi).max()
tt = np.arange(n) / SR
speed = np.zeros(n)
t0 = 0.0
for d in SEG:
    msk = (tt >= t0) & (tt < t0 + d)
    tau = (tt[msk] - t0) / d
    speed[msk] = np.sin(np.pi * tau) ** 2             # du/dτ ∝ sin(πτ)
    t0 += d
wh = 0.05 * speed * (0.7 * nz_lo + 0.5 * nz_hi * speed)
L += wh
R += np.roll(wh, 300)
# ---- финал: искорки на удержании ----
tf = sum(SEG)
srng = np.random.default_rng(2027)
for i in range(9):
    put(note(int(srng.choice([84, 86, 88, 91, 93, 96])), float(srng.uniform(0.04, 0.08)), ring=1.0, kind="glass"),
        tf + 0.25 + i * 0.15 + float(srng.uniform(-0.03, 0.03)), float(srng.uniform(-0.6, 0.6)))
st = np.stack([L, R], 1)
t_ = np.arange(int(1.0 * SR)) / SR                  # короткий зал
ir = rng.normal(0, 1, len(t_)) * np.exp(-t_ * 7)
ir = sosfiltfilt(butter(2, 5000, fs=SR, output="sos"), ir)
ir /= np.sqrt(np.sum(ir ** 2)) * 6
for c in range(2):
    st[:, c] = st[:, c] + 0.5 * fftconvolve(st[:, c], ir)[:n]
seg = st[:int(TT * SR)]
fade = np.clip((TT - np.arange(len(seg)) / SR) / 0.3, 0, 1)
seg = seg * fade[:, None]
seg *= 0.7 / (np.abs(seg).max() + 1e-9)
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((seg * 32767).astype(np.int16).tobytes())
print("ок", OUT, round(TT, 2), "с")
