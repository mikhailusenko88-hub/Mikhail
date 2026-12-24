"""Звук мармеладных мишек: python3 gummy_snd.py events.json out.wav DUR [start=кадр] [rev=a-b]
На каждое касание пресса — «пружинистая» нота мишки (до ре ми фа соль), мягкий «чвяк» желе и лёгкие аккорды шкатулки.
start — кадр, который идёт в ролике первым; rev=a-b — кадры ролика с обратным ходом (тихий «вжух»)."""
import json
import sys
import wave

import numpy as np

SR = 44100
ev = json.load(open(sys.argv[1]))
OUT, DUR = sys.argv[2], float(sys.argv[3])
KW = dict(a.split("=", 1) for a in sys.argv[4:] if "=" in a)
START = float(KW.get("start", "1"))
N = int((DUR + 1) * SR)
au = np.zeros(N)
rng = np.random.default_rng(3)
SCALE = [0, 2, 4, 5, 7]                       # до ре ми фа соль
BASE = 523.25                                 # до второй октавы


def put(sig, t):
    i = int(t * SR)
    if 0 <= i < N:
        au[i:i + len(sig)] += sig[:N - i]


def boing(f, dur=0.55, vol=0.32):
    """нота «желе»: тон с лёгким подъёмом высоты в начале (пружина) и мягким спадом, немного второй гармоники"""
    t = np.arange(int(dur * SR)) / SR
    bend = 1.0 + 0.06 * np.exp(-t * 40)        # чуть выше в момент удара — «боинг»
    ph = 2 * np.pi * np.cumsum(f * bend) / SR
    env = np.exp(-t * 5.5) * np.minimum(1, t / 0.006)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 6 * t)
    return vol * env * (np.sin(ph * vib) + 0.22 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph))


def squish(vol=0.10):
    """«чвяк»: короткий шум, сглаженный (низы), быстро гаснет"""
    m = int(0.07 * SR)
    x = rng.normal(0, 1, m)
    x = np.convolve(x, np.ones(18) / 18, mode="same")
    t = np.arange(m) / SR
    return vol * x / (np.abs(x).max() + 1e-9) * np.exp(-t * 55)


def tine(f, vol, ring=1.2):
    t = np.arange(int(ring * SR)) / SR
    return vol * np.exp(-t * 2.5) * np.minimum(1, t / 0.003) * (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t))


hits, mel = ev["hit"], ev["mel"]
for h, m in zip(hits, mel):
    t = (h - START) / 30.0
    f = BASE * 2 ** (SCALE[m] / 12)
    put(boing(f), t)
    put(boing(f / 2, 0.4, 0.10), t)            # октавой ниже — тело
    put(squish(), t)
# аккорды шкатулки на начало каждой фразы «Оды»: C | G | C | G C
bpm = ev.get("bpm", 150)
t0 = (hits[0] - START) / 30.0
beat = 60 / bpm
for b, ch in ((0, (60, 64, 67)), (4, (60, 64, 67)), (8, (59, 62, 67)), (12, (59, 62, 67)),
              (16, (60, 64, 67)), (20, (60, 64, 67)), (24, (59, 62, 67)), (28, (60, 64, 67))):
    for k, mm in enumerate(ch):
        put(tine(440 * 2 ** ((mm - 69) / 12), 0.05), t0 + b * beat + 0.02 * k)
tl = (hits[-1] - START) / 30.0
for k, mm in enumerate((72, 76, 79, 84)):      # финальное арпеджио
    put(tine(440 * 2 ** ((mm - 69) / 12), 0.07, 1.8), tl + 0.35 + 0.12 * k)
if "rev" in KW:
    a, b = [float(v) for v in KW["rev"].split("-")]
    ta, tb = (a - START) / 30.0, (b - START) / 30.0
    m = int(max(0.1, tb - ta) * SR)
    x = np.convolve(rng.uniform(-1, 1, m), np.ones(40) / 40, mode="same")
    put(0.2 * x * np.sin(np.linspace(0, np.pi, m)) ** 2, ta)
au = au[:int(DUR * SR)]
au = au / (np.abs(au).max() + 1e-9) * 0.89
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((au * 32767).astype(np.int16).tobytes())
print("звук мишек:", len(hits), "нот", OUT)
