"""Ёлочные шары, полные цветных шариков, падают на пол и разбиваются (осколки на ломких связях). Blender 4.2, Cycles, Bullet.
Параметры: cols=red,gold  ox  R (радиус шара-игрушки)  nsh (осколков)  thr (прочность связей)  h0 (высота низа шара в кадре 1)  ts (замедление)  r (шарики внутри).
Серия «ведро против сосуда». Blender 4.2, Cycles, физика Bullet. Параметры как в marbles.py + vessel=cat, nosim=1.
blender -b --factory-startup -P marbles.py -- name=NAME frames=40,120,220 res=1080x1920 samples=64 n=3000
  frames=a,b,c   — какие кадры отрисовать (симуляция идёт до последнего)
  range=S-E      — кадры подряд (для видео)
Выход: out/NAME/f_0040.jpg …, out/NAME/pos.npz (координаты шаров по кадрам — для звука)."""
import math
import os
import random
import sys
import time

import bmesh
import bpy
import numpy as np
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
A = dict(a.split("=", 1) for a in argv if "=" in a)
NAME = A.get("name", "test")
OUT = os.path.join("out", NAME)
os.makedirs(OUT, exist_ok=True)
RX, RY = (int(v) for v in A.get("res", "1080x1920").split("x"))
SAMPLES = int(A.get("samples", "64"))
FR_END = int(A.get("end", "300"))
if "range" in A:
    a, b = (int(v) for v in A["range"].split("-"))
    FRAMES = list(range(a, b + 1))
else:
    FRAMES = [int(v) for v in A.get("frames", "40,120,220").split(",")]
SIM_TO = max(FRAMES) if "range" not in A else max(FRAMES)
BR = float(A.get("r", "0.0075"))                 # радиус шара, м
SEED = int(A.get("seed", "7"))
ANIM = A.get("anim")                             # out/<sim>/anim.npz — готовое движение шаров (рендер без физики)
BG = A.get("bg", "light")                         # dark — тёмная студия (первый ролик), light — светлая студия с циклорамой (как у топа ниши)
LP = float(A.get("lp", "0.55"))                     # множитель силы ламп
PALN = A.get("pal", "rainbow")                   # rainbow | candy (пастель)
random.seed(SEED)
t0 = time.time()

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = float(A.get("noise", "0.03"))
sc.cycles.use_denoising = True
sc.cycles.denoiser = "OPENIMAGEDENOISE"
sc.cycles.max_bounces = 10
sc.cycles.transmission_bounces = 10
sc.cycles.transparent_max_bounces = 10
sc.cycles.glossy_bounces = 6
sc.cycles.caustics_reflective = False
sc.cycles.caustics_refractive = False
sc.cycles.blur_glossy = 1.0
sc.render.resolution_x, sc.render.resolution_y = RX, RY
sc.render.resolution_percentage = 100
sc.render.fps = 30
sc.frame_start, sc.frame_end = 1, FR_END
sc.view_settings.view_transform = A.get("vt", "Standard")
try:
    sc.view_settings.look = A.get("look", "Medium High Contrast").replace("_", " ")
except TypeError as e:                           # имя «вида» не подошло к этому view transform — без него
    print("look не подошёл:", e, flush=True)
    sc.view_settings.look = "None"
sc.view_settings.exposure = float(A.get("ev", "-1.3"))
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 93

# ---------------------------------------------------------------- материалы
def mat_principled(name, **kw):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    for k, v in kw.items():
        p.inputs[k].default_value = v
    return m, p


if BG == "light":
    m_floor, _ = mat_principled("floor", **{"Base Color": (0.40, 0.40, 0.42, 1), "Roughness": 0.34, "Specular IOR Level": 0.45})
else:
    m_floor, _ = mat_principled("floor", **{"Base Color": (0.006, 0.007, 0.010, 1), "Roughness": 0.16, "Specular IOR Level": 0.7})
m_glass, _ = mat_principled("glass", **{"Base Color": (0.97, 0.99, 1.0, 1), "Roughness": 0.015, "IOR": 1.5, "Transmission Weight": 1.0})
m_metal, _ = mat_principled("bucket", **{"Base Color": (0.012, 0.07, 0.36, 1), "Roughness": 0.35, "Coat Weight": 0.35, "Coat Roughness": 0.18})   # синее эмалированное ведро
m_ball, pb = mat_principled("ball", **{"Roughness": 0.18, "Coat Weight": 0.8, "Coat Roughness": 0.04})
nt = m_ball.node_tree
oi = nt.nodes.new("ShaderNodeObjectInfo")
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.interpolation = "CONSTANT"
PAL = [(0.85, 0.01, 0.02), (1.0, 0.22, 0.0), (1.0, 0.62, 0.0), (0.04, 0.6, 0.04), (0.0, 0.45, 0.85),
       (0.03, 0.08, 0.9), (0.35, 0.03, 0.85), (0.95, 0.04, 0.35)]   # линейные значения: в Standard выходят сочными
if PALN == "candy":                              # пастель «леденцы»
    PAL = [(1.0, 0.32, 0.45), (1.0, 0.52, 0.22), (1.0, 0.82, 0.2), (0.3, 0.82, 0.5), (0.3, 0.62, 1.0),
           (0.55, 0.4, 1.0), (1.0, 0.25, 0.25), (0.15, 0.78, 0.82)]
els = ramp.color_ramp.elements
while len(els) < len(PAL):
    els.new(0.5)
for i, c in enumerate(PAL):
    els[i].position = i / len(PAL)
    els[i].color = (*c, 1)
nt.links.new(oi.outputs["Random"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], pb.inputs["Base Color"])

# ---------------------------------------------------------------- мир, пол, свет
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
if BG == "light":
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.56, 0.60, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = float(A.get("wl", "0.8"))
else:
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.005, 0.009, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0

if "fcol" in A:                                 # цвет циклорамы (зимний голубой фон для снеговика)
    m_floor.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*[float(v) for v in A["fcol"].split(",")], 1)
if "wcol" in A:
    w.node_tree.nodes["Background"].inputs[0].default_value = (*[float(v) for v in A["wcol"].split(",")], 1)


def neon_hex_floor():
    """Тёмный глянцевый пол со светящимися сотами (как у соседей с ёлочными шарами, 27.11.2026).
    hs — радиус соты (м), hw — толщина линии (м), hcol — цвет линий r,g,b, hem — сила свечения."""
    s = float(A.get("hs", "0.05"))
    lw = float(A.get("hw", "0.0035"))
    ppm = float(A.get("hppm", "6000"))                  # пикселей на метр
    hc = [float(v) for v in A.get("hcol", "0.0,0.85,1.0").split(",")]
    s3 = math.sqrt(3.0)
    tw, th = int(round(3 * s * ppm)), int(round(s3 * s * ppm))   # плитка повторения сетки (плоский верх): 3s × √3·s
    X, Y = np.meshgrid((np.arange(tw) + 0.5) / ppm, (np.arange(th) + 0.5) / ppm)
    cx_ = (2.0 / 3.0) * X / s
    cz_ = (-1.0 / 3.0 * X + s3 / 3.0 * Y) / s
    cy_ = -cx_ - cz_
    rx, ry, rz = np.round(cx_), np.round(cy_), np.round(cz_)
    dx, dy, dz = np.abs(rx - cx_), np.abs(ry - cy_), np.abs(rz - cz_)
    m1 = (dx > dy) & (dx > dz)
    m2 = ~m1 & (dy > dz)
    rx = np.where(m1, -ry - rz, rx)
    ry = np.where(m2, -rx - rz, ry)
    rz = np.where(~m1 & ~m2, -rx - ry, rz)
    px, py = X - s * 1.5 * rx, Y - s * s3 * (rz + rx / 2.0)
    c30 = s3 / 2.0
    mx = np.maximum(np.abs(py), np.maximum(np.abs(c30 * px + 0.5 * py), np.abs(c30 * px - 0.5 * py)))
    d = np.clip(s * s3 / 2.0 - mx, 0, None)              # расстояние до ребра соты
    v = np.clip(np.clip(1.0 - d / lw, 0, 1) + 0.35 * np.exp(-d / (lw * 2.5)), 0, 1)
    rgba = np.zeros((th, tw, 4), np.float32)
    for k in range(3):
        rgba[..., k] = v * hc[k]
    rgba[..., 3] = 1.0
    img = bpy.data.images.new("hexneon", tw, th, alpha=False, float_buffer=True)
    img.pixels.foreach_set(rgba.ravel())
    img.pack()
    mt = bpy.data.materials.new("neonfloor")
    mt.use_nodes = True
    ntf = mt.node_tree
    p = ntf.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.004, 0.006, 0.010, 1)
    p.inputs["Roughness"].default_value = float(A.get("frough", "0.22"))
    p.inputs["Specular IOR Level"].default_value = 0.6
    tc = ntf.nodes.new("ShaderNodeTexCoord")
    mp = ntf.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0 / (3 * s), 1.0 / (s3 * s), 1.0)
    it = ntf.nodes.new("ShaderNodeTexImage")
    it.image = img
    it.extension = "REPEAT"
    ntf.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    ntf.links.new(mp.outputs["Vector"], it.inputs["Vector"])
    ntf.links.new(it.outputs["Color"], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = float(A.get("hem", "4.0"))
    return mt


bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
floor = bpy.context.active_object
if BG == "neon":
    m_floor = neon_hex_floor()
floor.data.materials.append(m_floor)
if BG == "light":                                # циклорама: пол плавно переходит в стену — фон без линии горизонта
    prof = [(0.45 + 0.9 * math.sin(math.radians(a)), 0.9 - 0.9 * math.cos(math.radians(a))) for a in range(0, 91, 5)] + [(1.35, 4.0)]
    if A.get("cycfix") == "1":                   # циклорама сама — и пол: с высокой камеры был виден шов пола и начала изгиба
        prof = [(-6.0, 0.0), (0.0, 0.0)] + prof[1:]
        floor.hide_render = True
    bmc = bmesh.new()
    rows = []
    for x in (-5.0, 5.0):
        rows.append([bmc.verts.new((x, y, max(z, 0.0 if A.get("cycfix") == "1" else 0.0006))) for y, z in prof])
    for i in range(len(prof) - 1):
        bmc.faces.new((rows[0][i], rows[1][i], rows[1][i + 1], rows[0][i + 1]))
    mec = bpy.data.meshes.new("cyc")
    bmc.to_mesh(mec)
    bmc.free()
    cyc = bpy.data.objects.new("cyc", mec)
    sc.collection.objects.link(cyc)
    cyc.data.materials.append(m_floor)
    for pg in cyc.data.polygons:
        pg.use_smooth = True


if BG == "bokeh":
    m_floor.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = float(A.get("frough", "0.10"))
    rng_b = np.random.default_rng(int(A.get("bseed", "3")))
    bme = bpy.data.meshes.new("bk")
    bmb = bmesh.new()
    bmesh.ops.create_uvsphere(bmb, u_segments=12, v_segments=8, radius=1.0)
    bmb.to_mesh(bme)
    bmb.free()
    BCOL = [(1.0, 0.62, 0.25)] * 6 + [(1.0, 0.85, 0.6)] * 3 + [(1.0, 0.25, 0.15), (0.35, 1.0, 0.45), (0.45, 0.6, 1.0)]
    bmats = []
    for i, cc in enumerate(BCOL):
        mb = bpy.data.materials.new(f"bk{i}")
        mb.use_nodes = True
        ntb = mb.node_tree
        ntb.nodes.remove(ntb.nodes["Principled BSDF"])
        e = ntb.nodes.new("ShaderNodeEmission")
        e.inputs["Color"].default_value = (*cc, 1)
        e.inputs["Strength"].default_value = float(A.get("bem", "40"))
        ntb.links.new(e.outputs[0], ntb.nodes["Material Output"].inputs["Surface"])
        bmats.append(mb)
    bme.materials.append(bmats[0])
    for i in range(int(A.get("nbk", "160"))):
        o = bpy.data.objects.new(f"bk{i}", bme)
        sc.collection.objects.link(o)
        y = rng_b.uniform(1.4, 4.0)
        o.location = (rng_b.uniform(-0.25, 0.25) * (y + 1.0), y, rng_b.uniform(0.03, 0.12 + 0.32 * (y + 1.0)))
        o.scale = [rng_b.uniform(0.006, 0.014)] * 3
        o.material_slots[0].link = "OBJECT"
        o.material_slots[0].material = bmats[int(rng_b.integers(0, len(bmats)))]
        o.visible_shadow = False
        o.visible_diffuse = False


SOFT = A.get("light") == "soft"                 # круглые мягкие софтбоксы вместо квадратных (в глянцевом шаре квадрат виден «кубиком»)


def area(name, loc, rot, size, power, color):
    d = bpy.data.lights.new(name, "AREA")
    if SOFT:
        d.shape = "DISK"
        size *= float(A.get("lsz", "1.8"))
    d.size = size
    d.energy = power * LP
    d.color = color
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.location = (loc[0], loc[1], loc[2] + float(A.get("lz", "0")))   # lz — свет выше (высокий снеговик)
    o.rotation_euler = rot
    o.visible_camera = False
    return o


area("top", (0.05, -0.45, 1.45), (math.radians(20), 0, 0), 0.7, 150, (1.0, 0.95, 0.88))
area("rim", (0.7, 0.55, 0.75), (math.radians(-55), math.radians(35), math.radians(140)), 0.45, 140 * float(A.get("rim", "0.25")), (0.55, 0.7, 1.0))   # в светлой студии rim<1: иначе синее пятно на стене
area("fill", (-0.9, -0.8, 0.5), (math.radians(70), 0, math.radians(-50)), 0.5, 45, (1.0, 0.8, 0.7))
if SOFT and BG == "bokeh":
    # в шаре отражается то, что за камерой: тёплая гирлянда (мелкие огоньки) и мягкий тёплый свет комнаты вместо чёрной пустоты
    rng_r = np.random.default_rng(int(A.get("rseed", "7")))
    rme = bpy.data.meshes.new("rk")
    bmr = bmesh.new()
    bmesh.ops.create_uvsphere(bmr, u_segments=10, v_segments=6, radius=1.0)
    bmr.to_mesh(rme)
    bmr.free()
    rmat = bpy.data.materials.new("rk")
    rmat.use_nodes = True
    ntr = rmat.node_tree
    ntr.nodes.remove(ntr.nodes["Principled BSDF"])
    er = ntr.nodes.new("ShaderNodeEmission")
    er.inputs["Color"].default_value = (1.0, 0.7, 0.35, 1)
    er.inputs["Strength"].default_value = float(A.get("rem", "60"))
    ntr.links.new(er.outputs[0], ntr.nodes["Material Output"].inputs["Surface"])
    rme.materials.append(rmat)
    for i in range(int(A.get("nrk", "140"))):
        o = bpy.data.objects.new(f"rk{i}", rme)
        sc.collection.objects.link(o)
        while True:                              # огоньки и сбоку, и сверху — в выпуклом шаре они разойдутся по всей лицевой стороне; в кадр не попадают
            x_, y_, z_ = rng_r.uniform(-2.6, 2.6), rng_r.uniform(-2.6, -0.2), rng_r.uniform(0.05, 2.6)
            if y_ < -0.9 or abs(x_) > 0.7 or z_ > 1.0:
                break
        o.location = (x_, y_, z_)
        o.scale = [rng_r.uniform(0.012, 0.026)] * 3
        o.visible_camera = False
        o.visible_diffuse = False
        o.visible_shadow = False
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, -3.4, 0.9), rotation=(math.radians(90), 0, 0))
    room = bpy.context.active_object
    room.scale = (4.0, 1.8, 1.0)
    rm2 = bpy.data.materials.new("room")
    rm2.use_nodes = True
    nt2 = rm2.node_tree
    nt2.nodes.remove(nt2.nodes["Principled BSDF"])
    e2 = nt2.nodes.new("ShaderNodeEmission")
    e2.inputs["Color"].default_value = (1.0, 0.72, 0.45, 1)
    e2.inputs["Strength"].default_value = float(A.get("room", "0.35"))
    nt2.links.new(e2.outputs[0], nt2.nodes["Material Output"].inputs["Surface"])
    room.data.materials.append(rm2)
    room.visible_camera = False
    room.visible_shadow = False

# ---------------------------------------------------------------- физика
bpy.ops.rigidbody.world_add()
rbw = sc.rigidbody_world
rbw.substeps_per_frame = int(A.get("sub", "10"))
rbw.solver_iterations = int(A.get("it", "10"))
rbw.point_cache.frame_start = 1
rbw.point_cache.frame_end = FR_END


def add_rb(obj, typ, shape, friction=0.45, rest=0.35, mass=0.01):
    bpy.context.view_layer.objects.active = obj
    for o in bpy.context.selected_objects:
        o.select_set(False)
    obj.select_set(True)
    bpy.ops.rigidbody.object_add(type=typ)
    rb = obj.rigid_body
    rb.collision_shape = shape
    rb.friction = friction
    rb.restitution = rest
    rb.mass = mass
    rb.collision_margin = 0.0008
    return rb



# ---------------------------------------------------------------- ёлочные шары
ts = float(A.get("ts", "0.6"))                   # замедление времени физики (0,6 — плавнее, «слоу-мо»)
rbw.time_scale = ts
ORN_R = float(A.get("R", "0.085"))
NSH = int(A.get("nsh", "60"))
THR = float(A.get("thr", "0.6"))
H0 = float(A.get("h0", "0.45"))
OXO = float(A.get("ox", "0.12"))
COLS = A.get("cols", "red,gold").split(",")
BRK = A.get("brk", "auto") == "auto"            # auto — раскол по сценарию в момент удара; off — только ломкие связи (thr)
BRK_SPREAD = int(A.get("spread", "3"))          # за сколько кадров трещина пробегает от низа до верха
F_IMP = 1 + int(math.sqrt(2 * float(A.get("h0", "0.45")) / 9.81) * 30 / float(A.get("ts", "0.6")))   # кадр касания пола
SEQ = A.get("seq") == "1"
TREE = False                        # шары по одному в ритм мелодии (Jingle Bells): каждый удар — нота
if SEQ:
    H0 = float(A.get("hd", "0.34"))              # высота падения (низ шара над полом)
    _ff = math.sqrt(2 * H0 / 9.81) * 30 / float(A.get("ts", "0.4"))   # кадров падения
    _bpm = float(A.get("bpm", "100"))
    _beats = [float(v) for v in A.get("beats", "0,1,2,4,5,6,8,9,10,11.5,12").split(",")]
    _f0 = int(A.get("fimp0", "21"))
    SEQ_FIMP = [int(round(_f0 + b * 60 / _bpm * 30)) for b in _beats]
    # шар после короткой ноты (восьмая «the» → «way») падает с большей высоты: иначе встаёт на место, пока прошлый ещё прямо под ним
    # colxy=x0,y0,x1,y1,… — шары по очереди падают в несколько «колонок» (быстрые ноты): соседняя нота — в соседнюю колонку,
    # тогда выше поднимать только тот шар, у которого прошлый в ЕГО колонке упал меньше hdgap долей назад
    _cxy = [float(v) for v in A["colxy"].split(",")] if "colxy" in A else None
    _nc = len(_cxy) // 2 if _cxy else 1
    _hg = float(A.get("hdgap", "1"))
    SEQ_H = [float(A.get("hd2", "0.6")) if i >= _nc and _beats[i] - _beats[i - _nc] < _hg else H0 for i in range(len(_beats))]
    SEQ_FR = [max(2, int(round(fi - math.sqrt(2 * h / 9.81) * 30 / float(A.get("ts", "0.4"))))) for fi, h in zip(SEQ_FIMP, SEQ_H)]

    _sk = A.get("skins", "ruby:swirl;emerald:dots;gold:swirl;sapphire:dots;ruby:dots;emerald:swirl;gold:dots;sapphire:swirl;silver:dots;ruby:swirl;emerald:dots").split(";")
    SEQ_SKIN = [_sk[i % len(_sk)] for i in range(len(_beats))]
    _rj = np.random.default_rng(int(A.get("jseed", "4")))   # куда падает каждый шар: рядом с прошлым, но не точь-в-точь
    SEQ_XY = [(0.0, 0.0)] + [(float(_rj.uniform(-1, 1)) * float(A.get("jx", "0.025")), float(_rj.uniform(-1, 1)) * float(A.get("jy", "0.02"))) for _ in range(len(_beats) - 1)]
    if _cxy:
        SEQ_XY = [(_cxy[2 * (i % _nc)] + (dx if i else 0.0), _cxy[2 * (i % _nc) + 1] + (dy if i else 0.0)) for i, (dx, dy) in enumerate(SEQ_XY)]
    print("удары (кадры):", SEQ_FIMP, "отпуск:", SEQ_FR, "высоты:", SEQ_H, flush=True)
FLUFFY = False
TREE = SEQ and A.get("tree") == "1"              # ёлка из шаров: висят по кольцам конуса, падают снизу вверх, по кругу
if TREE:
    _rc = [int(v) for v in A.get("rings", "8,7,5,4,2").split(",")]
    _r0, _r1 = float(A.get("tr0", "0.24")), float(A.get("tr1", "0.055"))
    _z0, _z1 = float(A.get("rz0", A.get("tz0", "0.17"))), float(A.get("rz1", A.get("tz1", "0.69")))   # rz0/rz1 — не путать с tz1 камеры (поворот взгляда)
    _of = [float(v) for v in A.get("toff", "0,25,0,45,90").split(",")]
    TREE_P = []
    FLUFFY = A.get("fluffy") == "1"              # настоящая пушистая ёлка (H80): шары висят на кончиках веток по передней дуге
    FT_H, FT_R, FT_Z0 = float(A.get("fth", "1.0")), float(A.get("ftr", "0.42")), float(A.get("ftz0", "0.10"))
    FT_R_AT = lambda z: max(0.0, FT_R * (1 - (z - FT_Z0) / FT_H))   # радиус кончиков веток на высоте z
    _arc = [float(v) for v in A.get("tarc", "110,105,100,95,80,40").split(",")]
    for k, n in enumerate(_rc):
        u = k / (len(_rc) - 1)
        r, z = _r0 + (_r1 - _r0) * u, _z0 + (_z1 - _z0) * u
        if FLUFFY:
            r = FT_R_AT(z) * float(A.get("tkr", "0.9"))
        for j in range(n):
            if FLUFFY:
                a = math.radians(-90 + _of[k]) + (math.radians(_arc[k % len(_arc)]) * (j / (n - 1) - 0.5) if n > 1 else 0.0)
            else:
                a = math.radians(-90 + _of[k]) + 2 * math.pi * j / n
            TREE_P.append((r * math.cos(a), r * math.sin(a), z))
    assert len(TREE_P) == len(SEQ_FIMP), (len(TREE_P), len(SEQ_FIMP))
    SEQ_XY = [(x, y) for x, y, z in TREE_P]
    SEQ_H = [z - ORN_R for x, y, z in TREE_P]
    SEQ_FR = [max(2, int(round(fi - math.sqrt(2 * h / 9.81) * 30 / float(A.get("ts", "0.4"))))) for fi, h in zip(SEQ_FIMP, SEQ_H)]
    print("ёлка: отпуск", SEQ_FR, flush=True)
