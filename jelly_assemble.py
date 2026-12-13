"""Сборка «0% vs 50% vs 100% softness»: отрезки → ролик, подписи над дорожками, звук ударов из физики + шкатулка Jingle Bells.
python3 jelly_assemble.py <out_dir> <track.npz> <labels.json> <seg-имена через запятую> <выход.mp4>
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

base, trk, labf, segs, OUT = sys.argv[1:6]
W, H, FPS, SR = 1080, 1920, 30, 44100
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get("FONT", "/home/claude/br-q/fonts/FiraSans-SemiBold.ttf")
tmp = "/home/claude/work3d/jtmp"
os.makedirs(tmp, exist_ok=True)

# ---------- видео ----------
lst = os.path.join(tmp, "list.txt")
with open(lst, "w") as f:
    for s in segs.split(","):
        f.write(f"file '{os.path.abspath(os.path.join(base, s, 'seg.mp4'))}'\n")
raw = os.path.join(tmp, "raw.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw], check=True)
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", raw],
                           capture_output=True, text=True).stdout.strip())

# ---------- подписи ----------
lab = json.loads(open(labf).read())
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)


def ctext(txt, size, y, fill=(255, 255, 255, 255), stroke=7, cx=W / 2):
    f = ImageFont.truetype(FONT, size)
    b = d.textbbox((0, 0), txt, font=f, stroke_width=stroke)
    d.text((cx - (b[2] - b[0]) / 2 - b[0], y - b[1]), txt, font=f, fill=fill, stroke_width=stroke,
           stroke_fill=(20, 22, 30, 255))


ctext("0% vs 50% vs 100%", 92, 150)
ctext("SOFTNESS", 70, 262, fill=(255, 226, 120, 255))
for txt, col in (("0%", (255, 90, 90, 255)), ("50%", (255, 205, 90, 255)), ("100%", (110, 235, 130, 255))):
    x, y = lab[txt]
    ctext(txt, 64, 380, fill=col, stroke=6, cx=x * W)
ovp = os.path.join(tmp, "ov.png")
ov.save(ovp)

# ---------- звук ударов ----------
t = np.load(trk)["track"]                     # кадры × шары × (x, y, z, сплющенность)
n = int(DUR * SR) + SR
mixL, mixR = np.zeros(n), np.zeros(n)
rng = np.random.default_rng(3)


def env(nn, a, r):
    tt = np.arange(nn) / SR
    return np.minimum(1, tt / a) * np.exp(-tt / r)


def clack(amp):                                # твёрдый стеклянный шар: звонкий модальный «дзынь-тук»
    nn = int(0.35 * SR)
    tt = np.arange(nn) / SR
    x = sum(a * np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * dk) for f0, a, dk in
            [(2350, 1.0, 30), (3920, 0.55, 42), (5480, 0.3, 60), (900, 0.35, 25)])
    return amp * x * np.minimum(1, tt / 0.0008)


def squish(amp, soft):                         # мягкий шар: глухой «шлёп», у желе — длиннее и ниже
    nn = int((0.22 + 0.18 * soft) * SR)
    tt = np.arange(nn) / SR
    f = (170 - 70 * soft) * np.exp(-tt * (9 - 4 * soft)) + 55
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(nn, 0.002, 0.06 + 0.08 * soft)
    nz = np.convolve(rng.standard_normal(nn), np.ones(18) / 18, "same") * env(nn, 0.001, 0.03 + 0.03 * soft)
    return amp * (body + 0.6 * nz)


kinds = ["hard", "mid", "soft"]
for k in range(t.shape[1]):
    p = t[:, k, :3]
    v = np.diff(p, axis=0) * FPS
    a = np.linalg.norm(np.diff(v, axis=0), axis=1)          # резкая смена скорости — удар
    last = -10
    thr = max(0.07, 0.3 * a.max())                         # ролик замедлен — порог от самого сильного удара шара
    for f in range(1, len(a) - 1):
        if a[f] > thr and a[f] >= a[f - 1] and a[f] >= a[f + 1] and f - last > 3 and f / FPS < DUR - 0.1:
            last = f
            amp = (a[f] / a.max()) ** 0.6 * (1.0, 0.9, 0.85)[k]
            s = clack(amp) if kinds[k] == "hard" else squish(amp, 1.0 if kinds[k] == "soft" else 0.4)
            i = int((f + 1) / FPS * SR)
            m = min(len(s), n - i)
            pan = np.clip(p[f, 0] / 0.45, -1, 1)
            mixL[i:i + m] += s[:m] * (1 - 0.35 * pan)
            mixR[i:i + m] += s[:m] * (1 + 0.35 * pan)
st = np.stack([mixL, mixR], 1)[: int(DUR * SR)]
st = st / (np.abs(st).max() or 1) * 0.89
sfx = os.path.join(tmp, "sfx.wav")
with wave.open(sfx, "wb") as wv:
    wv.setnchannels(2)
    wv.setsampwidth(2)
    wv.setframerate(SR)
    wv.writeframes((st * 32767).astype("<i2").tobytes())
mus = os.path.join(tmp, "mus.wav")
subprocess.run([sys.executable, os.path.join(HERE, "music_xmas.py"), mus, f"{DUR:.2f}", f"{DUR - 0.9:.2f}", "0.15"], check=True)
mixw = os.path.join(tmp, "mix.wav")
subprocess.run([sys.executable, os.path.join(HERE, "mix_music.py"), sfx, mus, mixw, "8"], check=True)

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-i", ovp, "-i", mixw, "-filter_complex",
                "[0:v][1:v]overlay=0:0,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "slow",
                "-crf", "16", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
print("готово", OUT, f"{DUR:.2f} с")
