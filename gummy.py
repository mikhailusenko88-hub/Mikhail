"""Мармеладные мишки играют мелодию (Beautiful Shorts, H87): над каждым мишкой хромированный пресс, на своей ноте пресс мнёт мишку,
мишка-желе (ткань с давлением и внутренними пружинами) сплющивается и пружинит обратно. Нота = мишка (C D E F G — красный…синий).
blender -b -P gummy.py -- name=N [frames=…|range=S-E] [sim=1] [anim=out/<sim>/anim.npz] [res=1080x1920] [samples=32]
sim=1 — физика до конца, запись точек мишек в out/<name>/anim.npz и моментов касаний в events.json; anim= — рендер по записи.
"""
import json
import math
import sys
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "gummy")
W, H = map(int, A.get("res", "540x960").split("x"))
FPS = 30
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)

# мелодия: «Ода к радости» (Бетховен, общественное достояние), две фразы — 30 нот, ступени 0..4 = до ре ми фа соль
MEL = A.get("mel", "2,2,3,4,4,3,2,1,0,0,1,2,2,1,1,2,2,3,4,4,3,2,1,0,0,1,2,1,0,0")
BEATS = A.get("beats", "0,1,2,3,4,5,6,7,8,9,10,11,12,13.5,14,16,17,18,19,20,21,22,23,24,25,26,27,28,29.5,30")
MEL = [int(v) for v in MEL.split(",")]
BEATS = [float(v) for v in BEATS.split(",")]
BPM = float(A.get("bpm", "150"))
F0 = float(A.get("f0", "24"))
HIT = [F0 + b * 60 / BPM * FPS for b in BEATS]            # кадр касания пресса
NF = int(A.get("end", str(int(HIT[-1] + 60))))
NB = 5
COLS = [(0.85, 0.02, 0.04), (1.0, 0.32, 0.0), (1.0, 0.78, 0.02), (0.10, 0.70, 0.08), (0.03, 0.25, 0.95)]
DXX, DY = float(A.get("dx", "0.092")), float(A.get("dy", "0.0"))     # мишки в ряд (dy>0 — по диагонали)


def bpos(i):
    return ((i - (NB - 1) / 2) * DXX, (i - (NB - 1) / 2) * DY)
BH = 0.13                                                  # высота мишки, м

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 32))
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8
sc.cycles.transmission_bounces = 8
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = 100
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, NF
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 94
sc.view_settings.view_transform = "Standard"
try:
    sc.view_settings.look = "Medium High Contrast"
except Exception:
    pass
sc.view_settings.exposure = float(A.get("ev", "-1.2"))


def mat(name, rgb, rough=0.3, metal=0.0, trans=0.0, coat=0.0, sss=0.0, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = 0.05
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.012, 0.006, 0.004)
        b.inputs["Subsurface Scale"].default_value = 1.0
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


# ---------------- мир: пастельный фон, глянцевый стол ----------------
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (*[float(v) for v in A.get("bg", "0.98,0.70,0.80").split(",")], 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = float(A.get("wl", "0.6"))
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0))
floor = bpy.context.active_object
floor.data.materials.append(mat("floor", tuple(float(v) for v in A.get("floorc", "0.95,0.62,0.74").split(",")), rough=0.18, coat=0.7))
floor.modifiers.new("col", "COLLISION")
floor.collision.cloth_friction = 20.0
floor.collision.thickness_outer = 0.002
# задник-циклорама: плавный изгиб пола вверх за мишками
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0.9, 1.5), rotation=(math.radians(90), 0, 0))
bk = bpy.context.active_object
bk.data.materials.append(mat("back", tuple(float(v) for v in A.get("backc", "0.55,0.30,0.45").split(",")), rough=0.6))


rngb = np.random.default_rng(4)
for k in range(46):                                      # мягкие огоньки далеко позади — боке
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=0.012, location=(rngb.uniform(-0.6, 0.6), rngb.uniform(0.7, 0.85), rngb.uniform(0.1, 1.1)))
    bl = bpy.context.active_object
    bl.data.materials.append(mat(f"bk{k}", [(1.0, 0.85, 0.5), (1.0, 0.5, 0.7), (0.6, 0.8, 1.0)][k % 3], emit=12.0))
    bl.visible_shadow = False


