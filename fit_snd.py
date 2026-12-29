"""Звук петли perfect fit (H91): каждый кусочек садится — щелчок/стук + нота восходящей гаммы; у плиток — тихое «шшш» скольжения.
Звук бесшовный: считаются два круга подряд, берётся второй (хвосты последних нот переходят в начало).
python3 fit_snd.py out/<проба>/events.json out.wav"""
import json
import math
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve

SR = 44100
EV = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
FPS = 30
T = EV["loop"] / FPS
MODE = EV["mode"]
rng = np.random.default_rng(91)
n = int(2 * T * SR) + SR
L = np.zeros(n)
R = np.zeros(n)
SCALE = [72, 74, 76, 79, 81, 84, 86, 88]               # до мажор пентатоника вверх
if MODE == "digits":
    SCALE = [67, 72, 76, 79]                           # соль — до — ми — соль: «фанфара» к последней цифре
if MODE == "flutes":
    SCALE = [76, 79, 81, 84, 86, 88]                   # бокалы: звон повыше, пентатоника вверх
if MODE == "dice":
    SCALE = [72, 74, 76, 79, 81, 84]                   # кости: до мажор пентатоника вверх, 1…6
if MODE == "bricks":
    SCALE = [72, 74, 76, 79, 81, 84, 86, 88]           # кирпичики: шкатулка, пентатоника вверх по кругу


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


def note(m, vel, ring=1.3, kind="glass"):
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    if kind == "glass":                                 # стеклянный звон
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.0) + 0.25 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 10)
    elif kind == "marimba":                             # деревянная маримба
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 6.0) + 0.3 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 25)
    else:                                               # шкатулка
        s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2) + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 14)
    return vel * s * att(t, 2) * np.clip((ring - t) / 0.25, 0, 1)


def click(vel, f0=2800, dur=0.03):
    """щелчок «встал на место»: две короткие затухающие синусоиды, без шума"""
    t = np.arange(int(dur * SR)) / SR
    s = np.sin(2 * np.pi * f0 * t) * np.exp(-t * 180) + 0.6 * np.sin(2 * np.pi * f0 * 1.7 * t + 1) * np.exp(-t * 260)
    return vel * s * att(t, 0.5)


def thud(vel, f0=110, dur=0.18):
    t = np.arange(int(dur * SR)) / SR
    fr = f0 * (1 + 0.6 * np.exp(-t * 40))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 22)
    return vel * s * att(t, 1)


SOS_SL = butter(2, [500, 2200], btype="band", fs=SR, output="sos")
SOS_POP = butter(2, [250, 1800], btype="band", fs=SR, output="sos")
SOS_FZ = butter(2, 5000, btype="high", fs=SR, output="sos")


def crystal(m, vel, ring=1.8):
    """хрустальный бокал: основной тон с медленными биениями + неровные верхние призвуки"""
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    s = (np.sin(2 * np.pi * f * t) + 0.8 * np.sin(2 * np.pi * f * 1.0035 * t)) * np.exp(-t * 2.4) * 0.55
    s += 0.22 * np.sin(2 * np.pi * 2.32 * f * t) * np.exp(-t * 7) + 0.10 * np.sin(2 * np.pi * 4.15 * f * t) * np.exp(-t * 16)
    return vel * s * att(t, 1.5) * np.clip((ring - t) / 0.3, 0, 1)


def pop(vel):
    """хлопок пробки: короткий шумовой удар + низкий «пом» с падающей высотой"""
    dur = 0.12
    t = np.arange(int(dur * SR)) / SR
    nz = sosfiltfilt(SOS_POP, np.random.default_rng(7).normal(0, 1, len(t)))
    nz = nz / (np.abs(nz).max() + 1e-9) * np.exp(-t * 90)
    fr = 520 * np.exp(-t * 18) + 160
    tone = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 35)
    return vel * (0.7 * nz + 0.6 * tone) * att(t, 0.4)


def fizz(vel, dur):
    """шипение пузырьков: редкие тихие щелчки сверху, затухают"""
    m = int(dur * SR)
    g = np.random.default_rng(11)
    s = np.zeros(m)
    for _ in range(int(dur * 260)):
        j = int(g.uniform(0, 1) ** 1.6 * (m - 200))
        s[j:j + 60] += g.uniform(0.3, 1.0) * np.exp(-np.arange(60) / 9.0) * g.choice([-1, 1])
    s = sosfiltfilt(SOS_FZ, s)
    env = np.exp(-np.arange(m) / SR * 2.2) * att(np.arange(m) / SR, 30)
    return vel * s / (np.abs(s).max() + 1e-9) * env