SNOW = SEQ and A.get("snow") == "1"              # снеговик из шаров: три «снежка» — кольца с шаром в центре, в одной плоскости лицом к камере
if SNOW:
    _sr = [tuple(float(x) for x in s_.split(":")) for s_ in A.get("srings", "0.17:10:1,0.125:7:1,0.11:6:1").split(",")]
    _sg, _sz0 = float(A.get("sgap2", "0.105")), float(A.get("sz0", "0.17"))
    SNOW_P, SNOW_Z, _top = [], [], None
    for k, (r, n, c) in enumerate(_sr):
        n = int(n)
        zk = _sz0 + r if k == 0 else _top + _sg + r
        SNOW_Z.append((zk, r))
        pts = [(r * math.cos(-math.pi / 2 + 2 * math.pi * j / n), zk + r * math.sin(-math.pi / 2 + 2 * math.pi * j / n), k, j) for j in range(n)]
        if c:
            pts.append((0.0, zk, k, -1))
        _top = max(p_[1] for p_ in pts)
        SNOW_P += pts
    SNOW_P.sort(key=lambda p_: (round(p_[1], 4), p_[0]))         # снизу вверх: падающий шар не задевает висящие
    assert len(SNOW_P) == len(SEQ_FIMP), (len(SNOW_P), len(SEQ_FIMP))
    SEQ_XY = [(x, 0.0) for x, z, k, j in SNOW_P]
    SEQ_H = [z - ORN_R for x, z, k, j in SNOW_P]
    SEQ_FR = [max(2, int(round(fi - math.sqrt(2 * h / 9.81) * 30 / float(A.get("ts", "0.4"))))) for fi, h in zip(SEQ_FIMP, SEQ_H)]
    _rs = A.get("sskins", "pearl:swirl;silver:dots;snow:swirl;pearl:dots;frost:swirl").split(";")
    SEQ_SKIN = [A.get("scskin", "frost:dots") if j < 0 else _rs[(j + 2 * k) % len(_rs)] for x, z, k, j in SNOW_P]
    print("снеговик: центры", [round(v[0], 3) for v in SNOW_Z], "отпуск", SEQ_FR, flush=True)
