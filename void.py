"""Радужные кольца вокруг бездны (Beautiful Shorts, 29.12.2026). Пол — игрушечные кирпичики 1×1 с шипом, посередине — чёрная дыра
размером в одну клетку. Мелкие кирпичики (клетка 1/N, N = 2R+1) падают сверху волной по кругу и кольцами R…1 заполняют дыру; в центре
остаётся дыра 1/N, камера ныряет в неё (в N раз) — последний кадр переходит в первый, петля бесшовная.
Цвет кирпичика — оттенок по углу вокруг дыры (радужный круг, сверху красный, по часовой — к фиолетовому), одинаковый на всех уровнях.
Сцена строится заново на каждый кадр (как nest.py): родитель (клетка N), пол (1), мелкие (1/N). Свет — солнце и небо: от масштаба
не зависят. Повод: Loop Verse «4 Rings Around the Void» (2,2 млн за 2,5 дня, скан 29.12).
blender -b -P void.py -- name=N [frames=…|range=S-E] [res=900x1600] [samples=12] [R=4] [fw=2.6] [tilt=38] [az=45] [lens=35]
30.12: вид «стеклянные плитки» (как плитки final56/68, наш лучший): bmat=glass (полупрозрачное стекло со свечением temit), stud=0 (без шипа —
плоская плитка), glow=1 (ореол Fog Glow в композиторе, gthr/gsize).
30.12 вечер: bmat=metal (металлик, metal=, brough=), pal=gs (шахматка золото/серебро) | jewel (золото + рубин, бирюза, аметист, изумруд
по кольцам) | rainbow, stud=4 (четыре шипа — плитка 2×2, sr=0.16). Повод: Loop Verse «Mini Bricks Drop Near the Void» (1,1 млн за 16 ч) и
«Metallic Silver & Gold Bricks Around the Void» (249 тыс. за 6 ч), скан 30.12.
31.12: pal=pastel — светлая пастель (молочно-белый + розовый, голубой, мятный, сливочный по кольцам), пластик. Повод: самая быстрая бездна
Loop Verse «4 Rings Around the Void» (2,2 млн) — светлая пастель, а наши кирпичики на тёмном (сердце, матрёшка) слабые.
31.12 вечер: pal=gc — тёмный металл + малиновый (Loop Verse «Gunmetal & Crimson Bricks Around the Void»), pal=gg — золото + тёмный металл;
цвета gunc=, crimc= (линейные).
1.01.2027: pal=amethyst — белый мрамор с золотой рамкой-инкрустацией (mwhite=, mscale=, fr0=, fr1=) + аметистовое стекло (amc=, amc2=,
trans=, temit=); плитки мрамора повёрнуты на 90°·n по клетке (рисунок разный, петля бесшовная).
2.01.2027: pal=flags — на каждой плитке флаг страны (атлас tex/flags80.png из tools/flags_atlas.py: 80 флагов, кольцо 1 — главные страны
канала), флаг — по координатам самой плитки (на боках — цвет края флага), ставить с az=0 (флаги прямо, верх флага — к дальнему краю),
stud=0. Повод: FSRS «120 Flag Puzzle Cubes Perfect Loop 🌏 Can you find your flag?» (43 тыс. за сутки при 0,3–1,7 тыс. у их остальных
новых). pal=sb — шахматка серебро + синий металлик (sbc=)."""
import colorsys
import json
import math
import os
import random
import subprocess
import sys
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "void")
W, H = map(int, A.get("res", "540x960").split("x"))
FPS = 30
R = int(A.get("R", "4"))                       # колец мелких кирпичиков
N = 2 * R + 1                                  # во столько раз мельче следующий уровень и во столько раз приближает камера
RP = int(A.get("RP", "2"))                     # колец родителя (клетка N) вокруг пола
RINGS = [float(v) for v in A.get("rings", "1.0,0.85,0.7,0.5").split(",")]   # длительность волны колец R, R−1, …, 1 (с)
RINGS += [RINGS[-1]] * (R - len(RINGS))
GAPR = float(A.get("gapr", "0.1"))             # пауза между кольцами
T0 = float(A.get("t0", "0.5"))                 # первая посадка
FALL, B1, B2 = int(A.get("fall", "14")), int(A.get("b1", "7")), int(A.get("b2", "4"))
ZPRE = float(A.get("zpre", "0.3"))             # зум начинается через столько после последней посадки
ZOOM = float(A.get("zoom", "2.6"))
HOLD = float(A.get("hold", "0.1"))
AZ = math.radians(float(A.get("az", "45")))   # 45 — клетки ромбами
TILT = math.radians(float(A.get("tilt", "38")))   # от вертикали
FW = float(A.get("fw", "2.6"))                 # ширина кадра на дыре в клетках пола (в начале)
TY = float(A.get("ty", "0.0"))                 # сдвиг точки взгляда к дальнему краю (доля ширины кадра): дыра ниже/выше центра
ALT = A.get("alt", "1") == "1"                 # кольца по очереди: по часовой / против
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)

