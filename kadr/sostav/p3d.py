# Обложка из 3D-кадра движка (все герои в одной сцене) + свиток/логотип/серия. Claude, 01.12.2026.
import os, sys
os.environ.setdefault('OBLOZHKA', '/home/claude/cov/ok'); sys.path.insert(0, '/home/claude/cov/covers'); sys.path.insert(0, '/home/claude/cov')
from stil30 import *
from PIL import Image, ImageEnhance
def canvas(frame, crop=None, sat=1.18, con=1.06, warm=18):
    im = Image.open(frame).convert('RGB')
    if crop: x0, y0, w = crop; W0, H0 = im.size; ww = W0 * w; hh = ww * 9 / 16; im = im.crop((int(W0 * x0), int(H0 * y0), int(W0 * x0 + ww), int(H0 * y0 + hh)))
    im = im.resize((BW, BH), Image.LANCZOS); im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con)
    cv = im.convert('RGBA'); L = A.layer(); ImageDraw.Draw(L).rectangle([0, 0, BW, BH], fill=(255, 150, 60, warm)); cv.alpha_composite(L); return cv
