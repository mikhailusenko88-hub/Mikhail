"""Marble music (Beautiful Shorts, H92). Стеклянные шарики катятся по спирали к центру чёрного стеклянного диска;
у каждого шарика своя нота (класс высоты), своя дорожка-рукав и свой цвет. На каждую ноту мелодии шарик этой ноты
перекатывается через стеклянную клавишу — клавиша вспыхивает и звенит. В конце все шарики падают в лунку в центре.
Без физики: путь — спираль Архимеда с постоянной скоростью шарика (к центру крутится всё быстрее, как в «воронке»).
blender -b -P marble.py -- name=N mel=tools/mm_elise.json [frames=…|range=S-E] [res=1080x1920] [samples=16]
"""
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "mm")
W, H = map(int, A.get("res", "540x960").split("x"))
FPS = int(A.get("fps", "30"))
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)
MEL = json.load(open(A.get("mel", "tools/mm_elise.json")))
SPB = float(A.get("spb", MEL["spb"]))
T0 = float(A.get("t0", "1.0"))                         # первая нота
NOTES = [(T0 + b * SPB, m) for b, m in MEL["notes"]]
T_END = NOTES[-1][0] + float(A.get("tail", "0.7"))     # шарики доходят до лунки
T_DROP = T_END + 0.05
DROPS = []
DUR = T_DROP + float(A.get("hold", "1.6"))
NF = int(math.ceil(DUR * FPS))

if "range" in A and A.get("one") != "1":              # каждый кадр — своим процессом Blender
    s0, e0 = map(int, A["range"].split("-"))
    e0 = min(e0, NF)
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

PCS = sorted({m % 12 for _, m in NOTES})               # классы высот → рукава
K = len(PCS)
R0 = float(A.get("r0", "0.36"))
R_END = float(A.get("rend", "0.075"))
TURNS = float(A.get("turns", "0.95"))
TH_E = 2 * math.pi * TURNS
B = (R0 - R_END) / TH_E
LEN = R0 * TH_E - B * TH_E ** 2 / 2
V = LEN / (T_END - 0.0)                                # шарики стартуют с края в кадре 1
RM = float(A.get("rm", "0.017"))
HOLE = float(A.get("hole", "0.042"))


def theta(t):
    t = min(max(t, 0.0), T_END)
    return (R0 - math.sqrt(max(R0 * R0 - 2 * B * V * t, 0.0))) / B


def pos(k, th):
    r = R0 - B * th
    a = 2 * math.pi * k / K + th
    return Vector((r * math.cos(a), r * math.sin(a), 0.0)), r, a


def tangent(k, th):
    r = R0 - B * th
    a = 2 * math.pi * k / K + th
    v = Vector((-B * math.cos(a) - r * math.sin(a), -B * math.sin(a) + r * math.cos(a), 0.0))
    return v.normalized()


sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 16))
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = float(A.get("noise", "0.03"))
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.cycles.transmission_bounces = 6
sc.cycles.caustics_reflective = False
sc.cycles.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = 100
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, NF
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 94
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = A.get("look", "AgX - Punchy")
except Exception:
    pass
sc.view_settings.exposure = float(A.get("ev", "0"))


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
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = emit
    return m, b


def hsv(h, s=0.85, v=1.0):
    import colorsys
    return colorsys.hsv_to_rgb(h % 1.0, s, v)


THEME = A.get("theme", "rainbow")
if THEME == "gold":                                    # новогодняя: золото и шампанское
    GOLDS = [(1.0, 0.72, 0.25), (0.82, 0.86, 0.95), (1.0, 0.88, 0.62), (1.0, 0.55, 0.45), (0.95, 0.95, 0.85), (1.0, 0.80, 0.40), (0.75, 0.80, 1.0), (1.0, 0.65, 0.30)]
    COLS = [GOLDS[i % len(GOLDS)] for i in range(K)]          # золото, серебро, шампанское, розовое золото
    DISK_COL, RING_COL = (0.006, 0.005, 0.008), (1.0, 0.75, 0.30)
else:
    COLS = [hsv(i / K * 0.85) for i in range(K)]
    DISK_COL, RING_COL = (0.004, 0.004, 0.007), (0.9, 0.9, 1.0)