SANTA = SEQ and A.get("santa") == "1"            # Санта из шаров: ряды «пиксель-арта» на шестиугольной сетке, лицом к камере
if SANTA:                                        # буквы: W борода, P лицо, F опушка, R колпак, O помпон
    _rows = A.get("prows", "W,WW,WWW,WWWW,WPPPW,FFFF,RRR,RR,R,O").split(",")
    _s, _z = float(A.get("psp", "0.105")), float(A.get("sz0", "0.17"))
    SANTA_P, _prev, ROWZ = [], None, []
    for k, row in enumerate(_rows):
        n = len(row)
        if _prev is not None:                    # соседние ряды разной чётности ложатся в ямки (шаг по высоте s·√3/2), одной — друг над другом
            _z += math.sqrt(_s ** 2 - (_s / 2) ** 2) if (n - _prev) % 2 else _s + float(A.get("pgap", "0.01"))
        for j, ch in enumerate(row):
            if ch != ".":                        # «.» — пустое место в ряду
                SANTA_P.append(((j - (n - 1) / 2) * _s + float(A.get("px", "0")), _z, ch, j, k))   # px — сдвиг фигуры вбок (олень сбоку)
        ROWZ.append(_z)
        _prev = n
    SANTA_FACE_Z = max([p_[1] for p_ in SANTA_P if p_[2] == "P"] or [ROWZ[len(ROWZ) // 2]])
    SANTA_P.sort(key=lambda p_: (round(p_[1], 4), p_[0]))
    assert len(SANTA_P) == len(SEQ_FIMP), (len(SANTA_P), len(SEQ_FIMP))
    SEQ_XY = [(x, 0.0) for x, z, ch, j, k in SANTA_P]
    SEQ_H = [z - ORN_R for x, z, ch, j, k in SANTA_P]
    SEQ_FR = [max(2, int(round(fi - math.sqrt(2 * h / 9.81) * 30 / float(A.get("ts", "0.4"))))) for fi, h in zip(SEQ_FIMP, SEQ_H)]
    _psk = {"W": A.get("pw", "ivory:dots;pearl:swirl;ivory:swirl;pearl:dots"), "P": A.get("pp", "skin:plain"), "F": A.get("pf", "pearl:dots"),
            "R": A.get("pr", "ruby:swirl;ruby:dots"), "O": A.get("po", "ivory:dots"),
            "B": A.get("pb", "cocoa:dots;cocoa:swirl"), "T": A.get("pt", "tan:plain;tan:dots"), "E": A.get("pe", "cocoa:bands"),
            "K": A.get("pk", "onyx:swirl;onyx:dots;onyx:bands"), "S": A.get("ps", "ruby:bands"), "D": A.get("pd", "pearl:swirl;ivory:dots;pearl:dots"), "U": A.get("pu", "ivory:swirl;pearl:plain"), "Y": A.get("py_", "honey:swirl;honey:dots"), "V": A.get("pv", "emerald:swirl;emerald:dots"), "Q": A.get("pq", "emerald:dots;emerald:plain"), "A": A.get("pa", "ginger:bands"), "G": A.get("pg", "ginger:dots;ginger:swirl"), "H": A.get("ph", "ginger:plain;ginger:dots")}   # пряничный: руки-ноги, тело, голова   # олень: шерсть, мордочка, уши
    SEQ_SKIN = [_psk[ch].split(";")[(j + k) % len(_psk[ch].split(";"))] for x, z, ch, j, k in SANTA_P]
    print("Санта: ряды", _rows, "лицо z", round(SANTA_FACE_Z, 3), "верх", round(max(p_[1] for p_ in SANTA_P), 3), "отпуск", SEQ_FR, flush=True)
HANG = TREE or SNOW or SANTA                     # шар висит на месте (кинематический) до кадра отпуска, без стоянки
if SEQ:
    import json
    with open(os.path.join(OUT, "centers.json"), "w") as fj:
        json.dump({"xy": SEQ_XY, "h": SEQ_H, "fimp": SEQ_FIMP, "fr": SEQ_FR, "R": ORN_R}, fj)
SHRINK = float(A.get("shrink", "0.998"))         # осколки чуть сжаты к своему центру (0,985 — видна сетка трещин)
ORN_COL = {
    "red": {"Base Color": (0.62, 0.012, 0.02, 1), "Metallic": 0.55, "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.03},
    "gold": {"Base Color": (1.0, 0.70, 0.28, 1), "Metallic": 1.0, "Roughness": 0.14, "Coat Weight": 0.6, "Coat Roughness": 0.05},
    "purple": {"Base Color": (0.22, 0.03, 0.55, 1), "Metallic": 0.55, "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.03},
    "silver": {"Base Color": (0.9, 0.92, 0.95, 1), "Metallic": 1.0, "Roughness": 0.1},
    "green": {"Base Color": (0.02, 0.35, 0.08, 1), "Metallic": 0.55, "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.03},
}
m_cap, _ = mat_principled("cap", **ORN_COL["silver"])
# толстая невидимая плита вместо тонкой плоскости пола: иначе быстрые осколки проваливаются сквозь пол и удар гасится
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -0.05))
slab = bpy.context.active_object
slab.scale = (3.0, 3.0, 0.1)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
slab.hide_render = True
slab.display_type = "WIRE"
add_rb(slab, "PASSIVE", "BOX", friction=0.6, rest=0.25)
slab.rigid_body.collision_collections = [i in (0, 1) for i in range(20)]      # пол — для всех: и осколков (слой 1), и колпачков (слой 2)
rng_o = np.random.default_rng(SEED)
dyn = []                                         # всё, что движется: осколки, колпачки, шарики (порядок = столбцы pos.npz)
NSHARD = 0
WHOLE = []                                       # (целый шар, его осколки) — подмена в кадре удара


LOOKS = {   # рисунок ёлочного шара: основа + узор (цвета линейные, Standard)
    "sapphire": ({"Base Color": (0.010, 0.040, 0.42, 1), "Metallic": 0.6, "Roughness": 0.10, "Coat Weight": 1.0, "Coat Roughness": 0.02},
                 {"Base Color": (0.92, 0.93, 0.96, 1), "Metallic": 1.0, "Roughness": 0.22}),
    "rosegold": ({"Base Color": (0.92, 0.42, 0.40, 1), "Metallic": 0.35, "Roughness": 0.16, "Coat Weight": 1.0, "Coat Roughness": 0.03},
                 {"Base Color": (0.92, 0.90, 0.86, 1), "Metallic": 0.0, "Roughness": 0.45}),
    "emerald": ({"Base Color": (0.008, 0.26, 0.07, 1), "Metallic": 0.6, "Roughness": 0.10, "Coat Weight": 1.0, "Coat Roughness": 0.02},
                {"Base Color": (1.0, 0.68, 0.18, 1), "Metallic": 0.6, "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.03}),
    "gold": ({"Base Color": (0.80, 0.42, 0.05, 1), "Metallic": 0.7, "Roughness": 0.20, "Coat Weight": 0.7, "Coat Roughness": 0.03},
             {"Base Color": (0.60, 0.008, 0.03, 1), "Metallic": 0.3, "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.02}),
    "ruby": ({"Base Color": (0.55, 0.006, 0.025, 1), "Metallic": 0.55, "Roughness": 0.10, "Coat Weight": 1.0, "Coat Roughness": 0.02},
             {"Base Color": (0.93, 0.92, 0.90, 1), "Metallic": 0.0, "Roughness": 0.4}),
    "silver": ({"Base Color": (0.85, 0.87, 0.92, 1), "Metallic": 1.0, "Roughness": 0.08},
               {"Base Color": (0.05, 0.20, 0.75, 1), "Metallic": 0.3, "Roughness": 0.3}),
    "pearl": ({"Base Color": (0.80, 0.80, 0.83, 1), "Metallic": 0.25, "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.02},
              {"Base Color": (0.93, 0.94, 0.97, 1), "Metallic": 1.0, "Roughness": 0.22}),
    "snow": ({"Base Color": (0.88, 0.88, 0.90, 1), "Metallic": 0.0, "Roughness": 0.30, "Coat Weight": 1.0, "Coat Roughness": 0.03},
             {"Base Color": (0.10, 0.32, 0.85, 1), "Metallic": 0.5, "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.02}),
    "frost": ({"Base Color": (0.30, 0.55, 0.92, 1), "Metallic": 0.6, "Roughness": 0.10, "Coat Weight": 1.0, "Coat Roughness": 0.02},
              {"Base Color": (0.94, 0.94, 0.96, 1), "Metallic": 0.0, "Roughness": 0.4}),
    "ginger": ({"Base Color": (0.40, 0.16, 0.05, 1), "Metallic": 0.3, "Roughness": 0.2, "Coat Weight": 1.0, "Coat Roughness": 0.02},
               {"Base Color": (0.97, 0.96, 0.94, 1), "Metallic": 0.0, "Roughness": 0.35}),       # пряник с белой глазурью
    "cocoa": ({"Base Color": (0.20, 0.08, 0.03, 1), "Metallic": 0.5, "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.02},
              {"Base Color": (1.0, 0.68, 0.18, 1), "Metallic": 0.85, "Roughness": 0.2}),
    "onyx": ({"Base Color": (0.010, 0.011, 0.016, 1), "Metallic": 0.5, "Roughness": 0.08, "Coat Weight": 1.0, "Coat Roughness": 0.02},
             {"Base Color": (0.85, 0.87, 0.92, 1), "Metallic": 1.0, "Roughness": 0.18}),      # чёрное стекло с серебром (пингвин)
    "honey": ({"Base Color": (0.85, 0.52, 0.10, 1), "Metallic": 0.7, "Roughness": 0.14, "Coat Weight": 1.0, "Coat Roughness": 0.02},
              {"Base Color": (0.97, 0.95, 0.90, 1), "Metallic": 0.2, "Roughness": 0.3}),     # золотые волосы ангела с белым узором
    "tabby": ({"Base Color": (0.88, 0.26, 0.025, 1), "Metallic": 0.45, "Roughness": 0.14, "Coat Weight": 1.0, "Coat Roughness": 0.02},
              {"Base Color": (0.98, 0.82, 0.58, 1), "Metallic": 0.1, "Roughness": 0.3}),     # рыжий кот: оранжевый с кремовыми полосками
    "tan": ({"Base Color": (0.78, 0.55, 0.34, 1), "Metallic": 0.2, "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.02},
            {"Base Color": (0.95, 0.92, 0.86, 1), "Metallic": 0.1, "Roughness": 0.3}),
    "ivory": ({"Base Color": (0.86, 0.85, 0.82, 1), "Metallic": 0.1, "Roughness": 0.22, "Coat Weight": 1.0, "Coat Roughness": 0.02},
              {"Base Color": (1.0, 0.68, 0.18, 1), "Metallic": 0.85, "Roughness": 0.2}),
    "skin": ({"Base Color": (0.85, 0.50, 0.38, 1), "Metallic": 0.15, "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.02},
             {"Base Color": (0.90, 0.35, 0.35, 1), "Metallic": 0.1, "Roughness": 0.3}),
    "pink": ({"Base Color": (0.95, 0.32, 0.52, 1), "Metallic": 0.3, "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.02},
             {"Base Color": (0.95, 0.93, 0.92, 1), "Metallic": 0.0, "Roughness": 0.4}),
    "mint": ({"Base Color": (0.16, 0.68, 0.50, 1), "Metallic": 0.3, "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.02},
             {"Base Color": (0.95, 0.93, 0.92, 1), "Metallic": 0.0, "Roughness": 0.4}),
}
SWP = []                                         # узлы «волны» во всех материалах — значение ставится на каждый кадр


def look_material(spec):
    """skin=… spec = 'sapphire:swirl,rosegold:dots' — шар A и шар B; между ними волна по оси X (узел swp: −10 — весь A, +10 — весь B).
    Узор считается из исходного направления точки на сфере (атрибут odir) — переезжает вместе с осколком."""
    (ca, pa), (cb, pb_) = [t.split(":") for t in spec.split(",")]
    m = bpy.data.materials.new("look_" + spec)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    out = nt.nodes["Material Output"]
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "odir"
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(at.outputs["Vector"], sep.inputs[0])

    def math_(op, a, b=None, v=None):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        for i, x in enumerate((a, b)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                n.inputs[i].default_value = x
            else:
                nt.links.new(x, n.inputs[i])
        return n.outputs[0]

    def smooth(x, lo, hi):
        n = nt.nodes.new("ShaderNodeMapRange")
        n.interpolation_type = "SMOOTHSTEP"
        nt.links.new(x, n.inputs["Value"])
        n.inputs["From Min"].default_value = lo
        n.inputs["From Max"].default_value = hi
        return n.outputs["Result"]

    def mask(kind):
        if kind == "swirl":                       # спиральные полосы: sin(N·долгота + T·высота)
            ang = math_("ARCTAN2", sep.outputs["Y"], sep.outputs["X"])
            v = math_("SINE", math_("ADD", math_("MULTIPLY", ang, float(A.get("swn", "6"))), math_("MULTIPLY", sep.outputs["Z"], float(A.get("swt", "5.5")))))
            return smooth(v, 0.55, 0.68)
        if kind == "dots":                        # горошек рядами по широте: в каждом ряду точки через равный угол, ряды со сдвигом
            M = float(A.get("dots", "7"))            # рядов от полюса до полюса
            Dl = math.pi / M
            ph = math_("ARCCOSINE", math_("MINIMUM", math_("MAXIMUM", sep.outputs["Z"], -1.0), 1.0))
            th = math_("ARCTAN2", sep.outputs["Y"], sep.outputs["X"])
            b = math_("FLOOR", math_("ADD", math_("DIVIDE", ph, Dl), 0.5))
            phb = math_("MULTIPLY", b, Dl)
            nb = math_("MAXIMUM", math_("ROUND", math_("DIVIDE", math_("MULTIPLY", math_("SINE", phb), 2 * math.pi), Dl)), 1.0)
            stp = math_("DIVIDE", 2 * math.pi, nb)
            off = math_("MULTIPLY", math_("MULTIPLY", math_("MODULO", b, 2.0), 0.5), stp)       # нечётные ряды сдвинуты на полшага
            th2 = math_("SUBTRACT", th, off)
            thc = math_("MULTIPLY", math_("FLOOR", math_("ADD", math_("DIVIDE", th2, stp), 0.5)), stp)
            dth = math_("MULTIPLY", math_("SUBTRACT", th2, thc), math_("SINE", phb))
            dph = math_("SUBTRACT", ph, phb)
            d = math_("SQRT", math_("ADD", math_("MULTIPLY", dth, dth), math_("MULTIPLY", dph, dph)))
            r = Dl * float(A.get("dotr", "0.30"))
            return math_("SUBTRACT", 1.0, smooth(d, r * 0.9, r))
        if kind == "bands":                       # широкие пояса по высоте
            v = math_("ABSOLUTE", math_("SINE", math_("MULTIPLY", sep.outputs["Z"], 7.0)))
            return smooth(v, 0.82, 0.88)
        return None

    def side(col, kind):
        base_kw, pat_kw = LOOKS[col]
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        for k, v in base_kw.items():
            b.inputs[k].default_value = v
        mk = mask(kind)
        if mk is None:
            return b.outputs[0]
        pt = nt.nodes.new("ShaderNodeBsdfPrincipled")
        for k, v in pat_kw.items():
            pt.inputs[k].default_value = v
        mx = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(mk, mx.inputs[0])
        nt.links.new(b.outputs[0], mx.inputs[1])
        nt.links.new(pt.outputs[0], mx.inputs[2])
        return mx.outputs[0]

    sa, sb = side(ca, pa), side(cb, pb_)
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sp.inputs[0])
    sw = nt.nodes.new("ShaderNodeValue")
    sw.name = "swp"
    sw.outputs[0].default_value = -10.0
    SWP.append(sw)
    dx = math_("SUBTRACT", sw.outputs[0], sp.outputs["X"])
    fac = math_("MINIMUM", math_("MAXIMUM", math_("DIVIDE", dx, float(A.get("sww", "0.03"))), 0.0), 1.0)
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(fac, mix.inputs[0])
    nt.links.new(sa, mix.inputs[1])
    nt.links.new(sb, mix.inputs[2])
    # искра на фронте волны
    g = math_("EXPONENT", math_("MULTIPLY", -1.0, math_("POWER", math_("DIVIDE", dx, float(A.get("swg", "0.012"))), 2.0)))
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (1.0, 0.78, 0.45, 1)
    nt.links.new(math_("MULTIPLY", g, float(A.get("swe", "6"))), em.inputs["Strength"])
    add = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(mix.outputs[0], add.inputs[0])
    nt.links.new(em.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], out.inputs["Surface"])
    return m


def set_odir(me, center=(0.0, 0.0, 0.0)):
    """атрибут odir — направление точки от центра целого шара (в осях объекта до движения)"""
    co = np.zeros(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    v = co.reshape(-1, 3) + np.array(center)
    v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-12
    at = me.attributes.new("odir", "FLOAT_VECTOR", "POINT")
    at.data.foreach_set("vector", v.ravel().astype(np.float32))


BELL = A.get("shape") == "bell"                  # стеклянный колокольчик вместо шара (юбка открыта снизу)
BELL_H = 2 * ORN_R * float(A.get("bh", "1.1"))   # высота колокольчика без колпачка
BELL_ZC = 0.42 * BELL_H                          # «центр» внутри колокольчика над краем юбки: из него каждая точка стенки видна один раз


def bell_r(t):
    """радиус колокольчика на высоте t (0 — край юбки, 1 — макушка): расширение к краю, ровная талия, купол"""
    r = ORN_R * (0.49 + 0.09 * (1 - t) + 0.40 * math.exp(-(t / 0.2) ** 2) + 0.025 * max(0.0, 1 - t / 0.035))
    if t > 0.72:
        r *= math.sqrt(max(0.0, 1.0 - ((t - 0.72) / 0.28) ** 2))
    return r


def bell_bmesh(nu, nt):
    """оболочка колокольчика (начало координат — BELL_ZC над краем), нормали наружу, низ открыт"""
    bm = bmesh.new()
    ts = 0.5 - 0.5 * np.cos(np.linspace(0.0, math.pi, nt))       # кольца гуще у края и у макушки
    rings = []
    for t in ts[:-1]:
        r, z = bell_r(t), t * BELL_H - BELL_ZC
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * k / nu), r * math.sin(2 * math.pi * k / nu), z)) for k in range(nu)])
    apex = bm.verts.new((0.0, 0.0, BELL_H - BELL_ZC))
    for a, b in zip(rings[:-1], rings[1:]):
        for k in range(nu):
            k2 = (k + 1) % nu
            bm.faces.new((a[k], a[k2], b[k2], b[k]))
    for k in range(nu):
        bm.faces.new((rings[-1][k], rings[-1][(k + 1) % nu], apex))
    bm.verts.index_update()
    bm.faces.index_update()
    bm.normal_update()
    return bm


def fib_sphere(n, jit):
    k = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * k / n)
    th = np.pi * (1 + 5 ** 0.5) * k
    p = np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)
    p += rng_o.normal(0, jit, p.shape)
    return p / np.linalg.norm(p, axis=1, keepdims=True)


def make_ornament(cx, col, fimp=None, look=None, fr=None, cyo=0.0, k_=0, h=None):
    """Сфера → ячейки Вороного по поверхности → осколки (стенка 2 мм), склеенные ломкими связями.
    fimp — кадр удара (свой у каждого шара в режиме seq), fr — кадр, когда шар отпускают (до него он «припаркован» вне сцены)."""
    global NSHARD
    fimp = F_IMP if fimp is None else fimp
    cz = (H0 if h is None else h) + (BELL_ZC if BELL else ORN_R)
    TOPO = (BELL_H - BELL_ZC) if BELL else ORN_R      # от центра до макушки (там колпачок)
    if look:
        mat = look_material(look + "," + look)
    else:
        mat = look_material(A["skin"]) if "skin" in A else mat_principled("orn_" + col, **ORN_COL[col])[0]
    if BELL:
        bm = bell_bmesh(96, 48)
    else:
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=48, radius=ORN_R)
    bm.faces.ensure_lookup_table()
    VN = np.array([tuple(v.normal) for v in bm.verts])            # гладкие нормали целой оболочки (у колокольчика — не радиус)
    seeds = fib_sphere(NSH, 0.12)
    fc = np.array([tuple(f.calc_center_median()) for f in bm.faces])
    lab = np.argmax((fc / np.linalg.norm(fc, axis=1, keepdims=True)) @ seeds.T, axis=1)
    adj = set()
    for e in bm.edges:
        lf = e.link_faces
        if len(lf) == 2:
            a, b = lab[lf[0].index], lab[lf[1].index]
            if a != b:
                adj.add((min(a, b), max(a, b)))
    pieces = {}
    for pid in range(NSH):
        fidx = np.where(lab == pid)[0]
        if not len(fidx):
            continue
        verts, faces, vmap, vids = [], [], {}, []
        for fi in fidx:
            f = bm.faces[int(fi)]
            ids = []
            for v in f.verts:
                if v.index not in vmap:
                    vmap[v.index] = len(verts)
                    verts.append(tuple(v.co))
                    vids.append(v.index)
                ids.append(vmap[v.index])
            faces.append(ids)
        V = np.array(verts)
        c = V.mean(0)
        V = c + (V - c) * SHRINK - c                  # сжать к центру осколка, начало координат — в центре
        me = bpy.data.meshes.new(f"sh_{col}_{pid}")
        me.from_pydata(V.tolist(), [], faces)
        me.update()
        set_odir(me, tuple(c))
        for pg in me.polygons:
            pg.use_smooth = True
        NR = VN[vids] if BELL else np.array(verts)
        NR = NR / np.linalg.norm(NR, axis=1, keepdims=True)          # нормали как у целой оболочки — швов между осколками не видно
        try:
            me.normals_split_custom_set_from_vertices([tuple(v) for v in NR])
        except Exception as ex:
            print("нормали:", ex, flush=True)
        o = bpy.data.objects.new(f"sh_{col}_{pid}", me)
        sc.collection.objects.link(o)
        o.location = (cx + c[0], cyo + c[1], cz + c[2])
        sol = o.modifiers.new("sol", "SOLIDIFY")
        sol.thickness = 0.002
        sol.offset = -1.0
        o.data.materials.append(mat)
        if not ANIM:
            rb = add_rb(o, "ACTIVE", "CONVEX_HULL", friction=0.5, rest=0.25, mass=0.003)
            rb.mesh_source = "FINAL"
            rb.collision_margin = 0.0004
        pieces[pid] = (o, c)
        dyn.append(o)
    bm.free()
    # колпачок с петелькой — приклеен к трём верхним осколкам
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.017, depth=0.022, location=(cx, cyo, cz + TOPO + 0.006))
    cap = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    cap.data.materials.append(m_cap)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.008, minor_radius=0.0018, location=(cx, cyo, cz + TOPO + 0.022), rotation=(math.radians(90), 0, 0))
    loop = bpy.context.active_object
    loop.data.materials.append(m_cap)
    loop.parent = cap
    loop.matrix_parent_inverse = cap.matrix_world.inverted()
    if not ANIM:
        add_rb(cap, "ACTIVE", "CONVEX_HULL", friction=0.5, rest=0.2, mass=float(A.get("capm", "0.004")))
        if SEQ:                                  # колпачок не сталкивается с осколками (только с полом): иначе задевал соседние осколки,
            cap.rigid_body.collision_collections = [i == 1 for i in range(20)]   # слабые связи (thr) рвались и он слетал ещё в полёте
    dyn.append(cap)
    NSHARD += len(pieces) + 1
    if True:   # для кадра: до удара — целый гладкий шар (едет вместе с колпачком), осколки появляются в момент удара
        if BELL:
            bmw = bell_bmesh(160, 80)
            mew = bpy.data.meshes.new("bell_whole")
            bmw.to_mesh(mew)
            bmw.free()
            wh = bpy.data.objects.new("bell_whole", mew)
            sc.collection.objects.link(wh)
            wh.location = (cx, cyo, cz)
            for pg in mew.polygons:
                pg.use_smooth = True
            sw_ = wh.modifiers.new("sol", "SOLIDIFY")     # открытая юбка: видно толщину стекла на краю
            sw_.thickness = 0.002
            sw_.offset = -1.0
            bpy.context.view_layer.update()
        else:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=ORN_R, location=(cx, cyo, cz))
            wh = bpy.context.active_object
            bpy.ops.object.shade_smooth()
        wh.data.materials.append(mat)
        set_odir(wh.data)
        wh.parent = cap
        wh.matrix_parent_inverse = cap.matrix_world.inverted()
        WHOLE.append((wh, [pieces[k][0] for k in pieces], fimp, None if HANG else fr, [cap, loop]))
    if fr is not None and not ANIM and HANG:         # ёлка, снеговик: шар висит на месте (кинематический) до кадра отпуска
        KICK = float(A.get("kick", "0")) if FLUFFY else 0.0   # пушистая ёлка: шар соскальзывает с ветки наружу (м/с) — падает перед нижними ветками
        _rn = math.hypot(cx, cyo) or 1.0
        _kd = Vector((cx / _rn, cyo / _rn, 0.0)) * (KICK * float(A.get("ts", "0.4")) / 30.0)
        for o in [pieces[k][0] for k in pieces] + [cap]:
            if KICK > 0 and fr > 3:
                home = Vector(o.location)
                o.keyframe_insert("location", frame=1)
                o.keyframe_insert("location", frame=fr - 2)
                o.location = home + _kd
                o.keyframe_insert("location", frame=fr - 1)
                o.location = home + _kd * 2
                o.keyframe_insert("location", frame=fr)
                o.location = home
                for fc in o.animation_data.action.fcurves:
                    for kp in fc.keyframe_points:
                        kp.interpolation = "LINEAR"
            o.rigid_body.kinematic = True
            o.rigid_body.keyframe_insert("kinematic", frame=1)
            o.rigid_body.keyframe_insert("kinematic", frame=max(1, fr - 1))
            o.rigid_body.kinematic = False
            o.rigid_body.keyframe_insert("kinematic", frame=fr)
    elif fr is not None and not ANIM:              # до отпуска шар стоит «на парковке» далеко за сценой (кинематический), за кадр до отпуска — на месте
        park = Vector((0.0, 0.0, 1.5 + 0.3 * k_))      # стоянка прямо над своим местом: при переезде на место шар ничего не задевает
        for o in [pieces[k][0] for k in pieces] + [cap]:
            home = Vector(o.location)
            o.location = home + park
            o.keyframe_insert("location", frame=1)
            o.keyframe_insert("location", frame=max(1, fr - 3))
            o.location = home                        # на место — за 2 кадра до отпуска: последний шаг «анимированного» тела без движения,
            o.keyframe_insert("location", frame=max(2, fr - 2))   # иначе Blender отдаёт ему скорость прыжка со стоянки (улетал на 3,6 м за кадр);
            # раньше нельзя: прошлый шар ещё падает прямо под этим местом (между ударами 18 кадров, падение 20) — задевал и сбивал его
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "CONSTANT"
            o.rigid_body.kinematic = True
            o.rigid_body.keyframe_insert("kinematic", frame=1)
            o.rigid_body.keyframe_insert("kinematic", frame=max(1, fr - 1))
            o.rigid_body.kinematic = False
            o.rigid_body.keyframe_insert("kinematic", frame=fr)
    if ANIM:
        if BRK:                                      # те же вызовы генератора, что при расчёте физики: иначе осколки второго шара выйдут другими
            for _ in range(len(adj) + 3):
                rng_o.integers(0, 2)
        return cz
    if A.get("burst"):                           # без шариков внутри некому выбить осколки — короткий толчок наружу от точки у низа шара
        zc_ = (BELL_ZC if BELL else ORN_R) + float(A.get("h0", "0.08")) if SEQ else cz   # как в светлых роликах: точка толчка на h0 выше центра шара в момент удара
        bpy.ops.object.effector_add(type="FORCE", location=(cx, cyo, zc_ - ORN_R * float(A.get("bz", "0.6"))))
        fe = bpy.context.active_object
        fld = fe.field
        fld.shape = "POINT"
        fld.falloff_type = "SPHERE"
        fld.falloff_power = 0.0
        fld.use_max_distance = True
        fld.distance_max = ORN_R * float(A.get("brad", "2.5"))
        S_b = float(A["burst"])
        nb_ = int(A.get("bfr", "3"))
        for f_, v_ in ((1, 0.0), (fimp, 0.0), (fimp + 1, S_b), (fimp + nb_, S_b), (fimp + nb_ + 1, 0.0)):
            fld.strength = v_
            fld.keyframe_insert("strength", frame=f_)
        fc_ = fe.animation_data.action.fcurves[0] if fe.animation_data and fe.animation_data.action else None
        if fc_:
            for kp in fc_.keyframe_points:
                kp.interpolation = "CONSTANT"
    top = sorted(pieces, key=lambda k: -pieces[k][1][2])[:3]
    links = list(adj) + [(-1, t) for t in top]
    for a, b in links:
        oa = cap if a == -1 else pieces[a][0]
        ob = pieces[b][0]
        global CON_T
        if CON_T is None:                            # первая связь — оператором (он же заводит коллекцию связей мира)
            e = bpy.data.objects.new("con", None)
            sc.collection.objects.link(e)
            bpy.context.view_layer.objects.active = e
            for s_ in bpy.context.selected_objects:
                s_.select_set(False)
            e.select_set(True)
            bpy.ops.rigidbody.constraint_add(type="FIXED")
            CON_T = e
        else:                                        # остальные — копии (оператор на тысячах связей шёл час: каждый вызов пересчитывает сцену)
            e = CON_T.copy()
            sc.collection.objects.link(e)
            if e.name not in rbw.constraints.objects:    # копия со связью сама попадает в коллекцию связей мира
                rbw.constraints.objects.link(e)
        e.location = (Vector(oa.location) + Vector(ob.location)) / 2
        k = e.rigid_body_constraint
        k.object1, k.object2 = oa, ob
        k.use_breaking = True
        k.breaking_threshold = THR
        k.disable_collisions = True
        if BRK:                                      # раскол по сценарию: связи выключаются в момент удара, снизу вверх (трещина бежит от пола)
            zrel = (e.location.z - (cz - ORN_R)) / (2 * ORN_R)          # 0 — низ шара, 1 — верх
            fb = fimp + int(round(zrel * BRK_SPREAD)) + int(rng_o.integers(0, 2))
            k.enabled = True
            k.keyframe_insert("enabled", frame=max(1, fb - 1))
            k.enabled = False
            k.keyframe_insert("enabled", frame=fb)
    return cz


CON_T = None
CENTERS = []
if SEQ:
    for i in range(len(SEQ_FIMP)):
        cx, cyo = SEQ_XY[i]
        fr_i = SEQ_FR[i] if SEQ_FR[i] > 3 else None      # первый шар падает с самого начала (в первом кадре уже летит)
        CENTERS.append((cx, make_ornament(cx, "red", fimp=SEQ_FIMP[i], look=SEQ_SKIN[i], fr=fr_i, cyo=cyo, k_=i, h=SEQ_H[i])))
else:
    for i, col in enumerate(COLS):
        cx = (i - (len(COLS) - 1) / 2) * 2 * OXO
        CENTERS.append((cx, make_ornament(cx, col)))
print(f"осколков и колпачков {NSHARD}, связей {len([o for o in sc.objects if o.name.startswith('con')])}", flush=True)

if TREE and FLUFFY:                              # пушистая ёлка: ствол, ветки, иголки (волосы), гирлянда и звезда — без физики
    _ftp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fluffy_tree.py") if "__file__" in globals() else "fluffy_tree.py"
    exec(open(_ftp if os.path.exists(_ftp) else "fluffy_tree.py").read())
if TREE and not FLUFFY:                          # звезда на макушке и гирлянда-спираль снаружи шаров (без физики)
    def emis_mat(name, col, strength, metal=None):
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        nt = m.node_tree
        bsdf = nt.nodes["Principled BSDF"]
        if metal:
            bsdf.inputs["Base Color"].default_value = (*metal, 1)
            bsdf.inputs["Metallic"].default_value = 1.0
            bsdf.inputs["Roughness"].default_value = 0.18
        else:
            bsdf.inputs["Base Color"].default_value = (*col, 1)
        bsdf.inputs["Emission Color"].default_value = (*col, 1)
        bsdf.inputs["Emission Strength"].default_value = strength
        return m, bsdf
    # звезда: 5 лучей, гранёная (передняя и задняя «пирамидки»)
    zs = _z1 + ORN_R + float(A.get("sgap", "0.075"))
    Ro, Ri, T = float(A.get("so", "0.075")), float(A.get("si", "0.032")), 0.022
    bms = bmesh.new()
    ring = []
    for q in range(10):
        a = math.pi / 2 + q * math.pi / 5
        rr = Ro if q % 2 == 0 else Ri
        ring.append(bms.verts.new((rr * math.cos(a), 0.0, rr * math.sin(a))))
    cf, cb = bms.verts.new((0, -T, 0)), bms.verts.new((0, T, 0))
    for q in range(10):
        bms.faces.new((cf, ring[(q + 1) % 10], ring[q]))
        bms.faces.new((cb, ring[q], ring[(q + 1) % 10]))
    bms.normal_update()
    mst = bpy.data.meshes.new("star")
    bms.to_mesh(mst)
    bms.free()
    star = bpy.data.objects.new("star", mst)
    sc.collection.objects.link(star)
    star.location = (0, 0, zs)
    sm, sb = emis_mat("star_gold", (1.0, 0.72, 0.25), float(A.get("sglow0", "0.6")), metal=(1.0, 0.70, 0.22))
    mst.materials.append(sm)
    lastf = SEQ_FIMP[-1]
    for f_, v_ in ((1, float(A.get("sglow0", "0.6"))), (lastf, float(A.get("sglow0", "0.6"))), (lastf + 12, float(A.get("sglow1", "6")))):
        sb.inputs["Emission Strength"].default_value = v_
        sb.inputs["Emission Strength"].keyframe_insert("default_value", frame=f_)
    # гирлянда: тёплые огоньки по спирали снаружи конуса шаров (+6 см), чтобы падающие шары их не задевали
    NB = int(A.get("nbeads", "130"))
    bmb = bmesh.new()
    gz0, gz1 = 0.10, _z1 + 0.02
    for q in range(NB):
        u = q / (NB - 1)
        z = gz0 + (gz1 - gz0) * u
        rr = _r0 + (_r1 - _r0) * (z - _z0) / (_z1 - _z0) + float(A.get("bout", "0.06"))
        a = -math.pi / 2 + 2 * math.pi * float(A.get("turns", "4.5")) * u
        bmesh.ops.create_icosphere(bmb, subdivisions=2, radius=0.0055,
                                   matrix=Matrix.Translation((rr * math.cos(a), rr * math.sin(a), z)))
    mbd = bpy.data.meshes.new("beads")
    bmb.to_mesh(mbd)
    bmb.free()
    beads = bpy.data.objects.new("beads", mbd)
    sc.collection.objects.link(beads)
    bm_, _ = emis_mat("beads_warm", (1.0, 0.62, 0.28), float(A.get("bglow", "18")))
    mbd.materials.append(bm_)

if SNOW or SANTA:                                # украшения без физики (остаются висеть, когда шары упали) и снег
    def pmat(name, **kw):
        return mat_principled(name, **kw)[0]
    m_coal = pmat("coal", **{"Base Color": (0.012, 0.012, 0.014, 1), "Roughness": 0.28, "Coat Weight": 1.0, "Coat Roughness": 0.05})
    m_hat = pmat("hat", **{"Base Color": (0.006, 0.006, 0.008, 1), "Roughness": 0.55, "Specular IOR Level": 0.25, "Sheen Weight": 0.25})   # чёрный фетр: без лака, иначе верхний софтбокс делает его серым
    m_band = pmat("band", **{"Base Color": (0.60, 0.010, 0.025, 1), "Roughness": 0.3, "Coat Weight": 0.6, "Coat Roughness": 0.1})
    m_carrot = pmat("carrot", **{"Base Color": (1.0, 0.26, 0.015, 1), "Roughness": 0.45, "Coat Weight": 0.4, "Coat Roughness": 0.2})
    m_btn = pmat("btn", **{"Base Color": (0.62, 0.008, 0.03, 1), "Metallic": 0.4, "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.02})
    m_twig = pmat("twig", **{"Base Color": (0.11, 0.055, 0.022, 1), "Roughness": 0.85})
    YF = -ORN_R - float(A.get("yf", "0.016"))     # всё лицо — перед плоскостью шаров: падающие шары проходят позади, не насквозь

    def ball(loc, r, m, seg=32):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
        o = bpy.context.active_object
        bpy.ops.object.shade_smooth()
        o.data.materials.append(m)
        return o

    def stick(p0, p1, r, m):
        p0, p1 = Vector(p0), Vector(p1)
        d = p1 - p0
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=r, radius2=r * 0.55, depth=d.length, location=(p0 + p1) / 2)
        o = bpy.context.active_object
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = d.to_track_quat("Z", "Y")
        bpy.ops.object.shade_smooth()
        o.data.materials.append(m)
        return o

    if SNOW:
        zh, rh = SNOW_Z[-1]
        zm, rm = SNOW_Z[1]
        # лицо: глаза-угольки, нос-морковка, улыбка
        for sx in (-1, 1):
            ball((sx * 0.034, YF - 0.012, zh + 0.030), 0.012, m_coal)
        CL = float(A.get("carl", "0.095"))
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.016, radius2=0.0025, depth=CL)
        car = bpy.context.active_object
        cd = Vector([float(v) for v in A.get("card", "0.62,-0.72,-0.18").split(",")]).normalized()   # остриём вбок-вперёд: в кадре видна морковка, а не точка
        car.rotation_mode = "QUATERNION"
        car.rotation_quaternion = cd.to_track_quat("Z", "Y")
        car.location = Vector((0, YF - 0.004, zh - 0.004)) + cd * (CL / 2)
        bpy.ops.object.shade_smooth()
        car.data.materials.append(m_carrot)
        for q in range(5):
            a = math.radians(222 + 24 * q)
            ball((0.046 * math.cos(a), YF - 0.006, zh + 0.012 + 0.046 * math.sin(a)), 0.0065, m_coal, 20)
        # пуговицы на среднем «снежке»
        for q in (-1, 0, 1):
            ball((0, YF - 0.016, zm + 0.048 * q), 0.0145, m_btn)
        # руки-веточки из боков среднего «снежка»
        for sx in (-1, 1):
            x0 = rm + ORN_R + 0.006
            p0, p1 = (sx * x0, 0.0, zm + 0.02), (sx * float(A.get("arm", "0.31")), 0.0, zm + 0.16)
            stick(p0, p1, 0.0065, m_twig)
            pm = Vector(p0).lerp(Vector(p1), 0.62)
            stick(pm, pm + Vector((sx * 0.025, 0.0, 0.07)), 0.0042, m_twig)
            stick(Vector(p1), Vector(p1) + Vector((sx * 0.045, 0.0, 0.02)), 0.0035, m_twig)
            stick(Vector(p1), Vector(p1) + Vector((sx * 0.012, 0.0, 0.05)), 0.0035, m_twig)
        # цилиндр на макушке; на последней ноте («hey!») он приподнимается и наклоняется — снеговик здоровается
        ztop = max(z for x, z, k, j in SNOW_P) + ORN_R + float(A.get("hgap", "0.024"))
        hat = bpy.data.objects.new("hat", None)
        sc.collection.objects.link(hat)
        hat.location = (0, 0, ztop)
        HS = float(A.get("hats", "1.12"))               # размер шляпы
        for loc, r, d, m in (((0, 0, 0.0), 0.098 * HS, 0.008, m_hat), ((0, 0, 0.004 + 0.0625 * HS), 0.060 * HS, 0.125 * HS, m_hat),
                             ((0, 0, 0.004 + 0.014 * HS), 0.0612 * HS, 0.022 * HS, m_band)):
            bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=d, location=(loc[0], loc[1], ztop + loc[2]))
            o = bpy.context.active_object
            bpy.ops.object.shade_smooth()
            o.data.materials.append(m)
            o.parent = hat
            o.matrix_parent_inverse = hat.matrix_world.inverted()
        lf = SEQ_FIMP[-1]
        for f_, dz, ang in ((1, 0, 0), (lf, 0, 0), (lf + 5, 0.055, -16), (lf + 9, 0.06, -18), (lf + 20, 0, 0)):
            hat.location = (0, 0, ztop + dz)
            hat.rotation_euler = (0, math.radians(ang), 0)
            hat.keyframe_insert("location", frame=f_)
            hat.keyframe_insert("rotation_euler", frame=f_)
    FACE = A.get("face", "santa")
    if SANTA and FACE == "deer":                 # олень: глаза, красный нос (вспыхивает на «hey!»), золотые рога — висят, когда шары упали
        m_gold = pmat("antler", **{"Base Color": (0.95, 0.62, 0.22, 1), "Metallic": 0.9, "Roughness": 0.28})
        m_rn = pmat("rnose", **{"Base Color": (0.80, 0.02, 0.03, 1), "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.02,
                                "Emission Color": (1.0, 0.05, 0.03, 1), "Emission Strength": 0.0})
        ze, zt = ROWZ[int(A.get("eyerow", "4"))], ROWZ[-1]
        EX = float(A.get("eyex", "0.105"))
        m_white = pmat("sclera", **{"Base Color": (0.95, 0.95, 0.95, 1), "Roughness": 0.25, "Coat Weight": 1.0, "Coat Roughness": 0.03})
        for sx in (-1, 1):                       # мультяшный глаз: белок + зрачок (на шоколадных шарах чёрный уголёк не виден)
            ball((sx * EX, YF - 0.024, ze + 0.012), 0.024, m_white)
            ball((sx * (EX - 0.004), YF - 0.044, ze + 0.008), 0.0125, m_coal, 24)
        ball((0, YF - 0.034, ROWZ[0] - 0.005), 0.034, m_rn)
        em = m_rn.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        lf = SEQ_FIMP[-1]
        for f_, v_ in ((1, 0.4), (lf, 0.4), (lf + 3, float(A.get("nglow", "6"))), (lf + 9, 2.2), (lf + 16, 1.8)):
            em.default_value = v_
            em.keyframe_insert("default_value", frame=f_)
        YA = float(A.get("ya", "0.03"))             # рога чуть позади плоскости шаров: растут «из-за головы»
        for sx in (-1, 1):
            AS = float(A.get("ants", "0.8"))   # размер рогов
            P_ = lambda x, z: Vector((sx * (0.06 + (x - 0.06) * AS), YA, zt + z * AS))
            stick(P_(0.09, 0.02), P_(0.19, 0.15), 0.013, m_gold)
            stick(P_(0.19, 0.15), P_(0.23, 0.29), 0.010, m_gold)
            stick(P_(0.15, 0.10), P_(0.09, 0.20), 0.007, m_gold)
            stick(P_(0.21, 0.22), P_(0.30, 0.26), 0.007, m_gold)
            stick(P_(0.23, 0.29), P_(0.20, 0.36), 0.006, m_gold)
            stick(P_(0.23, 0.29), P_(0.30, 0.34), 0.006, m_gold)
            ball(tuple(P_(0.09, 0.02)), 0.013, m_gold, 20)
    if SANTA and FACE == "ginger":               # пряничный человечек: глаза, улыбка из глазури, бантик, пуговицы-мармеладки; на «hey!» подмигивает
        m_white = pmat("icing", **{"Base Color": (0.96, 0.95, 0.93, 1), "Roughness": 0.3, "Coat Weight": 0.6, "Coat Roughness": 0.08})
        m_bow = pmat("bow", **{"Base Color": (0.70, 0.01, 0.03, 1), "Roughness": 0.25, "Coat Weight": 1.0, "Coat Roughness": 0.03})
        m_gr = pmat("gumg", **{"Base Color": (0.05, 0.55, 0.12, 1), "Roughness": 0.15, "Coat Weight": 1.0, "Coat Roughness": 0.02})
        m_gm = pmat("gumr", **{"Base Color": (0.80, 0.02, 0.05, 1), "Roughness": 0.15, "Coat Weight": 1.0, "Coat Roughness": 0.02})
        zH = ROWZ[int(A.get("headrow", "6"))]
        EX = float(A.get("eyex", "0.05"))
        eyes = []
        for sx in (-1, 1):
            e1 = ball((sx * EX, YF - 0.022, zH + 0.018), 0.022, m_white)
            e2 = ball((sx * (EX - 0.003), YF - 0.041, zH + 0.016), 0.0115, m_coal, 24)
            eyes.append((e1, e2))
        for q in range(7):                       # улыбка — капли глазури
            a = math.radians(205 + 130 * q / 6)
            ball((0.052 * math.cos(a), YF - 0.007, zH - 0.004 + 0.052 * math.sin(a)), 0.0075, m_white, 20)
        zb = (ROWZ[4] + ROWZ[5]) / 2             # бантик на шее
        for sx in (-1, 1):
            bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.028, radius2=0.004, depth=0.05)
            c = bpy.context.active_object
            c.rotation_euler = (0, math.radians(-90 * sx), 0)   # остриём к центру
            c.location = (sx * 0.027, YF - 0.016, zb)
            bpy.ops.object.shade_smooth()
            c.data.materials.append(m_bow)
        ball((0, YF - 0.02, zb), 0.012, m_bow, 24)
        for q, zr in enumerate((ROWZ[1], ROWZ[2], ROWZ[3])):   # пуговицы-мармеладки
            g = ball((0, YF - 0.016, zr), 1.0, m_gr if q == 1 else m_gm, 24)
            g.scale = (0.019, 0.016, 0.015)
        lf = SEQ_FIMP[-1]
        for o_ in eyes[1]:
            for f_, k_ in ((1, 1.0), (lf + 2, 1.0), (lf + 6, 0.12), (lf + 12, 0.12), (lf + 16, 1.0)):
                o_.scale = (o_.scale[0], o_.scale[1], o_.scale[0] * k_)
                o_.keyframe_insert("scale", frame=f_)
    if SANTA and FACE == "penguin":              # пингвин: глаза, клюв, щёчки, шарф, лапки, колпак Санты; на «hey!» колпак подпрыгивает и крутится, хвост шарфа машет
        m_or = pmat("beak", **{"Base Color": (0.90, 0.20, 0.008, 1), "Roughness": 0.3, "Coat Weight": 0.8, "Coat Roughness": 0.05})
        m_ck = pmat("cheek", **{"Base Color": (0.95, 0.30, 0.42, 1), "Roughness": 0.5})
        m_sc = pmat("scarf", **{"Base Color": (0.48, 0.004, 0.016, 1), "Roughness": 0.6, "Specular IOR Level": 0.3, "Sheen Weight": 0.12, "Sheen Roughness": 0.5})   # глубокий красный: сильный sheen под мягким светом делал его розовым
        m_fur = pmat("fur", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 1.0, "Sheen Roughness": 0.5})
        m_hl = pmat("hl", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.2, "Emission Color": (1, 1, 1, 1), "Emission Strength": 1.5})
        ze = ROWZ[int(A.get("eyerow", "4"))] + float(A.get("eyez", "0.012"))
        EX = float(A.get("eyex", "0.0525"))
        for sx in (-1, 1):
            ball((sx * EX, YF - 0.017, ze), 0.018, m_coal)
            ball((sx * EX - 0.006, YF - 0.033, ze + 0.008), 0.0055, m_hl, 16)
            ck = ball((sx * (EX + 0.024), YF - 0.006, ze - 0.03), 1.0, m_ck, 20)
            ck.scale = (0.015, 0.006, 0.010)
        BL = float(A.get("beakl", "0.05"))       # клюв: остриём вниз-вперёд, в кадре — оранжевый треугольник
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.022, radius2=0.002, depth=BL)
        bk = bpy.context.active_object
        bd = Vector((0, -0.55, -1)).normalized()
        bk.rotation_mode = "QUATERNION"
        bk.rotation_quaternion = bd.to_track_quat("Z", "Y")
        bk.location = Vector((0, YF - 0.016, ze - 0.016)) + bd * (BL / 2)
        bk.scale = (1.15, 0.8, 1.0)
        bpy.ops.object.shade_smooth()
        bk.data.materials.append(m_or)
        zs = ROWZ[int(A.get("scrow", "3"))] + float(A.get("scz", "0.005"))   # шарф на шее
        SW = float(A.get("scw", "0.17"))
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.021, depth=2 * SW, location=(0, YF - 0.006, zs))
        sb = bpy.context.active_object
        sb.rotation_euler = (0, math.radians(90), 0)
        bpy.ops.object.shade_smooth()
        sb.data.materials.append(m_sc)
        for q in (-2, -1, 0, 1, 2):              # белые полоски вязки
            bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.0222, depth=0.012, location=(q * SW * 0.4, YF - 0.006, zs))
            st = bpy.context.active_object
            st.rotation_euler = (0, math.radians(90), 0)
            bpy.ops.object.shade_smooth()
            st.data.materials.append(m_fur)
        tail = bpy.data.objects.new("scarf_tail", None)   # хвост шарфа висит справа; ось — у шеи
        sc.collection.objects.link(tail)
        tail.location = (SW * 0.55, YF - 0.012, zs)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(SW * 0.55 + 0.012, YF - 0.012, zs - 0.075))
        tb = bpy.context.active_object
        tb.scale = (0.036, 0.012, 0.15)
        tb.rotation_euler = (0, math.radians(-10), 0)
        tb.data.materials.append(m_sc)
        mod = tb.modifiers.new("bev", "BEVEL")
        mod.width, mod.segments = 0.005, 3
        for q in range(2):
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(SW * 0.55 + 0.012 + (0.025 - 0.05 * q) * math.sin(math.radians(-10)), YF - 0.0185, zs - 0.05 - 0.05 * q))
            tq = bpy.context.active_object
            tq.scale = (0.0365, 0.002, 0.012)
            tq.rotation_euler = (0, math.radians(-10), 0)
            tq.data.materials.append(m_fur)
        for o_ in [o_ for o_ in sc.collection.objects if o_.type == "MESH" and o_.data.materials and o_.data.materials[0] in (m_sc, m_fur) and abs(o_.location.z - zs) > 0.03]:
            o_.parent = tail
            o_.matrix_parent_inverse = tail.matrix_world.inverted()
        zf = ROWZ[0] - ORN_R - float(A.get("footz", "0.02"))   # лапки под телом
        for sx in (-1, 1):
            ft = ball((sx * 0.06, YF - 0.004, zf), 1.0, m_or, 24)
            ft.scale = (0.046, 0.03, 0.015)
        HS = float(A.get("hats", "1.0"))          # колпак Санты на макушке: опушка, мягкий конус с загибом, помпон
        ztop = ROWZ[-1] + ORN_R - 0.006
        hat = bpy.data.objects.new("hat", None)
        sc.collection.objects.link(hat)
        hat.location = (0, 0, ztop)
        hp = []
        bpy.ops.mesh.primitive_torus_add(major_radius=0.112 * HS, minor_radius=0.028 * HS, major_segments=64, minor_segments=20, location=(0, 0, ztop + 0.01 * HS))
        hp.append((bpy.context.active_object, m_fur))
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.105 * HS, radius2=0.052 * HS, depth=0.10 * HS, location=(0.008 * HS, 0, ztop + 0.06 * HS))
        c1 = bpy.context.active_object
        c1.rotation_euler = (0, math.radians(10), 0)
        hp.append((c1, m_sc))
        p0 = Vector((0.018 * HS, 0, ztop + 0.105 * HS))
        p1 = p0 + Vector((0.11, 0, 0.055)) * HS
        hp.append((stick(p0, p1, 0.052 * HS, m_sc), None))
        hp.append((ball(tuple(p1 + Vector((0.012, 0, -0.006)) * HS), 0.03 * HS, m_fur, 24), None))
        for o_, m_ in hp:
            if m_ is not None:
                bpy.ops.object.select_all(action="DESELECT")
                o_.select_set(True)
                bpy.context.view_layer.objects.active = o_
                bpy.ops.object.shade_smooth()
                o_.data.materials.append(m_)
            o_.parent = hat
            o_.matrix_parent_inverse = hat.matrix_world.inverted()
        lf = SEQ_FIMP[-1]
        HJ = float(A.get("hjump", "0.09"))
        for f_, dz, rz, tl in ((1, 0, 0, 0), (lf + 1, 0, 0, 0), (lf + 5, HJ * 0.8, 150, -8), (lf + 9, HJ, 290, -12), (lf + 14, 0.004, 360, 0), (lf + 18, 0, 360, 0)):
            hat.location = (0, 0, ztop + dz)
            hat.rotation_euler = (0, math.radians(tl), math.radians(rz))
            hat.keyframe_insert("location", frame=f_)
            hat.keyframe_insert("rotation_euler", frame=f_)
        for f_, a_ in ((1, 0), (lf + 1, 0), (lf + 6, 22), (lf + 11, -12), (lf + 16, 4), (lf + 20, 0)):
            tail.rotation_euler = (0, math.radians(a_), 0)
            tail.keyframe_insert("rotation_euler", frame=f_)
    def face_feats(style, EX, zE, m_white, m_ck, m_lip, nose=False, mouthz=0.03):
        """Лицо героя: cartoon — глаза с белком и бликом, щёчки, улыбка; coal — маленькие глянцевые глазки (как у Санты) и носик;
        closed — закрытые глазки-дуги и лёгкий румянец; none — без лица."""
        if style == "none":
            return
        if style == "coal":
            for sx in (-1, 1):
                ball((sx * EX, YF - 0.012, zE), float(A.get("coalr", "0.015")), m_coal, 24)
                ball((sx * EX - 0.005, YF - 0.025, zE + 0.006), 0.0035, m_white, 12)
            if nose:
                ball((0, YF - 0.014, zE - 0.03), 0.013, m_ck, 20)
            return
        if style == "closed":
            m_lash = pmat("lash", **{"Base Color": (0.10, 0.05, 0.035, 1), "Roughness": 0.4})
            for sx in (-1, 1):
                for q in range(6):
                    a_ = math.radians(200 + 140 * q / 5)
                    ball((sx * EX + 0.019 * math.cos(a_), YF - 0.006, zE + 0.008 + 0.012 * math.sin(a_)), 0.0036, m_lash, 12)
                ck = ball((sx * (EX + 0.022), YF - 0.004, zE - 0.03), 1.0, m_ck, 20)
                ck.scale = (0.014, 0.004, 0.008)
            return
        for sx in (-1, 1):                       # cartoon
            ball((sx * EX, YF - 0.022, zE), 0.022, m_white)
            ball((sx * (EX - 0.004), YF - 0.04, zE - 0.002), 0.012, m_coal, 24)
            ball((sx * (EX - 0.009), YF - 0.05, zE + 0.005), 0.0038, m_white, 12)
            ck = ball((sx * (EX + 0.035), YF - 0.006, zE - 0.04), 1.0, m_ck, 20)
            ck.scale = (0.016, 0.006, 0.010)
        if nose:
            ball((0, YF - 0.016, zE - 0.03), 0.014, m_ck, 20)
        zm = zE - mouthz
        for q in range(5):
            a_ = math.radians(220 + 100 * q / 4)
            ball((0.03 * math.cos(a_), YF - 0.008, zm + 0.03 * math.sin(a_) + 0.03), 0.0055, m_lip, 16)
    if SANTA and FACE == "elf":                  # эльф: глаза, щёчки, улыбка, острые уши, опушка колпака, ремень, башмаки; на макушке бубенчик — на «hey!» звенит (качается и вспыхивает), уши дёргаются
        m_white = pmat("eyew", **{"Base Color": (0.96, 0.95, 0.93, 1), "Roughness": 0.3, "Coat Weight": 0.6, "Coat Roughness": 0.08})
        m_ck = pmat("cheek", **{"Base Color": (0.95, 0.30, 0.42, 1), "Roughness": 0.5})
        m_lip = pmat("lip", **{"Base Color": (0.38, 0.02, 0.03, 1), "Roughness": 0.3, "Coat Weight": 0.6})
        m_sk = pmat("skin_acc", **{"Base Color": (0.85, 0.50, 0.38, 1), "Metallic": 0.15, "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.02})
        m_fur = pmat("fur", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 0.5, "Sheen Roughness": 0.5})
        m_blt = pmat("belt", **{"Base Color": (0.012, 0.010, 0.010, 1), "Roughness": 0.35, "Coat Weight": 0.6, "Coat Roughness": 0.1})
        m_gd = pmat("goldacc", **{"Base Color": (1.0, 0.70, 0.28, 1), "Metallic": 1.0, "Roughness": 0.14, "Coat Weight": 0.6, "Coat Roughness": 0.05})
        m_bell = pmat("bell", **{"Base Color": (1.0, 0.70, 0.28, 1), "Metallic": 1.0, "Roughness": 0.12, "Coat Weight": 0.6, "Coat Roughness": 0.05, "Emission Color": (1.0, 0.75, 0.3, 1), "Emission Strength": 0.0})
        m_sh = pmat("shoe", **{"Base Color": (0.48, 0.004, 0.016, 1), "Roughness": 0.45, "Coat Weight": 0.5, "Coat Roughness": 0.1})
        HR = int(A.get("headrow", "4"))
        zE = (ROWZ[HR] + ROWZ[HR + 1]) / 2 + float(A.get("eyez", "0.012"))
        EX = float(A.get("eyex", "0.058"))
        face_feats(A.get("fstyle", "cartoon"), EX, zE, m_white, m_ck, m_lip, nose=True)
        ears = []
        for sx in (-1, 1):                       # острые уши — перед плоскостью шаров, ось у основания
            pv = bpy.data.objects.new("ear_piv", None)
            sc.collection.objects.link(pv)
            base = Vector((sx * float(A.get("earx", "0.19")), YF - 0.012, ROWZ[HR] + 0.02))
            pv.location = base
            dvec = Vector((sx * 1.0, 0, float(A.get("earup", "0.95")))).normalized()
            EL = float(A.get("earl", "0.10"))
            bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.034, radius2=0.002, depth=EL)
            er = bpy.context.active_object
            er.rotation_mode = "QUATERNION"
            er.rotation_quaternion = dvec.to_track_quat("Z", "Y")
            er.location = base + dvec * (EL / 2)
            er.scale = (1.0, 0.55, 1.0)
            bpy.ops.object.shade_smooth()
            er.data.materials.append(m_sk)
            er.parent = pv
            er.matrix_parent_inverse = pv.matrix_world.inverted()
            ears.append((pv, sx))
        zb = (ROWZ[HR + 1] + ROWZ[HR + 2]) / 2 - 0.004     # белая опушка колпака
        BW = float(A.get("brimw", "0.20"))
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.027, depth=2 * BW, location=(0, YF - 0.008, zb))
        br = bpy.context.active_object
        br.rotation_euler = (0, math.radians(90), 0)
        bpy.ops.object.shade_smooth()
        br.data.materials.append(m_fur)
        for sx in (-1, 1):
            ball((sx * BW, YF - 0.008, zb), 0.027, m_fur, 24)
        zr = ROWZ[int(A.get("beltrow", "2"))]   # ремень с золотой пряжкой
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.02, depth=float(A.get("beltw", "0.40")), location=(0, YF - 0.004, zr))
        bl = bpy.context.active_object
        bl.rotation_euler = (0, math.radians(90), 0)
        bpy.ops.object.shade_smooth()
        bl.data.materials.append(m_blt)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, YF - 0.026, zr))
        bk = bpy.context.active_object
        bk.scale = (0.05, 0.008, 0.042)
        mod = bk.modifiers.new("bev", "BEVEL")
        mod.width, mod.segments = 0.006, 3
        bk.data.materials.append(m_gd)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, YF - 0.031, zr))
        bh = bpy.context.active_object
        bh.scale = (0.026, 0.006, 0.02)
        bh.data.materials.append(m_blt)
        zs = ROWZ[0] - ORN_R - float(A.get("footz", "0.022"))   # башмаки с загнутыми носками
        for sx in (-1, 1):
            x0 = sx * float(A.get("legx", "0.0525"))
            sh = ball((x0 + sx * 0.022, YF - 0.004, zs), 1.0, m_sh, 24)
            sh.scale = (0.05, 0.03, 0.019)
            stick((x0 + sx * 0.06, YF - 0.004, zs + 0.004), (x0 + sx * 0.095, YF - 0.004, zs + 0.03), 0.014, m_sh)
            ball((x0 + sx * 0.097, YF - 0.004, zs + 0.034), 0.009, m_gd, 16)
        lf = SEQ_FIMP[-1]
        zt = ROWZ[-1] + ORN_R                    # бубенчик над верхним шаром колпака, на ниточке
        piv = bpy.data.objects.new("bell_piv", None)
        sc.collection.objects.link(piv)
        piv.location = (0, YF - 0.01, zt + 0.004)
        BR = float(A.get("bellr", "0.034"))
        bc = Vector((0.0, YF - 0.01, zt + 0.004 + 0.035 + BR))
        bparts = [ball(tuple(bc), BR, m_bell, 40)]
        bpy.ops.mesh.primitive_torus_add(major_radius=BR * 0.98, minor_radius=0.0035, major_segments=48, minor_segments=8, location=tuple(bc))
        sl = bpy.context.active_object
        sl.data.materials.append(m_blt)
        bparts.append(sl)
        bparts.append(ball(tuple(bc + Vector((0, -BR * 0.72, -BR * 0.55))), 0.0065, m_blt, 12))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.009, minor_radius=0.0025, location=tuple(bc + Vector((0, 0, BR + 0.006))), rotation=(math.radians(90), 0, 0))
        lp = bpy.context.active_object
        lp.data.materials.append(m_bell)
        bparts.append(lp)
        bparts.append(stick(tuple(bc + Vector((0, 0, BR + 0.012))), (0, YF - 0.01, zt + 0.004), 0.0022, m_lip))
        for o_ in bparts:
            o_.parent = piv
            o_.matrix_parent_inverse = piv.matrix_world.inverted()
        for f_, a_ in ((1, 0), (lf, 0), (lf + 3, 30), (lf + 7, -24), (lf + 11, 15), (lf + 15, -7), (lf + 19, 0)):
            piv.rotation_euler = (0, math.radians(a_), 0)
            piv.keyframe_insert("rotation_euler", frame=f_)
        en = m_bell.node_tree.nodes.get("Principled BSDF")
        if en is not None:
            es = en.inputs["Emission Strength"]
            for f_, v_ in ((1, 0.0), (lf, 0.0), (lf + 2, float(A.get("bellglow", "3.0"))), (lf + 10, 0.8), (lf + 18, 0.0)):
                es.default_value = v_
                es.keyframe_insert("default_value", frame=f_)
        for pv, sx in ears:                      # уши дёргаются вверх
            for f_, a_ in ((1, 0), (lf + 1, 0), (lf + 4, -14 * sx), (lf + 8, 6 * sx), (lf + 12, -4 * sx), (lf + 16, 0)):
                pv.rotation_euler = (0, math.radians(a_), 0)
                pv.keyframe_insert("rotation_euler", frame=f_)
    if SANTA and FACE == "angel":                # ангел: глаза, щёчки, улыбка, крылья за спиной (позади плоскости шаров), золотой нимб; на «hey!» нимб вспыхивает и взлетает с поворотом, крылья взмахивают
        m_white = pmat("eyew", **{"Base Color": (0.96, 0.95, 0.93, 1), "Roughness": 0.3, "Coat Weight": 0.6, "Coat Roughness": 0.08})
        m_ck = pmat("cheek", **{"Base Color": (0.95, 0.30, 0.42, 1), "Roughness": 0.5})
        m_lip = pmat("lip", **{"Base Color": (0.55, 0.06, 0.08, 1), "Roughness": 0.3, "Coat Weight": 0.6})
        m_wing = pmat("wing", **{"Base Color": (0.95, 0.95, 0.97, 1), "Roughness": 0.45, "Specular IOR Level": 0.3, "Sheen Weight": 0.6, "Sheen Roughness": 0.4, "Coat Weight": 0.3, "Coat Roughness": 0.1})
        m_halo = pmat("halo", **{"Base Color": (1.0, 0.74, 0.30, 1), "Metallic": 1.0, "Roughness": 0.12, "Emission Color": (1.0, 0.66, 0.18, 1), "Emission Strength": 0.4})
        zF = ROWZ[int(A.get("eyerow", "5"))] + float(A.get("eyez", "-0.004"))
        EX = float(A.get("eyex", "0.05"))
        face_feats(A.get("fstyle", "cartoon"), EX, zF, m_white, m_ck, m_lip, nose=False, mouthz=float(A.get("mouthz", "0.062")))
        lf = SEQ_FIMP[-1]
        zW = ROWZ[int(A.get("wingrow", "3"))] + float(A.get("wingz", "0.03"))
        WS = float(A.get("wings", "1.0"))
        YW = float(A.get("wingy", "0.075"))      # крылья позади шаров: падающие шары их не задевают
        for sx in (-1, 1):
            pv = bpy.data.objects.new("wing_piv", None)
            sc.collection.objects.link(pv)
            pv.location = (sx * 0.10, YW, zW)
            parts = []
            for a_, L in ((62, 0.27), (46, 0.32), (30, 0.33), (14, 0.30), (-2, 0.25), (-18, 0.19), (-32, 0.14)):
                L *= WS
                d_ = Vector((sx * math.cos(math.radians(a_)), 0, math.sin(math.radians(a_))))
                f_o = ball(tuple(Vector((sx * 0.10, YW, zW)) + d_ * (L * 0.5)), 1.0, m_wing, 24)
                f_o.rotation_mode = "QUATERNION"
                f_o.rotation_quaternion = d_.to_track_quat("X", "Y")
                f_o.scale = (L * 0.5, 0.012, 0.034 * WS)
                parts.append(f_o)
            for a_, r_, sz in ((40, 0.09, (0.10, 0.016, 0.06)), (10, 0.08, (0.09, 0.016, 0.05))):   # кроющие перья у основания
                d_ = Vector((sx * math.cos(math.radians(a_)), 0, math.sin(math.radians(a_))))
                f_o = ball(tuple(Vector((sx * 0.10, YW - 0.012, zW)) + d_ * r_ * WS), 1.0, m_wing, 24)
                f_o.rotation_mode = "QUATERNION"
                f_o.rotation_quaternion = d_.to_track_quat("X", "Y")
                f_o.scale = tuple(v * WS for v in sz)
                parts.append(f_o)
            for o_ in parts:
                o_.parent = pv
                o_.matrix_parent_inverse = pv.matrix_world.inverted()
            for f_, a_ in ((1, 0), (lf, 0), (lf + 4, -24 * sx), (lf + 8, 10 * sx), (lf + 12, -18 * sx), (lf + 16, 6 * sx), (lf + 20, 0)):
                pv.rotation_euler = (0, math.radians(a_), 0)
                pv.keyframe_insert("rotation_euler", frame=f_)
        zt = ROWZ[-1] + ORN_R + float(A.get("haloz", "0.055"))   # нимб над головой
        hp = bpy.data.objects.new("halo_piv", None)
        sc.collection.objects.link(hp)
        hp.location = (0, 0, zt)
        bpy.ops.mesh.primitive_torus_add(major_radius=float(A.get("halor", "0.10")), minor_radius=0.013, major_segments=72, minor_segments=16, location=(0, 0, zt))
        ho = bpy.context.active_object
        bpy.ops.object.shade_smooth()
        ho.data.materials.append(m_halo)
        ho.parent = hp
        ho.matrix_parent_inverse = hp.matrix_world.inverted()
        TL = float(A.get("halotilt", "22"))
        for f_, dz, rz in ((1, 0, 0), (lf, 0, 0), (lf + 5, 0.045, 140), (lf + 10, 0.06, 300), (lf + 15, 0.01, 360), (lf + 19, 0, 360)):
            hp.location = (0, 0, zt + dz)
            hp.rotation_euler = (math.radians(TL), 0, math.radians(rz))
            hp.keyframe_insert("location", frame=f_)
            hp.keyframe_insert("rotation_euler", frame=f_)
        es = m_halo.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        for f_, v_ in ((1, 0.4), (lf, 0.4), (lf + 2, float(A.get("haloglow", "3.2"))), (lf + 10, 1.6), (lf + 20, 0.8)):
            es.default_value = v_
            es.keyframe_insert("default_value", frame=f_)
    if SANTA and FACE == "nutcracker":           # Щелкунчик: глазки-угольки, брови, румяные щёки, белые усы, челюсть-борода на шарнире, золотые пуговицы, кокарда на шапке; на «hey!» челюсть щёлкает дважды
        m_fur = pmat("fur", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 0.5, "Sheen Roughness": 0.5})
        m_ck = pmat("cheek", **{"Base Color": (0.80, 0.10, 0.12, 1), "Roughness": 0.4, "Coat Weight": 0.5})
        m_gd = pmat("goldacc", **{"Base Color": (1.0, 0.70, 0.28, 1), "Metallic": 1.0, "Roughness": 0.14, "Coat Weight": 0.6, "Coat Roughness": 0.05})
        m_bw = pmat("brow", **{"Base Color": (0.02, 0.02, 0.025, 1), "Roughness": 0.4})
        m_sk = pmat("nose_acc", **{"Base Color": (0.85, 0.42, 0.33, 1), "Roughness": 0.25, "Coat Weight": 0.8})
        m_wb = pmat("whitebelt", **{"Base Color": (0.95, 0.95, 0.94, 1), "Roughness": 0.35, "Coat Weight": 0.4})
        FR = int(A.get("facerow", "5"))
        zF = ROWZ[FR]
        EX = float(A.get("eyex", "0.0525"))
        for sx in (-1, 1):
            ball((sx * EX, YF - 0.012, zF + 0.014), 0.014, m_coal, 24)
            ball((sx * EX - 0.004, YF - 0.024, zF + 0.019), 0.0032, m_wb, 12)
            stick((sx * (EX - 0.022), YF - 0.008, zF + 0.042), (sx * (EX + 0.022), YF - 0.008, zF + 0.044), 0.0055, m_bw)
            ck = ball((sx * (EX + 0.02), YF - 0.004, zF - 0.016), 1.0, m_ck, 20)
            ck.scale = (0.014, 0.004, 0.012)
        ball((0, YF - 0.016, zF - 0.004), 0.013, m_sk, 20)
        for sx in (-1, 1):                       # усы — два белых завитка
            mu = ball((sx * 0.034, YF - 0.014, zF - 0.026), 1.0, m_fur, 24)
            mu.scale = (0.036, 0.014, 0.014)
            mu.rotation_euler = (0, math.radians(-14 * sx), 0)
            ball((sx * 0.07, YF - 0.012, zF - 0.017), 0.011, m_fur, 16)
        jaw = bpy.data.objects.new("jaw_piv", None)   # челюсть-борода на шарнире у усов
        sc.collection.objects.link(jaw)
        jaw.location = (0, YF - 0.006, zF - 0.036)
        jb = ball((0, YF - 0.012, zF - 0.036 - 0.04), 1.0, m_fur, 32)
        jb.scale = (0.058, 0.022, 0.048)
        jb.parent = jaw
        jb.matrix_parent_inverse = jaw.matrix_world.inverted()
        lf = SEQ_FIMP[-1]
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, YF - 0.004, zF - 0.052))   # тёмный рот — виден, когда челюсть опускается
        mo = bpy.context.active_object
        mo.scale = (0.075, 0.006, 0.04)
        mo.data.materials.append(m_bw)
        JD = float(A.get("jawdrop", "0.034"))
        j0 = jaw.location.z
        for f_, dz in ((1, 0), (lf, 0), (lf + 3, -JD), (lf + 6, 0), (lf + 9, -JD), (lf + 12, 0), (lf + 16, 0)):
            jaw.location = (0, YF - 0.006, j0 + dz)
            jaw.keyframe_insert("location", frame=f_)
        for zr in (ROWZ[2], ROWZ[3]):            # золотые пуговицы
            ball((0, YF - 0.008, zr), 0.012, m_gd, 20)
        if A.get("ncfull") == "1":           # белые ремни крест-накрест и золотые эполеты, как на пробе nc1
            z0x, z1x = ROWZ[2] - 0.02, ROWZ[4] + 0.03    # белые ремни крест-накрест
            for sx in (-1, 1):
                stick((sx * 0.13, YF - 0.004, z0x), (-sx * 0.12, YF - 0.004, z1x), 0.009, m_wb)
            for sx in (-1, 1):                       # золотые эполеты
                ep = ball((sx * 0.155, YF - 0.006, ROWZ[4] + 0.045), 1.0, m_gd, 24)
                ep.scale = (0.05, 0.016, 0.018)
                for q in range(4):
                    stick((sx * (0.12 + 0.023 * q), YF - 0.008, ROWZ[4] + 0.035), (sx * (0.12 + 0.023 * q), YF - 0.008, ROWZ[4] + 0.008), 0.004, m_gd)
        zH = ROWZ[int(A.get("hatrow", "7"))]   # кокарда на шапке и плюмаж сверху
        ball((0, YF - 0.006, zH), 0.022, m_gd, 24)
        ball((0, YF - 0.026, zH), 0.012, m_ck, 16)
        if A.get("ncfull") == "1":           # плюмаж над шапкой
            zt = ROWZ[-1] + ORN_R
            pl = bpy.data.objects.new("plume_piv", None)
            sc.collection.objects.link(pl)
            pl.location = (0, 0, zt)
            pp = ball((0, 0, zt + 0.05), 1.0, m_fur, 24)
            pp.scale = (0.03, 0.03, 0.055)
            pp.parent = pl
            pp.matrix_parent_inverse = pl.matrix_world.inverted()
            for f_, a_ in ((1, 0), (lf, 0), (lf + 4, 18), (lf + 8, -12), (lf + 12, 6), (lf + 16, 0)):
                pl.rotation_euler = (0, math.radians(a_), 0)
                pl.keyframe_insert("rotation_euler", frame=f_)
    if SANTA and FACE == "santafull":            # Санта в полный рост: глазки, нос, румянец, усы, опушка колпака, помпон, ремень с пряжкой; на «hey!» «хо-хо-хо» — живот с ремнём подпрыгивает трижды, усы и помпон подскакивают
        m_nose = pmat("nose", **{"Base Color": (0.75, 0.02, 0.03, 1), "Metallic": 0.2, "Roughness": 0.15, "Coat Weight": 1.0, "Coat Roughness": 0.02})
        m_fur = pmat("fur", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 0.5, "Sheen Roughness": 0.5})
        m_ck = pmat("cheek", **{"Base Color": (0.90, 0.35, 0.38, 1), "Roughness": 0.5})
        m_wb = pmat("hl", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.2})
        m_blt = pmat("belt", **{"Base Color": (0.012, 0.010, 0.010, 1), "Roughness": 0.35, "Coat Weight": 0.6, "Coat Roughness": 0.1})
        m_gd = pmat("goldacc", **{"Base Color": (1.0, 0.70, 0.28, 1), "Metallic": 1.0, "Roughness": 0.14, "Coat Weight": 0.6, "Coat Roughness": 0.05})
        FR = int(A.get("facerow", "6"))
        zF = ROWZ[FR]
        lf = SEQ_FIMP[-1]
        EX = float(A.get("eyex", "0.055"))
        for sx in (-1, 1):
            ball((sx * EX, YF - 0.012, zF + 0.018), 0.014, m_coal, 24)
            ball((sx * EX - 0.004, YF - 0.024, zF + 0.023), 0.0032, m_wb, 12)
            ck = ball((sx * (EX + 0.03), YF - 0.004, zF - 0.008), 1.0, m_ck, 20)
            ck.scale = (0.015, 0.004, 0.010)
        ball((0, YF - 0.02, zF - 0.004), 0.02, m_nose, 24)
        mup = bpy.data.objects.new("mus_piv", None)
        sc.collection.objects.link(mup)
        mup.location = (0, YF - 0.02, zF - 0.032)
        for sx in (-1, 1):                       # усы
            mu = ball((sx * 0.046, YF - 0.022, zF - 0.034), 1.0, m_fur, 24)
            mu.scale = (0.056, 0.022, 0.022)
            mu.rotation_euler = (0, math.radians(sx * 16), 0)
            mu.parent = mup
            mu.matrix_parent_inverse = mup.matrix_world.inverted()
        zb = (ROWZ[FR] + ROWZ[FR + 1]) / 2 + float(A.get("brimz", "0.03"))      # белая опушка колпака — над глазами
        BW = float(A.get("brimw", "0.12"))
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.02, depth=2 * BW, location=(0, YF - 0.008, zb))
        br = bpy.context.active_object
        br.rotation_euler = (0, math.radians(90), 0)
        bpy.ops.object.shade_smooth()
        br.data.materials.append(m_fur)
        for sx in (-1, 1):
            ball((sx * BW, YF - 0.008, zb), 0.02, m_fur, 24)
        zt = ROWZ[-1] + ORN_R                    # помпон над колпаком
        pp_ = bpy.data.objects.new("pom_piv", None)
        sc.collection.objects.link(pp_)
        pp_.location = (0, 0, zt)
        pm = ball((0.02, 0, zt + 0.03), 0.034, m_fur, 32)
        pm.parent = pp_
        pm.matrix_parent_inverse = pp_.matrix_world.inverted()
        zr = ROWZ[int(A.get("beltrow", "3"))]   # ремень с золотой пряжкой — «живот»
        bp = bpy.data.objects.new("belt_piv", None)
        sc.collection.objects.link(bp)
        bp.location = (0, YF, zr)
        parts = []
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.022, depth=float(A.get("beltw", "0.42")), location=(0, YF - 0.004, zr))
        bl = bpy.context.active_object
        bl.rotation_euler = (0, math.radians(90), 0)
        bpy.ops.object.shade_smooth()
        bl.data.materials.append(m_blt)
        parts.append(bl)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, YF - 0.028, zr))
        bk = bpy.context.active_object
        bk.scale = (0.056, 0.008, 0.046)
        bk.data.materials.append(m_gd)
        parts.append(bk)
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, YF - 0.033, zr))
        bh = bpy.context.active_object
        bh.scale = (0.03, 0.006, 0.022)
        bh.data.materials.append(m_blt)
        parts.append(bh)
        for o_ in parts:
            o_.parent = bp
            o_.matrix_parent_inverse = bp.matrix_world.inverted()
        H = float(A.get("hoho", "0.022"))       # «хо-хо-хо»: три подскока
        for f_, dz in ((1, 0), (lf, 0), (lf + 3, H), (lf + 6, 0), (lf + 9, H), (lf + 12, 0), (lf + 15, H * 0.8), (lf + 18, 0)):
            bp.location = (0, YF, zr + dz)
            bp.keyframe_insert("location", frame=f_)
            mup.location = (0, YF - 0.02, zF - 0.032 + dz * 0.45)
            mup.keyframe_insert("location", frame=f_)
        for f_, a_ in ((1, 0), (lf, 0), (lf + 4, 22), (lf + 9, -14), (lf + 14, 8), (lf + 19, 0)):
            pp_.rotation_euler = (0, math.radians(a_), 0)
            pp_.keyframe_insert("rotation_euler", frame=f_)
    if SANTA and FACE == "rudolph":              # олень в полный рост сбоку: глаз, красный нос (вспыхивает), золотые рога, хвостик, красный ошейник с бубенцами; на «hey!» нос вспыхивает, бубенцы звенят
        m_gold = pmat("antler", **{"Base Color": (0.95, 0.62, 0.22, 1), "Metallic": 0.9, "Roughness": 0.28})
        m_rn = pmat("rnose", **{"Base Color": (0.80, 0.02, 0.03, 1), "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.02,
                                "Emission Color": (1.0, 0.05, 0.03, 1), "Emission Strength": 0.0})
        m_wb = pmat("hl", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.2})
        m_fur = pmat("fur", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 0.5, "Sheen Roughness": 0.5})
        m_col = pmat("collar", **{"Base Color": (0.48, 0.004, 0.016, 1), "Roughness": 0.45, "Coat Weight": 0.5, "Coat Roughness": 0.1})
        m_bell = pmat("bell", **{"Base Color": (1.0, 0.70, 0.28, 1), "Metallic": 1.0, "Roughness": 0.12, "Coat Weight": 0.6, "Coat Roughness": 0.05})
        lf = SEQ_FIMP[-1]
        HX = float(A.get("headx", "0.2625"))    # центр головы (ряд 5, правее тела)
        zH = ROWZ[int(A.get("headrow", "5"))]
        ball((HX, YF - 0.014, zH + 0.02), 0.015, m_coal, 24)                 # глаз
        ball((HX - 0.005, YF - 0.027, zH + 0.025), 0.0035, m_wb, 12)
        NX = float(A.get("nosex", "0.42"))
        ball((NX, YF - 0.02, zH - 0.008), 0.032, m_rn)                       # красный нос на кончике морды
        em = m_rn.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        for f_, v_ in ((1, 0.4), (lf, 0.4), (lf + 3, float(A.get("nglow", "6"))), (lf + 9, 2.2), (lf + 16, 1.8)):
            em.default_value = v_
            em.keyframe_insert("default_value", frame=f_)
        zt = ROWZ[-1] + ORN_R                    # рога назад-вверх, два — один за другим
        AS = float(A.get("ants", "0.75"))
        for dy, dx in ((0.03, 0.0), (0.06, -0.03)):
            P_ = lambda x, z: Vector((HX + dx + x * AS, dy, zt - 0.01 + z * AS))
            stick(P_(0.0, 0.0), P_(-0.06, 0.15), 0.012, m_gold)
            stick(P_(-0.06, 0.15), P_(-0.04, 0.29), 0.009, m_gold)
            stick(P_(-0.04, 0.08), P_(0.04, 0.17), 0.007, m_gold)
            stick(P_(-0.05, 0.21), P_(0.03, 0.27), 0.006, m_gold)
            stick(P_(-0.04, 0.29), P_(-0.12, 0.33), 0.006, m_gold)
            ball(tuple(P_(0.0, 0.0)), 0.012, m_gold, 20)
        TX = float(A.get("tailx", "-0.36"))      # белый хвостик слева
        tl = ball((TX, YF - 0.004, ROWZ[3] + 0.03), 1.0, m_fur, 24)
        tl.scale = (0.03, 0.022, 0.026)
        zc = ROWZ[int(A.get("neckrow", "4"))]   # ошейник с бубенцами на шее
        CX = float(A.get("collarx", "0.21"))
        cp = stick((CX - 0.07, YF - 0.006, zc - 0.04), (CX + 0.07, YF - 0.006, zc + 0.03), 0.014, m_col)
        bells = []
        for q, (bx, bz) in enumerate(((CX - 0.04, zc - 0.035), (CX, zc - 0.012), (CX + 0.04, zc + 0.01))):
            pv = bpy.data.objects.new(f"bell_piv{q}", None)
            sc.collection.objects.link(pv)
            pv.location = (bx, YF - 0.02, bz)
            b_ = ball((bx, YF - 0.02, bz - 0.022), 0.017, m_bell, 24)
            b_.parent = pv
            b_.matrix_parent_inverse = pv.matrix_world.inverted()
            bells.append(pv)
        for q, pv in enumerate(bells):
            for f_, a_ in ((1, 0), (lf, 0), (lf + 2 + q, 26), (lf + 6 + q, -20), (lf + 10 + q, 12), (lf + 14 + q, -6), (lf + 18 + q, 0)):
                pv.rotation_euler = (0, math.radians(a_), 0)
                pv.keyframe_insert("rotation_euler", frame=f_)
    if SANTA and FACE == "bell":                 # золотой колокол (H76, «Щедрик»): язычок под краем, красный бант и кольцо сверху; на последней ноте язычок раскачивается, кольцо вспыхивает, от колокола расходятся две золотые волны «дон-н»
        lf = SEQ_FIMP[-1]
        BX = float(A.get("px", "0"))
        BY = YF - 0.035
        m_br = pmat("bclapper", **{"Base Color": (0.55, 0.36, 0.12, 1), "Metallic": 1.0, "Roughness": 0.22,
                                   "Emission Color": (1.0, 0.72, 0.30, 1), "Emission Strength": 0.0})
        m_bg = pmat("bgold", **{"Base Color": (0.95, 0.66, 0.24, 1), "Metallic": 1.0, "Roughness": 0.18,
                                "Emission Color": (1.0, 0.78, 0.35, 1), "Emission Strength": 0.0})
        m_bow = pmat("bbow", **{"Base Color": (0.62, 0.02, 0.05, 1), "Roughness": 0.35, "Sheen Weight": 0.6})
        m_wave = pmat("bwave", **{"Base Color": (1.0, 0.75, 0.3, 1), "Emission Color": (1.0, 0.70, 0.25, 1), "Emission Strength": 0.0, "Alpha": 0.0})
        try:
            m_wave.blend_method = "BLEND"
        except Exception:
            pass
        # язычок: шарнир внутри колокола, стержень и шарик ниже края
        zl = ROWZ[0]
        zp = zl - ORN_R * 0.55                  # шарнир у нижнего края, язычок короткий — висит прямо под краем
        piv = bpy.data.objects.new("clap_piv", None)
        sc.collection.objects.link(piv)
        piv.location = (BX, BY, zp)
        rod_len = 0.036
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.004, depth=rod_len, location=(BX, BY, zp - rod_len / 2))
        rod = bpy.context.active_object
        rod.data.materials.append(m_br)
        cl = ball((BX, BY, zp - rod_len - 0.016), 0.02, m_br, 32)
        for o_ in (rod, cl):
            o_.parent = piv
            o_.matrix_parent_inverse = piv.matrix_world.inverted()
        for f_, a_ in ((1, 0), (lf, 0), (lf + 3, 26), (lf + 7, -23), (lf + 11, 16), (lf + 15, -9), (lf + 20, 4), (lf + 26, 0)):
            piv.rotation_euler = (0, math.radians(a_), 0)
            piv.keyframe_insert("rotation_euler", frame=f_)
        # бант и кольцо над верхним рядом
        zt = ROWZ[-1] + ORN_R + 0.028
        for sx in (-1, 1):
            lp = ball((BX + sx * 0.030, BY, zt + 0.004), 0.022, m_bow, 24)
            lp.scale = (1.25, 0.55, 0.85)
            bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.012, radius2=0.002, depth=0.06,
                                            location=(BX + sx * 0.018, BY, zt - 0.03), rotation=(0, math.radians(-sx * 25), 0))
            tl = bpy.context.active_object
            tl.scale = (1.0, 0.45, 1.0)
            tl.data.materials.append(m_bow)
        ball((BX, BY, zt + 0.004), 0.012, m_bow, 20)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.022, minor_radius=0.0045, location=(BX, BY, zt + 0.046), rotation=(math.pi / 2, 0, 0))
        ring = bpy.context.active_object
        bpy.ops.object.shade_smooth()
        ring.data.materials.append(m_bg)
        BG_ = float(A.get("bglow", "6"))
        for m_, pk in ((m_br, BG_ * 0.7), (m_bg, BG_)):
            em = m_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            for f_, v_ in ((1, 0.0), (lf, 0.0), (lf + 2, pk), (lf + 8, pk * 0.35), (lf + 14, pk * 0.6), (lf + 24, 0.4)):
                em.default_value = v_
                em.keyframe_insert("default_value", frame=f_)
        # две волны звука: тонкие кольца расходятся от центра колокола и гаснут
        zc = (ROWZ[0] + ROWZ[-1]) / 2
        pr_ = m_wave.node_tree.nodes["Principled BSDF"].inputs
        for f_, e_, a_ in ((1, 0, 0), (lf, 0, 0), (lf + 1, 2.6, 0.55), (lf + 12, 1.2, 0.28), (lf + 22, 0, 0)):
            pr_["Emission Strength"].default_value = e_
            pr_["Emission Strength"].keyframe_insert("default_value", frame=f_)
            pr_["Alpha"].default_value = a_
            pr_["Alpha"].keyframe_insert("default_value", frame=f_)
        for k_, d_ in ((0, 0), (1, 6)):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.10, minor_radius=0.0016, location=(BX, BY - 0.01, zc), rotation=(math.pi / 2, 0, 0))
            wv = bpy.context.active_object
            bpy.ops.object.shade_smooth()
            wv.data.materials.append(m_wave)
            for f_, sc_ in ((1, 0.01), (lf + d_, 0.01), (lf + d_ + 1, 1.0), (lf + d_ + 22, 2.4)):
                wv.scale = (sc_, sc_, sc_)
                wv.keyframe_insert("scale", frame=f_)
    if SANTA and FACE == "heart":                # стеклянное сердце (H74): маленькое светящееся сердечко перед шарами — после разбиения висит одно; на последней ноте бьётся дважды и вспыхивает
        lf = SEQ_FIMP[-1]
        m_hc = pmat("hcore", **{"Base Color": (0.85, 0.03, 0.10, 1), "Roughness": 0.15, "Coat Weight": 1.0, "Coat Roughness": 0.03,
                                "Emission Color": (1.0, 0.10, 0.22, 1), "Emission Strength": 0.0})
        HS = float(A.get("hsize", "0.034"))
        HXc = float(A.get("px", "0"))
        HZc = ROWZ[int(A.get("hrow", "3"))] + float(A.get("hdz", "0.02"))
        pv = bpy.data.objects.new("heart_piv", None)
        sc.collection.objects.link(pv)
        pv.location = (HXc, YF - 0.035, HZc)
        parts = []
        for sx in (-1, 1):                      # две доли — шары, низ — конус остриём вниз
            parts.append(ball((HXc + sx * 0.50 * HS, YF - 0.035, HZc + 0.28 * HS), 0.56 * HS, m_hc, 32))
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=1.02 * HS, radius2=0.0, depth=1.25 * HS,
                                        location=(HXc, YF - 0.035, HZc - 0.36 * HS), rotation=(math.pi, 0, 0))
        cn = bpy.context.active_object
        cn.scale = (1.0, 0.55, 1.0)
        bpy.ops.object.shade_smooth()
        cn.data.materials.append(m_hc)
        parts.append(cn)
        for o_ in parts:
            o_.parent = pv
            o_.matrix_parent_inverse = pv.matrix_world.inverted()
        em = m_hc.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        HG = float(A.get("hglow", "7"))
        for f_, v_ in ((1, 0.8), (lf, 0.8), (lf + 2, HG), (lf + 5, 1.6), (lf + 8, HG * 0.85), (lf + 12, 1.4), (lf + 20, 1.2)):
            em.default_value = v_
            em.keyframe_insert("default_value", frame=f_)
        for f_, k_ in ((1, 1.0), (lf, 1.0), (lf + 2, 1.45), (lf + 5, 1.05), (lf + 8, 1.38), (lf + 12, 1.0), (lf + 20, 1.0)):
            pv.scale = (k_, k_, k_)
            pv.keyframe_insert("scale", frame=f_)
    if SANTA and FACE == "xtree":                # ёлка-треугольник: гирлянда огоньков перед шарами, золотая звезда, ствол и подарки; на «hey!» гирлянда загорается, звезда вспыхивает и поворачивается
        lf = SEQ_FIMP[-1]
        m_trunk = pmat("trunk", **{"Base Color": (0.22, 0.10, 0.04, 1), "Roughness": 0.6})
        m_star = pmat("star", **{"Base Color": (1.0, 0.72, 0.25, 1), "Metallic": 1.0, "Roughness": 0.15, "Emission Color": (1.0, 0.78, 0.35, 1), "Emission Strength": 0.3})
        m_wire = pmat("wire", **{"Base Color": (0.05, 0.22, 0.06, 1), "Roughness": 0.4})
        cols = [(1.0, 0.12, 0.10), (1.0, 0.78, 0.20), (0.15, 0.45, 1.0), (0.20, 0.95, 0.30), (1.0, 0.35, 0.75)]
        m_bulbs = [pmat(f"bulb{i}", **{"Base Color": (c_[0], c_[1], c_[2], 1), "Roughness": 0.15, "Coat Weight": 1.0, "Transmission Weight": 0.3,
                                      "Emission Color": (c_[0], c_[1], c_[2], 1), "Emission Strength": 0.15}) for i, c_ in enumerate(cols)]
        rw = {}                                  # полуширина рядов
        for x, z, ch, j, k in SANTA_P:
            rw[round(z, 4)] = max(rw.get(round(z, 4), 0.0), abs(x - float(A.get("px", "0"))))
        zs_ = sorted(rw)
        XP = int(A.get("xtpot", "0"))            # нижние ряды — не ёлка (шар-ствол и кадка): гирлянда только по ёлке, ствол-цилиндр не нужен
        zall_, zs_ = zs_, zs_[XP:]
        nb = 0
        for i in range(len(zs_) - 2):            # провисающие нитки огоньков между рядами
            za, zb_ = zs_[i], zs_[i + 1]
            zl = (za + zb_) / 2 - 0.004
            hw = (rw[za] + rw[zb_]) / 2 + ORN_R * 0.55
            nbul = max(4, int(2 * hw / float(A.get("bulbstep", "0.05"))))
            pts = []
            for q in range(nbul + 1):
                x = -hw + 2 * hw * q / nbul
                sag = float(A.get("sag", "0.022")) * (1 - (x / hw) ** 2)
                pts.append((x, YF - 0.004, zl - sag + 0.012 * (x / hw)))
            for a_, b_ in zip(pts[:-1], pts[1:]):
                stick(a_, b_, 0.0018, m_wire)
            for q, p_ in enumerate(pts[1:-1]):
                ball((p_[0], YF - 0.012, p_[2] - 0.006), float(A.get("bulbr", "0.0085")), m_bulbs[(q + i) % len(m_bulbs)], 16)
                nb += 1
        for m_ in m_bulbs:                       # на «hey!» гирлянда загорается и чуть мигает
            es = m_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            G = float(A.get("glow", "7.0"))
            for f_, v_ in ((1, 0.15), (lf, 0.15), (lf + 2, G), (lf + 6, G * 0.55), (lf + 10, G), (lf + 16, G * 0.7)):
                es.default_value = v_
                es.keyframe_insert("default_value", frame=f_)
        zt = ROWZ[-1] + ORN_R + float(A.get("starz", "0.06"))   # пятиконечная звезда на макушке
        bm = bmesh.new()
        RO, RI, T = 0.07, 0.03, 0.018
        vf, vb = [], []
        for q in range(10):
            a_ = math.pi / 2 + q * math.pi / 5
            r_ = RO if q % 2 == 0 else RI
            vf.append(bm.verts.new((r_ * math.cos(a_), -T / 2, r_ * math.sin(a_))))
            vb.append(bm.verts.new((r_ * math.cos(a_), T / 2, r_ * math.sin(a_))))
        cf, cb = bm.verts.new((0, -T, 0)), bm.verts.new((0, T, 0))
        for q in range(10):
            q2 = (q + 1) % 10
            bm.faces.new((cf, vf[q], vf[q2]))
            bm.faces.new((cb, vb[q2], vb[q]))
            bm.faces.new((vf[q], vb[q], vb[q2], vf[q2]))
        me_ = bpy.data.meshes.new("star")
        bm.to_mesh(me_)
        bm.free()
        st = bpy.data.objects.new("star", me_)
        sc.collection.objects.link(st)
        me_.materials.append(m_star)
        st.location = (float(A.get("px", "0")), YF - 0.01, zt)
        for f_, rz in ((1, 0), (lf, 0), (lf + 8, 200), (lf + 16, 360)):
            st.rotation_euler = (0, 0, math.radians(rz))
            st.keyframe_insert("rotation_euler", frame=f_)
        es = m_star.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        for f_, v_ in ((1, 0.3), (lf, 0.3), (lf + 2, float(A.get("starglow", "5.0"))), (lf + 12, 2.0), (lf + 20, 1.2)):
            es.default_value = v_
            es.keyframe_insert("default_value", frame=f_)
        zb0 = ROWZ[0] - ORN_R                    # ствол и два подарка
        if not XP:
            bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.034, depth=0.09, location=(float(A.get("px", "0")), YF + 0.04, zb0 - 0.045))
            bpy.ops.object.shade_smooth()
            bpy.context.active_object.data.materials.append(m_trunk)
        for sx, cbox, crib in ((-1, (0.62, 0.02, 0.04), (1.0, 0.72, 0.25)), (1, (1.0, 0.70, 0.25), (0.62, 0.02, 0.04))):
            mb = pmat(f"gift{sx}", **{"Base Color": (*cbox, 1), "Roughness": 0.3, "Coat Weight": 0.6, "Metallic": 0.3 if sx > 0 else 0.0})
            mr = pmat(f"ribbon{sx}", **{"Base Color": (*crib, 1), "Roughness": 0.25, "Metallic": 0.6 if sx < 0 else 0.0})
            gx = float(A.get("px", "0")) + sx * 0.12
            gz = zb0 - 0.05
            if XP:                               # подарки по бокам кадки, дном вровень с её низом
                gx = float(A.get("px", "0")) + sx * (rw[zall_[0]] + ORN_R + 0.055)
                gz = zb0 + 0.035
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(gx, YF - 0.02, gz))
            gb = bpy.context.active_object
            gb.scale = (0.08, 0.06, 0.07)
            md = gb.modifiers.new("bev", "BEVEL")
            md.width, md.segments = 0.004, 2
            gb.data.materials.append(mb)
            for sc_ in ((0.083, 0.062, 0.014), (0.014, 0.062, 0.073)):
                bpy.ops.mesh.primitive_cube_add(size=1.0, location=(gx, YF - 0.02, gz))
                rb = bpy.context.active_object
                rb.scale = sc_
                rb.data.materials.append(mr)
            ball((gx, YF - 0.02, gz + 0.042), 0.012, mr, 16)
    if SANTA and FACE == "panda":                # панда в колпаке Санты (H81, «угадай, кто соберётся»): чёрные уши, «очки» вокруг глаз, нос, колпак;
        # при reveal=1 всё лицо появляется только на «hey!» (ролик идёт задом наперёд: в прямом времени видно до кадра первого удара, потом исчезает)
        m_blk = pmat("pblack", **{"Base Color": (0.02, 0.02, 0.025, 1), "Roughness": 0.18, "Coat Weight": 1.0, "Coat Roughness": 0.03})
        m_hl = pmat("hl", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.2, "Emission Color": (1, 1, 1, 1), "Emission Strength": 1.5})
        m_eye = pmat("peye", **{"Base Color": (0.85, 0.85, 0.88, 1), "Roughness": 0.25, "Coat Weight": 0.8, "Coat Roughness": 0.05})
        m_sc = pmat("hatred", **{"Base Color": (0.48, 0.004, 0.016, 1), "Roughness": 0.6, "Specular IOR Level": 0.3, "Sheen Weight": 0.12, "Sheen Roughness": 0.5})
        m_fur = pmat("fur", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 1.0, "Sheen Roughness": 0.5})
        ZT = ROWZ[-1]
        root = bpy.data.objects.new("face_root", None)
        sc.collection.objects.link(root)
        root.location = (0, YF, ROWZ[3])
        made = []
        ze = ROWZ[3] + float(A.get("eyez", "0.035"))
        EX = float(A.get("eyex", "0.105"))
        for sx in (-1, 1):                       # «очки» панды: чёрные овалы, наклонённые к носу, в них глаз с бликом
            pt = ball((sx * EX, YF - 0.006, ze), 1.0, m_blk, 32)
            pt.scale = (0.052, 0.016, 0.068)
            pt.rotation_euler = (0, math.radians(sx * -28), 0)
            e_ = ball((sx * (EX - 0.006), YF - 0.024, ze + 0.008), 0.017, m_eye, 24)
            e2 = ball((sx * (EX - 0.006), YF - 0.036, ze + 0.008), 0.011, m_coal, 20)
            h_ = ball((sx * (EX - 0.006) - 0.005, YF - 0.046, ze + 0.014), 0.004, m_hl, 12)
            made += [pt, e_, e2, h_]
        zn = ROWZ[2] + float(A.get("nosez", "0.02"))
        nose = ball((0, YF - 0.02, zn), 1.0, m_blk, 32)
        nose.scale = (0.036, 0.02, 0.024)
        made += [nose, ball((-0.01, YF - 0.04, zn + 0.008), 0.005, m_hl, 12)]
        for sx in (-1, 1):                       # круглые чёрные уши за макушкой
            made.append(ball((sx * float(A.get("earx", "0.19")), 0.015, ZT + float(A.get("earz", "0.03"))), float(A.get("earr", "0.07")), m_blk, 32))
        HS = float(A.get("hats", "0.8"))          # колпак Санты
        ztop = ZT + ORN_R - 0.006
        hp = []
        bpy.ops.mesh.primitive_torus_add(major_radius=0.112 * HS, minor_radius=0.028 * HS, major_segments=64, minor_segments=20, location=(0, 0, ztop + 0.01 * HS))
        hp.append((bpy.context.active_object, m_fur))
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.105 * HS, radius2=0.052 * HS, depth=0.10 * HS, location=(0.008 * HS, 0, ztop + 0.06 * HS))
        c1 = bpy.context.active_object
        c1.rotation_euler = (0, math.radians(10), 0)
        hp.append((c1, m_sc))
        p0 = Vector((0.018 * HS, 0, ztop + 0.105 * HS))
        p1 = p0 + Vector((0.11, 0, 0.055)) * HS
        hp.append((stick(p0, p1, 0.052 * HS, m_sc), None))
        hp.append((ball(tuple(p1 + Vector((0.012, 0, -0.006)) * HS), 0.03 * HS, m_fur, 24), None))
        for o_, m_ in hp:
            if m_ is not None:
                bpy.ops.object.select_all(action="DESELECT")
                o_.select_set(True)
                bpy.context.view_layer.objects.active = o_
                bpy.ops.object.shade_smooth()
                o_.data.materials.append(m_)
            made.append(o_)
        for o_ in made:
            o_.parent = root
            o_.matrix_parent_inverse = root.matrix_world.inverted()
        if A.get("reveal") == "1":               # лицо «выпрыгивает» на последней ноте (в прямом времени — исчезает после первого удара)
            f0 = int(round(SEQ_FIMP[0])) if SEQ_FIMP else 20
            for f_, k_ in ((1, 1.0), (f0 - 3, 1.0), (f0 - 1, 1.18), (f0 + 1, 0.0005)):
                root.scale = (k_, k_, k_)
                root.keyframe_insert("scale", frame=f_)
    if SANTA and FACE == "puppy":                # щенок с рожками оленя на ободке (H79): висячие уши, глазки-угольки, нос, язычок, бубенчик на красной ленточке
        m_ear = pmat("pupear", **{"Base Color": (0.30, 0.14, 0.05, 1), "Metallic": 0.35, "Roughness": 0.2, "Coat Weight": 1.0, "Coat Roughness": 0.03})
        m_pink = pmat("tongue", **{"Base Color": (0.95, 0.38, 0.48, 1), "Roughness": 0.3, "Coat Weight": 0.8, "Coat Roughness": 0.05})
        m_hl = pmat("hl", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.2, "Emission Color": (1, 1, 1, 1), "Emission Strength": 1.5})
        m_nose = pmat("pupnose", **{"Base Color": (0.02, 0.015, 0.015, 1), "Roughness": 0.1, "Coat Weight": 1.0, "Coat Roughness": 0.02})
        m_ant = pmat("feltant", **{"Base Color": (0.55, 0.30, 0.12, 1), "Roughness": 0.85, "Sheen Weight": 0.8, "Sheen Roughness": 0.4})
        m_band = pmat("band", **{"Base Color": (0.55, 0.01, 0.03, 1), "Roughness": 0.35, "Coat Weight": 0.6, "Coat Roughness": 0.05})
        m_sc = pmat("ribbon", **{"Base Color": (0.55, 0.01, 0.03, 1), "Roughness": 0.4})
        m_gb = pmat("jbell", **{"Base Color": (1.0, 0.72, 0.25, 1), "Metallic": 1.0, "Roughness": 0.15})
        ze = ROWZ[int(A.get("eyerow", "3"))] + float(A.get("eyez", "0.045"))
        EX = float(A.get("eyex", "0.10"))
        for sx in (-1, 1):
            e_ = ball((sx * EX, YF - 0.012, ze), float(A.get("coalr", "0.024")), m_coal, 24)
            ball((sx * EX - 0.007, YF - 0.035, ze + 0.01), 0.006, m_hl, 12)
        zn = ROWZ[2] + float(A.get("nosez", "0.03"))
        nose = ball((0, YF - 0.02, zn), 1.0, m_nose, 32)
        nose.scale = (0.04, 0.022, 0.028)
        ball((-0.012, YF - 0.044, zn + 0.01), 0.006, m_hl, 12)
        tg = ball((0.008, YF - 0.02, zn - 0.062), 1.0, m_pink, 24)   # язычок
        tg.scale = (0.022, 0.009, 0.03)
        tg.rotation_euler = (0, math.radians(8), 0)
        EARS = []
        for sx in (-1, 1):                       # висячие уши по бокам головы
            piv = bpy.data.objects.new(f"ear_piv{sx}", None)
            sc.collection.objects.link(piv)
            ex_, ez_ = sx * float(A.get("earx", "0.29")), ROWZ[4] + float(A.get("earz", "0.02"))
            piv.location = (ex_, 0.01, ez_)
            o = ball((ex_ + sx * 0.012, 0.01, ez_ - 0.10), 1.0, m_ear, 32)
            o.scale = (0.062, 0.024, 0.125)
            o.rotation_euler = (0, math.radians(sx * -14), 0)
            o.parent = piv
            o.matrix_parent_inverse = piv.matrix_world.inverted()
            EARS.append(piv)
        zt = ROWZ[-1] + ORN_R * 0.6               # ободок с рожками оленя
        bpy.ops.mesh.primitive_torus_add(major_radius=float(A.get("bandr", "0.17")), minor_radius=0.011, major_segments=64, minor_segments=12, location=(0, 0.02, zt - 0.10), rotation=(math.pi / 2, 0, 0))
        bd = bpy.context.active_object
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(bd.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < 0.07], context="VERTS")   # только верхняя дуга над макушкой (после поворота локальная y → мировая z)
        bm.to_mesh(bd.data)
        bm.free()
        bpy.ops.object.shade_smooth()
        bd.data.materials.append(m_band)
        AS = float(A.get("ants", "0.62"))
        for sx in (-1, 1):
            P_ = lambda x, z: Vector((sx * (0.06 + (x - 0.06) * AS), 0.02, zt + z * AS))
            stick(P_(0.09, 0.0), P_(0.17, 0.15), 0.016, m_ant)
            stick(P_(0.17, 0.15), P_(0.20, 0.28), 0.013, m_ant)
            stick(P_(0.14, 0.09), P_(0.07, 0.18), 0.010, m_ant)
            stick(P_(0.19, 0.22), P_(0.28, 0.27), 0.010, m_ant)
            ball(tuple(P_(0.20, 0.28)), 0.013, m_ant, 20)
            ball(tuple(P_(0.07, 0.18)), 0.010, m_ant, 20)
            ball(tuple(P_(0.28, 0.27)), 0.010, m_ant, 20)
        zb = ROWZ[0] - ORN_R - float(A.get("bellz", "0.03"))   # бубенчик на красной ленточке
        for sx in (-1, 1):
            bw = ball((sx * 0.024, YF - 0.01, zb + 0.022), 1.0, m_sc, 20)
            bw.scale = (0.026, 0.01, 0.014)
            bw.rotation_euler = (0, math.radians(sx * -15), 0)
        ball((0, YF - 0.016, zb + 0.022), 0.009, m_sc, 16)
        ball((0, YF - 0.014, zb - 0.01), 0.026, m_gb, 32)
        TW = [int(v) for v in A.get("twitch", "").split(",") if v]   # уши качнутся в конце сборки (для сборки по нотам)
        if TW:
            f0 = TW[0]
            for q, piv in enumerate(EARS):
                sgn = -1 if q == 0 else 1
                for f_, a_ in ((max(1, f0 - 1), 0), (f0 + 2, 16), (f0 + 4, -8), (f0 + 6, 0)):
                    piv.rotation_euler = (0, math.radians(a_ * sgn), 0)
                    piv.keyframe_insert("rotation_euler", frame=f_)
    if SANTA and FACE == "bear":                 # белый медведь в зелёном шарфе (H78): круглые уши, глазки-угольки, чёрный нос, шарф с хвостом; на «hey!» хвост шарфа машет, уши дёргаются
        m_snow = pmat("bearear", **{"Base Color": (0.90, 0.90, 0.92, 1), "Roughness": 0.25, "Coat Weight": 1.0, "Coat Roughness": 0.03})
        m_in = pmat("bearin", **{"Base Color": (0.55, 0.50, 0.52, 1), "Roughness": 0.4, "Coat Weight": 0.6, "Coat Roughness": 0.05})
        m_hl = pmat("hl", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.2, "Emission Color": (1, 1, 1, 1), "Emission Strength": 1.5})
        m_nose = pmat("bearnose", **{"Base Color": (0.015, 0.015, 0.02, 1), "Roughness": 0.12, "Coat Weight": 1.0, "Coat Roughness": 0.02})
        m_scf = pmat("scarf", **{"Base Color": (0.02, 0.30, 0.10, 1), "Roughness": 0.65, "Sheen Weight": 0.6, "Sheen Roughness": 0.4})
        m_fr = pmat("fringe", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.9, "Sheen Weight": 1.0, "Sheen Roughness": 0.5})
        ze = ROWZ[int(A.get("eyerow", "3"))] + float(A.get("eyez", "0.045"))
        EX = float(A.get("eyex", "0.10"))
        for sx in (-1, 1):
            e_ = ball((sx * EX, YF - 0.012, ze), float(A.get("coalr", "0.023")), m_coal, 24)
            ball((sx * EX - 0.007, YF - 0.034, ze + 0.01), 0.0055, m_hl, 12)
        zn = ROWZ[2] + float(A.get("nosez", "0.035"))
        nose = ball((0, YF - 0.02, zn), 1.0, m_nose, 32)
        nose.scale = (0.042, 0.022, 0.029)
        ball((-0.012, YF - 0.044, zn + 0.01), 0.006, m_hl, 12)
        ZT = ROWZ[-1]
        EARS = []
        for sx in (-1, 1):                       # круглые уши за макушкой
            piv = bpy.data.objects.new(f"ear_piv{sx}", None)
            sc.collection.objects.link(piv)
            ex_, ez_ = sx * float(A.get("earx", "0.17")), ZT + float(A.get("earz", "0.035"))
            piv.location = (ex_, 0.015, ez_ - 0.04)
            o1 = ball((ex_, 0.015, ez_), float(A.get("earr", "0.066")), m_snow, 32)
            o2 = ball((ex_, -0.045, ez_), 1.0, m_in, 24)
            o2.scale = (0.036, 0.012, 0.036)
            for o_ in (o1, o2):
                o_.parent = piv
                o_.matrix_parent_inverse = piv.matrix_world.inverted()
            EARS.append(piv)
        zs = ROWZ[0] - ORN_R + float(A.get("scarfz", "0.0"))   # шарф: кольцо вокруг шеи + свисающий хвост
        bpy.ops.mesh.primitive_torus_add(major_radius=float(A.get("scarfr", "0.13")), minor_radius=0.036, major_segments=64, minor_segments=20, location=(0, 0, zs))
        ring = bpy.context.active_object
        import bmesh                            # только передняя половина кольца — полоса шарфа на шее, без «дырки бублика»
        bm = bmesh.new()
        bm.from_mesh(ring.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.035], context="VERTS")
        bm.to_mesh(ring.data)
        bm.free()
        ring.scale = (1.0, 0.8, 1.35)
        bpy.ops.object.shade_smooth()
        ring.data.materials.append(m_scf)
        knot = ball((tx0 := float(A.get("tailx", "0.075")), YF - 0.035, zs), 1.0, m_scf, 24)   # узел шарфа
        knot.scale = (0.045, 0.03, 0.042)
        tail = bpy.data.objects.new("scarf_tail", None)
        sc.collection.objects.link(tail)
        tx = float(A.get("tailx", "0.075"))
        tail.location = (tx, YF - 0.02, zs - 0.01)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(tx + 0.012, YF - 0.022, zs - 0.085))
        tb = bpy.context.active_object
        tb.scale = (0.062, 0.016, 0.15)
        tb.rotation_euler = (0, math.radians(-8), 0)
        bpy.ops.object.modifier_add(type="BEVEL")
        tb.modifiers[-1].width = 0.006
        tb.modifiers[-1].segments = 3
        tb.data.materials.append(m_scf)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(tx + 0.022, YF - 0.022, zs - 0.168))
        fr = bpy.context.active_object
        fr.scale = (0.064, 0.018, 0.022)
        fr.rotation_euler = (0, math.radians(-8), 0)
        fr.data.materials.append(m_fr)
        for o_ in (tb, fr):
            o_.parent = tail
            o_.matrix_parent_inverse = tail.matrix_world.inverted()
        lf = int(round(SEQ_FIMP[-1])) if SEQ_FIMP else 300
        for f_, a_ in ((1, 0), (lf, 0), (lf + 3, 28), (lf + 7, -18), (lf + 11, 12), (lf + 16, -5), (lf + 22, 0)):
            tail.rotation_euler = (0, math.radians(a_), 0)
            tail.keyframe_insert("rotation_euler", frame=f_)
        for q, piv in enumerate(EARS):
            sgn = -1 if q == 0 else 1
            for f_, a_ in ((1, 0), (lf + 1, 0), (lf + 4, 18), (lf + 7, -8), (lf + 10, 6), (lf + 14, 0)):
                piv.rotation_euler = (0, math.radians(a_ * sgn), 0)
                piv.keyframe_insert("rotation_euler", frame=f_)
        for f_, k_ in ((1, 1.0), (lf, 1.0), (lf + 3, 1.25), (lf + 8, 0.95), (lf + 12, 1.0)):
            nose.scale = (0.042 * k_, 0.022 * k_, 0.029 * k_)
            nose.keyframe_insert("scale", frame=f_)
    if SANTA and FACE == "cat":                  # рыжий кот в колпаке Санты (H77): уши, глазки-угольки, розовый нос, усы, бубенчик на ленточке, колпак; висят, когда шары упали
        m_ear = pmat("catear", **{"Base Color": (0.88, 0.26, 0.025, 1), "Metallic": 0.45, "Roughness": 0.16, "Coat Weight": 1.0, "Coat Roughness": 0.03})
        m_pink = pmat("catpink", **{"Base Color": (0.95, 0.42, 0.52, 1), "Roughness": 0.35, "Coat Weight": 0.8, "Coat Roughness": 0.05})
        m_wh = pmat("whisker", **{"Base Color": (0.96, 0.96, 0.97, 1), "Roughness": 0.3, "Coat Weight": 0.5, "Coat Roughness": 0.1})
        m_hl = pmat("hl", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.2, "Emission Color": (1, 1, 1, 1), "Emission Strength": 1.5})
        m_sc = pmat("hatred", **{"Base Color": (0.48, 0.004, 0.016, 1), "Roughness": 0.6, "Specular IOR Level": 0.3, "Sheen Weight": 0.12, "Sheen Roughness": 0.5})
        m_fur = pmat("fur", **{"Base Color": (0.93, 0.93, 0.95, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 1.0, "Sheen Roughness": 0.5})
        m_gb = pmat("jbell", **{"Base Color": (1.0, 0.72, 0.25, 1), "Metallic": 1.0, "Roughness": 0.15})
        ze = ROWZ[int(A.get("eyerow", "3"))] + float(A.get("eyez", "0.045"))
        EX = float(A.get("eyex", "0.10"))
        for sx in (-1, 1):                       # глазки-угольки с бликом (без белков и щёк)
            e_ = ball((sx * EX, YF - 0.012, ze), float(A.get("coalr", "0.023")), m_coal, 24)
            e_.scale = (1.0, 1.0, 1.15)
            ball((sx * EX - 0.007, YF - 0.034, ze + 0.01), 0.0055, m_hl, 12)
        zn = ROWZ[2] + float(A.get("nosez", "0.04"))
        nz = ball((0, YF - 0.016, zn), 1.0, m_pink, 24)   # носик-сердечко: приплюснутый розовый
        nz.scale = (0.024, 0.012, 0.016)
        WL = float(A.get("whl", "0.27"))
        for sx in (-1, 1):                       # усы: по три с каждой стороны, веером
            for dz0, dz1 in ((0.016, 0.06), (0.0, 0.004), (-0.016, -0.05)):
                stick((sx * 0.055, YF - 0.022, zn - 0.022 + dz0), (sx * (0.055 + WL), YF - 0.03, zn - 0.022 + dz1), 0.0032, m_wh)
        ZT = ROWZ[-1]
        EARS = []
        for sx in (-1, 1):                       # уши: плоские треугольники из-за макушки (позади плоскости шаров), внутри розовые
            piv = bpy.data.objects.new(f"ear_piv{sx}", None)
            sc.collection.objects.link(piv)
            bx, bz = sx * float(A.get("earx", "0.20")), ZT + float(A.get("earz", "-0.01"))
            piv.location = (bx, 0.02, bz)
            EH = float(A.get("earh", "0.19"))
            tilt = math.radians(sx * float(A.get("eartilt", "14")))   # кончики наружу
            for r1, dp, yy, sy, m_ in ((0.078, EH, 0.02, 0.32, m_ear), (0.046, EH * 0.66, 0.02 - 0.026, 0.22, m_pink)):
                bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=r1, radius2=0.004, depth=dp, location=(bx, yy, bz + dp / 2))
                o = bpy.context.active_object
                o.scale = (1.0, sy, 1.0)
                bpy.ops.object.shade_smooth()
                o.data.materials.append(m_)
                o.parent = piv
                o.matrix_parent_inverse = piv.matrix_world.inverted()
            piv.rotation_euler = (0, tilt, 0)
            EARS.append((piv, tilt))
        zb = ROWZ[0] - ORN_R - float(A.get("bellz", "0.03"))   # бубенчик на красной ленточке под подбородком
        for sx in (-1, 1):
            bw = ball((sx * 0.024, YF - 0.01, zb + 0.022), 1.0, m_sc, 20)
            bw.scale = (0.026, 0.01, 0.014)
            bw.rotation_euler = (0, math.radians(sx * -15), 0)
        ball((0, YF - 0.016, zb + 0.022), 0.009, m_sc, 16)
        ball((0, YF - 0.014, zb - 0.01), 0.026, m_gb, 32)
        HS = float(A.get("hats", "0.82"))         # колпак Санты на макушке между ушами, чуть набок
        ztop = ZT + ORN_R - 0.006
        hat = bpy.data.objects.new("hat", None)
        sc.collection.objects.link(hat)
        hat.location = (0, 0, ztop)
        hp = []
        bpy.ops.mesh.primitive_torus_add(major_radius=0.112 * HS, minor_radius=0.028 * HS, major_segments=64, minor_segments=20, location=(0, 0, ztop + 0.01 * HS))
        hp.append((bpy.context.active_object, m_fur))
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.105 * HS, radius2=0.052 * HS, depth=0.10 * HS, location=(0.008 * HS, 0, ztop + 0.06 * HS))
        c1 = bpy.context.active_object
        c1.rotation_euler = (0, math.radians(10), 0)
        hp.append((c1, m_sc))
        p0 = Vector((0.018 * HS, 0, ztop + 0.105 * HS))
        p1 = p0 + Vector((0.11, 0, 0.055)) * HS
        hp.append((stick(p0, p1, 0.052 * HS, m_sc), None))
        hp.append((ball(tuple(p1 + Vector((0.012, 0, -0.006)) * HS), 0.03 * HS, m_fur, 24), None))
        for o_, m_ in hp:
            if m_ is not None:
                bpy.ops.object.select_all(action="DESELECT")
                o_.select_set(True)
                bpy.context.view_layer.objects.active = o_
                bpy.ops.object.shade_smooth()
                o_.data.materials.append(m_)
            o_.parent = hat
            o_.matrix_parent_inverse = hat.matrix_world.inverted()
        hat.rotation_euler = (0, math.radians(float(A.get("hattilt", "-8"))), 0)
        TW = [int(v) for v in A.get("twitch", "").split(",") if v]   # кадры, где уши дёргаются (для сборки по нотам — до отпуска первого шара)
        for q, (piv, tilt) in enumerate(EARS):
            if not TW:
                continue
            f0 = TW[0]
            for f_, a_ in ((max(1, f0 - 1), 0), (f0 + 2, 14), (f0 + 4, -6), (f0 + 6, 0)):
                piv.rotation_euler = (0, tilt + math.radians(a_ * (-1 if q == 0 else 1)), 0)
                piv.keyframe_insert("rotation_euler", frame=f_)
    if SANTA and FACE in ("gift", "cake", "star", "sun", "nye", "moon"):   # «что внутри?»: после последней ноты из обломков всплывает золотая надпись и летит конфетти (поздравление для статуса)
        lf = SEQ_FIMP[-1]
        if "gtf0" in A:                              # надпись не после последней ноты, а в свой кадр (минус 1: ниже везде lf + 1)
            lf = int(A["gtf0"]) - 1
        GT_HIDE = int(A.get("gthide", "0"))          # >0 — к этому кадру надпись и конфетти исчезают
        BX = float(A.get("px", "0"))
        BY = YF - 0.02
        zc = float(A.get("gtz", str((ROWZ[0] + ROWZ[-1]) / 2)))
        if FACE == "gift":                           # бант из двух петель и хвосты ленты (без физики, висят над коробкой)
            m_bow = pmat("gbow", **{"Base Color": (0.95, 0.64, 0.20, 1), "Metallic": 1.0, "Roughness": 0.2,
                                    "Emission Color": (1.0, 0.75, 0.3, 1), "Emission Strength": 0.0})
            zt = ROWZ[-1] + ORN_R * float(A.get("bowz", "1.0"))
            bdx = float(A.get("bowdx", "0.062"))
            for sx in (-1, 1):                       # петли банта: сплюснутые «капли», наклонены наружу (как у банта колокола)
                lp = ball((BX + sx * bdx, BY, zt + 0.035), 0.05, m_bow, 32)
                lp.scale = (1.45, 0.45, 0.78)
                lp.rotation_euler = (0, math.radians(sx * -22), 0)
            if A.get("bowknot", "1") == "1":
                ball((BX, BY - 0.004, zt + 0.02), 0.026, m_bow, 24)
            for f_, v_ in ((1, 0.0), (lf, 0.0), (lf + 3, 4.0), (lf + 14, 0.5)):
                em = m_bow.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
                em.default_value = v_
                em.keyframe_insert("default_value", frame=f_)
        if FACE == "cake":                           # свечи над тортом (висят, когда шары упали); на последней ноте гаснут, идёт дымок
            m_cw = pmat("cwax", **{"Base Color": (0.95, 0.93, 0.88, 1), "Roughness": 0.35, "Subsurface Weight": 0.3})
            m_cr = pmat("cwaxr", **{"Base Color": (0.75, 0.03, 0.08, 1), "Roughness": 0.35})
            m_wk = pmat("wick", **{"Base Color": (0.02, 0.02, 0.02, 1), "Roughness": 0.8})
            m_fl = pmat("flame", **{"Base Color": (1.0, 0.6, 0.2, 1), "Emission Color": (1.0, 0.55, 0.15, 1), "Emission Strength": 18.0,
                                    "Transmission Weight": 0.0})
            m_sm = pmat("smoke", **{"Base Color": (0.55, 0.55, 0.6, 1), "Roughness": 1.0, "Alpha": 0.0})
            try:
                m_sm.blend_method = "BLEND"
            except Exception:
                pass
            ncan = int(A.get("ncandle", "3"))
            ztop_ = ROWZ[-1] + ORN_R * 0.95
            ch_ = float(A.get("candleh", "0.10"))
            rc2 = np.random.default_rng(3)
            for ci in range(ncan):
                cx_ = BX + (ci - (ncan - 1) / 2) * float(A.get("candledx", "0.105"))
                nseg = 6
                for sg in range(nseg):                # полоски: белый/красный
                    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.0085, depth=ch_ / nseg,
                                                        location=(cx_, BY, ztop_ + ch_ / nseg * (sg + 0.5)))
                    cs = bpy.context.active_object
                    bpy.ops.object.shade_smooth()
                    cs.data.materials.append(m_cr if sg % 2 else m_cw)
                bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.0012, depth=0.012, location=(cx_, BY, ztop_ + ch_ + 0.006))
                bpy.context.active_object.data.materials.append(m_wk)
                fpiv = bpy.data.objects.new(f"flame_piv{ci}", None)
                sc.collection.objects.link(fpiv)
                fpiv.location = (cx_, BY, ztop_ + ch_ + 0.008)
                fl = ball((0, 0, 0.014), 0.0085, m_fl, 20)
                fl.scale = (1.0, 1.0, 2.1)
                fl.parent = fpiv
                pl = bpy.data.lights.new(f"cl{ci}", "POINT")
                pl.energy = 0.6
                pl.color = (1.0, 0.62, 0.3)
                pl.shadow_soft_size = 0.01
                plo = bpy.data.objects.new(f"cl{ci}", pl)
                sc.collection.objects.link(plo)
                plo.parent = fpiv
                plo.location = (0, -0.01, 0.02)
                for f_ in range(1, lf, 3):            # живое пламя: чуть дрожит
                    a_ = 1.0 + rc2.uniform(-0.12, 0.12)
                    fpiv.scale = (a_, a_, 1.0 + rc2.uniform(-0.15, 0.15))
                    fpiv.rotation_euler = (0, math.radians(rc2.uniform(-6, 6)), 0)
                    fpiv.keyframe_insert("scale", frame=f_)
                    fpiv.keyframe_insert("rotation_euler", frame=f_)
                for f_, s_, r_ in ((lf, 1.0, 0), (lf + 2, 0.55, -35), (lf + 4, 0.001, -60)):
                    fpiv.scale = (s_, s_, s_)
                    fpiv.rotation_euler = (0, math.radians(r_), 0)
                    fpiv.keyframe_insert("scale", frame=f_)
                    fpiv.keyframe_insert("rotation_euler", frame=f_)
                for f_, e_ in ((1, 0.6), (lf, 0.6), (lf + 4, 0.0)):
                    pl.energy = e_
                    pl.keyframe_insert("energy", frame=f_)
                for k_ in range(5):                    # дымок: серые клубы поднимаются, растут и тают
                    sm = ball((cx_ + rc2.uniform(-0.004, 0.004), BY, ztop_ + ch_ + 0.02), 0.008, m_sm, 16)
                    d0 = lf + 3 + k_ * 3
                    for f_, z_, s_ in ((1, 0, 0.001), (d0, 0, 0.001), (d0 + 1, 0.0, 0.6), (d0 + 40, 0.16 + 0.02 * k_, 2.0)):
                        sm.location.z = ztop_ + ch_ + 0.02 + z_
                        sm.location.x = cx_ + (0.015 * math.sin(k_ + z_ * 40) if z_ else 0)
                        sm.scale = (s_, s_, s_)
                        sm.keyframe_insert("location", frame=f_)
                        sm.keyframe_insert("scale", frame=f_)
            al = m_sm.node_tree.nodes["Principled BSDF"].inputs["Alpha"]
            for f_, a_ in ((1, 0.0), (lf + 3, 0.0), (lf + 6, 0.14), (lf + 45, 0.0)):
                al.default_value = a_
                al.keyframe_insert("default_value", frame=f_)
        if FACE == "sun":                            # лучи вокруг полудиска солнца (висят, когда шары упали); медленно вращаются, на последней ноте вспыхивают и вытягиваются
            m_ray = pmat("sray", **{"Base Color": (1.0, 0.72, 0.25, 1), "Metallic": 1.0, "Roughness": 0.2,
                                    "Emission Color": (1.0, 0.70, 0.25, 1), "Emission Strength": 0.6})
            full_ = A.get("rayfull", "1") == "1"         # лучи по кругу (солнце-диск) или веером над горизонтом
            c0 = Vector((BX, BY + 0.01, zc if full_ else ROWZ[0]))
            rpiv = bpy.data.objects.new("ray_piv", None)
            sc.collection.objects.link(rpiv)
            rpiv.location = c0
            r_in = float(A.get("rayin", "0.42"))
            nr_ = int(A.get("nrays", "12"))
            for k_ in range(nr_):
                a_ = math.radians(k_ * 360 / nr_ + 15) if full_ else math.radians(8 + k_ * (164 / (nr_ - 1)))
                ln = 0.13 if k_ % 2 == 0 else 0.09
                d_ = Vector((math.cos(a_), 0, math.sin(a_)))
                bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.016, radius2=0.002, depth=ln, location=d_ * (r_in + ln / 2))
                ry = bpy.context.active_object
                bpy.ops.object.shade_smooth()
                ry.rotation_mode = "QUATERNION"
                ry.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d_)
                ry.scale = (1.0, 0.45, 1.0)
                ry.data.materials.append(m_ray)
                ry.parent = rpiv
            for f_, a_ in ((1, 0), (lf, 9), (lf + 60, 13)):
                rpiv.rotation_euler = (0, math.radians(-a_), 0)
                rpiv.keyframe_insert("rotation_euler", frame=f_)
            for f_, s_ in ((1, 1.0), (lf, 1.0), (lf + 5, 1.18), (lf + 14, 1.08)):
                rpiv.scale = (s_, s_, s_)
                rpiv.keyframe_insert("scale", frame=f_)
            em = m_ray.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            for f_, v_ in ((1, 0.6), (lf, 0.6), (lf + 4, 6.0), (lf + 16, 1.5)):
                em.default_value = v_
                em.keyframe_insert("default_value", frame=f_)
        if FACE == "moon":                           # звёзды позади месяца (за плоскостью шаров — падающие шары проходят перед ними): мерцают, на последней ноте вспыхивают
            s_ = float(A.get("psp", "0.105"))
            zc_m = (ROWZ[0] + ROWZ[-1]) / 2
            st_ = [(1.8, 0.6, 0.34), (2.9, -0.8, 0.24), (1.2, -1.8, 0.19), (3.1, 2.0, 0.18), (-5.0, 3.4, 0.17), (3.2, -2.9, 0.16),
                   (-5.2, -3.0, 0.14), (1.0, 4.9, 0.14), (2.5, 3.6, 0.15), (-2.0, 5.4, 0.11), (-2.8, -5.2, 0.12), (1.8, -4.5, 0.13)]
            ry_ = float(A.get("stary", "0.10"))
            rs_ = np.random.default_rng(int(A.get("starseed", "90")))
            for i_, (dx_, dz_, r_) in enumerate(st_):
                R_ = r_ * s_
                th_ = R_ * 0.22
                vs, fs = [], []
                for side in (-1, 1):
                    vs.append((0, side * th_ / 2, 0))
                    for k_ in range(10):
                        a_ = math.radians(90 + k_ * 36)
                        rr = R_ if k_ % 2 == 0 else R_ * 0.44
                        vs.append((rr * math.cos(a_), side * th_ / 2 * (0.25 if k_ % 2 == 0 else 1.0), rr * math.sin(a_)))
                for k_ in range(10):
                    a0, a1 = 1 + k_, 1 + (k_ + 1) % 10
                    fs.append((0, a1, a0))
                    fs.append((11, 11 + a0, 11 + a1))
                    fs.append((a0, a1, 11 + a1, 11 + a0))
                me_ = bpy.data.meshes.new(f"star{i_}")
                me_.from_pydata(vs, [], fs)
                me_.update()
                so = bpy.data.objects.new(f"star{i_}", me_)
                sc.collection.objects.link(so)
                so.location = (BX + dx_ * s_, BY + ry_, zc_m + dz_ * s_)
                c_ = (1.0, 0.80, 0.38) if i_ % 3 else (1.0, 0.92, 0.70)
                ms = pmat(f"starm{i_}", **{"Base Color": c_ + (1,), "Metallic": 1.0, "Roughness": 0.22,
                                          "Emission Color": c_ + (1,), "Emission Strength": 1.5})
                so.data.materials.append(ms)
                em = ms.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
                ph_, sp_ = rs_.uniform(0, 6.28), rs_.uniform(0.12, 0.22)
                for f_ in range(1, int(lf), 6):
                    em.default_value = 2.6 + 1.6 * math.sin(ph_ + f_ * sp_)
                    em.keyframe_insert("default_value", frame=f_)
                for f_, v_ in ((lf, 2.0), (lf + 3, 9.0), (lf + 16, 3.0), (FR_END, 3.0)):
                    em.default_value = v_
                    em.keyframe_insert("default_value", frame=f_)
                so.rotation_mode = "XYZ"
                for f_, a_ in ((1, rs_.uniform(-12, 12)), (FR_END, rs_.uniform(-30, 30))):
                    so.rotation_euler = (0, math.radians(a_), 0)
                    so.keyframe_insert("rotation_euler", frame=f_)
                for f_, k_ in ((1, 1.0), (lf, 1.0), (lf + 4, 1.35), (lf + 14, 1.15)):
                    so.scale = (k_, k_, k_)
                    so.keyframe_insert("scale", frame=f_)
        if FACE == "nye":                            # салют позади цифр: вспышки из светящихся искр разлетаются, падают и гаснут
            rf_ = np.random.default_rng(int(A.get("fwseed", "27")))
            fcols = [(1.0, 0.75, 0.25), (1.0, 0.25, 0.3), (0.35, 0.6, 1.0), (0.4, 1.0, 0.5), (1.0, 0.5, 0.9), (1.0, 1.0, 1.0)]
            fws = [int(v) for v in A.get("fwframes", "6,11,17,24,31,38").split(",")]
            for bi, fb in enumerate(fws):
                c_ = fcols[bi % len(fcols)]
                mfw = pmat(f"fw{bi}", **{"Base Color": c_ + (1,), "Emission Color": c_ + (1,), "Emission Strength": 0.0})
                em_ = mfw.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
                for f_, v_ in ((1, 0.0), (fb - 1, 0.0), (fb, 40.0), (fb + 8, 18.0), (fb + 22, 0.0)):
                    em_.default_value = v_
                    em_.keyframe_insert("default_value", frame=f_)
                cx_ = BX + rf_.uniform(-0.55, 0.55)
                cz_ = zc + rf_.uniform(0.1, 0.9)
                cy_ = 0.9 + rf_.uniform(0, 0.4)
                for k_ in range(int(A.get("fwn", "70"))):
                    th_ = rf_.uniform(0, 2 * math.pi)
                    ph_ = math.acos(rf_.uniform(-1, 1))
                    sp_ = rf_.uniform(0.6, 0.85) * float(A.get("fwsp", "0.55"))
                    d_ = Vector((math.sin(ph_) * math.cos(th_), math.sin(ph_) * math.sin(th_) * 0.4, math.cos(ph_)))
                    sk = ball((cx_, cy_, cz_), 0.006, mfw, 8)
                    sk.visible_shadow = False
                    for f_ in range(fb - 1, fb + 24, 2):
                        t_ = max(0, f_ - fb) / 30.0
                        p_ = Vector((cx_, cy_, cz_)) + d_ * sp_ * (1 - math.exp(-t_ * 3.0)) / 3.0 * 3.0 - Vector((0, 0, 0.35 * t_ * t_))
                        sk.location = p_
                        s_ = 0.001 if f_ < fb else max(0.001, 1.0 - t_ * 1.2)
                        sk.scale = (s_, s_, s_)
                        sk.keyframe_insert("location", frame=f_)
                        sk.keyframe_insert("scale", frame=f_)
                    sk.scale = (0.001, 0.001, 0.001)
                    sk.keyframe_insert("scale", frame=1)
                    sk.keyframe_insert("scale", frame=fb - 2)
        font = None
        try:                                         # красивый шрифт (OFL) — с GitHub Google Fonts; нет сети — встроенный
            import urllib.request
            fp_ = "/tmp/orn_font.ttf"
            if not os.path.exists(fp_):
                urllib.request.urlretrieve(A.get("fonturl", "https://github.com/google/fonts/raw/main/ofl/lobster/Lobster-Regular.ttf"), fp_)
            font = bpy.data.fonts.load(fp_)
        except Exception as e_:
            print("шрифт:", e_)
        m_txt = pmat("gtxt", **{"Base Color": (1.0, 0.72, 0.26, 1), "Metallic": 1.0, "Roughness": 0.16, "Coat Weight": 0.5,
                                "Emission Color": (1.0, 0.70, 0.28, 1), "Emission Strength": 0.0})
        lines = A.get("gtext", "Merry|Christmas").replace("_", " ").split("|")
        gsz = float(A.get("gsize", "0.17"))
        tpiv = bpy.data.objects.new("gtxt_piv", None)
        sc.collection.objects.link(tpiv)
        tpiv.location = (float(A.get("gtx", str(BX))), BY, zc)
        for i_, line in enumerate(lines):
            cu = bpy.data.curves.new(f"gt{i_}", "FONT")
            cu.body = line
            cu.align_x = "CENTER"
            cu.align_y = "CENTER"
            if font:
                cu.font = font
            cu.size = gsz
            cu.extrude = gsz * 0.07
            cu.bevel_depth = gsz * 0.022
            cu.bevel_resolution = 3
            o_ = bpy.data.objects.new(f"gt{i_}", cu)
            sc.collection.objects.link(o_)
            o_.data.materials.append(m_txt)
            o_.parent = tpiv
            o_.rotation_euler = (math.pi / 2, 0, 0)
            o_.location = (0, 0, ((len(lines) - 1) / 2 - i_) * gsz * 1.05)
        _tk = [(1, 0.001), (lf + 1, 0.001), (lf + 7, 1.14), (lf + 11, 0.95), (lf + 15, 1.0)]
        if GT_HIDE:
            _tk += [(GT_HIDE - 3, 1.0), (GT_HIDE, 0.001)]
        for f_, sc_ in _tk:
            tpiv.scale = (sc_, sc_, sc_)
            tpiv.keyframe_insert("scale", frame=f_)
        for f_, a_ in ((lf + 1, -14), (lf + 9, 5), (lf + 16, -2), (lf + 24, 0)):
            tpiv.rotation_euler = (0, 0, math.radians(a_))
            tpiv.keyframe_insert("rotation_euler", frame=f_)
        em = m_txt.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        for f_, v_ in ((1, 0.0), (lf + 1, 0.0), (lf + 6, float(A.get("tglow", "3.0"))), (lf + 16, 0.7), (lf + 60, 0.7)):
            em.default_value = v_
            em.keyframe_insert("default_value", frame=f_)
        # конфетти: плоские кусочки разлетаются из центра, кружатся и падают
        rc_ = np.random.default_rng(int(A.get("cseed", "7")))
        ccols = [(0.95, 0.10, 0.15), (1.0, 0.75, 0.15), (0.15, 0.75, 0.30), (0.15, 0.45, 1.0), (1.0, 0.45, 0.75), (1.0, 1.0, 1.0)]
        cm = [pmat(f"conf{k}", **{"Base Color": c_ + (1,), "Metallic": 0.6, "Roughness": 0.25, "Emission Color": c_ + (1,),
                                  "Emission Strength": 0.25}) for k, c_ in enumerate(ccols)]
        nconf = int(A.get("nconf", "90"))
        g_ = 1.6                                      # «замедленная» тяжесть конфетти, м/с²
        for k in range(nconf):
            bpy.ops.mesh.primitive_plane_add(size=0.022, location=(BX, BY - 0.01, zc))
            cf = bpy.context.active_object
            cf.scale = (1.0, 0.55, 1.0)
            cf.data.materials.append(cm[k % len(cm)])
            ang = rc_.uniform(0, 2 * math.pi)
            sp = rc_.uniform(0.35, 1.0)
            vx, vz = math.cos(ang) * sp, math.sin(ang) * sp * 0.8 + 0.45
            vy = rc_.uniform(-0.35, 0.05)
            spin = rc_.uniform(-14, 14, 3)
            f0 = lf + 2 + int(rc_.integers(0, 3))
            cf.scale = (0.001, 0.001, 0.001)
            cf.keyframe_insert("scale", frame=1)
            cf.keyframe_insert("scale", frame=f0 - 1)
            cf.scale = (1.0, 0.55, 1.0)
            for df in range(0, 70, 2):
                if GT_HIDE and f0 + df >= GT_HIDE - 1:
                    break
                t_ = df / 30.0
                cf.location = (BX + vx * t_, BY - 0.01 + vy * t_, zc + vz * t_ - 0.5 * g_ * t_ * t_)
                cf.rotation_euler = tuple(spin * t_ + rc_.uniform(0, 0.01, 3))
                cf.keyframe_insert("location", frame=f0 + df)
                cf.keyframe_insert("rotation_euler", frame=f0 + df)
                cf.keyframe_insert("scale", frame=f0 + df)
            if GT_HIDE:
                cf.scale = (0.001, 0.001, 0.001)
                cf.keyframe_insert("scale", frame=GT_HIDE)
    if SANTA and FACE == "santa":                # глаза, красный нос, белые усы — висят перед шарами; на «hey!» правый глаз подмигивает
        m_nose = pmat("nose", **{"Base Color": (0.75, 0.02, 0.03, 1), "Metallic": 0.2, "Roughness": 0.15, "Coat Weight": 1.0, "Coat Roughness": 0.02})
        m_fur = pmat("fur", **{"Base Color": (0.92, 0.92, 0.94, 1), "Roughness": 0.95, "Specular IOR Level": 0.15, "Sheen Weight": 1.0, "Sheen Roughness": 0.5})   # матовый мех усов, без пластикового блика
        z5 = SANTA_FACE_Z
        EX, EZ = float(A.get("eyex", "0.075")), float(A.get("eyez", "0.03"))
        eyes = [ball((sx * EX, YF - 0.014, z5 + EZ), 0.014, m_coal) for sx in (-1, 1)]
        ball((0, YF - 0.026, z5 - 0.012), 0.026, m_nose)
        for sx in (-1, 1):
            mu = ball((sx * 0.058, YF - 0.03, z5 - 0.05), 1.0, m_fur)
            mu.scale = (0.072, 0.03, 0.03)
            mu.rotation_euler = (0, math.radians(sx * 18), 0)       # кончики усов вниз
        e, lf = eyes[1], SEQ_FIMP[-1]
        for f_, k_ in ((1, 1.0), (lf + 2, 1.0), (lf + 6, 0.12), (lf + 12, 0.12), (lf + 16, 1.0)):
            e.scale = (1.0, 1.0, k_)
            e.keyframe_insert("scale", frame=f_)
    # снег: мелкие хлопья за снеговиком медленно падают (в фокусе нет — мягкие пятна)
    NFL = int(A.get("snowfall", "0"))
    if NFL:
        m_fl = pmat("flake", **{"Base Color": (0.95, 0.96, 1.0, 1), "Roughness": 0.6, "Emission Color": (0.9, 0.94, 1.0, 1), "Emission Strength": float(A.get("fem", "0.6"))})
        bmf = bmesh.new()
        bmesh.ops.create_icosphere(bmf, subdivisions=2, radius=1.0)
        mef = bpy.data.meshes.new("flake")
        bmf.to_mesh(mef)
        bmf.free()
        mef.materials.append(m_fl)
        for pg in mef.polygons:
            pg.use_smooth = True
        rf = np.random.default_rng(int(A.get("fseed", "5")))
        for q in range(NFL):
            o = bpy.data.objects.new(f"fl{q}", mef)
            sc.collection.objects.link(o)
            y = rf.uniform(0.25, 2.6)
            x = rf.uniform(-0.55, 0.55) * (1 + 0.35 * y)
            z0 = rf.uniform(-0.05, 1.7 + 0.25 * y)
            o.scale = [rf.uniform(0.0035, 0.0075)] * 3
            o.visible_shadow = False
            fall = rf.uniform(0.22, 0.42)
            for f_, k_ in ((1, 0.0), (FR_END, 1.0)):
                o.location = (x + 0.04 * math.sin(6.3 * k_ + q), y, z0 - fall * k_)
                o.keyframe_insert("location", frame=f_)
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"