UP = Vector((math.sin(AZ), math.cos(AZ), 0))   # куда смотрит камера по горизонтали = верх кадра
RT = Vector((math.cos(AZ), -math.sin(AZ), 0))  # вправо по кадру
UPANG = math.atan2(UP.y, UP.x)


def ring_cells(k):
    return [(i, j) for i in range(-k, k + 1) for j in range(-k, k + 1) if max(abs(i), abs(j)) == k]


def scr_key(c):
    """угол клетки от верха кадра по часовой (0…2π)"""
    p = Vector((c[0], c[1], 0))
    a = math.atan2(p.dot(UP), p.dot(RT))       # от «вправо» против часовой
    return (math.pi / 2 - a) % (2 * math.pi)


# ---------------- расписание: кольцо R первым, волна по кругу от верха кадра ----------------
LAND = {}                                      # (i, j) → время посадки, с
RING_END = []
t = T0
for n_, k in enumerate(range(R, 0, -1)):
    cells = sorted(ring_cells(k), key=scr_key)
    if ALT and n_ % 2 == 1:
        cells = [cells[0]] + cells[1:][::-1]
    d = RINGS[n_]
    for m, c in enumerate(cells):
        LAND[c] = t + d * m / len(cells)
    RING_END.append(t + d * (len(cells) - 1) / len(cells))
    t += d + GAPR
ZS = max(LAND.values()) + ZPRE
ZE = ZS + ZOOM
T = int(round((ZE + HOLD) * FPS))


def hue_of(c):
    return ((UPANG - math.atan2(c[1], c[0])) / (2 * math.pi)) % 1.0


json.dump({"fps": FPS, "loop": T, "R": R, "N": N, "b": [B1, B2], "zs": ZS, "ze": ZE, "ring_end": RING_END,
           "land": sorted([[LAND[c], max(abs(c[0]), abs(c[1])), hue_of(c)] for c in LAND])},
          open(OUT / "events.json", "w"))
MULTI = "range" in A or "," in A.get("frames", "1")
if MULTI and A.get("one") != "1":              # каждый кадр — своим процессом (сцена своя на каждый кадр)
    if "range" in A:
        s0, e0 = map(int, A["range"].split("-"))
        FR = list(range(s0, min(e0, T) + 1))
    else:
        FR = [min(int(v), T) for v in A["frames"].split(",")]
    base = [a for a in sys.argv[sys.argv.index("--") + 1:] if not a.startswith(("range=", "frames="))]
    bad = []
    for f in FR:
        dst = OUT / f"f_{f:04d}.jpg"
        for attempt in range(3):
            if dst.exists():
                break
            r = subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__),
                                "--", *base, f"frames={f}", "one=1"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            print(f"кадр {f} попытка {attempt + 1} код {r.returncode}", flush=True)
            if r.returncode != 0:
                print(r.stdout[-1500:], flush=True)
        if not dst.exists():
            bad.append(f)
    print("кадров", T, "не вышли:", bad or "нет", flush=True)
    os._exit(1 if bad else 0)

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 12))
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = float(A.get("noise", "0.05"))
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.transmission_bounces = 8
sc.cycles.caustics_reflective = False
sc.cycles.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 94
sc.view_settings.view_transform = A.get("vt", "Standard")
try:
    sc.view_settings.look = A.get("look", "None")
