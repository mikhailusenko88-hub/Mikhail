"""Матрёшка из кирпичиков (Beautiful Shorts, H95, 29.12.2026): один игрушечный кирпичик → картинка 16×16 из кирпичиков → эта картинка —
один кирпичик следующей → … Камера смотрит почти сверху и на каждую картинку отъезжает в 16 раз (лог-зум с плавным замедлением на картинке).
Картинки и клетки, где сидит предыдущая, — в tools/nest_*.json (pal, pics — ряды сверху вниз, child — [столбец, ряд]).
Сцена строится заново на каждый кадр в своих координатах: внук (клетка 1/256), ребёнок (1/16), картинка (1), родитель (16) —
так нет больших чисел и любой кадр считается отдельно. Свет — солнце и небо: от масштаба не зависят, все уровни выглядят одинаково.
Тайминг (seg=…, hold=…) должен совпадать с nest_asm.py и nest_snd.py — они берут его из events.json.
blender -b -P nest.py -- name=N art=tools/nest_ny.json [frames=…|range=S-E] [res=900x1600] [samples=12]"""
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import bpy
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "nest")
W, H = map(int, A.get("res", "540x960").split("x"))
FPS = 30
ART = json.load(open(A.get("art", "tools/nest_ny.json")))
PICS, CHILD, PAL = ART["pics"], ART["child"], ART["pal"]
NP = len(PICS)
SEG = [float(v) for v in A.get("seg", "2.4," + ",".join(["3.0"] * (NP - 1))).split(",")]
HOLD = float(A.get("hold", "1.6"))
T = int(round((sum(SEG) + HOLD) * FPS))
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)

json.dump({"fps": FPS, "loop": T, "seg": SEG, "hold": HOLD, "n": NP}, open(OUT / "events.json", "w"))
MULTI = "range" in A or "," in A.get("frames", "1")
if MULTI and A.get("one") != "1":              # каждый кадр — своим процессом (сцена своя на каждый кадр; Blender на GitHub падает после нескольких кадров подряд)
    if "range" in A:
        s0, e0 = map(int, A["range"].split("-"))
        FR = list(range(s0, min(e0, T) + 1))
    else:
        FR = [int(v) for v in A["frames"].split(",")]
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
    print("не вышли кадры:", bad or "нет", flush=True)
    os._exit(1 if bad else 0)


def state(f):
    """кадр → (номер отъезда j, прогресс u 0…1 с замедлением на картинках)"""
    t = (f - 1) / FPS
    for j, d in enumerate(SEG):
        if t < d:
            tau = t / d
            return j, 0.5 - 0.5 * math.cos(math.pi * tau)
        t -= d
    return len(SEG) - 1, 1.0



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

# ---------------- материалы ----------------
MATS = {}


def pmat(ch):
    if ch in MATS:
        return MATS[ch]
    rgb = tuple(PAL[ch])
    m = bpy.data.materials.new("p_" + ch)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = float(A.get("brough", "0.22"))
    b.inputs["Coat Weight"].default_value = float(A.get("coat", "0.5"))
    em = float(A.get("temit", "0.25")) * (0.25 if ch in ".kR" else 1.0)
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = em
    MATS[ch] = m
    return m


# ---------------- кирпичик 1×1 с шипом (единичный, начало — середина низа) ----------------
GAP = float(A.get("gap", "0.05"))
HB = float(A.get("hb", "0.5"))                # высота тела в долях клетки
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
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=float(A.get("sr", "0.30")), depth=SH, location=(0, 0, HB + SH / 2 - 0.002))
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
bpy.ops.object.select_all(action="DESELECT")
_c.select_set(True)
_s.select_set(True)
bpy.context.view_layer.objects.active = _c
bpy.ops.object.join()
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)   # начало — середина низа: тело 0…HB, шип над ним
BRICK = _c.data
BRICK.materials.append(pmat("."))
bpy.data.objects.remove(_c, do_unlink=True)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.5))   # подложка под картинкой внутри клетки родителя (верх в z=0)
_p = bpy.context.active_object
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)   # подложка: z −1…0
PAD = _p.data
PAD.materials.append(pmat("."))
bpy.data.objects.remove(_p, do_unlink=True)

NOBJ = [0]