# ---------------- мишка: метаболы → сетка → ткань с давлением ----------------
def bear_mesh(name):
    mb = bpy.data.metaballs.new(name + "_mb")
    mb.resolution = 0.004
    mb.render_resolution = 0.004
    mb.threshold = 0.6
    parts = [((0, 0, 0.034), 0.034), ((0, -0.004, 0.056), 0.034), ((0, 0, 0.098), 0.032),          # тело, грудь, голова
             ((-0.024, 0.002, 0.124), 0.014), ((0.024, 0.002, 0.124), 0.014),                          # уши
             ((0, -0.026, 0.091), 0.015),                                                              # мордочка
             ((-0.032, -0.006, 0.062), 0.015), ((0.032, -0.006, 0.062), 0.015),                        # лапки
             ((-0.019, -0.006, 0.014), 0.018), ((0.019, -0.006, 0.014), 0.018)]                        # ножки
    for co, r in parts:
        el = mb.elements.new()
        el.type = "BALL"
        el.co = co
        el.radius = r * 1.35
        el.stiffness = 2.0
    o = bpy.data.objects.new(name + "_mbo", mb)
    sc.collection.objects.link(o)
    for o2 in bpy.context.view_layer.objects:            # иначе convert «запечёт» и ткань у прошлых мишек
        o2.select_set(False)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.convert(target="MESH")
    o = bpy.context.active_object
    rm = o.modifiers.new("rm", "REMESH")
    rm.mode = "VOXEL"
    rm.voxel_size = float(A.get("vox", "0.0065"))
    bpy.ops.object.modifier_apply(modifier="rm")
    bm = bmesh.new()
    bm.from_mesh(o.data)
    zmin = min(v.co.z for v in bm.verts)
    for v in bm.verts:
        v.co.z -= zmin                                  # стоит на полу
    zmax = max(v.co.z for v in bm.verts)
    for v in bm.verts:
        v.co *= BH / zmax
    vol = bm.calc_volume()
    bm.to_mesh(o.data)
    bm.free()
    o.name = name
    for p in o.data.polygons:
        p.use_smooth = True
    return o, vol


BEARS = []
for i in range(NB):
    o, vol = bear_mesh(f"bear{i}")
    o.location = (*bpos(i), 0.0015)
    o.data.materials.append(mat(f"gum{i}", COLS[i], rough=0.10, trans=float(A.get("trans", "0.25")), coat=1.0,
                                sss=float(A.get("sss", "0.5"))))
    vg = o.vertex_groups.new(name="pin")                   # ножки прикреплены к столу: после пресса мишка не падает
    vg.add([v.index for v in o.data.vertices if v.co.z < BH * float(A.get("pinh", "0.06"))], 1.0, "REPLACE")
    md = o.modifiers.new("cloth", "CLOTH")
    s = md.settings
    s.vertex_group_mass = "pin"
    s.quality = int(A.get("cq", "10"))
    s.mass = float(A.get("vm", "0.002"))
    s.air_damping = 0.5
    s.tension_stiffness = s.compression_stiffness = float(A.get("tens", "15"))
    s.shear_stiffness = float(A.get("tens", "15")) * 0.6
    s.bending_stiffness = float(A.get("bend", "0.4"))
    s.tension_damping = s.compression_damping = 4.0
    s.shear_damping = 4.0
    s.time_scale = float(A.get("slow", "0.8"))
    s.use_pressure = True
    s.use_pressure_volume = True
    s.target_volume = vol
    s.pressure_factor = float(A.get("press", "5"))
    try:
        s.use_internal_springs = True
        s.internal_spring_max_length = 0.0
        s.internal_tension_stiffness = float(A.get("itens", "10"))
        s.internal_compression_stiffness = float(A.get("itens", "10"))
    except Exception as e_:
        print("внутренние пружины:", e_)
    md.collision_settings.use_collision = True
    md.collision_settings.distance_min = 0.0015
    md.collision_settings.collision_quality = 4
    md.collision_settings.use_self_collision = False
    md.point_cache.frame_start, md.point_cache.frame_end = 1, NF
    sub = o.modifiers.new("sub", "SUBSURF")
    sub.levels, sub.render_levels = 0, 1
    BEARS.append(o)
print("вершин в мишке:", len(BEARS[0].data.vertices), flush=True)

