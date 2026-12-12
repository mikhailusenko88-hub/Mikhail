"""Петля «11 ёлочных шаров разбиваются по одному и играют Jingle Bells → осколки собираются обратно» (H58, seq=1).
python3 seq_orn.py out.mp4 pos.npz F0 seg1,seg2,… S END fimp1,fimp2,… [hold=8] [speed=2.6] [db=1]
  F0   — номер кадра, с которого начинается первый отрезок (отрезки идут подряд: seg.mp4 или f_*.jpg);
  S    — первый кадр ролика (первый шар уже летит), END — последний кадр «вперёд»;
  fimp — кадры касания (дробные, из pos.npz: центр шара опустился на радиус).
Порядок: S…END вперёд → пауза hold кадров → обратно END…S (сначала медленно, в середине быстро, к концу снова медленно) → снова S.
Звук: удары из pos.npz (sound3d) + шкатулка Jingle Bells (music_xmas, нота точно на удар);
на обратном ходе — тот же звон осколков задом наперёд и сжатый по скорости, перед сборкой каждого шара — нота задом наперёд."""
import math
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np
from scipy.signal import fftconvolve

HERE = os.path.dirname(os.path.abspath(__file__))
OUTF, POS, F0 = sys.argv[1], sys.argv[2], int(sys.argv[3])
SEGS = sys.argv[4].split(",")
S, END = int(sys.argv[5]), int(sys.argv[6])
FIMP = [float(v) for v in sys.argv[7].split(",")]               # кадры касания (дробные — по pos.npz)
KV = dict(a.split("=", 1) for a in sys.argv[8:])
HOLD = int(KV.get("hold", "8"))
SPEED = float(KV.get("speed", "2.6"))
DB = float(KV.get("db", "1"))
FPS, SR = 30, 44100
tmp = tempfile.mkdtemp(prefix="seqorn_")

# ---------------------------------------------------------------- кадры
src = []
for nm in SEGS:
    d0 = os.path.join("out", nm)
    if os.path.exists(os.path.join(d0, "seg.mp4")):
        d = os.path.join(tmp, "s_" + nm)
        os.makedirs(d)
        subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(d0, "seg.mp4"), os.path.join(d, "%04d.png")], check=True)
        src += [os.path.join(d, f) for f in sorted(os.listdir(d))]
    else:
        src += [os.path.abspath(os.path.join(d0, f)) for f in sorted(os.listdir(d0)) if f.startswith("f_") and f.endswith(".jpg")]
FR = {F0 + i: p for i, p in enumerate(src)}
assert S in FR and END in FR, (S, END, min(FR), max(FR))

R = max(10, round((END - S) / SPEED))
u = (np.arange(R) + 1) / R
if KV.get("ease") == "fast":                                    # сборка сразу: разгон за ~8% хода, дальше плавное торможение (Михаил: «быстрее начал собираться»)
    VEL = np.minimum(1.0, u / 0.08) * (1 - u + 1e-3) ** 1.3
else:
    VEL = 1 - np.cos(2 * np.pi * u)                                # скорость 0 → максимум → 0
ease = np.cumsum(VEL) / VEL.sum()
rew = END - (END - S) * ease                                    # кадр-источник на каждом кадре обратного хода
seq = list(range(S, END + 1)) + [END] * HOLD + [int(round(v)) for v in rew[:-1]]
NF = len(seq)
T = NF / FPS
T_FWD = (END - S + 1) / FPS
T_REW0 = T_FWD + HOLD / FPS
sd = os.path.join(tmp, "seq")
os.makedirs(sd)
conv = {}
for i, f in enumerate(seq):
    p = FR[f]
    if p.endswith(".jpg"):
        if p not in conv:
            q = os.path.join(tmp, f"j{len(conv):04d}.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, q], check=True)
            conv[p] = q
        p = conv[p]
    os.symlink(p, os.path.join(sd, f"{i:05d}.png"))
vid = os.path.join(tmp, "v.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(sd, "%05d.png"),
                "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", vid], check=True)
print(f"кадров {NF} ({T:.2f} с): вперёд {END - S + 1}, пауза {HOLD}, назад {R - 1}")

# ---------------------------------------------------------------- звук ударов (без «телепорта» шаров со стоянки на место)
d = dict(np.load(POS))
pos = d["pos"].astype(np.float32)
jump = np.linalg.norm(np.diff(pos, axis=0), axis=2) > 0.5       # кадр, где шар со стоянки встал на место
for i in np.where(jump.any(0))[0]:
    k = np.where(jump[:, i])[0][-1]
    pos[:k + 1, i] = pos[k + 1, i]
d["pos"] = pos.astype(np.float16)
pos_c = os.path.join(tmp, "pos_c.npz")
np.savez_compressed(pos_c, **d)
sfx_p = os.path.join(tmp, "sfx.wav")
subprocess.run(["python3", os.path.join(HERE, "sound3d.py"), pos_c, sfx_p, f"{(S + 0.01) / FPS:.4f}", f"{T_FWD:.4f}"], check=True,
               env=dict(os.environ, GTS="1", TH=KV.get("th", "0.2")))