# шарики внутри: сеткой с дрожанием
BR = float(A.get("r", "0.006"))
bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=BR, location=(0, 0, -5))
base = bpy.context.active_object
bpy.ops.object.shade_smooth()
base.data.materials.append(m_ball)
if not ANIM:
    add_rb(base, "ACTIVE", "SPHERE", friction=0.5, rest=float(A.get("brest", "0.45")), mass=0.002)
    base.rigid_body.linear_damping = 0.05
    base.rigid_body.angular_damping = float(A.get("adamp", "0.6"))
step = 2.08 * BR
RIN = ORN_R - 0.0022 - BR - 0.0015
balls = []
NB = []
for cx, cz in CENTERS:
    n0 = len(balls)
    m = int(RIN / step) if A.get("balls", "1") != "0" else -1
    for ix in range(-m, m + 1):
        for iy in range(-m, m + 1):
            for iz in range(-m, m + 1):
                x, y, z = ix * step, iy * step, iz * step
                if x * x + y * y + z * z > RIN * RIN:
                    continue
                o = base.copy()
                sc.collection.objects.link(o)
                if not ANIM and rbw.collection.objects.get(o.name) is None:
                    rbw.collection.objects.link(o)
                o.location = (cx + x + random.uniform(-0.1, 0.1) * BR, y + random.uniform(-0.1, 0.1) * BR, cz + z)
                balls.append(o)
    NB.append(len(balls) - n0)