except Exception:
    pass
sc.view_settings.exposure = float(A.get("ev", "0.0"))

# ---------------- материалы: оттенок по углу, кольца через одно чуть темнее ----------------
MATS = {}
SAT, VAL, RINGV = float(A.get("sat", "0.80")), float(A.get("val", "0.95")), float(A.get("ringv", "0.10"))
HBINS = 72
GLASS = A.get("bmat", "plastic") == "glass"
METAL = A.get("bmat", "plastic") == "metal"     # 30.12 вечер: металлик (золото, серебро, цветной металл)
PAL = A.get("pal", "rainbow")                   # rainbow — радужный круг; gs — шахматка золото/серебро; jewel — золото + цвет кольца
# линейные цвета металлов (F0) и «драгоценных» металликов
GOLD, SILVER = (1.0, 0.71, 0.29), (0.93, 0.93, 0.95)
JEWEL = [(0.55, 0.015, 0.04), (0.02, 0.32, 0.36), (0.20, 0.03, 0.42), (0.02, 0.33, 0.10)]   # рубин, бирюза, аметист, изумруд
# 31.12: pal=pastel — шахматка: молочно-белый + пастель кольца (розовый, голубой, мятный, сливочно-жёлтый), sRGB → линейный
_pw = float(A.get("pwhite", "0.95"))           # яркость «белого» (sRGB): 0.95 под Standard выбеливается — 0.80–0.86
PWHITE = tuple(v ** 2.2 for v in (_pw, _pw, _pw * 0.98))
GUNMETAL, CRIMSON = tuple(float(v) for v in A.get("gunc", "0.16,0.17,0.19").split(",")), tuple(float(v) for v in A.get("crimc", "0.55,0.015,0.035").split(","))
PASTEL = [tuple(v ** 2.2 for v in rgb) for rgb in ((0.96, 0.56, 0.64), (0.55, 0.70, 0.96), (0.52, 0.88, 0.80), (0.97, 0.86, 0.50))]
# 1.01.2027: pal=amethyst — шахматка: белый мрамор с тонкой золотой рамкой-инкрустацией + аметистовое стекло (кольца через одно
# темнее/светлее). Повод: в скане «void loop satisfying» за месяц — «Wait for the Last Amethyst Piece… Can You Spot the Loop? 💎»
# (аметистовое стекло + белые плитки с золотом), а наши кислотные цвета на телефоне выглядят дёшево (final75).
_mw = float(A.get("mwhite", "0.84"))          # яркость мрамора (sRGB)
MWHITE = tuple(v ** 2.2 for v in (_mw, _mw * 0.995, _mw * 0.985))
MVEIN = tuple(v ** 2.2 for v in (0.52, 0.52, 0.56))
AMETHYST = [tuple(float(v) for v in A.get("amc", "0.24,0.05,0.55").split(",")),
            tuple(float(v) for v in A.get("amc2", "0.40,0.18,0.78").split(","))]


