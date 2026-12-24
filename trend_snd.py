"""Звук для роликов trend.py из events.json: python3 trend_snd.py events.json out.wav DUR [fps=30] [start=1] [rev=a-b]
domino — дробь костяшек, pendulum — нота на каждом проходе через центр, galton — тики о гвоздики по высоте x,
fit — глухой «тук» + нота на каждую фигуру, аккорд на последней.
start — кадр события, который в ролике идёт первым; rev=a-b — в конце ролика обратный ход кадров a..b (звук «перемотки»)."""
import json
import sys
import wave

import numpy as np

SR = 44100
ev = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
DUR = float(sys.argv[3])
KW = dict(a.split("=", 1) for a in sys.argv[4:] if "=" in a)
FPS = float(KW.get("fps", "30"))
START = float(KW.get("start", "1"))
MODE = ev["mode"]
N = int((DUR + 1.0) * SR)
au = np.zeros(N)
rng = np.random.default_rng(5)
PENTA = [0, 2, 4, 7, 9]


def tf(frame):
    return (frame - START) / FPS


def put(sig, t):
    s = int(t * SR)
    if 0 <= s < N:
        au[s:s + len(sig)] += sig[:N - s]


def tone(f, dur, vol, decay=6.0, harm=((1, 1.0), (2, 0.3), (3, 0.08)), att=0.004):
    tt = np.arange(int(dur * SR)) / SR
    env = np.exp(-tt * decay) * np.minimum(1, tt / att)
    return vol * env * sum(a * np.sin(2 * np.pi * f * h * tt) for h, a in harm)


def click(vol, f=2600.0, dur=0.03, decay=140.0):
    m = int(dur * SR)
    tt = np.arange(m) / SR
    x = rng.uniform(-1, 1, m)
    x = np.convolve(x, np.ones(3) / 3, mode="same")
    return vol * np.exp(-tt * decay) * (0.6 * x + 0.8 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 60))


def note(semi, base=261.63):
    return base * 2 ** (semi / 12)


E = ev["events"]
if MODE == "domino":
    by = {}
    for e in E:
        by.setdefault(e[0], 0)
        by[e[0]] += 1
    mx = max(by.values()) if by else 1
    for fr, n in sorted(by.items()):
        v = 0.12 + 0.5 * (n / mx) ** 0.6
        for k in range(min(n, 4)):
            put(click(v / 2, f=rng.uniform(1900, 3400)), tf(fr) + rng.uniform(0, 0.025))
elif MODE == "pendulum":
    for fr, kind, n in E:
        semi = PENTA[n % 5] + 12 * (n // 5)
        put(tone(note(semi, 196.0), 1.6, 0.16, decay=3.2, harm=((1, 1.0), (2, 0.18), (4, 0.05))), tf(fr))
elif MODE == "galton":
    zmin = float(KW.get("zmin", ev.get("meta", {}).get("zpeg0", 0.95) - 0.06))
    hits = sorted((e for e in E if e[4] > zmin), key=lambda e: e[0])
    cnt = {}
    for fr, kind, k, x, z in hits:
        key = int(fr)
        cnt[key] = cnt.get(key, 0) + 1
        if cnt[key] > 6:                       # не больше 6 тиков на кадр — иначе каша
            continue
        semi = PENTA[int((x + 1.0) * 7) % 5] + 12 * (int((x + 1.0) * 7) // 5)
        put(tone(note(semi, 523.25), 0.18, 0.05, decay=26, harm=((1, 1.0), (2.76, 0.25))), tf(fr) + rng.uniform(0, 0.03))
    for e in E:
        if e[1] == "bin":
            put(tone(180.0 + 40 * rng.random(), 0.12, 0.10, decay=40, harm=((1, 1.0), (1.6, 0.3))), tf(e[0]))
            put(click(0.06, f=1500, dur=0.02, decay=160), tf(e[0]))
elif MODE == "fit":
    scale = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26]
    for fr, kind, j, shape, last in E:
        t = tf(fr)
        put(tone(110.0, 0.22, 0.55, decay=24, harm=((1, 1.0), (1.5, 0.35), (2.2, 0.2))), t)       # глухой «тук»
        put(click(0.25, f=900, dur=0.04, decay=90), t)
        if last:
            for s_ in (0, 4, 7, 12, 16, 19, 24):
                put(tone(note(s_, 261.63), 2.6, 0.10, decay=1.8), t + 0.03)
        else:
            put(tone(note(scale[j % len(scale)], 392.0), 0.7, 0.12, decay=5.5), t + 0.01)
elif MODE == "sort":
    for e in E:
        fr, kind = e[0], e[1]
        t = tf(fr)
        if kind == "drop":
            c, k_to = e[3], e[4]
            semi = PENTA[c % 5] + 12 * (c // 5) + 2 * (3 - k_to)          # цвет — нота, ниже в пробирке — чуть выше звук
            put(tone(note(semi, 523.25), 0.5, 0.10, decay=9, harm=((1, 1.0), (2.76, 0.35), (5.4, 0.1))), t)   # стеклянный «дзынь»
            put(click(0.12, f=3200, dur=0.02, decay=200), t)
        elif kind == "done":
            for i, s_ in enumerate((0, 4, 7, 12)):
                put(tone(note(s_ + 2 * (e[4] - 1), 523.25), 0.9, 0.07, decay=4), t + 0.05 + 0.05 * i)
        elif kind == "solved":
            for s_ in (0, 4, 7, 12, 16, 19, 24):
                put(tone(note(s_, 261.63), 2.8, 0.10, decay=1.6), t + 0.05)
if "rev" in KW:                                    # обратный ход: мягкий «вжух» на всю длину
    a, b = [float(v) for v in KW["rev"].split("-")]
    t0, t1 = tf(a), tf(b)
    m = int(max(0.1, t1 - t0) * SR)
    x = rng.uniform(-1, 1, m)
    x = np.convolve(x, np.ones(25) / 25, mode="same")
    env = np.sin(np.linspace(0, np.pi, m)) ** 2
    put(0.25 * x * env, t0)
au = au / max(1e-9, np.abs(au).max()) * 0.89
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((au[:int(DUR * SR)] * 32767).astype(np.int16).tobytes())
print("звук", MODE, len(E), "событий", OUT)
