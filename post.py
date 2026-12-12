"""Сборка 3D-проб: подписи, текст, звук поверх кадров Blender.
python3 post.py razmer <папка с seg_*.mp4 и labels_*.json> <выход.mp4>
python3 post.py zemlya <папка> <выход.mp4>
"""
import glob
import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

import sfx
from ugaday import FB, FM, H, W, over, text_layer, wrap, ease

FPS = 30


def frames_of(folder):
    segs = sorted(glob.glob(f"{folder}/*/seg.mp4")) or sorted(glob.glob(f"{folder}/seg*.mp4"))
    for s in segs:
        cap = cv2.VideoCapture(s)
        while True:
            ok, fr = cap.read()
            if not ok:
                break
            yield cv2.resize(fr, (W, H), interpolation=cv2.INTER_LANCZOS4)


def load_json(folder, pat):
    d = {}
    for p in sorted(glob.glob(f"{folder}/*/{pat}") + glob.glob(f"{folder}/{pat}")):
        d.update({int(k): v for k, v in json.loads(Path(p).read_text()).items()})
    return d


def pill(text, size, big=True):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(FB if big else FM, size)
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    b = d.textbbox((0, 0), text, font=f)
    w, h = b[2] - b[0] + 44, b[3] - b[1] + 30
    im = Image.new("RGBA", (w, h + 26), (0, 0, 0, 0))
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=(255, 255, 255, 235))
    dd.polygon([(w / 2 - 14, h - 1), (w / 2 + 14, h - 1), (w / 2, h + 24)], fill=(255, 255, 255, 235))
    dd.text((22 - b[0], 15 - b[1]), text, font=f, fill=(20, 22, 28, 255))
    return np.array(im)


def paste(fr, im, cx, bottom, a=1.0):
    h, w = im.shape[:2]
    x0, y0 = int(cx - w / 2), int(bottom - h)
    x0 = max(10, min(W - w - 10, x0))
    y0 = max(10, min(H - h - 10, y0))
    sub = fr[y0:y0 + h, x0:x0 + w]
    al = im[..., 3:4].astype(np.float32) / 255 * a
    fr[y0:y0 + h, x0:x0 + w] = (sub * (1 - al) + im[..., :3] * al).astype(np.uint8)
    return fr


def encode(out, gen, wav):
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9",
                           "-shortest", out], stdin=subprocess.PIPE)
    for fr in gen:
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()


def razmer(folder, out):
    st = json.loads(Path(sorted(glob.glob(f"{folder}/*/stages.json") + glob.glob(f"{folder}/stages.json"))[0]).read_text())
    stages, t_end = st["stages"], st["t_end"]
    labels = load_json(folder, "labels_*.json")
    pills = {s["key"]: pill(f"{s['label']} · {s['size']}", 46) for s in stages}
    hook = text_layer(wrap(st.get("hook", "НАСКОЛЬКО ОГРОМНА САМАЯ БОЛЬШАЯ ПОДЛОДКА?"), FB, 92, 980), 92, 120)
    fin = text_layer(wrap(st.get("fin", "Поставь «Акулу» на корму — она выше «Лондонского глаза» и втрое выше Пизанской башни"),
                          FB, 70, 980), 70, 110, box=(15, 18, 26, 200), stroke=0)
    endl = text_layer(["Что сравнить дальше? Пиши в комментариях"], 50, 1800, font=FM, stroke=5)
    t_fin = stages[-1]["t"] + 3.0
    parts = [(0.0, sfx.pad(t_end, 0.10, (196.0, 246.94, 293.66)))]
    parts += [(s["t"], sfx.whoosh(0.6, 0.35)) for s in stages[1:]]
    parts += [(stages[-1]["t"], sfx.rumble(2.5, 0.55)), (t_fin, sfx.ding(660, 1.8, 0.4))]
    wav = str(Path(out).with_suffix(".wav"))
    sfx.save_wav(wav, sfx.mix(t_end, parts))

    def gen():
        for i, fr in enumerate(frames_of(folder)):
            t = i / FPS
            lb = labels.get(i + 1, {})
            for k, s in enumerate(stages):
                if s["key"] not in lb:
                    continue
                x, y, sc = lb[s["key"]]
                if sc < 0.6 or t > t_fin + 0.3:
                    continue
                newest = k == max(j for j, ss in enumerate(stages) if t >= ss["t"])
                a = ease((t - s["t"] - GROW_L) / 0.3) * (1.0 if newest else 0.8)
                fr = paste(fr, pills[s["key"]], x * W, y * H - 8, a)
            if t < stages[1]["t"] + 0.3:
                fr = over(fr, hook, ease(t / 0.3) * (1 - ease((t - stages[1]["t"]) / 0.3)))
            if t >= t_fin:
                fr = over(fr, fin, ease((t - t_fin) / 0.4))
                fr = over(fr, endl, ease((t - t_fin - 1.0) / 0.4))
            yield fr

    encode(out, gen(), wav)


