"""Пиксель-арт 16×16 для nest.py (матрёшка из кирпичиков): звезда → снежинка → подарок → часы → 2027.
Пишет tools/nest_ny.json и превью."""
import json, math, sys
N = 16
def blank(): return [["." for _ in range(N)] for _ in range(N)]
def rows(g): return ["".join(r) for r in g]

# P0 звезда
star = [
"................",
".......yy.......",
".......yy.......",
"......yyyy......",
"......yyyo......",
".yyyyyyyyyyyyyo.",
"..yyyyyyyyyyyo..",
"...yyyyyyyyyo...",
"....yyyyyyyo....",
"....yyyyyyyo....",
"...yyyyyyyyyo...",
"...yyyo..yyyo...",
"..yyo......yyo..",
"..yo........yo..",
"................",
"................"]
star = [list(r) for r in star]
for c, r in ((1, 1), (13, 2), (2, 9), (14, 11), (6, 14), (12, 14)):
    if star[r][c] == ".": star[r][c] = "w"

# P1 снежинка (центр 7,7)
g = blank()
def put(c, r, ch):
    if 0 <= c < N and 0 <= r < N: g[r][c] = ch
C0 = 8
for d in range(1, 7):
    for dc, dr in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        put(C0 + dc * d, C0 + dr * d, "w")
for d in range(1, 5):
    for dc, dr in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        put(C0 + dc * d, C0 + dr * d, "c")
for dc, dr in ((0, 1), (0, -1), (1, 0), (-1, 0)):    # веточки на осях
    for k in (3, 5):
        pc, pr = -dr, dc                              # перпендикуляр
        a = k - 1
        put(C0 + dc * k + pc, C0 + dr * k + pr, "w")
        put(C0 + dc * k - pc, C0 + dr * k - pr, "w")
put(C0, C0, "c")
for c, r in ((1, 1), (14, 2), (2, 13), (13, 14)):
    put(c, r, "w")
snow = g

# P2 подарок
gift = [
"................",
"................",
"....GGG..GGG....",
"...G...GG...G...",
"...G...GG...G...",
"....GGGGGGGG....",
".rrrrrrGGrrrrrR.",
".rrrrrrGGrrrrrR.",
".RRRRRRGGRRRRRR.",
"..rrrrrGGrrrrR..",
"..rrrrrGGrrrrR..",
"..rrrrrGGrrrrR..",
"..rrrrrGGrrrrR..",
"..rrrrrGGrrrrR..",
"..RRRRRGGRRRRR..",
"................"]
gift = [list(r) for r in gift]
for c, r in ((1, 1), (14, 2), (1, 12), (14, 13)):
    gift[r][c] = "w"

# P3 часы 11:55 (центр между клетками 7 и 8 → 8.0, 8.0)
g = blank()
for r in range(N):
    for c in range(N):
        d = math.hypot(c + 0.5 - 8, r + 0.5 - 8)
        if d <= 5.6: g[r][c] = "w"
        elif d <= 7.5: g[r][c] = "o" if (c + 0.5 - 8) + (r + 0.5 - 8) > -3 else "y"
MARKS = {(7, 2): "r", (8, 2): "r", (13, 7): "r", (13, 8): "r", (7, 13): "r", (8, 13): "r", (2, 7): "r", (2, 8): "r",
         (10, 3): "k", (12, 5): "k", (12, 10): "k", (10, 12): "k", (5, 12): "k", (3, 10): "k", (3, 5): "k", (5, 3): "k"}
for (c, r), ch in MARKS.items():
    g[r][c] = ch
for c, r in ((8, 4), (8, 5), (8, 6), (8, 7)):         # часовая — на 12
    g[r][c] = "k"
for c, r in ((4, 8), (5, 8), (6, 8), (7, 8)):         # минутная — на 9: 23:45, без четверти полночь
    g[r][c] = "k"
g[8][8] = "r"                                         # центр
clock = g

# P4 2027
D = {"2": [".####.", "##..##", "....##", "..###.", ".##...", "##....", "######"],
     "0": [".####.", "##..##", "##..##", "##..##", "##..##", "##..##", ".####."],
     "7": ["######", "....##", "...##.", "..##..", "..##..", "..##..", "..##.."]}
g = blank()
for (ch, c0, r0, col) in (("2", 1, 1, "r"), ("0", 9, 1, "y"), ("2", 1, 9, "g"), ("7", 9, 9, "b")):
    for rr, line in enumerate(D[ch]):
        for cc, x in enumerate(line):
            if x == "#": g[r0 + rr][c0 + cc] = col
for c, r in ((0, 0), (15, 8), (7, 3), (8, 12), (15, 0), (0, 15)):
    if g[r][c] == ".": g[r][c] = "w"
y2027 = g

PAL = {".": (0.012, 0.018, 0.07), "y": (1.0, 0.80, 0.08), "o": (1.0, 0.42, 0.04), "w": (0.92, 0.93, 0.96), "c": (0.30, 0.72, 1.0),
       "b": (0.10, 0.32, 0.98), "r": (0.92, 0.06, 0.08), "R": (0.45, 0.02, 0.03), "g": (0.10, 0.75, 0.25), "G": (1.0, 0.68, 0.12),
       "k": (0.02, 0.02, 0.025), "p": (0.95, 0.25, 0.65), "v": (0.55, 0.20, 0.92)}
pics = [rows(star), rows(snow), rows(gift), rows(clock), rows(y2027)]
# клетка ребёнка в каждой картинке (столбец, ряд сверху): 0 — стартовый кирпичик в звезде; дальше — где сидит предыдущая картинка
child = [[7, 8], [9, 6], [6, 4], [8, 8], [7, 8]]
for i, (c, r) in enumerate(child):
    print(i, "клетка", (c, r), "цвет", pics[i][r][c])
json.dump({"pal": PAL, "pics": pics, "child": child, "names": ["star", "snowflake", "gift", "clock", "2027"]},
          open(sys.argv[1], "w"), ensure_ascii=False, indent=0)
from PIL import Image, ImageDraw
S = 16
im = Image.new("RGB", (5 * (N * S + 8), N * S))
dr = ImageDraw.Draw(im)
for i, p in enumerate(pics):
    for r, line in enumerate(p):
        for c, ch in enumerate(line):
            col = tuple(int(255 * min(1, v ** (1 / 2.2))) for v in PAL[ch])
            x0 = i * (N * S + 8) + c * S
            dr.rectangle([x0, r * S, x0 + S - 2, r * S + S - 2], fill=col)
    c, r = child[i]
    x0 = i * (N * S + 8) + c * S
    dr.rectangle([x0, r * S, x0 + S - 2, r * S + S - 2], outline=(255, 0, 255))
im.save(sys.argv[2])
