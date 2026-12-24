"""Звук к «стеклянным фруктам» (H89): каждый разрез — стеклянный звон на ноту Carol of the Bells
(«Щедрик», М. Леонтович, 1916, — общественное достояние; аранжировка своя) + короткий хруст стекла,
ломтик ложится — тихий «тинь»; на сильную долю такта — мягкий бас шкатулки (G–F–Es–D), в конце — аккорд соль минор.
python3 fruit_snd.py out/<проба>/events.json out.wav [dur]
Чистый звук: у тонов только нижние призвуки, хруст короткий и в полосе 1,5–7 кГц, без лимитера."""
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
NF = EV["end"]
MELF = next((a for a in sys.argv[3:] if a.endswith(".json")), None)
DARGS = [a for a in sys.argv[3:] if not a.endswith(".json")]
DUR = float(DARGS[0]) if DARGS else NF / FPS
BEAT = 60 / EV["bpm"]
rng = np.random.default_rng(89)
n = int((DUR + 0.05) * SR)
L = np.zeros(n)
R = np.zeros(n)
# соль минор: ostinato B♭ A B♭ G (такты 1–4), выше D C D B♭ (5–6), ещё выше F E♭ F D (7–8)
MOT = [(70, 69, 70, 67)] * 4 + [(74, 72, 74, 70)] * 2 + [(77, 75, 77, 74)] * 2
BASS = [43, 41, 39, 38]
FINAL = (43, 55, 67, 70, 74, 79)
if MELF:                                                # своя мелодия: ноты по разрезам, бас по фруктам, финальный аккорд
    MJ = json.load(open(MELF))
    MOT = [tuple(MJ["notes"][i:i + EV["ncut"]]) for i in range(0, len(MJ["notes"]), EV["ncut"])]
    BASS = MJ.get("bass", BASS)
    FINAL = tuple(MJ.get("final", FINAL))


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def att(t, ms):
    return 0.5 - 0.5 * np.cos(np.pi * np.clip(t / (ms / 1000), 0, 1))


def put(sig, at, pan=0.0):
    i = int(at * SR)
    if i >= n or i < 0:
        return
    m = min(len(sig), n - i)
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
    L[i:i + m] += sig[:m] * gl * 1.41
    R[i:i + m] += sig[:m] * gr * 1.41


def glass(m, vel, ring=1.8):
    """стеклянный колокольчик: основной + 2,0 (октава, тише) + 2,76 и 5,4 (стекло, быстро гаснут)"""
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.4)
    s += 0.30 * np.sin(2 * np.pi * 2.0 * f * t + 0.4) * np.exp(-t * 4.0)
    if 2.76 * f < 9000:
        s += 0.20 * np.sin(2 * np.pi * 2.76 * f * t + 1.1) * np.exp(-t * 9.0)
    if 5.4 * f < 9500:
        s += 0.10 * np.sin(2 * np.pi * 5.4 * f * t + 2.0) * np.exp(-t * 22.0)
    s *= att(t, 1.5) * np.clip((ring - t) / 0.3, 0, 1)
    return vel * s


SOS_CR = butter(4, [1500, 7000], btype="band", fs=SR, output="sos")


def crunch(vel, dur=0.05):
    """хруст стекла под ножом: 5–8 коротких щелчков-«зёрен» в полосе 1,5–7 кГц, всего ~50 мс"""
    m = int((dur + 0.03) * SR)
    s = np.zeros(m)
    for _ in range(rng.integers(5, 9)):
        i = int(rng.uniform(0, dur) * SR)
        k = int(rng.uniform(0.002, 0.006) * SR)
        g = rng.uniform(-1, 1, k) * np.hanning(k) * rng.uniform(0.4, 1.0)
        s[i:i + k] += g[:m - i]
    s = sosfiltfilt(SOS_CR, s)
    return vel * s / (np.abs(s).max() + 1e-9)


def tink(vel):
    f = rng.uniform(2600, 3600)
    t = np.arange(int(0.25 * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 30) + 0.4 * np.sin(2 * np.pi * 1.6 * f * t) * np.exp(-t * 45)
    return vel * s * att(t, 1)


def bass(m, vel, ring=1.6):
    f = hz(m)
    t = np.arange(int(ring * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 1.6) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 3.0)
    return vel * s * att(t, 6) * np.clip((ring - t) / 0.3, 0, 1)


ev = EV["events"]
for j, (hf, fn, k, land) in enumerate(ev):
    bar, kk = divmod(j, EV["ncut"])
    t = hf / FPS
    note = MOT[bar % len(MOT)][kk % len(MOT[bar % len(MOT)])]
    pan = ((kk / 3) - 0.5) * 0.5
    put(glass(note, 0.42 if kk == 0 else 0.36), t, pan)
    put(glass(note + 12, 0.07, 1.0), t + 0.004, -pan)      # лёгкий блеск октавой выше
    put(crunch(0.10), t - 0.010, pan * 0.5)
    put(tink(0.05), land / FPS, -pan)
    if kk == 0:
        put(bass(BASS[bar % len(BASS)], 0.30), t)
        put(bass(BASS[bar % len(BASS)] + 12, 0.10), t + 0.003)
# финал: аккорд соль минор на сильную долю следующего такта
t_end = (ev[-1][0] / FPS) + BEAT * 1.0
for m, v in zip(FINAL, (0.30, 0.16, 0.26, 0.22, 0.20, 0.14)):
    put(glass(m, v, 3.0) if m > 50 else bass(m, v, 3.0), t_end + (0.012 if m > 60 else 0), 0.0)
# зал: короткий мягкий хвост
tt = np.arange(int(1.4 * SR)) / SR
ir = rng.normal(0, 1, len(tt)) * np.exp(-tt * 4.5)
ir = sosfiltfilt(butter(2, 6000, fs=SR, output="sos"), ir)
ir /= np.abs(ir).sum() ** 0.5 * 9
L2 = L + 0.22 * fftconvolve(L, ir)[:n]
R2 = R + 0.22 * fftconvolve(R, ir[::-1] * 0.98)[:n]
st = np.stack([L2, R2], 1)
st *= 0.7 / (np.abs(st).max() + 1e-9)
fade = int(0.4 * SR)
st[-fade:] *= np.linspace(1, 0, fade)[:, None]
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((st * 32767).astype(np.int16).tobytes())
print("ок", OUT, round(DUR, 2), "с")
