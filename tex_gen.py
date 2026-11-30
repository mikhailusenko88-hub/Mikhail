# Принты упаковок для сцен scenes2.py: python3 tex_gen.py  -> tex/*.png
import math, random
from PIL import Image, ImageDraw, ImageFilter

random.seed(3)
OUT = 'tex/'

def hexc(h, a=255):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

def snowflake(d, cx, cy, r, col, w):
    for k in range(6):
        a = math.pi / 3 * k + math.pi / 6
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line((cx, cy, x2, y2), fill=col, width=w)
        for t in (0.45, 0.7):
            bx, by = cx + r * t * math.cos(a), cy + r * t * math.sin(a)
            for s in (-1, 1):
                b = a + s * math.pi / 4
                d.line((bx, by, bx + r * 0.28 * math.cos(b), by + r * 0.28 * math.sin(b)), fill=col, width=max(1, w - 1))
    d.ellipse((cx - w, cy - w, cx + w, cy + w), fill=col)

def pattern(name, bg, fg, accent, n=34, S=1024):
    im = Image.new('RGBA', (S, S), hexc(bg)); d = ImageDraw.Draw(im)
    # мелкая крапка
    for _ in range(420):
        x, y = random.uniform(0, S), random.uniform(0, S); r = random.uniform(2, 4.5)
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                d.ellipse((x + ox - r, y + oy - r, x + ox + r, y + oy + r), fill=hexc(fg, 150))
    pts = []
    while len(pts) < n:
        x, y = random.uniform(0, S), random.uniform(0, S)
        if all(min(abs(x - a), S - abs(x - a)) ** 2 + min(abs(y - b), S - abs(y - b)) ** 2 > 130 ** 2 for a, b in pts):
            pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        r = random.uniform(34, 58); col = hexc(accent) if i % 5 == 0 else hexc(fg)
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                snowflake(d, x + ox, y + oy, r, col, 6)
    im.save(OUT + name + '.png')

pattern('pat_red', 'B5202B', 'FFFFFF', 'F2C14E')
pattern('pat_blue', '1D4FA0', 'FFFFFF', 'BFD9FF')
pattern('pat_green', '17734A', 'FFFFFF', 'F2C14E')
pattern('pat_pink', 'E2558F', 'FFFFFF', 'FFE0EC')

# ---------- пряничный жестяной домик
BROWN = '8E4E2C'; ICING = 'FFF8EE'
def bricks(d, W, H, y0=0):
    for row, y in enumerate(range(y0, H, 34)):
        d.line((0, y, W, y), fill=hexc('7A4024'), width=2)
        off = 0 if row % 2 else 40
        for x in range(-off, W, 80):
            d.line((x, y, x, y + 34), fill=hexc('7A4024'), width=2)

def icing_top(d, W, y, amp=22, step=60):
    d.rectangle((0, 0, W, y), fill=hexc(ICING))
    for x in range(0, W + step, step):
        d.ellipse((x - step / 2, y - amp, x + step / 2, y + amp), fill=hexc(ICING))
    for x in range(step // 2, W, step * 2):
        L = random.uniform(18, 40)
        d.rounded_rectangle((x - 7, y, x + 7, y + L), 7, fill=hexc(ICING))

def snow_bottom(d, W, H, h=46):
    d.rectangle((0, H - h, W, H), fill=hexc('FFFFFF'))
    for x in range(0, W + 80, 80):
        d.ellipse((x - 50, H - h - 22, x + 50, H - h + 22), fill=hexc('FFFFFF'))

def window(d, cx, cy, w, h):
    d.rounded_rectangle((cx - w / 2 - 12, cy - h / 2 - 12, cx + w / 2 + 12, cy + h / 2 + 12), 22, fill=hexc(ICING))
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 14, fill=hexc('FFC85A'))
    d.ellipse((cx - w * 0.35, cy - h * 0.35, cx + w * 0.35, cy + h * 0.35), fill=hexc('FFE7A6'))
    d.rectangle((cx - 5, cy - h / 2, cx + 5, cy + h / 2), fill=hexc(ICING))
    d.rectangle((cx - w / 2, cy - 5, cx + w / 2, cy + 5), fill=hexc(ICING))
    # снег на подоконнике
    d.rounded_rectangle((cx - w / 2 - 22, cy + h / 2 + 4, cx + w / 2 + 22, cy + h / 2 + 26), 12, fill=hexc('FFFFFF'))