bpy.data.objects.remove(base, do_unlink=True)
dyn += balls
balls = dyn                                      # дальше (запись движения и рендер) — все движущиеся тела
VES = None
LIFT = 0.0
print(f"шариков {NB}, всего тел {len(balls)}, сцена {time.time() - t0:.0f} с", flush=True)

# ---------------------------------------------------------------- камера: вертикальный кадр, медленный наезд
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 50
cam_d.sensor_fit = "VERTICAL"
cam_d.sensor_height = 36
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
tgt = bpy.data.objects.new("tgt", None)
sc.collection.objects.link(tgt)
tgt.location = (float(A.get("tx", "0")), 0, float(A.get("tz", "0.14")))
if "tz1" in A:   # после удара камера плавно опускает взгляд к шарикам на полу (tf0 → tf1)
    for f, z in ((1, float(A["tz"])), (int(A.get("tf0", "34")), float(A["tz"])), (int(A.get("tf1", "80")), float(A["tz1"]))):
        tgt.location[2] = z
        tgt.keyframe_insert("location", index=2, frame=f)
c = cam.constraints.new("TRACK_TO")
c.target = tgt
c.track_axis = "TRACK_NEGATIVE_Z"
c.up_axis = "UP_Y"
CY0, CY1 = float(A.get("cy0", "-2.15")), float(A.get("cy1", "-1.85"))     # камера: отъезд/наезд (м) и высота
CZ0, CZ1 = float(A.get("cz0", "0.72")), float(A.get("cz1", "0.62"))
for f, y, z in ((1, CY0, CZ0), (FR_END, CY1, CZ1)):
    cam.location = (float(A.get("cx", "0")), y, z)
    cam.keyframe_insert("location", frame=f)
