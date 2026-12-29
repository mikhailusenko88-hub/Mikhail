"""Надпись и счётчик для матрёшки из кирпичиков (nest.py): сверху «WATCH WHAT 1 BRICK BECOMES» и жёлтое число 2^⌊8·(j+u)⌋ —
удваивается вместе с отъездом камеры (как в nest.py: u = 0.5 − 0.5·cos(πτ)). Звук копируется как есть.
python3 nest_text.py raw.mp4 out/<часть>/events.json out.mp4 [title=…] [ty=170]"""
import json
import math
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

SRC, EVF, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
KW = dict(a.split("=", 1) for a in sys.argv[4:] if "=" in a)
EV = json.load(open(EVF))
FPS, SEG = EV["fps"], EV["seg"]
W, H = 1080, 1920
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
f1 = ImageFont.truetype(FB, int(KW.get("fs1", "46")))
f2 = ImageFont.truetype(FB, int(KW.get("fs2", "112")))
TITLE = KW.get("title", "WATCH WHAT 1 BRICK BECOMES")
TY = int(KW.get("ty", "170"))


def zoom(f):
    t = (f - 1) / FPS
    for j, d in enumerate(SEG):
        if t < d:
            return j + 0.5 - 0.5 * math.cos(math.pi * t / d)
        t -= d
    return float(len(SEG))


dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-i", SRC, "-map", "0:v", "-map", "1:a", "-c:a", "copy",
                        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                        "-color_trc", "bt709", "-color_range", "tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", OUT], stdin=subprocess.PIPE)
f = 0
last, bump = None, 0
FONTS = {}
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    f += 1
    im = Image.frombytes("RGB", (W, H), buf)
    dr = ImageDraw.Draw(im)
    val = 2 ** int(math.floor(8 * zoom(f) + 1e-6))
    txt = f"{val:,}"
    if txt != last:
        last, bump = txt, 4
    dr.text((W // 2, TY), TITLE, font=f1, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    base = int(KW.get("fs2", "112"))
    wd = dr.textlength(txt, font=f2)
    size = base * min(1.0, 960 / wd) * (1 + 0.025 * max(0, bump))   # длинное число ужимается в ширину кадра
    fs = FONTS.setdefault(int(size), ImageFont.truetype(FB, int(size)))
    dr.text((W // 2, TY + 105), txt, font=fs, fill=(255, 210, 26), anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    bump -= 1
    enc.stdin.write(im.tobytes())
enc.stdin.close()
enc.wait()
dec.wait()
print("готово", OUT, f, "кадров, последнее число", last)
