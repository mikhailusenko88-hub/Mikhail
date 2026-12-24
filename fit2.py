"""Perfect fit — бесшовная петля (Beautiful Shorts, H91). Бесконечный пол с дырами, камера медленно едет вперёд;
кусочки по одному заходят в дыру и закрывают её «в ноль». За один круг камера проезжает ровно один шаг P:
дыры позади уже закрыты, впереди ещё пустые — последний кадр стыкуется с первым.
mode=tiles  — 8 стеклянных плиток въезжают с боков и падают в паз;
mode=gifts  — 6 коробок-подарков падают сверху в гнёзда;
mode=cake   — 6 кусочков торта падают сверху в противень.
blender -b -P fit2.py -- name=N mode=tiles [frames=…|range=S-E] [res=1080x1920] [samples=16]
"""
import json
import math
import os
import random
import subprocess
import sys
from pathlib import Path

import bpy
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "fit")
MODE = A.get("mode", "tiles")
W, H = map(int, A.get("res", "540x960").split("x"))
FPS = 30
T = int(A.get("loop", "240"))                  # кадров в круге
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)
rng = random.Random(int(A.get("seed", "91")))

if "range" in A and A.get("one") != "1":       # каждый кадр — своим процессом (Blender на GitHub падает после нескольких кадров подряд)
    s0, e0 = map(int, A["range"].split("-"))
    e0 = min(e0, T)
    base = [a for a in sys.argv[sys.argv.index("--") + 1:] if not a.startswith("range=")]
    bad = []
    for f in range(s0, e0 + 1):
        dst = OUT / f"f_{f:04d}.jpg"
        for attempt in range(3):
            if dst.exists():
                break
            r = subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__),
                                "--", *base, f"frames={f}", "one=1"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            print(f"кадр {f} попытка {attempt + 1} код {r.returncode}", flush=True)
        if not dst.exists():
            bad.append(f)
    print("не вышли кадры:", bad or "нет", flush=True)
    os._exit(1 if bad else 0)

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 16))
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = float(A.get("noise", "0.03"))
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8
sc.cycles.transmission_bounces = 8
sc.cycles.caustics_reflective = False
sc.cycles.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = 100
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, T
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 94
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = A.get("look", "AgX - Punchy")
except Exception:
    pass
sc.view_settings.exposure = float(A.get("ev", "-0.6"))


def mat(name, rgb, rough=0.2, trans=0.0, coat=0.0, metal=0.0, emit=0.0, ior=1.45):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Metallic"].default_value = metal
    b.inputs["IOR"].default_value = ior
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m, b


def marble(name, base, vein, scale=6.0, rough=0.3, w=0.045):
    m, b = mat(name, base, rough=rough, coat=0.12)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 8
    nz.inputs["Distortion"].default_value = 4.0
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = 0.5 - w
    rp.color_ramp.elements[0].color = (*base, 1)
    e = rp.color_ramp.elements.new(0.5)
    e.color = (*vein, 1)
    rp.color_ramp.elements[1].position = 0.5 + w
    rp.color_ramp.elements[1].color = (*base, 1)
    nt.links.new(tc.outputs["Position"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], rp.inputs[0])
    nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    return m


def wood(name):
    m, b = mat(name, (0.3, 0.16, 0.07), rough=0.5, coat=0.08)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (6.0, 1.0, 6.0)
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.wave_type = "BANDS"
    wv.inputs["Scale"].default_value = 3.0
    wv.inputs["Distortion"].default_value = 10.0
    wv.inputs["Detail"].default_value = 4.0
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.06, 0.03, 0.012, 1)
    cr.color_ramp.elements[1].color = (0.20, 0.10, 0.045, 1)
    nt.links.new(tc.outputs["Position"], mp.inputs[0])
    nt.links.new(mp.outputs[0], wv.inputs[0])
    nt.links.new(wv.outputs["Fac"], cr.inputs[0])
    nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    return m