cam_d.lens = float(A.get("lens", "50"))
cam_d.dof.use_dof = True
cam_d.dof.focus_object = tgt
cam_d.dof.aperture_fstop = float(A.get("fstop", "8"))
if "fdist" in A:                                 # фокус на заданном расстоянии от камеры (м) вместо цели
    cam_d.dof.focus_object = None
    cam_d.dof.focus_distance = float(A["fdist"])

# ---------------------------------------------------------------- симуляция (по кадрам) или готовое движение
def render_from(APOS, AROT):
    """кадры по готовому движению (без физики): объекты ставятся в записанные положения; так можно прятать/показывать осколки"""
    assert APOS.shape[1] == len(balls), (APOS.shape, len(balls))
    rbw.enabled = False
    for o in balls:                              # ключи стоянки (seq) иначе при рендере вернули бы шары на место поверх записанного движения
        if o.animation_data:
            o.animation_data_clear()
    for o in balls:
        o.rotation_mode = "QUATERNION"
    if "sweep" in A:                             # sweep=K:f — кадр f K раз, волна идёт от sw0 до sw1 (A → B)
        K_, fS = (int(v) for v in A["sweep"].split(":"))
        s0, s1 = float(A.get("sw0", "-0.16")), float(A.get("sw1", "0.16"))
        ia, ib = (int(v) for v in A["swr"].split("-")) if "swr" in A else (1, K_)   # swr=a-b — часть волны для этой машины
        JOBS = [(fS, s0 + (s1 - s0) * i / (K_ - 1), f"f_{i + 1:04d}.jpg") for i in range(ia - 1, ib)]
    elif "spin" in A:                            # spin=S:deg — целый шар в кадре 1 плавно поворачивается на deg (0 → deg, без последнего кадра)
        sp_ = A["spin"].split(":")                # spin=S:deg[:a-b] — кадры поворота a…b (с 1) из S, для раздачи по машинам
        S_, deg = int(sp_[0]), float(sp_[1])
        ia, ib = (int(v) for v in sp_[2].split("-")) if len(sp_) > 2 else (1, S_)
        sv = 10.0 if A.get("state", "A") == "B" else -10.0
        JOBS = [(1, sv, f"f_{i + 1:04d}.jpg", math.radians(deg) * (1 - math.cos(math.pi * i / S_)) / 2) for i in range(ia - 1, ib)]
    else:
        sv = 10.0 if A.get("state", "A") == "B" else -10.0
        JOBS = [(f, sv, f"f_{f:04d}.jpg") for f in FRAMES]
    from mathutils import Quaternion
    for job in JOBS:
        f, sv, fname = job[:3]
        for n_ in SWP:
            n_.outputs[0].default_value = sv
        sc.frame_set(f)
        k = min(f - 1, APOS.shape[0] - 1)
        for i, o in enumerate(balls):
            o.location = APOS[k, i]
            o.rotation_quaternion = AROT[k, i]
        if len(job) > 3:                         # поворот целого шара вокруг вертикали (колпачок — его родитель)
            for wh, shs, *_ in WHOLE:
                wh.parent.rotation_quaternion = Quaternion((0, 0, 1), job[3]) @ Quaternion(wh.parent.rotation_quaternion)
        for wh, shs, fimp_, fr_, extra in WHOLE:
            cracked = f >= (int(A["swap"]) if "swap" in A else fimp_)
            waiting = fr_ is not None and f < fr_ - 1
            wh.hide_render = cracked or waiting
            for o in shs:
                o.hide_render = (not cracked) or waiting
            for o in extra:
                o.hide_render = waiting
        sc.render.filepath = os.path.join(OUT, fname)
        bpy.ops.render.render(write_still=True)
        print(f"кадр {f} ({fname}) нарисован, {time.time() - t0:.0f} с", flush=True)


