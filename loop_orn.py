"""Петля «шар разбился → волна нового цвета → собрался другим → поворот → снова» (H52).
python3 loop_orn.py out.mp4 pos.npz N A=a01,a02,… B=b01,… SW=s01 PA=pa1 PB=pb1 [music=1]
  A, B   — отрезки кадров 1…N шара A и шара B (рендер state=A / state=B), по порядку;
  SW     — отрезок волны смены цвета A → B на кадре N (sweep=K:N);
  PA, PB — повороты целого шара A и B в кадре 1 (spin=S:deg).
Порядок: A вперёд → волна → B назад (собирается) → поворот B → B вперёд → волна назад → A назад → поворот A → (снова A вперёд).
Звук: удары из pos.npz (sound3d), при сборке — тот же звук задом наперёд, на волне — перебор шкатулки."""
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np
from scipy.signal import fftconvolve

HERE = os.path.dirname(os.path.abspath(__file__))
OUTF, POS, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
KV = dict(a.split("=", 1) for a in sys.argv[4:])
FPS, SR = 30, 44100
tmp = tempfile.mkdtemp(prefix="loop_")


def frames_of(names, tag):
    out = []
    for nm in names.split(","):
        src = os.path.join("out", nm)
        if not os.path.exists(os.path.join(src, "seg.mp4")):          # волна и поворот приходят кадрами jpg (без range= машина не склеивает)
            out += [os.path.abspath(os.path.join(src, f)) for f in sorted(os.listdir(src)) if f.startswith("f_") and f.endswith(".jpg")]
            continue
        d = os.path.join(tmp, f"{tag}_{nm}")
        os.makedirs(d)
        subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(src, "seg.mp4"), os.path.join(d, "%04d.png")], check=True)
        out += [os.path.join(d, f) for f in sorted(os.listdir(d))]
    return out


A = frames_of(KV["A"], "A")
B = frames_of(KV["B"], "B")
SW = frames_of(KV["SW"], "S")
PA = frames_of(KV["PA"], "PA")
PB = frames_of(KV["PB"], "PB")
assert len(A) == N and len(B) == N, (len(A), len(B), N)
seq = A + SW + B[::-1] + PB + B + SW[::-1] + A[::-1] + PA            # начинается с падения — удар уже на 0,5 с
parts = [("fwd", N), ("sweep", len(SW)), ("rev", N), ("spin", len(PB)), ("fwd", N), ("sweep", len(SW)), ("rev", N), ("spin", len(PA))]
sd = os.path.join(tmp, "seq")
os.makedirs(sd)
conv = {}
for i, p in enumerate(seq):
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
T = len(seq) / FPS
print(f"кадров {len(seq)}, {T:.2f} с; части: {parts}")

# ---------------------------------------------------------------- звук
sfx_p = os.path.join(tmp, "sfx.wav")
subprocess.run(["python3", os.path.join(HERE, "sound3d.py"), POS, sfx_p, "0", f"{N / FPS:.4f}"], check=True)
w = wave.open(sfx_p)
ch = w.getnchannels()
sfx = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(float).mean(1) / 32767
L = int(N / FPS * SR)
sfx = np.pad(sfx, (0, max(0, L - len(sfx))))[:L]
n = int(T * SR) + 1
out = np.zeros((n, 2))
rng = np.random.default_rng(4)


def tine(f, vel, ring=1.4):
    t = np.arange(int(ring * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.4) + 0.2 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 14) * (f * 5.4 < 9500)
    return vel * s * np.minimum(1, t / 0.003) * np.clip((ring - t) / 0.2, 0, 1)


def put(sig, at, pan=0.0):
    i = int(at * SR)
    if i >= n:
        return
    m = min(len(sig), n - i)
    out[i:i + m, 0] += sig[:m] * (1 - pan) * 0.75
    out[i:i + m, 1] += sig[:m] * (1 + pan) * 0.75


t = 0.0
k_sw = 0
for kind, nf in parts:
    d = nf / FPS
    if kind == "fwd":
        put(sfx, t)
    elif kind == "rev":                               # сборка — звук удара задом наперёд, чуть тише
        put(0.7 * sfx[::-1], t)
    elif kind == "spin":                              # поворот целого шара — тихий звон
        put(tine(440 * 2 ** ((84 - 69) / 12), 0.05, 1.2), t + 0.05, pan=0.3)
    elif kind == "sweep":                             # волна цвета — восходящий перебор шкатулки
        notes = [72, 76, 79, 84, 88, 91, 96] if k_sw == 0 else [74, 77, 81, 86, 89, 93, 98]
        for j, m in enumerate(notes):
            put(tine(440 * 2 ** ((m - 69) / 12), 0.10), t + j * d / len(notes), pan=-0.5 + j / len(notes))
        k_sw += 1
    t += d
# лёгкий зал
ir_t = np.arange(int(1.2 * SR)) / SR
ir = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t * 6.9 / 0.9)
ir /= np.sqrt(np.sum(ir ** 2))
for c in range(2):
    out[:, c] += 0.15 * fftconvolve(out[:, c], ir)[:n]
out /= np.abs(out).max() + 1e-9
out *= 0.9
wav_p = os.path.join(tmp, "a.wav")
with wave.open(wav_p, "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((out * 32767).astype(np.int16).tobytes())
enc = os.path.join(os.path.dirname(HERE), "ear", "studio", "enc.py")
a_m4a = os.path.join(tmp, "a.m4a")
if os.path.exists(enc):
    subprocess.run(["python3", enc, wav_p, a_m4a], check=True)
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav_p, "-c:a", "aac", "-b:a", "256k", a_m4a], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", a_m4a, "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest",
                "-movflags", "+faststart", OUTF], check=True)
print("готово", OUTF, f"{T:.2f} с", "звук", wav_p)