def box(name, size, loc, m, bevel=0.002, segs=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        bv = o.modifiers.new("bev", "BEVEL")
        bv.width = bevel
        bv.segments = segs
        bv.limit_method = "NONE"
    o.data.materials.append(m)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


# ---------------- размеры ----------------
if MODE == "tiles":
    HW, HD, DEP = 0.16, 0.24, 0.02          # дыра (x, y), глубина = толщина плитки
    NX, NY = 1, 8
elif MODE == "gifts":
    HW, HD, DEP = 0.17, 0.25, 0.06
    NX, NY = 2, 3
else:                                       # cake
    HW, HD, DEP = 0.17, 0.25, 0.045
    NX, NY = 2, 3
P = float(A.get("pitch", str(HD + 0.36)))   # шаг дыр по y = путь камеры за круг
GAP = 0.0015                                # щель между кусочками
WF = 0.9
KS = range(-3, 5)                           # дыры от −3 до 4 (−: закрыты, 0: закрывается, +: пустые)

# ---------------- пол ----------------
if MODE == "tiles":
    m_floor = marble("floor", (0.11, 0.11, 0.12), (0.30, 0.30, 0.32), scale=2.5, rough=0.35, w=0.03)   # тёмный камень — радуга ярче
    m_pit = mat("pit", (0.005, 0.005, 0.006), rough=0.8)[0]
elif MODE == "gifts":
    m_floor = marble("floor", (0.02, 0.09, 0.05), (0.80, 0.60, 0.22), scale=3.0, rough=0.3, w=0.012)   # тёмно-зелёный мрамор с тонкими золотыми жилками
    m_pit = mat("pit", (0.35, 0.02, 0.04), rough=0.8)[0]                                       # красный бархат внутри
else:
    m_floor = wood("floor")                                                                    # стол тёмного ореха
    m_pit = mat("pit", (0.05, 0.05, 0.055), rough=0.6)[0]                                       # противень — тёмный
TH = 0.08                                    # толщина пола
yl, yh = KS[0] * P - P / 2, KS[-1] * P + P / 2
segs = []
for k in KS:                                 # пол собирается полосами вокруг дыр (без булевых операций)
    yc = k * P
    segs.append((yc + HD / 2, yc + P - HD / 2, -WF / 2, WF / 2))          # между дырами — во всю ширину
    segs.append((yc - HD / 2, yc + HD / 2, -WF / 2, -HW / 2))             # слева от дыры
    segs.append((yc - HD / 2, yc + HD / 2, HW / 2, WF / 2))               # справа
for i, (y0, y1, x0, x1) in enumerate(segs):
    box(f"fl{i}", (x1 - x0, y1 - y0, TH), ((x0 + x1) / 2, (y0 + y1) / 2, -TH / 2), m_floor, bevel=0)
for k in KS:                                 # дно дыры
    box(f"pit{k}", (HW, HD, 0.004), (0, k * P, -DEP - 0.002), m_pit, bevel=0)
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -TH - 0.001))
bpy.context.active_object.data.materials.append(mat("under", (0.02, 0.02, 0.02), rough=0.9)[0])

# ---------------- кусочки ----------------
cw, cd = HW / NX, HD / NY
cells = []                                   # (ix, iy) в порядке заполнения: от дальнего края к ближнему
for iy in reversed(range(NY)):
    for ix in range(NX):
        cells.append((ix, iy))
N = len(cells)
t_first, t_step = float(A.get("t0", "0.75")), float(A.get("step", str(6.4 / N)))
TIMES = [round((t_first + i * t_step) * FPS) for i in range(N)]    # кадр «посадки» каждого кусочка
PAL = {
    "tiles": [(0.95, 0.15, 0.20), (1.0, 0.45, 0.05), (1.0, 0.80, 0.10), (0.25, 0.80, 0.25),
              (0.10, 0.70, 0.75), (0.15, 0.35, 0.95), (0.50, 0.20, 0.90), (0.95, 0.30, 0.65)],
    "gifts": [(0.80, 0.04, 0.06), (0.95, 0.70, 0.20), (0.06, 0.40, 0.18), (0.12, 0.25, 0.70), (0.95, 0.95, 0.95), (0.60, 0.08, 0.35)],
    "cake": [(0.40, 0.20, 0.08), (0.95, 0.75, 0.80), (0.98, 0.95, 0.85), (0.55, 0.85, 0.55), (0.95, 0.85, 0.40), (0.60, 0.35, 0.65)],
}[MODE]
mats = {}


def piece_mat(i):
    if i in mats:
        return mats[i]
    c = PAL[i % len(PAL)]
    if MODE == "tiles":
        m = mat(f"glass{i}", c, rough=0.04, trans=0.5, coat=1.0, ior=1.5, emit=0.25)[0]
    elif MODE == "gifts":
        m = mat(f"paper{i}", c, rough=0.35, coat=0.4)[0]
    else:
        m = cake_mat(i, c)
    mats[i] = m
    return m


def cake_mat(i, top):
    """бисквит слоями (полосы по высоте) + кремовые прослойки"""
    m, b = mat(f"cake{i}", (0.85, 0.62, 0.35), rough=0.6)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = 2 * math.pi * 3 / DEP
    nt.links.new(sep.outputs["Z"], mul.inputs[0])
    sn = nt.nodes.new("ShaderNodeMath")
    sn.operation = "SINE"
    nt.links.new(mul.outputs[0], sn.inputs[0])
    gt = nt.nodes.new("ShaderNodeMath")
    gt.operation = "GREATER_THAN"
    gt.inputs[1].default_value = 0.55
    nt.links.new(sn.outputs[0], gt.inputs[0])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs[6].default_value = ((0.55, 0.30, 0.12, 1) if i % 2 == 0 else (0.90, 0.70, 0.40, 1))
    mix.inputs[7].default_value = (*top, 1)
    nt.links.new(gt.outputs[0], mix.inputs[0])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    return m