def house_wall(name, W, H, door):
    im = Image.new('RGBA', (W, H), hexc(BROWN)); d = ImageDraw.Draw(im)
    bricks(d, W, H, 40)
    icing_top(d, W, 26)
    if door:
        dw, dh = 170, 300; cx = W / 2
        d.rounded_rectangle((cx - dw / 2 - 14, H - dh - 60, cx + dw / 2 + 14, H), 70, fill=hexc(ICING))
        d.rounded_rectangle((cx - dw / 2, H - dh - 46, cx + dw / 2, H), 60, fill=hexc('8E1B24'))
        d.ellipse((cx + 40, H - dh / 2 - 30, cx + 56, H - dh / 2 - 14), fill=hexc('F2C14E'))
        # венок
        wy = H - dh - 5
        for k in range(20):
            a = math.tau * k / 20; d.ellipse((cx + 48 * math.cos(a) - 16, wy + 48 * math.sin(a) - 16, cx + 48 * math.cos(a) + 16, wy + 48 * math.sin(a) + 16), fill=hexc('2E7D3A'))
        for k in range(6):
            a = math.tau * k / 6 + 0.3; d.ellipse((cx + 48 * math.cos(a) - 7, wy + 48 * math.sin(a) - 7, cx + 48 * math.cos(a) + 7, wy + 48 * math.sin(a) + 7), fill=hexc('D7263D'))
        window(d, W * 0.2, H * 0.47, 150, 150); window(d, W * 0.8, H * 0.47, 150, 150)
    else:
        window(d, W * 0.5, H * 0.47, 170, 150)
    snow_bottom(d, W, H)
    # гирлянда
    for i, x in enumerate(range(30, W, 55)):
        y = 70 + 14 * math.sin(i * 0.9)
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=hexc(['FF4B4B', 'FFD34E', '4BC0FF', '7BE36A'][i % 4]))
    im.save(OUT + name + '.png')

house_wall('house_front', 1100, 520, True)
house_wall('house_side', 800, 520, False)

def roof(name, W=1100, H=560):
    im = Image.new('RGBA', (W, H), hexc('B5202B')); d = ImageDraw.Draw(im)
    for r, y in enumerate(range(H - 40, 0, -46)):
        off = 0 if r % 2 else 35
        for x in range(-off, W + 70, 70):
            d.pieslice((x - 35, y - 35, x + 35, y + 35), 0, 180, fill=hexc('C7323C'), outline=hexc('8E1B24'), width=3)
    # снег сверху (у конька) — верх картинки
    sn = Image.new('RGBA', (W, H), (0, 0, 0, 0)); s = ImageDraw.Draw(sn)
    s.rectangle((0, 0, W, H * 0.16), fill=hexc('FFFFFF'))
    for x in range(0, W + 90, 90):
        s.ellipse((x - 60, H * 0.16 - 30, x + 60, H * 0.16 + 30 * random.uniform(0.6, 1.4)), fill=hexc('FFFFFF'))
    for _ in range(9):
        x, y = random.uniform(40, W - 40), random.uniform(H * 0.35, H * 0.8); r = random.uniform(30, 55)
        s.ellipse((x - r * 1.6, y - r * 0.55, x + r * 1.6, y + r * 0.55), fill=hexc('FFFFFF'))
    sn = sn.filter(ImageFilter.GaussianBlur(1.5)); im.alpha_composite(sn)
    # глазурь по нижнему краю
    for x in range(0, W + 40, 40):
        d.ellipse((x - 22, H - 26, x + 22, H + 18), fill=hexc(ICING))
    for x in range(20, W, 80):
        d.rounded_rectangle((x - 6, H - 20, x + 6, H + 30 * random.uniform(0.3, 1)), 6, fill=hexc(ICING))
    im.save(OUT + name + '.png')
roof('house_roof')

def gable(name, W=800, H=420):
    im = Image.new('RGBA', (W, H), hexc(BROWN)); d = ImageDraw.Draw(im)
    bricks(d, W, H)
    cx, cy = W / 2, H * 0.62
    d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=hexc(ICING)); d.ellipse((cx - 56, cy - 56, cx + 56, cy + 56), fill=hexc('FFC85A'))
    d.rectangle((cx - 4, cy - 56, cx + 4, cy + 56), fill=hexc(ICING)); d.rectangle((cx - 56, cy - 4, cx + 56, cy + 4), fill=hexc(ICING))
    im.save(OUT + name + '.png')
gable('house_gable')

# ---------- лицо барашка
def sheep_face(name, S=600):
    im = Image.new('RGBA', (S, S), hexc('E9D7C3')); d = ImageDraw.Draw(im)
    for k in range(4000):
        x, y = random.uniform(0, S), random.uniform(0, S); c = random.randint(-10, 10)
        d.point((x, y), fill=(233 + c, 215 + c, 195 + c, 255))
    ex = 0.30 * S
    for sx in (-1, 1):
        cx, cy = S / 2 + sx * ex * 0.55, S * 0.42
        d.ellipse((cx - 34, cy - 40, cx + 34, cy + 40), fill=hexc('2A1E1A'))
        d.ellipse((cx - 12 + 8, cy - 26, cx + 8 + 4, cy - 10), fill=hexc('FFFFFF'))
        d.ellipse((cx - 40 + sx * 12, cy + 52, cx + 24 + sx * 12, cy + 80), fill=hexc('F4A7B9', 160))  # щёчки
    d.ellipse((S / 2 - 40, S * 0.60, S / 2 + 40, S * 0.67), fill=hexc('B9707A'))
    d.line((S / 2, S * 0.67, S / 2, S * 0.72), fill=hexc('5A3A30'), width=6)
    d.arc((S / 2 - 34, S * 0.66, S / 2, S * 0.76), 10, 150, fill=hexc('5A3A30'), width=6)
    d.arc((S / 2, S * 0.66, S / 2 + 34, S * 0.76), 30, 170, fill=hexc('5A3A30'), width=6)
    im = im.filter(ImageFilter.GaussianBlur(0.8))
    im.save(OUT + name + '.png')
sheep_face('sheep_face')
print('ok')