# ---------------- диск с лункой ----------------
RD = R0 + 0.06
bpy.ops.mesh.primitive_cylinder_add(vertices=192, radius=RD, depth=0.03, location=(0, 0, -0.015))
disk = bpy.context.active_object
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=HOLE, depth=0.2, location=(0, 0, 0))
cut = bpy.context.active_object
bo = disk.modifiers.new("hole", "BOOLEAN")
bo.operation = "DIFFERENCE"
bo.object = cut
cut.hide_render = True
cut.hide_viewport = True
bv = disk.modifiers.new("bev", "BEVEL")
bv.width = 0.004
bv.segments = 4
bv.limit_method = "ANGLE"
m_disk, b_disk = mat("disk", DISK_COL, rough=0.04, coat=1.0)
disk.data.materials.append(m_disk)
try:
    bpy.ops.object.shade_smooth_by_angle(angle=0.6)
except Exception:
    pass
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=HOLE + 0.002, depth=0.004, location=(0, 0, -0.03))
bpy.context.active_object.data.materials.append(mat("holebot", (0, 0, 0), rough=1.0)[0])
bpy.ops.mesh.primitive_torus_add(major_radius=HOLE + 0.004, minor_radius=0.0025, major_segments=96, minor_segments=12, location=(0, 0, 0.0005))
ring = bpy.context.active_object
m_ring, b_ring = mat("ring", RING_COL, rough=0.15, metal=1.0, emit=0.6)
ring.data.materials.append(m_ring)
bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(major_radius=RD - 0.004, minor_radius=0.003, major_segments=256, minor_segments=12, location=(0, 0, 0.0))
rim = bpy.context.active_object
rim.data.materials.append(mat("rim", RING_COL, rough=0.15, metal=1.0, emit=0.15)[0])
bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -0.031))
bpy.context.active_object.data.materials.append(mat("floor", (0.003, 0.003, 0.004), rough=0.6)[0])

