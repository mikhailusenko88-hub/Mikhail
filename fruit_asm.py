"""Сборка «стеклянных фруктов» (H89): склеить части (seg.mp4 или кадры f_*.jpg) по порядку, проверить число кадров,
наложить звук fruit_snd.py. python3 fruit_asm.py out.mp4 out/<часть с events.json> part1,part2,…"""
import glob
import json
import os
import subprocess
import sys

OUT, EVDIR, PARTS = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
EV = json.load(open(os.path.join(EVDIR, "events.json")))
NF = EV["end"]
tmp = "/tmp/fruit_asm"
os.makedirs(tmp, exist_ok=True)
lst = []
COL = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
for p in PARTS:
    d = os.path.join("out", p)
    seg = os.path.join(d, "seg.mp4")
    if not os.path.exists(seg):                     # кадры не склеились на машине — склеить здесь
        jp = sorted(glob.glob(os.path.join(d, "f_*.jpg")))
        if not jp:
            sys.exit(f"нет кадров в {d}")
        seg = os.path.join(tmp, p + ".mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-pattern_type", "glob", "-i", os.path.join(d, "f_*.jpg"),
                        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", *COL, "-c:v", "libx264", "-preset", "slow", "-crf", "15", seg], check=True)
    lst.append(os.path.abspath(seg))
open(os.path.join(tmp, "list.txt"), "w").write("".join(f"file '{s}'\n" for s in lst))
vid = os.path.join(tmp, "v.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"), "-c", "copy", vid], check=True)
n = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames",
                        "-of", "csv=p=0", vid], capture_output=True, text=True).stdout.strip())
print("кадров", n, "из", NF)
wav = os.path.join(tmp, "a.wav")
subprocess.run([sys.executable, "fruit_snd.py", os.path.join(EVDIR, "events.json"), wav, str(n / 30)], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "-movflags", "+faststart", OUT], check=True)
print("готово", OUT)
