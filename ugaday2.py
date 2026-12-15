"""«Угадай, что это» (формат 1): сверхкрупно → камера отъезжает → 3-2-1 → ответ и факт.
python3 ugaday.py <фото> <выход.mp4> "<ОТВЕТ>" "<факт>" "<подпись автора>" [cx cy z0]
cx, cy — центр начального кадра (доли 0..1), z0 — доля ширины фото в первом кадре (по умолчанию 0.12).
"""
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import sfx

HERE = Path(__file__).parent
FB = str(HERE / "fonts/FiraSans-SemiBold.ttf")
FM = str(HERE / "fonts/FiraSans-Medium.ttf")
W, H, FPS = 1080, 1920, 30
T_ZOOM0, T_ZOOM1, T_REVEAL, T_END = 0.5, 9.6, 10.0, 14.5
MOS0, MOS_END = 22, 0.42


def text_layer(lines, size, y, fill=(255, 255, 255), stroke=8, font=FB, box=None):
    """Строки по центру; возвращает RGBA-слой во весь кадр."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(font, size)
    hs = [d.textbbox((0, 0), ln, font=f, stroke_width=stroke) for ln in lines]
    tot = sum(b[3] - b[1] for b in hs) + (len(lines) - 1) * size * 0.18
    if box:
        pad = 40
        wmax = max(b[2] - b[0] for b in hs)
        d.rounded_rectangle([(W - wmax) / 2 - pad, y - pad * 0.7, (W + wmax) / 2 + pad, y + tot + pad * 0.9],
                            radius=36, fill=box)
    yy = y
    for ln, b in zip(lines, hs):
        w = b[2] - b[0]
        d.text(((W - w) / 2 - b[0], yy - b[1]), ln, font=f, fill=fill, stroke_width=stroke,
               stroke_fill=(0, 0, 0, 255))
        yy += (b[3] - b[1]) + size * 0.18
    return np.array(im)


def wrap(text, font, size, maxw):
    f = ImageFont.truetype(font, size)
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur:
            out.append(cur)
            cur = w
        else:
            cur = t
    return out + [cur]


def over(frame, layer, a=1.0):
    if a <= 0:
        return frame
    al = layer[..., 3:4].astype(np.float32) / 255 * a
    return (frame * (1 - al) + layer[..., :3] * al).astype(np.uint8)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def main():
    src, out, answer, fact, credit = sys.argv[1:6]
    cx, cy, z0 = (float(x) for x in (sys.argv[6:9] if len(sys.argv) >= 9 else (0.5, 0.5, 0.12)))
    img = cv2.cvtColor(np.array(Image.open(src).convert("RGB")), cv2.COLOR_RGB2BGR)
    ih, iw = img.shape[:2]
    # конечный кадр — фото целиком (по ширине или высоте), вокруг — размытая копия
    w1 = max(iw, ih * W / H)
    w0 = max(iw * z0, 110)   # v2 (16.12): старт глубже — Михаил: «сразу видно, что это»
    ex1, ey1 = iw / 2, ih / 2
    ex0, ey0 = cx * iw, cy * ih
    k = max(W / iw, H / ih)
    bg = cv2.resize(img, (int(iw * k) + 2, int(ih * k) + 2), interpolation=cv2.INTER_AREA)
    oy, ox = (bg.shape[0] - H) // 2, (bg.shape[1] - W) // 2
    bg = bg[oy:oy + H, ox:ox + W]
    small = cv2.resize(bg, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    bg = cv2.resize(cv2.GaussianBlur(small, (0, 0), 9), (W, H), interpolation=cv2.INTER_LINEAR)
    bg = (bg * 0.55).astype(np.uint8)
    ones = np.full((ih, iw), 255, np.uint8)

    hook = text_layer(["ЧТО ЭТО?"], 150, 170)
    sub = text_layer(["Угадай, пока камера отъезжает"], 54, 360, font=FM, stroke=5)
    nums = {k: text_layer([str(k)], 260, 1450) for k in (3, 2, 1)}
    ans_lines = wrap(answer.upper(), FB, 120, 960)
    ans = text_layer(ans_lines, 120, 200, box=(20, 20, 24, 200), stroke=0)
    fact_l = text_layer(wrap(fact, FM, 60, 900), 60, 1420, box=(20, 20, 24, 190), stroke=0, font=FM)
    end = text_layer(["Угадал? Пиши в комментариях"], 58, 1720, font=FM, stroke=5)
    cred = text_layer([credit[:90]], 26, 1870, font=FM, stroke=2, fill=(235, 235, 235))

    # звук заранее
    parts = [(0.0, sfx.pad(T_END, 0.10))]
    parts += [(t, sfx.tick()) for t in np.arange(1.0, T_REVEAL - 0.2, 1.0)]
    parts += [(T_REVEAL - 3.2, sfx.riser(3.2)), (T_REVEAL - 0.35, sfx.whoosh(0.5)), (T_REVEAL, sfx.ding(880))]
    sfx.save_wav(Path(out).with_suffix(".wav"), sfx.mix(T_END, parts))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", str(Path(out).with_suffix(".wav")), "-c:v", "libx264",
                           "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                           "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-shortest", out], stdin=subprocess.PIPE)
    n = int(T_END * FPS)
    for i in range(n):
        t = i / FPS
        ur = min(1.0, max(0.0, (t - T_ZOOM0) / (T_ZOOM1 - T_ZOOM0)))
        u = ease(ur * ur)          # v2: долго держим крупно, отъезд — в последней трети
        cw = np.exp(np.log(w0) * (1 - u) + np.log(w1) * u)
        ch = cw * H / W
        x = ex0 + (ex1 - ex0) * u
        y = ey0 + (ey1 - ey0) * u
        x = min(max(x, cw / 2), iw - cw / 2) if cw <= iw else iw / 2
        y = min(max(y, ch / 2), ih - ch / 2) if ch <= ih else ih / 2
        M = np.float32([[W / cw, 0, -(x - cw / 2) * W / cw], [0, H / ch, -(y - ch / 2) * H / ch]])
        fl = cv2.INTER_CUBIC if cw < W else cv2.INTER_AREA
        fr = cv2.warpAffine(img, M, (W, H), flags=fl, borderMode=cv2.BORDER_CONSTANT)
        if cw > iw or ch > ih:
            a = cv2.warpAffine(ones, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
            a3 = cv2.merge([a, a, a])
            fr = cv2.add(cv2.multiply(fr, a3, scale=1 / 255), cv2.multiply(bg, 255 - a3, scale=1 / 255))
        if ur < MOS_END:            # v2: мозаика в начале — первый кадр и обложка не выдают ответ
            b = int(round(MOS0 * (1 - ur / MOS_END)))
            if b >= 3:
                sm = cv2.resize(fr, (max(1, W // b), max(1, H // b)), interpolation=cv2.INTER_AREA)
                fr = cv2.resize(sm, (W, H), interpolation=cv2.INTER_NEAREST)
        if t < T_REVEAL:
            fr = over(fr, hook, ease(t / 0.3))
            fr = over(fr, sub, ease((t - 0.3) / 0.4) * (1 - ease((t - 6.5) / 0.4)))
            k = int(np.ceil(T_REVEAL - t))
            if k in nums and t > T_REVEAL - 3:
                ph = (T_REVEAL - t) % 1
                fr = over(fr, nums[k], min(1.0, ph * 3))
        else:
            fl = max(0.0, 1 - (t - T_REVEAL) / 0.18)
            if fl > 0:
                fr = cv2.addWeighted(fr, 1 - fl * 0.8, np.full_like(fr, 255), fl * 0.8, 0)
            fr = over(fr, ans, ease((t - T_REVEAL) / 0.25))
            fr = over(fr, fact_l, ease((t - T_REVEAL - 0.6) / 0.35))
            fr = over(fr, cred, ease((t - T_REVEAL - 0.6) / 0.35))
            fr = over(fr, end, ease((t - 12.6) / 0.4))
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()
    print("готово", out)


if __name__ == "__main__":
    main()