SAPPH = tuple(float(v) for v in A.get("sbc", "0.02,0.07,0.42").split(","))   # 2.01: синий металлик для pal=sb
FLAGS = {}                                      # 2.01: pal=flags — клетка → номер флага в атласе
if PAL == "flags":
    _fj = json.load(open(Path(__file__).resolve().parent / "tex" / "flags80.json"))
    FCOLS, FROWS = _fj["cols"], _fj["rows"]
    for _k, _codes in enumerate(_fj["rings"], start=1):
        _cells = sorted([(i, j) for i in range(-_k, _k + 1) for j in range(-_k, _k + 1) if max(abs(i), abs(j)) == _k],
                        key=lambda c: (math.pi / 2 - math.atan2(c[0] * math.sin(AZ) + c[1] * math.cos(AZ),
                                                                 c[0] * math.cos(AZ) - c[1] * math.sin(AZ))) % (2 * math.pi))
        for _c, _code in zip(_cells, _codes):
            FLAGS[_c] = _fj["codes"].index(_code)
    FIMG = bpy.data.images.load(str(Path(__file__).resolve().parent / "tex" / "flags80.png"))


def pal_of(c):
    """цвет клетки (зависит только от клетки — одинаков на всех уровнях, петля бесшовная) → (ключ, rgb линейный)"""
    k = max(abs(c[0]), abs(c[1]))
    if PAL == "gs":
        q = (c[0] + c[1]) % 2
        return ("gs", q), (GOLD if q == 0 else SILVER)
    if PAL == "jewel":
        if (c[0] + c[1]) % 2 == 0:
            return ("j", "g"), GOLD
        return ("j", (k - 1) % len(JEWEL)), JEWEL[(k - 1) % len(JEWEL)]
    if PAL in ("gc", "gg"):                     # 31.12 вечер: gc — шахматка тёмный металл (gunmetal) + малиновый металлик; gg — золото + gunmetal
        q = (c[0] + c[1]) % 2
        return (PAL, q), ((GUNMETAL if q == 0 else CRIMSON) if PAL == "gc" else (GOLD if q == 0 else GUNMETAL))
    if PAL == "pastel":
        if (c[0] + c[1]) % 2 == 0:
            return ("p", "w"), PWHITE
        return ("p", (k - 1) % len(PASTEL)), PASTEL[(k - 1) % len(PASTEL)]
    if PAL == "amethyst":
        if (c[0] + c[1]) % 2 == 0:
            return ("am", "w"), MWHITE
        return ("am", k % 2), AMETHYST[k % 2]
    if PAL == "sb":
        q = (c[0] + c[1]) % 2
        return ("sb", q), (SILVER if q == 0 else SAPPH)
    if PAL == "flags":
        return ("f", FLAGS.get(c, 0)), (0.5, 0.5, 0.5)
    hb = int(round(hue_of(c) * HBINS)) % HBINS
    rgb = colorsys.hsv_to_rgb(hb / HBINS, SAT, VAL * (1 - RINGV * (k % 2 == 0)))
    return (hb, k % 2), tuple(v ** 2.2 for v in rgb)


def _mth(nt, op, a, b=0.0):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    for j, v in enumerate((a, b)):
        if isinstance(v, (int, float)):
            n.inputs[j].default_value = v
        else:
            nt.links.new(v, n.inputs[j])
    return n.outputs[0]