def obj(mesh, loc, scale, ch):
    NOBJ[0] += 1
    o = bpy.data.objects.new(f"b{NOBJ[0]}", mesh)
    sc.collection.objects.link(o)
    o.location = loc
    o.scale = scale
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = pmat(ch)
    return o


ZTOP = 0.0                                     # верх тел всех уровней — на одной высоте (шипы торчат над ним)


def cellpos(cr, s):
    c, r = cr
    return Vector(((c + 0.5 - 8) * s, (8 - r - 0.5) * s, 0))


def board(pic, center, s, skip=None, padch="."):
    """картинка 16×16 кирпичиков размером клетки s с центром center; клетку skip занимает картинка поменьше — там подложка"""
    for r, line in enumerate(pic):
        for c, ch in enumerate(line):
            p = center + cellpos((c, r), s)
            if skip is not None and (c, r) == tuple(skip):
                obj(PAD, (p.x, p.y, ZTOP - HB * s / 16), (s * (1 - GAP * 0.3), s * (1 - GAP * 0.3), HB * s), padch)   # верх — у дна кирпичиков ребёнка
                continue
            obj(BRICK, (p.x, p.y, ZTOP - HB * s), (s, s, s), ch)


F = int(A.get("frames", "1").split(",")[0])
j, u = state(F)
BG = "." * 16
# уровни в координатах картинки j (клетка 1, доска 16×16 с центром в 0)
P = PICS[j]
board(P, Vector((0, 0, 0)), 1.0, skip=CHILD[j] if j >= 1 else None)
if j >= 1:                                     # ребёнок — картинка j−1 в клетке CHILD[j]
    cC = cellpos(CHILD[j], 1.0)
    board(PICS[j - 1], cC, 1 / 16, skip=CHILD[j - 1] if j >= 2 else None)
    if j >= 2:                                 # внук — картинка j−2 в клетке CHILD[j−1] ребёнка
        cG = cC + cellpos(CHILD[j - 1], 1 / 16)
        board(PICS[j - 2], cG, 1 / 256, skip=None)
QPIC = PICS[j + 1] if j + 1 < NP else [BG] * 16
QCH = CHILD[j + 1] if j + 1 < NP else [7, 8]
cQ = -cellpos(QCH, 16.0)                       # родитель: картинка j сидит в его клетке QCH
board(QPIC, cQ, 16.0, skip=QCH)

# ---------------- камера: почти сверху, всё масштабируется вокруг точки взгляда ----------------
M = float(A.get("margin", "1.10"))            # ширина кадра = ширина того, что в кадре целиком, × M
v = M * 16 ** u                                # в начале отъезда j в кадре ребёнок (шириной 1 клетку), в конце — вся картинка (16)
wq = (16 ** u - 1) / 15
cen = cellpos(CHILD[j], 1.0) * (1 - wq)        # от центра ребёнка к центру картинки
cen.y += float(A.get("ty", "0.0")) * v        # сдвиг картинки в кадре (доля ширины кадра)
cd_ = bpy.data.cameras.new("cam")
cd_.sensor_fit = "VERTICAL"
cd_.sensor_height = 24
cd_.lens = float(A.get("lens", "40"))
hfov = 2 * math.atan(12 * W / H / cd_.lens)
D = v / 2 / math.tan(hfov / 2)
tilt = math.radians(float(A.get("tilt", "12")))
cam = bpy.data.objects.new("cam", cd_)
sc.collection.objects.link(cam)
sc.camera = cam
tgt = Vector((cen.x, cen.y, ZTOP))
cam.location = tgt + Vector((0, -D * math.sin(tilt), D * math.cos(tilt)))
cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
cd_.clip_start = D * 0.02
cd_.clip_end = D * 20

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
ramp.color_ramp.elements[0].color = (0.02, 0.02, 0.03, 1)
ramp.color_ramp.elements[1].position = 1.0
ramp.color_ramp.elements[1].color = (0.75, 0.78, 0.85, 1)
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = float(A.get("sky", "1.2"))

print(f"кадр {F}: отъезд {j}, u={u:.3f}, объектов {NOBJ[0]}, ширина кадра {v:.3f}", flush=True)
sc.render.filepath = str(OUT / f"f_{F:04d}.jpg")
bpy.ops.render.render(write_still=True)
print("кадр", F, flush=True)