def slide(vel, dur):
    m = int(dur * SR)
    s = sosfiltfilt(SOS_SL, rng.normal(0, 1, m))
    env = np.sin(np.linspace(0, np.pi, m)) ** 1.5
    return vel * s / (np.abs(s).max() + 1e-9) * env


for rep in (0, 1):
    for tr, i in EV.get("rolls", []):                   # кость перекатилась на ребро: тихий стеклянный «ток» о камень
        t = rep * T + tr / FPS
        pan = 0.45 * (-1 if i % 2 == 0 else 1)
        put(click(0.06, 3300 + 150 * (i % 3), 0.012), t, pan)
        put(thud(0.07, 230, 0.05), t, pan)
    for tl, i in EV["events"]:
        t = rep * T + tl / FPS
        pan = 0.35 * (1 if i % 2 else -1) if MODE == "tiles" else 0.25 * ((i % 2) * 2 - 1)
        m = SCALE[i % len(SCALE)]
        if MODE == "tiles":
            put(slide(0.035, 0.4), t - 0.42, pan)
            put(click(0.30), t, pan)
            put(note(m, 0.30, kind="glass"), t + 0.004, pan * 0.5)
        elif MODE == "gifts":
            put(thud(0.45, 95), t, pan)
            put(click(0.10, 1800), t + 0.002, pan)
            put(note(m, 0.28, kind="box"), t + 0.01, pan * 0.5)
        elif MODE == "orn":                             # стеклянный шар сел в ячейку: «тук» о бархат, звон, тихий второй звон на отскоке
            put(thud(0.22, 160, 0.10), t, pan)
            put(click(0.16, 3600, 0.02), t + 0.001, pan)
            put(note(m, 0.30, ring=1.6, kind="glass"), t + 0.004, pan * 0.5)
            put(click(0.05, 4200, 0.015), t + 8 / FPS, pan)
            put(note(m + 12, 0.05, ring=0.6, kind="glass"), t + 8 / FPS, pan * 0.5)
            if i == EV["n"] - 1:                        # коробка полная — тихий аккорд и искорки на время переезда камеры
                for dm, v in ((0, 0.10), (4, 0.08), (7, 0.08), (12, 0.06)):
                    put(note(72 + dm, v, ring=2.0, kind="glass"), t + 0.30 + dm * 0.004, 0.0)
                srng = np.random.default_rng(88)
                for j in range(7):
                    put(note(int(srng.choice([84, 86, 88, 91, 93, 96])), float(srng.uniform(0.03, 0.06)), ring=1.0, kind="glass"),
                        t + 0.6 + j * 0.24 + float(srng.uniform(-0.04, 0.04)), float(srng.uniform(-0.6, 0.6)))
        elif MODE == "digits":                          # золотая цифра встала в прорезь: короткий «вжик» вращения, металлический щелчок, нота
            put(slide(0.03, 0.45), t - 0.48, pan)
            put(thud(0.30, 120, 0.12), t, pan)
            put(click(0.22, 2400, 0.03), t + 0.002, pan)
            put(note(m, 0.32, ring=1.6, kind="box"), t + 0.01, pan * 0.5)
            if i == EV["n"] - 1:                        # последняя цифра — аккорд
                for dm, v in ((0, 0.16), (4, 0.13), (7, 0.13), (12, 0.10)):
                    put(note(60 + dm + 12, v, ring=2.2, kind="glass"), t + 0.06 + dm * 0.004, 0.0)
                srng = np.random.default_rng(2027)          # искорки после аккорда (одинаковые в обоих кругах)
                for j in range(9):
                    put(note(int(srng.choice([84, 86, 88, 91, 93, 96])), float(srng.uniform(0.035, 0.07)), ring=1.0, kind="glass"),
                        t + 0.45 + j * 0.22 + float(srng.uniform(-0.04, 0.04)), float(srng.uniform(-0.6, 0.6)))
        elif MODE == "flutes":                          # бокал лёг в бархат: мягкий «тук», хрустальный звон с биениями
            put(thud(0.18, 150, 0.09), t, pan)
            put(click(0.10, 3800, 0.015), t + 0.001, pan)
            put(crystal(m, 0.30), t + 0.004, pan * 0.5)
            if i == EV["n"] - 1:                        # футляр полон: хлопок пробки, шипение и аккорд на переезде камеры
                put(pop(0.55), t + 0.32, 0.15)
                put(fizz(0.05, 1.6), t + 0.36, 0.0)
                for dm, v in ((0, 0.09), (4, 0.07), (7, 0.07), (12, 0.06)):
                    put(crystal(72 + dm, v, ring=2.0), t + 0.42 + dm * 0.004, 0.0)
        elif MODE == "dice":                            # кость упала в гнездо: «клак» о дно, стеклянная нота
            put(thud(0.26, 130, 0.11), t, pan)
            put(click(0.18, 2900, 0.02), t + 0.001, pan)
            put(note(m, 0.30, ring=1.5, kind="glass"), t + 0.004, pan * 0.5)
            put(click(0.04, 3800, 0.012), t + 3 / FPS, pan)
            if i == EV["n"] - 1:                        # все шесть на месте — аккорд и искорки на переезде камеры
                for dm, v in ((0, 0.10), (4, 0.08), (7, 0.08), (12, 0.06)):
                    put(note(72 + dm, v, ring=2.0, kind="glass"), t + 0.30 + dm * 0.004, 0.0)
                srng = np.random.default_rng(66)
                for j in range(6):
                    put(note(int(srng.choice([84, 86, 88, 91, 93, 96])), float(srng.uniform(0.03, 0.06)), ring=1.0, kind="glass"),
                        t + 0.6 + j * 0.22 + float(srng.uniform(-0.04, 0.04)), float(srng.uniform(-0.6, 0.6)))
        elif MODE == "bricks":                          # пластиковый кирпичик: «ток» о дно, отскок потише, щелчок «встал на место» + нота шкатулки
            b1, b2 = EV.get("b", [8, 5])
            put(click(0.09, 2100, 0.018), t, pan)
            put(thud(0.07, 220, 0.05), t, pan)
            put(click(0.045, 2400, 0.014), t + b1 / FPS, pan)
            put(click(0.22, 3300, 0.022), t + (b1 + b2) / FPS, pan)
            put(note(m, 0.15 if EV["n"] <= 60 else 0.08, ring=0.9, kind="box"), t + (b1 + b2) / FPS + 0.003, pan * 0.5)   # много кирпичиков — ноты тише
            if i == EV["n"] - 1:                        # надпись собрана — аккорд и искорки на переезде камеры
                ta = t + (b1 + b2) / FPS
                for dm, v in ((0, 0.12), (4, 0.10), (7, 0.10), (12, 0.08)):
                    put(note(72 + dm, v, ring=2.0, kind="glass"), ta + 0.10 + dm * 0.004, 0.0)
                srng = np.random.default_rng(2027)
                for j in range(6):
                    put(note(int(srng.choice([84, 86, 88, 91, 93, 96])), float(srng.uniform(0.03, 0.06)), ring=1.0, kind="glass"),
                        ta + 0.4 + j * 0.2 + float(srng.uniform(-0.04, 0.04)), float(srng.uniform(-0.6, 0.6)))
        else:
            put(thud(0.35, 140, 0.12), t, pan)
            put(note(m - 12, 0.30, kind="marimba"), t + 0.006, pan * 0.5)
st = np.stack([L, R], 1)
tt = np.arange(int(1.0 * SR)) / SR                     # короткий зал
ir = rng.normal(0, 1, len(tt)) * np.exp(-tt * 7)
ir = sosfiltfilt(butter(2, 5000, fs=SR, output="sos"), ir)
ir /= np.sqrt(np.sum(ir ** 2)) * 6
for c in range(2):
    st[:, c] = st[:, c] + 0.5 * fftconvolve(st[:, c], ir)[:n]
seg = st[int(T * SR):int(2 * T * SR)]
seg *= 0.7 / (np.abs(seg).max() + 1e-9)
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((seg * 32767).astype(np.int16).tobytes())
print("ок", OUT, round(T, 2), "с")