def marble_gold_mat(name):
    """белый мрамор + золотая рамка на верхней грани. Узор — в координатах самой плитки (Object): одинаков на всех уровнях,
    петля бесшовная; разнообразие — поворот плитки на 90°·n по клетке (brick())."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sp.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = float(A.get("mscale", "2.2"))
    nz.inputs["Detail"].default_value = 8
    nz.inputs["Distortion"].default_value = float(A.get("mdist", "3.0"))
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB")
    els = rp.color_ramp.elements
    w = float(A.get("mvw", "0.025"))
    els[0].position, els[0].color = 0.5 - w, (*MWHITE, 1)
    els[1].position, els[1].color = 0.5 + w, (*MWHITE, 1)
    mid = els.new(0.5)
    mid.color = (*MVEIN, 1)
    nt.links.new(nz.outputs["Fac"], rp.inputs[0])
    ax = _mth(nt, "ABSOLUTE", sp.outputs["X"])
    ay = _mth(nt, "ABSOLUTE", sp.outputs["Y"])
    mx = _mth(nt, "MAXIMUM", ax, ay)
    f0, f1 = float(A.get("fr0", "0.30")), float(A.get("fr1", "0.33"))
    fr = _mth(nt, "MULTIPLY", _mth(nt, "GREATER_THAN", mx, f0), _mth(nt, "LESS_THAN", mx, f1))
    fr = _mth(nt, "MULTIPLY", fr, _mth(nt, "GREATER_THAN", sp.outputs["Z"], HB - 0.004))   # только верхняя грань
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(fr, mix.inputs[0])
    nt.links.new(rp.outputs["Color"], mix.inputs[6])
    mix.inputs[7].default_value = (*GOLD, 1)
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    nt.links.new(fr, b.inputs["Metallic"])
    nt.links.new(_mth(nt, "ADD", _mth(nt, "MULTIPLY", fr, 0.06), float(A.get("mrough", "0.12"))), b.inputs["Roughness"])
    b.inputs["Coat Weight"].default_value = float(A.get("mcoat", "0.6"))
    return m


def amethyst_mat(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = float(A.get("brough", "0.03"))
    b.inputs["Coat Weight"].default_value = 1.0
    b.inputs["Transmission Weight"].default_value = float(A.get("trans", "0.45"))
    b.inputs["IOR"].default_value = 1.55
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = float(A.get("temit", "0.12"))
    return m


def flag_mat(name, idx):
    """флаг из атласа на верхней грани плитки (координаты Object: x, y ∈ ±(1−GAP)/2), на боках — цвет края флага"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    ins = 0.985                                 # отступ от края клетки атласа — без ореола соседнего флага
    col, row = idx % FCOLS, idx // FCOLS
    mp.inputs["Scale"].default_value = (ins / (FCOLS * (1 - GAP)), ins / (FROWS * (1 - GAP)), 0)
    mp.inputs["Location"].default_value = ((col + 0.5) / FCOLS, (FROWS - 1 - row + 0.5) / FROWS, 0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = FIMG
    im.extension = "EXTEND"
    im.interpolation = "Cubic"
    nt.links.new(mp.outputs["Vector"], im.inputs["Vector"])
    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = float(A.get("fsat", "1.05"))
    hsv.inputs["Value"].default_value = float(A.get("fval", "0.85"))
    nt.links.new(im.outputs["Color"], hsv.inputs["Color"])
    nt.links.new(hsv.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = float(A.get("brough", "0.25"))
    b.inputs["Coat Weight"].default_value = float(A.get("coat", "0.7"))
    b.inputs["Coat Roughness"].default_value = 0.04
    nt.links.new(hsv.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = float(A.get("temit", "0.06"))
    return m


def cmat(c):
    key, rgb = pal_of(c)
    if key in MATS:
        return MATS[key]
    if PAL == "flags":
        MATS[key] = flag_mat(f"m{len(MATS)}", key[1])
        return MATS[key]
    if PAL == "amethyst":
        MATS[key] = marble_gold_mat(f"m{len(MATS)}") if key[1] == "w" else amethyst_mat(f"m{len(MATS)}", rgb)
        return MATS[key]
    m = bpy.data.materials.new(f"m{len(MATS)}")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = float(A.get("brough", "0.04" if GLASS else ("0.28" if METAL else "0.22")))
    b.inputs["Coat Weight"].default_value = float(A.get("coat", "1.0" if GLASS else "0.5"))
    if GLASS:
        b.inputs["Transmission Weight"].default_value = float(A.get("trans", "0.5"))
        b.inputs["IOR"].default_value = 1.5
    if METAL:
        b.inputs["Metallic"].default_value = float(A.get("metal", "1.0"))
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = float(A.get("temit", "0.0" if METAL else "0.25"))
    MATS[key] = m
    return m


# ---------------- кирпичик 1×1 с шипом (начало — середина низа, верх тела в z = HB) ----------------
GAP = float(A.get("gap", "0.05"))
HB = float(A.get("hb", "0.5"))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, HB / 2))
_c = bpy.context.active_object
_c.scale = (1 - GAP, 1 - GAP, HB)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
_bv = _c.modifiers.new("bev", "BEVEL")
_bv.width = float(A.get("bbev", "0.07"))
_bv.segments = 3
_bv.limit_method = "NONE"
try:
    _bv.harden_normals = True
except Exception:
    pass
bpy.ops.object.shade_smooth()
bpy.ops.object.modifier_apply(modifier="bev")
SH = float(A.get("sh", "0.17"))
STUD = A.get("stud", "1")                      # 0 — без шипа, 1 — один шип посередине, 4 — четыре шипа (плитка 2×2, как Loop Verse)
SR = float(A.get("sr", "0.30" if STUD != "4" else "0.16"))
SPOS = [(0, 0)] if STUD != "4" else [(dx, dy) for dx in (-0.25, 0.25) for dy in (-0.25, 0.25)]
studs = []
for dx, dy in SPOS:
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=SR, depth=SH, location=(dx, dy, HB + SH / 2 - 0.002))
    _s = bpy.context.active_object
    _sv = _s.modifiers.new("bev", "BEVEL")
    _sv.width = SH * 0.3
    _sv.segments = 3
    _sv.limit_method = "ANGLE"
    try:
        _sv.harden_normals = True
    except Exception:
        pass
    bpy.ops.object.shade_smooth()
    bpy.ops.object.modifier_apply(modifier="bev")
    studs.append(_s)
