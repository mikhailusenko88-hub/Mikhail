"""Новогодний ролик H88: «2026» бьётся по нотам «Auld Lang Syne» → вспышка «полночь» → «2027» собирается из осколков по нотам →
салют и надпись Happy New Year. Два расчёта: A — «2026» бьётся (показ вперёд), B — «2027» бьётся (показ задом наперёд + начало вперёд).
python3 nye_asm.py out.mp4 A_pos.npz A_parts A_contacts B_pos.npz B_parts B_contacts [sa=1] [eb=…] [frel=…] [fwd=55] [db=-3] [th=0.3]
  A_parts/B_parts — части через запятую (out/<имя>), кадры с 1; *_contacts — кадры касаний пола по возрастанию (tools/contacts.py).
  frel — кадр B, где «2027» ещё целый (до первого отпуска); fwd — сколько кадров начала B показать вперёд (надпись, салют)."""
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np
from scipy.signal import fftconvolve

HERE = os.path.dirname(os.path.abspath(__file__))
OUTF = sys.argv[1]
A_POS, A_SEGS, A_C = sys.argv[2], sys.argv[3].split(","), [float(v) for v in sys.argv[4].split(",")]
B_POS, B_SEGS, B_C = sys.argv[5], sys.argv[6].split(","), [float(v) for v in sys.argv[7].split(",")]
KV = dict(a.split("=", 1) for a in sys.argv[8:])
FPS, SR = 30, 44100
BREAK = [0, 1, 2.5, 3, 4, 5, 6.5, 7, 8, 9, 10.5, 11, 12, 13]
REB = [16, 17, 18.5, 19, 20, 21, 22.5, 23, 24, 25, 26.5, 27, 28, 29]
tmp = tempfile.mkdtemp(prefix="nye_")


def frames_of(segs, tag):
    src = []
    for nm in segs:
        d0 = nm if os.path.isdir(nm) else os.path.join("out", nm)
        if os.path.exists(os.path.join(d0, "seg.mp4")):
            d = os.path.join(tmp, tag + os.path.basename(d0))
            os.makedirs(d)
            subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(d0, "seg.mp4"), "-q:v", "2", os.path.join(d, "%04d.jpg")], check=True)
            src += [os.path.join(d, f) for f in sorted(os.listdir(d))]
        else:
            src += [os.path.abspath(os.path.join(d0, f)) for f in sorted(os.listdir(d0)) if f.startswith("f_") and f.endswith(".jpg")]
    return {1 + i: p for i, p in enumerate(src)}


FA, FB = frames_of(A_SEGS, "a"), frames_of(B_SEGS, "b")


def grid(contacts, beats_per_ball):
    """ровная сетка нот по касаниям: кадр = a + b·доля"""
    k, b = np.polyfit(beats_per_ball, contacts, 1)
    return b, k