# ---------------- прессы: хромированный шток и подушка, на своей ноте опускаются ----------------
chrome = mat("chrome", (0.92, 0.93, 0.95), rough=0.08, metal=1.0)
padm = mat("pad", (0.92, 0.93, 0.95), rough=0.25, metal=1.0)
PZ_UP = BH + 0.075                                          # нижняя грань подушки в покое
SQ = float(A.get("squash", "0.42"))                         # до какой высоты (доля мишки) жмёт пресс
PRESS = []
for i in range(NB):
    x, y = bpos(i)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.040, depth=0.014, location=(x, y - 0.002, PZ_UP + 0.008))
    pad = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    pad.data.materials.append(padm)
    bv = pad.modifiers.new("bev", "BEVEL")
    bv.width = 0.003
    bv.segments = 3
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.006, depth=1.0, location=(x, y - 0.002, PZ_UP + 0.016 + 0.5))
    rod = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    rod.data.materials.append(chrome)
    rod.parent = pad
    rod.location = (0, 0, 0.508)
    pad.modifiers.new("col", "COLLISION")
    pad.collision.thickness_outer = 0.002
    pad.collision.cloth_friction = 5.0
    PRESS.append(pad)


def keys_for(i):
    """ключи высоты подушки пресса i по нотам: вниз за 3 кадра до касания, дожим, вверх"""
    out = [(1, PZ_UP)]
    hits = [h for h, m in zip(HIT, MEL) if m == i]
    for k, h in enumerate(hits):
        nxt = hits[k + 1] if k + 1 < len(hits) else 1e9
        fast = nxt - h < 9
        touch = BH + 0.002
        out += [(h - 3, PZ_UP), (h, touch), (h + 2, BH * SQ), (h + (3 if fast else 4), BH * SQ * 1.05),
                (h + (5 if fast else 9), PZ_UP)]
    return out


for i, pad in enumerate(PRESS):
    for f, z in keys_for(i):
        pad.location.z = z + 0.008
        pad.keyframe_insert("location", index=2, frame=max(1, f))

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


area("key", (-0.5, -0.7, 0.9), (0, 0, 0.06), 0.6, float(A.get("kpow", "60")), (1.0, 0.96, 0.92))
area("rim", (0.4, 0.6, 0.5), (0, 0, 0.08), 0.5, float(A.get("rpow", "45")), (0.9, 0.95, 1.0))
area("top", (0.0, -0.1, 1.2), (0, 0, 0.0), 0.8, float(A.get("tpow", "35")))
cd = bpy.data.cameras.new("cam")
cd.lens = float(A.get("lens", "42"))
cd.sensor_fit = "VERTICAL"
cd.sensor_height = 24
cd.dof.use_dof = True
cd.dof.aperture_fstop = float(A.get("fstop", "5.6"))
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
sc.camera = cam
cam.location = (float(A.get("camx", "0.0")), -float(A.get("camd", "1.25")), float(A.get("camz", "0.36")))
tgt = Vector((0, 0.0, float(A.get("tgz", "0.17"))))
cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
cd.dof.focus_distance = (tgt - cam.location).length

# ---------------- расчёт и рендер ----------------
if "range" in A:
    s0, e0 = map(int, A["range"].split("-"))
    frames = list(range(s0, min(e0, NF) + 1))
else:
    frames = [int(x) for x in A.get("frames", "1").split(",")]
want = set(frames)
ANIM = A.get("anim")
if ANIM:
    AN = np.load(ANIM)
    for o in BEARS:
        o.modifiers.remove(o.modifiers["cloth"])
        o.location = (0, 0, 0)
last = NF if ("sim" in A and not ANIM) else max(frames)
rec = {o.name: [] for o in BEARS}
for f in range(1, last + 1):
    if ANIM and f not in want:
        continue
    sc.frame_set(f)
    if ANIM:
        for o in BEARS:
            o.data.vertices.foreach_set("co", AN[o.name][f - 1].astype(np.float32).ravel())
            o.data.update()
    elif "sim" in A:
        dg = bpy.context.evaluated_depsgraph_get()
        for o0 in BEARS:
            o = o0.evaluated_get(dg)
            me = o.to_mesh()
            n = len(o0.data.vertices)
            P = np.empty(len(me.vertices) * 3, np.float32)
            me.vertices.foreach_get("co", P)
            P = P.reshape(-1, 3) @ np.array(o.matrix_world.to_3x3()).T + np.array(o.matrix_world.translation)
            o.to_mesh_clear()
            rec[o0.name].append(P[:n].astype(np.float32))
    if f in want:
        sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
        bpy.ops.render.render(write_still=True)
        print("кадр", f, flush=True)
if "sim" in A and not ANIM:
    np.savez_compressed(OUT / "anim.npz", **{k: np.array(v) for k, v in rec.items()})
json.dump({"hit": HIT, "mel": MEL, "end": NF, "bpm": BPM}, open(OUT / "events.json", "w"))