if ANIM:
    an = np.load(ANIM)
    render_from(an["pos"].astype(np.float32), an["rot"].astype(np.float32))
    sys.exit(0)

if A.get("nosim"):
    rbw.enabled = False                          # проба вида: без физики, но вёдра наклоняются по кадрам
    for f in FRAMES:
        sc.frame_set(f)
        sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
        bpy.ops.render.render(write_still=True)
    sys.exit(0)
pos = np.zeros((SIM_TO, len(balls), 3), np.float32)
rot = np.zeros((SIM_TO, len(balls), 4), np.float32)
for f in range(1, SIM_TO + 1):
    sc.frame_set(f)
    for i, o in enumerate(balls):
        mw = o.matrix_world
        pos[f - 1, i] = mw.translation
        rot[f - 1, i] = mw.to_quaternion()
    if f % 30 == 0:
        print(f"кадр {f}, {time.time() - t0:.0f} с", flush=True)
np.savez_compressed(os.path.join(OUT, "pos.npz"), pos=pos.astype(np.float16), r=BR, fps=30, orn=1, nshard=NSHARD, nb=np.array(NB), ts=ts)
np.savez_compressed(os.path.join(OUT, "anim.npz"), pos=pos, rot=rot.astype(np.float16))
print(f"симуляция готова, {time.time() - t0:.0f} с", flush=True)
if A.get("mode") == "sim":
    sys.exit(0)

# ---------------------------------------------------------------- рендер пробы — по только что записанному движению
render_from(pos, rot.astype(np.float32))