# доли каждого шара — как в tools/h88_*_params.txt
nA, nB = len(A_C), len(B_C)
bA = [BREAK[k * 14 // nA] for k in range(nA)]
bB = sorted(29 - REB[13 - (k * 14 // nB)] for k in range(nB))
aA, kA = grid(sorted(A_C), bA)
aB, kB = grid(sorted(B_C), bB)
print(f"сетка A: кадр {aA:.1f} + {kA:.2f}·доля; B: кадр {aB:.1f} + {kB:.2f}·доля")
SA = int(KV.get("sa", "1"))
BEAT = kA / FPS
tA0 = (aA - SA) / FPS                                  # первая нота
EB = int(KV.get("eb", str(int(max(B_C)) + 30)))
TB0 = tA0 + 29 * BEAT - (EB - aB) / FPS                # когда начинается обратный показ B (кадр EB)
FREL = int(KV.get("frel", "58"))
FWD = int(KV.get("fwd", "55"))
nA_show = int(round(TB0 * FPS))                        # кадров A до вспышки
assert SA + nA_show - 1 <= max(FA), ("A коротковат", SA + nA_show - 1, max(FA))
seq = [("A", SA + i) for i in range(nA_show)] + [("B", f) for f in range(EB, FREL - 1, -1)] + [("B", f) for f in range(1, FWD + 1)]
NF = len(seq)
T = NF / FPS
iflash = nA_show                                       # первый кадр B
print(f"кадров {NF} ({T:.2f} с): A {nA_show}, B назад {EB - FREL + 1}, B вперёд {FWD}; вспышка на {iflash / FPS:.2f} с")

# ---------------------------------------------------------------- видео: вспышка «полночь» — в белое и из белого
sda, sdb = os.path.join(tmp, "seqA"), os.path.join(tmp, "seqB")      # до вспышки и после — отдельными входами (fade in белит всё до своего начала)
os.makedirs(sda)
os.makedirs(sdb)
for i, (w, f) in enumerate(seq):
    if i < iflash:
        os.symlink(FA[f] if w == "A" else FB[f], os.path.join(sda, f"{i:05d}.jpg"))
    else:
        os.symlink(FA[f] if w == "A" else FB[f], os.path.join(sdb, f"{i - iflash:05d}.jpg"))
tf = iflash / FPS
fc = (f"[0]fade=t=out:st={tf - 0.17:.3f}:d=0.15:color=white[a];[1]fade=t=in:st=0:d=0.30:color=white[b];[a][b]concat=n=2:v=1:a=0,"
      "scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p")
vid = os.path.join(tmp, "v.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(sda, "%05d.jpg"),
                "-framerate", str(FPS), "-i", os.path.join(sdb, "%05d.jpg"), "-filter_complex", fc,
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                "-c:v", "libx264", "-preset", "slow", "-crf", "17", vid], check=True)


# ---------------------------------------------------------------- звук
def read(p):
    w = wave.open(p)
    ch = w.getnchannels()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(float) / 32767
    return np.repeat(x, 2, 1) if ch == 1 else x


def write(p, x):
    with wave.open(p, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


n = int((T + 0.1) * SR)
SFX = np.zeros((n, 2))


def add(buf, sig, at, g=1.0):
    i = int(at * SR)
    if i < 0:
        sig, i = sig[-i:], 0
    m = min(len(sig), n - i)
    if m > 0:
        buf[i:i + m] += g * sig[:m]


env = dict(os.environ, GTS="1", TH=KV.get("th", "0.3"))
sa_p = os.path.join(tmp, "sa.wav")
subprocess.run(["python3", os.path.join(HERE, "sound3d.py"), A_POS, sa_p, f"{(SA + 0.01) / FPS:.4f}", f"{TB0:.4f}"], check=True, env=env)
sa = read(sa_p)
m_ = min(len(sa), int(TB0 * SR))
fade = np.clip((TB0 - np.arange(m_) / SR) / 0.15, 0, 1)[:, None]
SFX[:m_] += sa[:m_] * fade
sb_p = os.path.join(tmp, "sb.wav")                     # B вперёд целиком — из него берём звон каждого удара и разворачиваем
subprocess.run(["python3", os.path.join(HERE, "sound3d.py"), B_POS, sb_p, "0.0", f"{EB / FPS + 0.5:.4f}"], check=True, env=env)
sb = read(sb_p)
for c in sorted(set(round(v, 1) for v in B_C)):
    t_imp = c / FPS
    a, b = int(max(0, t_imp - 0.04) * SR), int((t_imp + 0.5) * SR)
    sn = sb[a:b][::-1]                                 # звон задом наперёд — осколки «втягиваются» в шар
    tr = TB0 + (EB - c) / FPS                          # когда этот удар показан при обратном ходе
    add(SFX, sn, tr - len(sn) / SR + 0.01, 0.6)
# салют: хлопок и треск на каждую вспышку (кадры fwframes в начале B, показанном вперёд)
rng = np.random.default_rng(9)
tF0 = (nA_show + EB - FREL + 1) / FPS                  # время кадра B=1 при показе вперёд
for fb in [int(v) for v in KV.get("fwframes", "6,11,17,24,31,38").split(",")]:
    t0 = tF0 + (fb - 1) / FPS
    m = int(0.35 * SR)
    t = np.arange(m) / SR
    boom = np.sin(2 * np.pi * 60 * t * (1 - 0.3 * t)) * np.exp(-t * 9) * 0.5
    crack = np.zeros(m)
    for _ in range(40):
        j = int(rng.uniform(0.04, 0.33) * SR)
        crack[j:j + 120] += rng.uniform(0.1, 0.35) * rng.normal(0, 1, min(120, m - j))
    s = boom + crack * np.exp(-t * 4)
    pan = rng.uniform(-0.6, 0.6)
    add(SFX, np.stack([s * (1 - pan) / 2 * 1.4, s * (1 + pan) / 2 * 1.4], 1), t0, 0.5)
# зал
ir_t = np.arange(int(1.0 * SR)) / SR
ir = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t * 6.9 / 0.8)
ir /= np.sqrt(np.sum(ir ** 2))
for c in range(2):
    SFX[:, c] += 0.10 * fftconvolve(SFX[:, c], ir)[:n]
mus_p = os.path.join(tmp, "mus.wav")
land = tA0 + 29 * BEAT
subprocess.run(["python3", os.path.join(HERE, "music_als.py"), mus_p, f"{T + 0.05:.3f}", f"{land:.4f}", f"{tA0:.4f}"], check=True)
sfx_full = os.path.join(tmp, "sfx.wav")
write(sfx_full, SFX / (np.abs(SFX).max() + 1e-9) * 0.9)
mix = os.path.join(tmp, "a.wav")
subprocess.run(["python3", os.path.join(HERE, "mix_music.py"), sfx_full, mus_p, mix, KV.get("db", "-3")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUTF], check=True)
print("готово", OUTF, f"{T:.2f} с; последняя нота на {land:.2f} с")