bpy.ops.object.select_all(action="DESELECT")
if STUD != "0":
    _c.select_set(True)
    for _s in studs:
        _s.select_set(True)
    bpy.context.view_layer.objects.active = _c
    bpy.ops.object.join()
else:
    for _s in studs:
        bpy.data.objects.remove(_s, do_unlink=True)
    bpy.context.view_layer.objects.active = _c
    _c.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)
BRICK = _c.data
BRICK.materials.append(cmat((1, 0)))
bpy.data.objects.remove(_c, do_unlink=True)
NOBJ = [0]


def brick(c, s, dz=0.0, rot=(0, 0, 0)):
    """кирпичик клетки c уровня с клеткой s: верх тела в z = 0 (+dz)"""
    NOBJ[0] += 1
    o = bpy.data.objects.new(f"b{NOBJ[0]}", BRICK)
    sc.collection.objects.link(o)
    o.rotation_mode = "XYZ"
    o.location = (c[0] * s, c[1] * s, -HB * s + dz)
    if PAL == "amethyst":                       # плитка симметрична — поворот на 90°·n меняет только рисунок мрамора (по клетке, бесшовно)
        rot = (rot[0], rot[1], rot[2] + math.pi / 2 * ((3 * c[0] + 5 * c[1]) % 4))
    o.rotation_euler = rot
    o.scale = (s, s, s)
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = cmat(c)
    return o


F = int(A.get("frames", "1").split(",")[0])
tf = (F - 1) / FPS

# ---------------- камера ----------------
cd_ = bpy.data.cameras.new("cam")
cd_.sensor_fit = "VERTICAL"
cd_.sensor_height = 24
cd_.lens = float(A.get("lens", "35"))
HFOV = 2 * math.atan(12 * W / H / cd_.lens)
D0 = FW / 2 / math.tan(HFOV / 2)
cam = bpy.data.objects.new("cam", cd_)
sc.collection.objects.link(cam)
sc.camera = cam


def place_cam(zz):
    k = N ** (-zz)                              # всё приближение — масштаб вокруг центра дыры
    D = D0 * k
    tgt = UP * (TY * FW * k)
    cam.location = tgt - UP * (D * math.sin(TILT)) + Vector((0, 0, D * math.cos(TILT)))
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd_.clip_start = D * 0.01
    cd_.clip_end = D * 60
    bpy.context.view_layer.update()


