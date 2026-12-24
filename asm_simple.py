"""Склейка частей (seg.mp4 или кадры f_*.jpg) по порядку + звук + масштаб до 1080×1920.
python3 asm_simple.py out.mp4 audio.wav part1,part2,… [nf=ожидаемое число кадров] [loop=2]
loop=N — повторить ролик N раз (для коротких бесшовных петель)."""
import glob
import os
import shutil
import subprocess
import sys

OUT, WAV, PARTS = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
KV = dict(a.split("=", 1) for a in sys.argv[4:] if "=" in a)
tmp = "/tmp/asm_simple"
shutil.rmtree(tmp, ignore_errors=True)
os.makedirs(tmp, exist_ok=True)
fr = os.path.join(tmp, "fr")
os.makedirs(fr, exist_ok=True)
i = 0
for p in PARTS:
    d = os.path.join("out", p)
    seg = os.path.join(d, "seg.mp4")
    if os.path.exists(seg):
        pre = os.path.join(tmp, "x_%s_" % p)
        subprocess.run(["ffmpeg", "-v", "error", "-i", seg, "-q:v", "2", pre + "%04d.jpg"], check=True)
        src = sorted(glob.glob(pre + "*.jpg"))
    else:
        src = sorted(glob.glob(os.path.join(d, "f_*.jpg")))
    if not src:
        sys.exit("нет кадров в " + d)
    for s in src:
        i += 1
        os.replace(s, os.path.join(fr, "%05d.jpg" % i)) if s.startswith(tmp) else os.symlink(os.path.abspath(s), os.path.join(fr, "%05d.jpg" % i))
print("кадров", i, "ожидалось", KV.get("nf", "?"))
if "nf" in KV and int(KV["nf"]) != i:
    sys.exit("число кадров не совпало")
loop = int(KV.get("loop", "1"))
vf = "scale=1080:1920:flags=lanczos,scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p"
vid = os.path.join(tmp, "v.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(fr, "%05d.jpg"), "-vf", vf,
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                "-c:v", "libx264", "-preset", "slow", "-crf", "16", vid], check=True)
if loop > 1:
    lst = os.path.join(tmp, "l.txt")
    open(lst, "w").write(("file '%s'\n" % vid) * loop)
    v2 = os.path.join(tmp, "v2.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", v2], check=True)
    a2 = os.path.join(tmp, "a2.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", str(loop - 1), "-i", WAV, "-c", "copy", a2], check=True)
    vid, WAV = v2, a2
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", WAV, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "-movflags", "+faststart", OUT], check=True)
print("готово", OUT)