m_gold = mat("gold", (1.0, 0.75, 0.30), rough=0.2, metal=1.0)[0]
m_cream = mat("cream", (0.98, 0.96, 0.92), rough=0.35, coat=0.5)[0]
m_berry = mat("berry", (0.85, 0.03, 0.06), rough=0.15, coat=1.0)[0]
m_choc = mat("choc", (0.18, 0.08, 0.03), rough=0.25, coat=0.8)[0]
m_mint = mat("mint", (0.35, 0.85, 0.55), rough=0.2, coat=0.8)[0]
TOPS = [mat("ganache", (0.10, 0.04, 0.015), rough=0.12, coat=1.0)[0], mat("pinkcr", (0.95, 0.45, 0.60), rough=0.3, coat=0.6)[0],
        mat("matcha", (0.45, 0.70, 0.25), rough=0.35, coat=0.4)[0], m_cream, mat("caramel", (0.80, 0.45, 0.12), rough=0.15, coat=1.0)[0],
        mat("berrycr", (0.55, 0.12, 0.40), rough=0.3, coat=0.6)[0]]


def make_piece(k, i, ix, iy):
    """кусочек i для дыры k; возвращает корневой объект (дети — лента, бант, ягода) и его конечное положение"""
    x = -HW / 2 + cw * (ix + 0.5)
    y = k * P - HD / 2 + cd * (iy + 0.5)
    sx, sy = cw - GAP, cd - GAP
    m = piece_mat(i)
    zf = -DEP / 2
    if MODE == "tiles":
        o = box(f"p{k}_{i}", (sx, sy, DEP), (x, y, zf), m, bevel=0.0015)
        return o, (x, y, zf)
    o = box(f"p{k}_{i}", (sx, sy, DEP), (x, y, zf), m, bevel=0.003 if MODE == "gifts" else 0.004)
    if MODE == "gifts":                       # лента крестом и бант
        r1 = box(f"r{k}_{i}a", (sx + 0.001, 0.012, DEP + 0.001), (x, y, zf), m_gold, bevel=0.001)
        r2 = box(f"r{k}_{i}b", (0.012, sy + 0.001, DEP + 0.001), (x, y, zf), m_gold, bevel=0.001)
        kids = [r1, r2]
        for s in (-1, 1):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1.0, location=(x + s * 0.011, y, 0.006))
            lp = bpy.context.active_object
            lp.scale = (0.014, 0.006, 0.009)
            lp.rotation_euler = (0, math.radians(s * -25), 0)
            lp.data.materials.append(m_gold)
            bpy.ops.object.shade_smooth()
            kids.append(lp)
    else:                                     # торт: крем сверху и ягода/завиток
        top = box(f"t{k}_{i}", (sx, sy, 0.006), (x, y, 0.0005), TOPS[i % len(TOPS)], bevel=0.0025, segs=4)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.011, location=(x, y, 0.012))
        be = bpy.context.active_object
        be.data.materials.append([m_berry, m_choc, m_mint][i % 3])
        bpy.ops.object.shade_smooth()
        kids = [top, be]
    for c in kids:
        c.parent = o
        c.matrix_parent_inverse = o.matrix_world.inverted()
    return o, (x, y, zf)


