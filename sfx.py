"""Свои звуки для проб форматов (numpy, без чужих записей): тик, нарастание, «дзынь», «вжух», гул, фон."""
import numpy as np

SR = 44100


def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))


def tick(vol=0.35):
    n = int(0.05 * SR)
    rng = np.random.default_rng(1)
    x = rng.standard_normal(n) * _env(n, 0.0005, 0.006)
    x += 0.6 * np.sin(2 * np.pi * 2400 * np.arange(n) / SR) * _env(n, 0.0005, 0.01)
    return vol * x / np.abs(x).max()


def ding(f0=880, dur=1.6, vol=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t * d) for m, a, d in
            [(1, 1, 2.2), (2.01, 0.45, 3.5), (3.03, 0.25, 5), (4.2, 0.12, 7)])
    return vol * x * np.minimum(1, t / 0.003) / np.abs(x).max()


def whoosh(dur=0.7, vol=0.45, up=True):
    n = int(dur * SR)
    rng = np.random.default_rng(7)
    x = rng.standard_normal(n)
    t = np.linspace(0, 1, n)
    out = np.zeros(n)
    # полосовой «вжух»: скользящее среднее разной длины
    for k, w in enumerate((3, 6, 12, 24)):
        y = np.convolve(x, np.ones(w) / w, mode="same")
        out += y * (t if up else 1 - t) ** (0.5 + k * 0.3)
    env = np.sin(np.pi * t) ** 1.5
    out *= env
    return vol * out / np.abs(out).max()


def riser(dur=3.0, vol=0.22, f0=180, f1=720):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
    trem = 0.75 + 0.25 * np.sin(2 * np.pi * (4 + 8 * t / dur) * t)
    return vol * x * trem * (t / dur) ** 1.4 / 1.45


def rumble(dur=2.0, vol=0.4):
    n = int(dur * SR)
    rng = np.random.default_rng(3)
    x = np.convolve(rng.standard_normal(n), np.ones(200) / 200, mode="same")
    t = np.arange(n) / SR
    x += 0.5 * np.sin(2 * np.pi * 45 * t)
    x *= np.minimum(1, t / 0.05) * np.exp(-t / (dur * 0.45))
    return vol * x / np.abs(x).max()


def pad(dur, vol=0.12, chord=(220.0, 277.18, 329.63), seed=0):
    """Тихий фон: аккорд из мягких синусов с медленным «дыханием»."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, f in enumerate(chord):
        for det in (-0.6, 0.6):
            x += np.sin(2 * np.pi * (f + det) * t + k) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t + k))
    x *= np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / 1.0)
    return vol * x / np.abs(x).max()


def mix(total, parts):
    """parts: [(t_start, signal)] -> стерео float32."""
    n = int(total * SR)
    out = np.zeros(n)
    for t0, s in parts:
        i = int(t0 * SR)
        if i >= n:
            continue
        m = min(len(s), n - i)
        out[i:i + m] += s[:m]
    peak = np.abs(out).max() or 1
    out = out / peak * 0.89
    return np.stack([out, out], 1).astype(np.float32)


def save_wav(path, st):
    import wave
    a = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(a.tobytes())