# ---------------- дорожки ----------------
for k in range(K):
    cu = bpy.data.curves.new(f"trk{k}", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 0.0011
    cu.bevel_resolution = 2
    sp = cu.splines.new("POLY")
    n = 400
    sp.points.add(n - 1)
    for i in range(n):
        th = TH_E * i / (n - 1)
        p, r, a = pos(k, th)
        sp.points[i].co = (p.x, p.y, 0.0005, 1)
    ob = bpy.data.objects.new(f"trk{k}", cu)
    sc.collection.objects.link(ob)
    ob.data.materials.append(mat(f"trkm{k}", COLS[k], rough=0.3, emit=float(A.get("trk_emit", "0.9")))[0])

# ---------------- клавиши ----------------
KEYS = []
for j, (t, m) in enumerate(NOTES):
    k = PCS.index(m % 12)
    th = theta(t)
    p, r, a = pos(k, th)
    tg = tangent(k, th)
    oct_ = (m - 60) / 12.0
    ln = float(A.get("klen", "0.030")) * (1.15 - 0.2 * oct_)        # ниже нота — длиннее клавиша
    bpy.ops.mesh.primitive_cube_add(size=1, location=(p.x, p.y, 0.003))
    key = bpy.context.active_object
    key.scale = (ln, 0.012, 0.006)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    kb = key.modifiers.new("bev", "BEVEL")
    kb.width = 0.0018
    kb.segments = 3
    key.rotation_euler = (0, 0, math.atan2(tg.y, tg.x) + math.pi / 2)
    mk, bk = mat(f"key{j}", COLS[k], rough=0.08, coat=1.0, emit=float(A.get("key_idle", "1.0")))
    key.data.materials.append(mk)
    em = bk.inputs["Emission Strength"]
    f0 = t * FPS + 1
    KI = float(A.get("key_idle", "1.0"))
    for f, v in ((1, KI), (f0 - 1, KI), (f0, 14.0), (f0 + 6, 4.0), (f0 + 24, KI * 1.6)):
        em.default_value = v
        em.keyframe_insert("default_value", frame=f)
    for f, z in ((1, 0.003), (f0 - 1, 0.003), (f0 + 1, 0.0008), (f0 + 5, 0.003)):
        key.location.z = z
        key.keyframe_insert("location", index=2, frame=f)
    KEYS.append(dict(t=t, m=m, k=k))

# ---------------- шарики ----------------
key_times = {k: [n["t"] for n in KEYS if n["k"] == k] for k in range(K)}
MARB = []
for k in range(K):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=RM)
    mb = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    mb.data.materials.append(mat(f"marb{k}", (0.95, 0.97, 1.0), rough=0.0, trans=1.0, ior=1.52)[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=RM * 0.62)
    core = bpy.context.active_object
    core.scale = (1.0, 0.28, 1.0)                     # «кошачий глаз» внутри — видно, что шарик катится
    bpy.ops.object.shade_smooth()
    core.data.materials.append(mat(f"core{k}", COLS[k], rough=0.3, emit=float(A.get("core_emit", "2.5")))[0])
    core.parent = mb
    mb.rotation_mode = "QUATERNION"
    q = Quaternion()
    prev = None
    for f in range(1, NF + 1):
        t = (f - 1) / FPS
        if t <= T_END:
            th = theta(t)
            p, r, a = pos(k, th)
            z = RM
            for tk in key_times[k]:                   # перекат через клавишу: горбик
                d = (t - tk) * FPS
                if -2.5 < d < 2.5:
                    z += 0.0058 * math.cos(d / 2.5 * math.pi / 2) ** 2
        else:                                         # по очереди к центру и вниз в лунку
            p0, r, a = pos(k, TH_E)
            tk0 = T_END + k * float(A.get("dstag", "0.09"))
            u = min(1.0, max(0.0, (t - tk0) / 0.22))
            p = p0 * (1 - u * u * (3 - 2 * u))
            z = RM - 0.08 * max(0.0, (t - tk0 - 0.12) / 0.28) ** 2
        loc = Vector((p.x, p.y, z))
        if prev is not None:
            d = loc - prev
            dist = Vector((d.x, d.y, 0)).length
            if dist > 1e-7:
                axis = Vector((0, 0, 1)).cross(Vector((d.x, d.y, 0))).normalized()
                q = Quaternion(axis, dist / RM) @ q
        mb.location = loc
        mb.rotation_quaternion = q
        mb.keyframe_insert("location", frame=f)
        mb.keyframe_insert("rotation_quaternion", frame=f)
        prev = loc
    MARB.append(mb)
for f, v in ((1, 0.6), (int(T_DROP * FPS), 0.6), (int(T_DROP * FPS) + 6, 8.0), (int(T_DROP * FPS) + 30, 1.5)):
    b_ring.inputs["Emission Strength"].default_value = v
    b_ring.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)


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
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.004, 0.006, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
area("key", (-1.2, -0.6, 0.5), (0, 0, 0), 0.6, float(A.get("kpow", "25")))
area("rim", (0.9, 1.0, 0.35), (0, 0, 0), 0.6, float(A.get("rpow", "30")), (0.8, 0.85, 1.0))
cdd = bpy.data.cameras.new("cam")
cdd.lens = float(A.get("lens", "24"))
cdd.sensor_fit = "VERTICAL"
cdd.sensor_height = 24
cdd.dof.use_dof = True
cdd.dof.aperture_fstop = float(A.get("fstop", "11"))
cam = bpy.data.objects.new("cam", cdd)
sc.collection.objects.link(cam)
sc.camera = cam
PITCH = math.radians(float(A.get("pitch", "68")))
DIST = float(A.get("dist", "1.6"))
TZ = float(A.get("tz", "-0.03"))
SPIN = math.radians(float(A.get("spin", "-18")))       # камера медленно облетает диск
for f in (1, NF):
    u = (f - 1) / max(1, NF - 1)
    az = -math.pi / 2 + SPIN * u
    cam.location = Vector((DIST * math.cos(PITCH) * math.cos(az), DIST * math.cos(PITCH) * math.sin(az), DIST * math.sin(PITCH) + TZ))
    cam.rotation_euler = (Vector((0, 0, TZ)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cdd.dof.focus_distance = DIST
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = "LINEAR"

json.dump({"notes": [[n["t"], n["m"], n["k"]] for n in KEYS], "bass": [[T0 + b * SPB, m] for b, m in MEL.get("bass", [])],
           "drop": T_DROP, "drops": [T_END + k * float(A.get("dstag", "0.09")) + 0.25 for k in range(K)], "dur": DUR, "nf": NF, "fps": FPS, "K": K, "name": MEL.get("name", "")}, open(OUT / "events.json", "w"))
if "range" in A:
    s0, e0 = map(int, A["range"].split("-"))
    frames = list(range(s0, min(e0, NF) + 1))
else:
    frames = [int(v) for v in A.get("frames", "1").split(",")]
for f in frames:
    sc.frame_set(f)
    sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print("кадр", f, flush=True)