EVENTS = []
for k in KS:
    for i, (ix, iy) in enumerate(cells):
        o, (x, y, zf) = make_piece(k, i, ix, iy)
        if k < 0:
            continue                          # закрытые дыры: кусочки на месте
        tl = TIMES[i]
        if MODE == "tiles":
            side = -1 if i % 2 == 0 else 1
            xs = side * (HW + 0.05)
            z_on = 0.0 + DEP / 2              # лежит на полу
            keys = [(tl - 14, xs, z_on), (tl - 2, x, z_on), (tl, x, zf - 0.002), (tl + 2, x, zf + 0.001), (tl + 4, x, zf)]
            if k >= 1:                        # ждёт сбоку
                o.location = (xs, y, z_on)
                if k == 1:                    # в конце круга дыра 1 становится «нулевой» — её плитки стоят так же, как у дыры 0 в начале
                    pass
                continue
            o.location = (xs, y, z_on)
            o.keyframe_insert("location", frame=1)
            for f, xx, zz in keys:
                o.location = (xx, y, zz)
                o.keyframe_insert("location", frame=f)
        else:
            if k >= 1:
                o.location = (x, y, 0.6)      # над кадром — не видно
                continue
            h0 = float(A.get("h0", "0.26")) + 0.02 * (i % 3)
            rz0 = math.radians(rng.uniform(-25, 25))
            o.rotation_mode = "XYZ"
            o.location = (x, y, h0)
            o.rotation_euler = (math.radians(rng.uniform(-10, 10)), math.radians(rng.uniform(-10, 10)), rz0)
            o.keyframe_insert("location", frame=1)
            o.keyframe_insert("rotation_euler", frame=1)
            fall = 9
            o.scale = (0.001, 0.001, 0.001)
            o.keyframe_insert("scale", frame=1)
            o.keyframe_insert("scale", frame=tl - fall - 1)
            for f, zz, rot, sxy, sz in ((tl - fall, h0, 1.0, 1.0, 1.0), (tl, zf, 0.0, 1.0, 1.0), (tl + 2, zf - 0.002, 0.0, 1.06, 0.88),
                                         (tl + 5, zf + 0.001, 0.0, 0.98, 1.03), (tl + 8, zf, 0.0, 1.0, 1.0)):
                o.location = (x, y, zz)
                o.rotation_euler = tuple(v * rot for v in (math.radians(rng.uniform(-10, 10)), 0, rz0)) if rot else (0, 0, 0)
                o.scale = (sxy, sxy, sz)
                o.keyframe_insert("location", frame=f)
                o.keyframe_insert("rotation_euler", frame=f)
                o.keyframe_insert("scale", frame=f)
            for fc in o.animation_data.action.fcurves:
                if fc.data_path == "location" and fc.array_index == 2:
                    for kp in fc.keyframe_points:
                        if abs(kp.co[0] - (tl - fall)) < 0.5:
                            kp.interpolation = "QUAD"
                            kp.easing = "EASE_IN"
        if k == 0:
            EVENTS.append([tl, i])
# у плиток дыры 1 и дальше: ждут сбоку — так же, как плитки дыры 0 в кадре 1

# ---------------- свет и камера ----------------
def area(name, loc, target, size, power, color=(1, 1, 1)):
    d = bpy.data.lights.new(name, "AREA")
    d.size = size
    d.energy = power
    d.color = color
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.03, 0.03, 0.035, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
LIGHTS = [area("key", (-0.8, -0.5, 1.0), (0, 0, 0), 1.4, float(A.get("kpow", "110")), (1.0, 0.95, 0.88)),
          area("fill", (0.6, -0.3, 0.7), (0, 0, 0), 1.0, float(A.get("fpow", "12")), (0.9, 0.95, 1.0)),
          area("back", (0.0, 0.9, 0.5), (0, 0, 0), 1.2, float(A.get("bpow", "40")))]
cd_ = bpy.data.cameras.new("cam")
cd_.lens = float(A.get("lens", "30"))
cd_.sensor_fit = "VERTICAL"
cd_.sensor_height = 24
cd_.dof.use_dof = True
cd_.dof.aperture_fstop = float(A.get("fstop", "8"))
cam = bpy.data.objects.new("cam", cd_)
sc.collection.objects.link(cam)
sc.camera = cam
PITCH = math.radians(float(A.get("pitch_deg", "62")))
DIST = float(A.get("dist", "0.85"))
TY0 = float(A.get("ty0", "0.03"))
GL = int(A.get("glide", "42"))                     # камера стоит, пока дыра закрывается, и плавно переезжает к следующей в конце круга
for f, yy in ((1, TY0), (T + 1 - GL, TY0), (T + 1, TY0 + P)):
    tgt = Vector((0, yy, 0))
    cam.location = tgt + Vector((0, -DIST * math.cos(PITCH), DIST * math.sin(PITCH)))
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd_.dof.focus_distance = DIST
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
    for L in LIGHTS:                          # свет едет с камерой
        if "x0" not in L:
            L["x0"] = tuple(L.location)
        L.location = (L["x0"][0], L["x0"][1] + (yy - TY0), L["x0"][2])
        L.keyframe_insert("location", frame=f)
for ob in [cam] + LIGHTS:
    for fc in ob.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "SINE" if abs(kp.co[0] - (T + 1 - GL)) < 0.5 else "LINEAR"
            kp.easing = "EASE_IN_OUT"

json.dump({"events": EVENTS, "loop": T, "mode": MODE, "n": N}, open(OUT / "events.json", "w"))
if "range" in A:
    s0, e0 = map(int, A["range"].split("-"))
    frames = list(range(s0, min(e0, T) + 1))
else:
    frames = [int(v) for v in A.get("frames", "1").split(",")]
for f in frames:
    sc.frame_set(f)
    sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print("кадр", f, flush=True)
