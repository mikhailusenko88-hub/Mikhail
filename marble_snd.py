"""Звук marble music (H92): каждая клавиша — стеклянный колокольчик своей ноты, бас шкатулки по events["bass"],
в конце шарики по очереди падают в лунку (глухие «тук» с отзвуком) и звучит финальный аккорд.
python3 marble_snd.py out/<проба>/events.json out.wav"""
import json
import math
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve

SR = 44100
EV = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
DUR = EV["nf"] / EV["fps"]
rng = np.random.default_rng(92)
n = int((DUR + 0.1) * SR)
L = np.zeros(n)
R = np.zeros(n)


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


def bell(m, vel, ring=2.0):
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2)
    s += 0.35 * np.sin(2 * np.pi * 2.0 * f * t + 0.3) * np.exp(-t * 3.5)
    if 3.0 * f < 9500:
        s += 0.12 * np.sin(2 * np.pi * 3.0 * f * t + 1.1) * np.exp(-t * 7)
    if 5.4 * f < 9500:
        s += 0.06 * np.sin(2 * np.pi * 5.4 * f * t + 2) * np.exp(-t * 18)
    return vel * s * att(t, 1.5) * np.clip((ring - t) / 0.3, 0, 1)


def pluck(m, vel, ring=1.4):
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.5) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 5)
    return vel * s * att(t, 6) * np.clip((ring - t) / 0.3, 0, 1)


def tick(vel):
    t = np.arange(int(0.02 * SR)) / SR
    return vel * np.sin(2 * np.pi * 3400 * t) * np.exp(-t * 300) * att(t, 0.4)


def drop(vel):
    t = np.arange(int(0.5 * SR)) / SR
    fr = 160 * (1 + 0.8 * np.exp(-t * 30))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 9) + 0.25 * np.sin(2 * np.pi * 900 * t) * np.exp(-t * 25)
    return vel * s * att(t, 1)


K = EV["K"]
for t, m, k in EV["notes"]:
    pan = (k / max(1, K - 1) - 0.5) * 0.8
    put(tick(0.05), t - 0.008, pan)
    put(bell(m, 0.34), t, pan)
for t, m in EV.get("bass", []):
    put(pluck(m, 0.20), t, 0.0)
for j, t in enumerate(EV.get("drops", [])):
    put(drop(0.30), t, (j / max(1, K - 1) - 0.5) * 0.6)
td = EV.get("drops", [EV["drop"]])[-1] + 0.12
last = EV["notes"][-1][1]
for mm, v in ((last - 24, 0.22), (last - 12, 0.18), (last, 0.20), (last + 4 if (last % 12) in (0, 5, 7) else last + 3, 0.15), (last + 7, 0.14), (last + 12, 0.10)):
    put(bell(mm, v, 3.0), td, 0.0)
st = np.stack([L, R], 1)
tt = np.arange(int(1.6 * SR)) / SR
ir = rng.normal(0, 1, len(tt)) * np.exp(-tt * 4.5)
ir = sosfiltfilt(butter(2, 6000, fs=SR, output="sos"), ir)
ir /= np.sqrt(np.sum(ir ** 2)) * 5
for c in range(2):
    st[:, c] = st[:, c] + 0.45 * fftconvolve(st[:, c], ir)[:n]
st *= 0.7 / (np.abs(st).max() + 1e-9)
fade = int(0.3 * SR)
st[-fade:] *= np.linspace(1, 0, fade)[:, None]
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((st * 32767).astype(np.int16).tobytes())
print("ок", OUT, round(DUR, 2), "с")
