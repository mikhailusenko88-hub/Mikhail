# Яркая сцена для обложки (Михаил 02.12: «всё затемнённое… сделай ярче»): дневное место серии, голубое небо, солнце,
# снег белый с голубыми тенями, без тёплой дымки; герои ярче и сочнее. Claude, 02.12.2026
from stil30 import *
from PIL import Image, ImageEnhance, ImageDraw, ImageFilter
def bright_scene(el, key='winter_day', zoom=(0.5, 0.42, 1.0), sky=True, sun=(.80, .10)):
    cv = A.background({"bg": bgf(el, key), "bg_zoom": list(zoom), "blur": .4, "sat": 1.45, "bri": 1.06, "con": 1.10}, el)
    if sky:
        L = A.layer(); d = ImageDraw.Draw(L); H0 = int(BH * .40)
        for y in range(0, H0, 3):
            k = y / H0; c = grad([(40, 120, 235), (80, 165, 250), (150, 210, 255), (220, 240, 255)], k); a = int(200 * (1 - max(0, (k - .5) / .5) ** 1.5))
            d.rectangle([0, y, BW, y + 3], fill=c + (a,))
        cv.alpha_composite(L.filter(ImageFilter.GaussianBlur(6 * S)))
    # снег: тёплый солнечный свет сверху-справа и голубые тени — не «белое на белом»
    rgb = cv.convert('RGB'); lum = rgb.convert('L').point(lambda v: 255 if v > 205 else (0 if v < 160 else (v - 160) * 5.6))
    warm = Image.new('RGBA', (BW, BH), (255, 196, 140, 0)); warm.putalpha(lum.point(lambda v: int(v * .32)))
    M = Image.new('L', (BW, BH), 0); ImageDraw.Draw(M).rectangle([0, int(BH * .45), BW, BH], fill=255); M = M.filter(ImageFilter.GaussianBlur(60 * S))
    from PIL import ImageChops
    warm.putalpha(ImageChops.multiply(warm.split()[3], M)); cv.alpha_composite(warm)
    cool = Image.new('RGBA', (BW, BH), (90, 140, 230, 0)); cool.putalpha(lum.point(lambda v: int((255 - v) * .0)))
    if sun: glow(cv, sun[0], sun[1], .16, col=(255, 240, 190), a=210)
    return cv
def pop(im, bri=1.10, sat=1.18, con=1.06):
    rgb = im.convert('RGB'); rgb = ImageEnhance.Brightness(rgb).enhance(bri); rgb = ImageEnhance.Color(rgb).enhance(sat); rgb = ImageEnhance.Contrast(rgb).enhance(con)
    return Image.merge('RGBA', (*rgb.split(), im.split()[3]))