def read(p):
    w = wave.open(p)
    ch = w.getnchannels()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(float) / 32767
    return np.repeat(x, 2, 1) if ch == 1 else x


def write(p, x):
    with wave.open(p, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


n = int((T + 0.05) * SR)
sfx_f = read(sfx_p)
SFX = np.zeros((n, 2))
m_ = min(len(sfx_f), int(T_FWD * SR))
SFX[:m_] = sfx_f[:m_]
MUS = np.zeros((n, 2))


def t_rew(f):
    """когда на обратном ходе показывается кадр f"""
    j = int(np.argmin(np.abs(rew - f)))
    return T_REW0 + j / FPS, max(0.4, (END - S) / R * VEL[j] / VEL.mean())


def add(buf, sig, at, g=1.0):
    i = int(at * SR)
    if i < 0:
        sig, i = sig[-i:], 0
    m = min(len(sig), n - i)
    if m > 0:
        buf[i:i + m] += g * sig[:m]


def tine(m, vel, ring=0.9):
    f = 440.0 * 2 ** ((m - 69) / 12)
    t = np.arange(int(ring * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.6) + 0.18 * np.sin(4 * np.pi * f * t + 0.7) * np.exp(-t * 5)
    s *= np.minimum(1, t / 0.003) * np.clip((ring - t) / 0.15, 0, 1)
    return vel * np.stack([s, s], 1)


MEL = [int(v) for v in KV.get("mel", "76,76,76,76,76,76,76,79,72,74,76").split(",")]   # по умолчанию E E E | E E E | E G C. D | E
for k, fi in enumerate(FIMP):
    t_imp = (fi - S) / FPS
    if t_imp < 0:
        continue
    tr, v = t_rew(fi)
    a, b = int(max(0, t_imp - 0.04) * SR), int((t_imp + 0.5) * SR)
    sn = sfx_f[a:b][::-1]                                       # звон осколков задом наперёд, сжат по скорости обратного хода
    L_ = max(8, int(len(sn) / v))
    xi = np.linspace(0, len(sn) - 1, L_)
    sn = np.stack([np.interp(xi, np.arange(len(sn)), sn[:, c]) for c in range(2)], 1)
    add(SFX, sn, tr - len(sn) / SR + 0.01, 0.55)
    tn = tine(MEL[k % len(MEL)] + 12, 0.16, 0.7)[::-1]          # нота задом наперёд — «втягивается» в собранный шар
    add(MUS, tn, tr - len(tn) / SR + 0.02)

# ---------------------------------------------------------------- шкатулка вперёд: нота точно на удар
mus_p = os.path.join(tmp, "mus.wav")
BEATS = [float(v) for v in KV.get("beats", "0,1,2,4,5,6,8,9,10,11.5,12").split(",")]
k_, b_ = np.polyfit(BEATS, FIMP, 1)                             # ровная сетка нот, ближайшая ко всем касаниям (шары падают на кучу — касание раньше)
print("ноты против касаний, кадры:", [round(b_ + k_ * bt - fi, 2) for bt, fi in zip(BEATS, FIMP)])
st = (b_ - S) / FPS
land = (b_ + BEATS[-1] * k_ - S) / FPS
subprocess.run(["python3", os.path.join(HERE, KV.get("music", "music_xmas.py")), mus_p, f"{T_REW0 + 0.9:.3f}", f"{land:.4f}", f"{st:.4f}"], check=True)
mf = read(mus_p)
MUS[:min(n, len(mf))] += mf[:n]
# лёгкий зал на обратном ходе (вперёд зал уже есть у шкатулки)
rng = np.random.default_rng(4)
ir_t = np.arange(int(1.0 * SR)) / SR
ir = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t * 6.9 / 0.8)
ir /= np.sqrt(np.sum(ir ** 2))
i0 = int(T_REW0 * SR)
for c in range(2):
    SFX[i0:, c] += 0.12 * fftconvolve(SFX[i0:, c], ir)[:n - i0]
sfx_full, mus_full = os.path.join(tmp, "sfx_full.wav"), os.path.join(tmp, "mus_full.wav")
write(sfx_full, SFX / (np.abs(SFX).max() + 1e-9) * 0.9)
write(mus_full, MUS / (np.abs(MUS).max() + 1e-9) * 0.9)
mix = os.path.join(tmp, "a.wav")
subprocess.run(["python3", os.path.join(HERE, "mix_music.py"), sfx_full, mus_full, mix, str(DB)], check=True)
enc = os.path.join(os.path.dirname(HERE), "ear", "studio", "enc.py")
a_m4a = os.path.join(tmp, "a.m4a")
if os.path.exists(enc):
    subprocess.run(["python3", enc, mix, a_m4a], check=True)
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mix, "-c:a", "aac", "-b:a", "256k", a_m4a], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", a_m4a, "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest",
                "-movflags", "+faststart", OUTF], check=True)
print("готово", OUTF, f"{T:.2f} с", "звук", mix)
