"""snd_choice.py — звук для ролика «Какой звук лучше? 1–4» (H82): у каждого шара свой звук удара.
python3 snd_choice.py out.wav DUR t1,t2,t3,t4 REW0 REW1
  DUR — длина ролика, t1..t4 — моменты ударов (с), REW0..REW1 — обратная сборка (шары собираются).
1 — хрусталь (высокий звон + осколки), 2 — колокол (низкий, долгий), 3 — лёд (хруст), 4 — шкатулка (аккорд-арпеджио).
"""
import sys
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(82)


def t_(dur):
    return np.arange(int(dur * SR)) / SR


def noise_band(dur, lo, hi, decay):
    n = rng.standard_normal(int(dur * SR))
    F = np.fft.rfft(n)
    f = np.fft.rfftfreq(len(n), 1 / SR)
    F[(f < lo) | (f > hi)] = 0
    x = np.fft.irfft(F, len(n))
    x /= np.max(np.abs(x)) + 1e-9
    return x * np.exp(-t_(dur) / decay)


def partial(f, dur, tau, amp=1.0, det=0.0):
    tt = t_(dur)
    return amp * np.sin(2 * np.pi * f * (1 + det) * tt) * np.exp(-tt / tau) * np.minimum(1, tt * 2000)


def put(buf, sig, at):
    s = int(at * SR)
    if 0 <= s < len(buf):
        buf[s:s + len(sig)] += sig[:len(buf) - s]


def norm(x, peak=0.9):
    return x / (np.max(np.abs(x)) + 1e-9) * peak


def crystal():
    x = np.zeros(int(1.6 * SR))
    put(x, 0.9 * noise_band(0.12, 3000, 11000, 0.025), 0)
    for f, tau, a in ((2637, 0.9, 1.0), (3951, 0.7, 0.7), (5274, 0.5, 0.55), (6645, 0.38, 0.4), (8372, 0.28, 0.3)):
        put(x, partial(f, 1.5, tau, a * 0.35, rng.uniform(-0.002, 0.002)), 0.002)
    for k in range(28):                            # осколки звенят, разлетаясь
        at = 0.04 + rng.exponential(0.22)
        if at < 1.2:
            put(x, partial(rng.uniform(3200, 8500), 0.15, rng.uniform(0.03, 0.08), 0.25 * np.exp(-at * 1.8)), at)
    return norm(x, 0.8)


def bell():
    x = np.zeros(int(2.6 * SR))
    tt = t_(0.18)
    put(x, 0.8 * np.sin(2 * np.pi * 78 * tt) * np.exp(-tt / 0.06), 0)
    put(x, 0.4 * noise_band(0.1, 900, 4500, 0.03), 0)
    f0 = 392.0
    for r, tau, a in ((0.5, 2.4, 0.6), (1.0, 1.9, 1.0), (1.183, 1.5, 0.55), (1.506, 1.2, 0.45), (2.0, 0.9, 0.35), (2.514, 0.7, 0.25), (2.662, 0.6, 0.2), (3.011, 0.45, 0.15)):
        put(x, partial(f0 * r, 2.5, tau, a * 0.35, rng.uniform(-0.0015, 0.0015)), 0.003)
    for k in range(10):
        at = 0.05 + rng.exponential(0.25)
        if at < 1.0:
            put(x, partial(rng.uniform(1500, 3500), 0.12, 0.05, 0.12 * np.exp(-at * 2)), at)
    return norm(x, 0.8)


def ice():
    x = np.zeros(int(1.0 * SR))
    tt = t_(0.2)
    put(x, 0.6 * np.sin(2 * np.pi * 118 * tt) * np.exp(-tt / 0.05), 0)
    for k in range(520):                           # плотный хруст: сотни коротких щелчков
        at = rng.exponential(0.11)
        if at < 0.7:
            put(x, noise_band(0.006, rng.uniform(700, 2500), rng.uniform(3000, 7000), 0.0015) * 0.55 * np.exp(-at * 4.5) * rng.uniform(0.3, 1.0), at)
    for k in range(8):
        at = rng.uniform(0.05, 0.5)
        put(x, partial(rng.uniform(4000, 7500), 0.08, 0.02, 0.15), at)
    x = np.tanh(2.2 * norm(x, 1.0)) / np.tanh(2.2)    # хруст плотнее и громче (иначе тише остальных на 3–4 дБ)
    return norm(x, 0.8)


def musicbox():
    x = np.zeros(int(2.2 * SR))
    put(x, 0.5 * noise_band(0.05, 1500, 8000, 0.012), 0)
    for i, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):   # до-ми-соль-до: волшебное арпеджио
        tt = t_(1.6)
        tone = (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(2 * np.pi * 4 * f * tt) + 0.08 * np.sin(2 * np.pi * 2 * f * tt))
        env = np.exp(-tt / 0.7) * np.minimum(1, tt * 900)
        put(x, 0.32 * tone * env, 0.012 + i * 0.085)
    for k in range(14):                            # искорки
        at = 0.1 + rng.uniform(0, 0.9)
        put(x, partial(rng.uniform(4000, 9000), 0.1, 0.03, 0.08), at)
    return norm(x, 0.8)


def rebuild(dur):
    x = np.zeros(int((dur + 0.6) * SR))
    n = int(dur * SR)
    w = rng.standard_normal(n)
    F = np.fft.rfft(w)
    f = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-((np.log(f + 1) - np.log(2500)) ** 2) / 1.2)
    w = np.fft.irfft(F, n)
    w /= np.max(np.abs(w)) + 1e-9
    env = (np.arange(n) / n) ** 2.2                # нарастающий «вдох»
    put(x, 0.35 * w * env, 0)
    for k in range(22):                            # обратные звоночки — осколки летят обратно
        at = dur * (1 - rng.exponential(0.25)) if True else 0
        if 0 < at < dur:
            p = partial(rng.uniform(2500, 7000), 0.12, 0.05, 0.15)[::-1]
            put(x, p, max(0.0, at - 0.12))
    tt = t_(0.9)
    put(x, 0.35 * np.sin(2 * np.pi * 2093 * tt) * np.exp(-tt / 0.35) * np.minimum(1, tt * 900), dur)   # «дзинь» — все целы
    return x


def main():
    out, dur = sys.argv[1], float(sys.argv[2])
    ts = [float(v) for v in sys.argv[3].split(",")]
    r0, r1 = float(sys.argv[4]), float(sys.argv[5])
    buf = np.zeros(int((dur + 0.1) * SR))
    for t, fn, g in zip(ts, (crystal, bell, ice, musicbox), (1.0, 0.95, 1.0, 0.78)):
        put(buf, g * fn(), t)
    put(buf, rebuild(r1 - r0), r0)
    buf = buf[:int(dur * SR)]
    fade = int(0.02 * SR)
    buf[-fade:] *= np.linspace(1, 0, fade)
    buf = norm(buf, 0.92)
    st = np.stack([buf, buf], 1)
    with wave.open(out, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((st * 32767).astype(np.int16).tobytes())
    print("звук", out, f"{dur:.2f} с, удары {ts}, сборка {r0:.2f}–{r1:.2f}")


if __name__ == "__main__":
    main()