# ---------------- мелкие кирпичики: падают из-за верхнего края, крутясь, два отскока, щелчок ----------------
place_cam(0.0)                                 # камера заполнения — стоит на месте
s1 = 1.0 / N
camz = cam.location.z
fall_list = []
for c, tl_s in LAND.items():
    tl = tl_s * FPS + 1
    ts = tl - FALL
    if F < ts:
        continue
    x, y = c[0] * s1, c[1] * s1
    if F <= tl:
        h0 = 0.0
        while h0 < camz * 0.8:                  # входит из-за верхнего края кадра (нижний край кирпичика)
            h0 += 0.02
            if world_to_camera_view(sc, cam, Vector((x, y, h0 - HB * s1))).y > 1.04:
                break
        rng = random.Random(hash(c) & 0xffff)
        r0 = (rng.uniform(-28, 28), rng.uniform(-28, 28), rng.choice([-1, 1]) * rng.uniform(90, 200))
        u = (F - ts) / FALL
        ra = max(0.0, 1.0 - u / 0.85)
        ra = ra * ra * (3 - 2 * ra)
        brick(c, s1, h0 * (1 - u * u), tuple(math.radians(v) * ra for v in r0))
    elif F <= tl + B1:
        q = (F - tl) / B1
        brick(c, s1, float(A.get("hb1", "0.6")) * s1 * 4 * q * (1 - q))
    elif F <= tl + B1 + B2:
        q = (F - tl - B1) / B2
        brick(c, s1, float(A.get("hb2", "0.18")) * s1 * 4 * q * (1 - q))
    else:
        brick(c, s1)
# пол (клетка 1) и родитель (клетка N)
for k in range(1, R + 1):
    for c in ring_cells(k):
        brick(c, 1.0)
for k in range(1, RP + 1):
    for c in ring_cells(k):
        brick(c, float(N))

tau = min(1.0, max(0.0, (tf - ZS) / ZOOM))
zz = 0.5 - 0.5 * math.cos(math.pi * tau)
place_cam(zz)


# ---------------- свет: солнце + небо (от масштаба не зависят) ----------------
def sun(name, rot_deg, energy, angle, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, "SUN")
    d.energy = energy
    d.angle = math.radians(angle)
    d.color = color
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    return o


sun("key", (float(A.get("kx", "28")), float(A.get("ky", "-18")), 0), float(A.get("kpow", "5.0")), 12, (1.0, 0.96, 0.9))
sun("fill", (-20, 25, 0), float(A.get("fpow", "0.8")), 30, (0.85, 0.9, 1.0))
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
nt = w.node_tree
bg = nt.nodes["Background"]
tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
ramp.color_ramp.elements[0].position = 0.45
ramp.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1)       # снизу — бездна
ramp.color_ramp.elements[1].position = 1.0
ramp.color_ramp.elements[1].color = (0.75, 0.78, 0.85, 1)
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = float(A.get("sky", "1.2"))

if A.get("glow") == "1":                      # неоновое свечение: Fog Glow в композиторе (как плитки fit2.py)
    sc.use_nodes = True
    nt_ = sc.node_tree
    for nd in list(nt_.nodes):
        nt_.nodes.remove(nd)
    rl = nt_.nodes.new("CompositorNodeRLayers")
    gl = nt_.nodes.new("CompositorNodeGlare")
    gl.glare_type = "FOG_GLOW"
    gl.quality = "HIGH"
    gl.threshold = float(A.get("gthr", "0.8"))
    gl.size = int(A.get("gsize", "7"))
    co_ = nt_.nodes.new("CompositorNodeComposite")
    nt_.links.new(rl.outputs["Image"], gl.inputs["Image"])
    nt_.links.new(gl.outputs["Image"], co_.inputs["Image"])
    sc.render.use_compositing = True

print(f"кадр {F}/{T}: t={tf:.2f} зум {zz:.3f}, объектов {NOBJ[0]}, D0={D0:.2f}", flush=True)
sc.render.filepath = str(OUT / f"f_{F:04d}.jpg")
bpy.ops.render.render(write_still=True)
print("кадр", F, flush=True)