GROW_L = 0.45


def zemlya(folder, out):
    t_end = 19.0
    caps = [  # (с, по, текст, y)
        (0.0, 3.0, "ЧТО БУДЕТ, ЕСЛИ ПРЫГНУТЬ В ТОННЕЛЬ СКВОЗЬ ЗЕМЛЮ?", 130),
        (3.2, 6.2, "Падаешь всё быстрее и быстрее…", 150),
        (6.3, 8.2, "Центр Земли: около 5 000 °C — почти как на Солнце", 150),
        (8.3, 10.6, "Скорость — больше 25 000 км/ч", 150),
        (10.7, 13.2, "Через 40 минут — уже на другой стороне Земли", 150),
        (13.3, 16.2, "…и падаешь обратно. Без воздуха — так вечно", 150),
        (16.3, 19.0, "А ты бы прыгнул? Пиши в комментариях", 150),
    ]
    layers = [(a, b, text_layer(wrap(tx, FB, 84 if k == 0 else 70, 980), 84 if k == 0 else 70, y,
                                box=None if k == 0 else (12, 14, 22, 190), stroke=8 if k == 0 else 0))
              for k, (a, b, tx, y) in enumerate(caps)]
    parts = [(0.0, sfx.pad(t_end, 0.11, (146.83, 174.61, 220.0))), (2.7, sfx.whoosh(0.9, 0.5)),
             (6.0, sfx.rumble(3.0, 0.5)), (10.6, sfx.ding(740, 1.6, 0.35)), (13.0, sfx.whoosh(0.9, 0.4, up=False))]
    wav = str(Path(out).with_suffix(".wav"))
    sfx.save_wav(wav, sfx.mix(t_end, parts))

    def gen():
        for i, fr in enumerate(frames_of(folder)):
            t = i / FPS
            for a, b, ly in layers:
                if a - 0.3 <= t <= b + 0.3:
                    fr = over(fr, ly, ease((t - a) / 0.3) * (1 - ease((t - b) / 0.3)))
            yield fr

    encode(out, gen(), wav)




def esli(folder, out):
    cj = json.loads(Path(sorted(glob.glob(f"{folder}/*/caps.json") + glob.glob(f"{folder}/caps.json"))[0]).read_text())
    caps, t_end = cj["caps"], cj["t_end"]
    pts = load_json(folder, "pts_*.json")
    layers = [(a, b, text_layer(wrap(tx, FB, 84 if k == 0 else 68, 980), 84 if k == 0 else 68, 130 if k == 0 else 150,
                                box=None if k == 0 else (12, 14, 22, 190), stroke=8 if k == 0 else 0))
              for k, (a, b, tx) in enumerate(caps)]
    pills = {}
    parts = [(0.0, sfx.pad(t_end, 0.11, (146.83, 174.61, 220.0)))]
    parts += [(a, sfx.whoosh(0.6, 0.3)) for a, _, _ in caps[1:]]
    parts += [(caps[2][0], sfx.ding(740, 1.6, 0.35))]
    wav = str(Path(out).with_suffix(".wav"))
    sfx.save_wav(wav, sfx.mix(t_end, parts))

    def gen():
        for i, fr in enumerate(frames_of(folder)):
            t = i / FPS
            for k, (x, y, txt, t0) in pts.get(i + 1, {}).items():
                if txt not in pills:
                    pills[txt] = pill(txt, 44)
                fr = paste(fr, pills[txt], x * W, y * H - 8, ease((t - t0) / 0.3))
            for a, b, ly in layers:
                if a - 0.3 <= t <= b + 0.3:
                    fr = over(fr, ly, ease((t - a) / 0.3) * (1 - ease((t - b) / 0.3)))
            yield fr

    encode(out, gen(), wav)


if __name__ == "__main__":
    kind, folder, out = sys.argv[1:4]
    {"razmer": razmer, "zemlya": zemlya, "esli": esli}[kind](folder, out)
    print("готово", out)
