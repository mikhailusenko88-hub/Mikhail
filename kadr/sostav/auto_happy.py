# Барсику на любой вырезке: найти зелёные радужки и сделать «улыбающиеся глаза» (glaza.eyes)
import numpy as np
from PIL import Image
from scipy import ndimage
import glaza
def barsik_happy(src, out, peak=.42):
    a = np.asarray(Image.open(src).convert('RGBA')).astype(int); r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    green = (g > r + 25) & (g > b + 15) & (al > 200)
    lab, n = ndimage.label(ndimage.binary_closing(green, iterations=2)); sizes = ndimage.sum(green, lab, range(1, n + 1))
    idx = np.argsort(sizes)[::-1][:2] + 1; boxes = []
    for i in idx:
        ys, xs = np.nonzero(lab == i); cx, cy = xs.mean(), ys.mean(); rx = (xs.max() - xs.min()) / 2; ry = (ys.max() - ys.min()) / 2
        boxes.append((cx - rx * 1.3, cy - ry * 1.15, cx + rx * 1.3, cy + ry * 1.2))
    boxes.sort(); glaza.eyes(src, out, boxes, peak=peak); return boxes
