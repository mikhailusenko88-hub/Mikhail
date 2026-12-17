"""«Собирается по нотам» (H73): ролик идёт задом наперёд — осколки взлетают и собираются в шары, каждая сборка — нота
Jingle Bells, на «hey!» герой собран целиком; потом короткая пауза и быстрый обвал вперёд (все шары падают и бьются за ~2 с) —
последний кадр обвала = первый кадр ролика, петля без шва.
Физику для этого считают с обратным ритмом: beats = sorted(30 − b) от обычного припева, тогда при обратном проигрывании
моменты сборки ложатся ровно на ноты.
python3 seq_rev.py out.mp4 pos.npz F0 seg1,seg2,… S END fimp1,…,fimp26 [hold=20] [cdur=1.9] [mel=…] [music=music_jb2.py] [th=0.35] [db=-3]
  F0 — номер кадра первого отрезка; S — кадр, где фигура ещё целая (до первого отпуска); END — кадр после «hey!» (все разбиты);
  fimp — кадры касаний пола при прямом ходе (по возрастанию, из tools/contacts.py)."""
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUTF, POS, F0 = sys.argv[1], sys.argv[2], int(sys.argv[3])
SEGS = sys.argv[4].split(",")
S, END = int(sys.argv[5]), int(sys.argv[6])
FIMP = [float(v) for v in sys.argv[7].split(",")]
KV = dict(a.split("=", 1) for a in sys.argv[8:])
HOLD = int(KV.get("hold", "20"))
CDUR = float(KV.get("cdur", "1.9"))
DB = float(KV.get("db", "-3"))
FPS, SR = 30, 44100
tmp = tempfile.mkdtemp(prefix="seqrev_")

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

rev = list(range(END, S - 1, -1))                               # сборка: END … S, скорость 1
NC = int(round(CDUR * FPS))
u = np.arange(NC) / NC
col = S + (END - S) * u ** 1.25                                 # обвал вперёд: сначала чуть медленнее, потом лавиной
seq = rev + [S] * HOLD + [int(round(v)) for v in col]
NF = len(seq)
T = NF / FPS
T_REV = len(rev) / FPS
T_COL0 = T_REV + HOLD / FPS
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
print(f"кадров {NF} ({T:.2f} с): сборка {len(rev)}, пауза {HOLD}, обвал {NC}")

# ---------------------------------------------------------------- звук прямого хода (как в seq_orn), потом задом наперёд
d = dict(np.load(POS))
pos = d["pos"].astype(np.float32)
jump = np.linalg.norm(np.diff(pos, axis=0), axis=2) > 0.5
for i in np.where(jump.any(0))[0]:
    k = np.where(jump[:, i])[0][-1]
    pos[:k + 1, i] = pos[k + 1, i]
d["pos"] = pos.astype(np.float16)
pos_c = os.path.join(tmp, "pos_c.npz")
np.savez_compressed(pos_c, **d)
sfx_p = os.path.join(tmp, "sfx.wav")
T_FWD = (END - S + 1) / FPS
subprocess.run(["python3", os.path.join(HERE, "sound3d.py"), pos_c, sfx_p, f"{(S + 0.01) / FPS:.4f}", f"{T_FWD:.4f}"], check=True,
               env=dict(os.environ, GTS="1", TH=KV.get("th", "0.35")))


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
fw = read(sfx_p)
m_ = min(len(fw), int(T_FWD * SR))
fw = np.vstack([fw[:m_], np.zeros((max(0, int(T_FWD * SR) - m_), 2))])
SFX = np.zeros((n, 2))
r_ = fw[::-1]                                                   # звон осколков задом наперёд — ровно под обратные кадры
SFX[:min(n, len(r_))] += 0.8 * r_[:n]


def add(buf, sig, at, g=1.0):
    i = int(at * SR)
    if i < 0:
        sig, i = sig[-i:], 0
    m = min(len(sig), n - i)
    if m > 0:
        buf[i:i + m] += g * sig[:m]


# обвал: те же удары вперёд, в моменты, когда обвал проходит кадр касания
for fi in FIMP:
    j = int(np.searchsorted(col, fi))
    if j >= NC:
        continue
    t_out = T_COL0 + j / FPS
    a = int(max(0, (fi - S) / FPS - 0.01) * SR)
    sn = fw[a:a + int(0.32 * SR)].copy()
    sn *= np.clip((0.32 - np.arange(len(sn)) / SR) / 0.12, 0, 1)[:, None]
    add(SFX, sn, t_out, 0.75)

# ---------------------------------------------------------------- шкатулка: ноты в моменты сборки
BEATS = [float(v) for v in KV.get("beats", "0,1,2,4,5,6,8,9,10,11.5,12,16,17,18,19.5,20,21,22,23,23.5,24,25,26,27,28,30").split(",")]
ev = [END - fi for fi in FIMP[::-1]]                            # кадр ролика, где собирается шар (по порядку сборки)
k_, b_ = np.polyfit(BEATS, ev, 1)
print("ноты против сборок, кадры:", [round(b_ + k_ * bt - e, 2) for bt, e in zip(BEATS, ev)])
mus_p = os.path.join(tmp, "mus.wav")
subprocess.run(["python3", os.path.join(HERE, KV.get("music", "music_jb2.py")), mus_p, f"{T:.3f}",
                f"{(b_ + BEATS[-1] * k_) / FPS:.4f}", f"{b_ / FPS:.4f}"], check=True)
MUS = np.zeros((n, 2))
mf = read(mus_p)
MUS[:min(n, len(mf))] += mf[:n]
sfx_full, mus_full = os.path.join(tmp, "sfx_full.wav"), os.path.join(tmp, "mus_full.wav")
write(sfx_full, SFX / (np.abs(SFX).max() + 1e-9) * 0.9)
write(mus_full, MUS / (np.abs(MUS).max() + 1e-9) * 0.9)
mix = os.path.join(tmp, "a.wav")
subprocess.run(["python3", os.path.join(HERE, "mix_music.py"), sfx_full, mus_full, mix, str(DB)], check=True)
a_m4a = os.path.join(tmp, "a.m4a")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mix, "-c:a", "aac", "-b:a", "256k", a_m4a], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", a_m4a, "-map", "0:v", "-map", "1:a", "-c", "copy", "-shortest",
                "-movflags", "+faststart", OUTF], check=True)
print("готово", OUTF, f"{T:.2f} с", "звук", mix, f"«hey!» на {(b_ + BEATS[-1] * k_) / FPS:.2f} с")
