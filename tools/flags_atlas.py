"""Атлас флагов для void.py pal=flags (Beautiful Shorts, 2.01.2027): 80 флагов по кольцам бездны → tex/flags80.png + tex/flags80.json.
Флаги — PNG 320×240 из ветки flagball (flags/<alpha-2>.png, рисунки флагов — общественное достояние). Каждый флаг обрезается по центру
до 264×240 и вписывается в квадрат 256×256 (плитка квадратная), атлас 10×8.
Кольцо 1 — главные страны канала (видны крупно в начале и в конце петли), порядок — по часовой от верха кадра (az=0):
верх, верх-право, право, низ-право, низ, низ-лево, лево, верх-лево.
python3 tools/flags_atlas.py <папка с флагами>"""
import json
import sys
from pathlib import Path

from PIL import Image

RINGS = [
    "in th br vn id us ph mx",
    "jp kr gb de fr it es ca tr pk bd my ar co eg ng",
    "au nl se no ch pl pt gr cl pe za ke ma sg nz ie be at dk fi cz ro hu lk",
    "kz uz ge am az mn gt kh la mm cn ae qa kw om jo dz tn gh et tz ug cm sn cu do ec bo uy py cr pa",
]
COLS, ROWS, S = 10, 8, 256
src = Path(sys.argv[1] if len(sys.argv) > 1 else "flags")
codes = [c for r in RINGS for c in r.split()]
assert len(codes) == COLS * ROWS == len(set(codes)), len(codes)
atlas = Image.new("RGB", (COLS * S, ROWS * S), (0, 0, 0))
for n, c in enumerate(codes):
    im = Image.open(src / f"{c}.png").convert("RGB")
    w, h = im.size
    cw = min(w, round(h * 1.1))
    im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h)).resize((S, S), Image.LANCZOS)
    atlas.paste(im, ((n % COLS) * S, (n // COLS) * S))
out = Path(__file__).resolve().parent.parent / "tex"
out.mkdir(exist_ok=True)
atlas.save(out / "flags80.png", optimize=True)
json.dump({"cols": COLS, "rows": ROWS, "codes": codes, "rings": [r.split() for r in RINGS]}, open(out / "flags80.json", "w"))
print("флагов", len(codes), "→", out / "flags80.png")
