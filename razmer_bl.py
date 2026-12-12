"""«Сравнение размеров» (формат 2, проба 12.12.2026): объекты в настоящем масштабе встают по очереди, камера отъезжает.
Blender 4.2, Cycles CPU. Параметры: frames=all|N,M,...  range=S-E  res=720x1280  samples=24
Кадры -> out/<name>/f_XXXX.jpg, экранные точки подписей -> out/<name>/labels_<S>.json
Тема пробы — подлодка «Акула» (проект 941, 173 м), поставленная вертикально.
"""
import bpy
import json
import math
import sys
from pathlib import Path

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "razmer")
W, H = map(int, A.get("res", "720x1280").split("x"))
SAMPLES = int(A.get("samples", 24))
FPS = 30
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)

# объект: имя, правый край по x (для кадра), высота, время появления (с)
STAGES = [
    dict(key="man", label="Человек", size="1,8 м", x0=-1.0, x1=1.0, h=1.8, t=0.0),
    dict(key="house", label="Девятиэтажка", size="27 м", x0=4, x1=24, h=27, t=2.2),
    dict(key="pisa", label="Пизанская башня", size="56 м", x0=32, x1=49, h=56, t=4.7),
    dict(key="eye", label="Колесо «Лондонский глаз»", size="135 м", x0=58, x1=112, h=135, t=7.2),
    dict(key="sub", label="Подлодка «Акула»", size="173 м", x0=123, x1=147, h=173, t=10.2),
]
T_END = 17.0
GROW = 0.7          # сек на «вырастание» объекта

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, int(T_END * FPS)
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 93
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = -1.3


def mat(name, rgb, rough=0.6, metal=0.0, tex=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if tex:
        tex(nt, b)
    return m


def windows(nt, b):
    """Окна девятиэтажки: кирпичная текстура — «кирпич» = окно, «раствор» = стена."""
    br = nt.nodes.new("ShaderNodeTexBrick")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    ad = nt.nodes.new("ShaderNodeMath")
    cb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(tc.outputs["Object"], sp.inputs[0])
    nt.links.new(sp.outputs["X"], ad.inputs[0])
    nt.links.new(sp.outputs["Y"], ad.inputs[1])
    nt.links.new(ad.outputs[0], cb.inputs["X"])          # стены: (x + y, z) — окна рядами по этажам
    nt.links.new(sp.outputs["Z"], cb.inputs["Y"])
    nt.links.new(cb.outputs[0], br.inputs["Vector"])
    br.offset = 0.0
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Brick Width"].default_value = 3.3
    br.inputs["Row Height"].default_value = 3.0
    br.inputs["Mortar Size"].default_value = 0.75
    br.inputs["Color1"].default_value = (0.10, 0.16, 0.26, 1)
    br.inputs["Color2"].default_value = (0.16, 0.24, 0.36, 1)
    br.inputs["Mortar"].default_value = (0.86, 0.84, 0.80, 1)
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])


def ground_grid(nt, b):
    br = nt.nodes.new("ShaderNodeTexBrick")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    br.offset = 0.0
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Brick Width"].default_value = 10.0
    br.inputs["Row Height"].default_value = 10.0
    br.inputs["Mortar Size"].default_value = 0.12
    br.inputs["Mortar Smooth"].default_value = 0.3
    br.inputs["Color1"].default_value = (0.16, 0.24, 0.12, 1)
    br.inputs["Color2"].default_value = (0.15, 0.23, 0.11, 1)
    br.inputs["Mortar"].default_value = (0.30, 0.36, 0.26, 1)
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])


def add(fn, parent=None, m=None, **kw):
    fn(**kw)
    o = bpy.context.active_object
    if "scale" in kw:
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if m:
        o.data.materials.append(m)
    if parent:
        o.parent = parent
    bpy.ops.object.shade_smooth() if fn in (bpy.ops.mesh.primitive_uv_sphere_add,) else None
    return o


def root(key, x, y=0.0):
    e = bpy.data.objects.new(key, None)
    sc.collection.objects.link(e)
    e.location = (x, y, 0)
    return e


# ---------- земля, небо, солнце ----------
g = add(bpy.ops.mesh.primitive_plane_add, size=6000, m=mat("ground", (0.5, 0.5, 0.5), 0.9, tex=ground_grid))
world = bpy.data.worlds.new("w")
sc.world = world
world.use_nodes = True
wn = world.node_tree
sky = wn.nodes.new("ShaderNodeTexSky")
sky.sky_type = "NISHITA"
sky.sun_elevation = math.radians(32)
sky.sun_rotation = math.radians(200)
sky.air_density = 1.2
sky.dust_density = 1.5
wn.links.new(sky.outputs["Color"], wn.nodes["Background"].inputs["Color"])
wn.nodes["Background"].inputs["Strength"].default_value = 0.25
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(55), 0, math.radians(-30)))
sun = bpy.context.active_object
sun.data.energy = 2.2
sun.data.angle = math.radians(1.5)

# ---------- объекты ----------
R = {}
r = R["man"] = root("man", 0)
skin = mat("man", (0.85, 0.30, 0.12), 0.5)
add(bpy.ops.mesh.primitive_cylinder_add, r, skin, radius=0.2, depth=1.5, location=(0, 0, 0.75))
add(bpy.ops.mesh.primitive_uv_sphere_add, r, skin, radius=0.14, location=(0, 0, 1.66))

r = R["house"] = root("house", 14)
add(bpy.ops.mesh.primitive_cube_add, r, mat("house", (0.8, 0.8, 0.8), 0.7, tex=windows), size=1, location=(0, 0, 13.5),
    scale=(20, 20, 27))
add(bpy.ops.mesh.primitive_cube_add, r, mat("roof", (0.35, 0.35, 0.36), 0.8), size=1, location=(0, 0, 27.2),
    scale=(20.4, 20.4, 0.5))

r = R["pisa"] = root("pisa", 40.5)
marble = mat("marble", (0.93, 0.91, 0.85), 0.45)
pt = bpy.data.objects.new("pisa_tilt", None)
sc.collection.objects.link(pt)
pt.parent = r
pt.rotation_euler = (0, math.radians(-4.0), 0)
add(bpy.ops.mesh.primitive_cylinder_add, pt, marble, vertices=48, radius=7.7, depth=50, location=(0, 0, 25))
add(bpy.ops.mesh.primitive_cylinder_add, pt, marble, vertices=48, radius=5.2, depth=6, location=(0, 0, 53))
for k in range(8):
    add(bpy.ops.mesh.primitive_cylinder_add, pt, mat(f"ring{k}", (0.80, 0.77, 0.70), 0.5), vertices=48,
        radius=8.05, depth=0.7, location=(0, 0, 6.5 + k * 6.2))

r = R["eye"] = root("eye", 85, 6)
white = mat("eye", (0.92, 0.93, 0.95), 0.35, 0.3)
ew = bpy.data.objects.new("eye_wheel", None)
sc.collection.objects.link(ew)
ew.parent = r
ew.location = (0, 0, 75)
ew.rotation_euler = (math.radians(90), 0, math.radians(58))
add(bpy.ops.mesh.primitive_torus_add, ew, white, major_radius=60, minor_radius=1.1, major_segments=128, minor_segments=12)
add(bpy.ops.mesh.primitive_torus_add, ew, white, major_radius=57, minor_radius=0.5, major_segments=128, minor_segments=8)
add(bpy.ops.mesh.primitive_uv_sphere_add, ew, white, radius=3.0)
for k in range(32):
    a = 2 * math.pi * k / 32
    s = add(bpy.ops.mesh.primitive_cylinder_add, ew, white, vertices=6, radius=0.18, depth=58,
            location=(29 * math.cos(a), 29 * math.sin(a), 0))
    s.rotation_euler = (0, math.radians(90), a)
    c = add(bpy.ops.mesh.primitive_uv_sphere_add, ew, mat(f"cap{k}", (0.75, 0.85, 0.95), 0.1, 0.0), radius=2.0,
            location=(62.5 * math.cos(a), 62.5 * math.sin(a), 0), scale=(1.4, 1.0, 1.0))
for sx in (-1, 1):
    leg = add(bpy.ops.mesh.primitive_cylinder_add, r, white, vertices=12, radius=1.4, depth=80)
    leg.location = (sx * 14 * math.cos(math.radians(58)), sx * 14 * math.sin(math.radians(58)) + 18, 37)
    leg.rotation_euler = (math.radians(-14), sx * math.radians(10), math.radians(58))

r = R["sub"] = root("sub", 135, 4)
hull = mat("hull", (0.035, 0.04, 0.045), 0.35, 0.2)
red = mat("red", (0.45, 0.05, 0.04), 0.5)
add(bpy.ops.mesh.primitive_cone_add, r, hull, vertices=64, radius1=3.0, radius2=11.5, depth=25, location=(0, 0, 12.5))
add(bpy.ops.mesh.primitive_cylinder_add, r, hull, vertices=64, radius=11.5, depth=136.5, location=(0, 0, 93.25))
add(bpy.ops.mesh.primitive_uv_sphere_add, r, hull, segments=64, ring_count=32, radius=11.5, location=(0, 0, 161.5))
add(bpy.ops.mesh.primitive_cylinder_add, r, red, vertices=64, radius=11.6, depth=4, location=(0, 0, 30))
add(bpy.ops.mesh.primitive_cube_add, r, hull, size=1, location=(0, -14, 118), scale=(6.5, 8, 30))
for k in range(4):
    f = add(bpy.ops.mesh.primitive_cube_add, r, hull, size=1, location=(0, 0, 10), scale=(30, 1.0, 10))
    f.rotation_euler = (0, 0, k * math.pi / 4)

# ---------- анимация: объект «вырастает» из земли ----------
def ease(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


for st in STAGES:
    o = R[st["key"]]
    f0 = 1 + int(st["t"] * FPS)
    for f in range(f0 - 1, f0 + int(GROW * FPS) + 2):
        u = ease((f - f0) / (GROW * FPS))
        o.scale = (1, 1, max(0.0001, u))
        o.keyframe_insert("scale", frame=f)
    if f0 > 2:
        o.scale = (1, 1, 0.0001)
        o.keyframe_insert("scale", frame=1)
    for ch in [o] + list(o.children_recursive):
        ch.hide_render = f0 > 2
        ch.keyframe_insert("hide_render", frame=1)
        ch.hide_render = False
        ch.keyframe_insert("hide_render", frame=max(2, f0))

# ---------- камера: держит в кадре всё, что уже стоит ----------
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 35
cam_d.sensor_fit = "VERTICAL"
cam_d.sensor_height = 36
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
VF = 2 * math.atan(18 / 35)
HF = 2 * math.atan(18 * W / H / 35)


def frame_for(st):
    x0, x1, h = -2.0, st["x1"] + 3, st["h"]
    if st["key"] == "man":
        x0, x1, h = -1.3, 1.3, 2.4
    wid = x1 - x0
    d = max(wid / 2 / math.tan(HF / 2) * 1.08, h / (2 * math.tan(VF / 2)) / 0.70)
    vis = 2 * d * math.tan(VF / 2)
    return Vector(((x0 + x1) / 2, -d, vis * 0.42))


# камера стоит на текущем объекте и отъезжает, только когда появляется следующий (1,4 с)
keys = [(0.0, frame_for(STAGES[0]))]
for a, b in zip(STAGES, STAGES[1:]):
    keys += [(b["t"], frame_for(a)), (b["t"] + 1.4, frame_for(b))]
keys.append((T_END, frame_for(STAGES[-1])))


def cam_at(t):
    for (ta, pa), (tb, pb) in zip(keys, keys[1:]):
        if ta <= t <= tb:
            u = (t - ta) / max(1e-6, tb - ta)
            u = u * u * (3 - 2 * u)
            # расстояние — по логарифму, чтобы отъезд был ровным на глаз
            d = math.exp(math.log(-pa.y) * (1 - u) + math.log(-pb.y) * u)
            return Vector((pa.x + (pb.x - pa.x) * u, -d, pa.z + (pb.z - pa.z) * u))
    return keys[-1][1]


for f in range(1, sc.frame_end + 1):
    p = cam_at((f - 1) / FPS)
    cam.location = p
    cam.rotation_euler = (math.radians(88), 0, 0)
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
cam_d.clip_end = 20000

# ---------- рендер ----------
fr = A.get("frames", "all")
if "range" in A:
    s, e = map(int, A["range"].split("-"))
    frames = list(range(s, e + 1))
elif fr == "all":
    frames = list(range(1, sc.frame_end + 1))
else:
    frames = [int(x) for x in fr.split(",")]

TOPS = {"man": (0, 0, 2.0), "house": (14, 0, 28), "pisa": (42, 0, 57), "eye": (85, 6, 136), "sub": (135, 4, 174)}
labels = {}
for f in frames:
    sc.frame_set(f)
    pts = {}
    for st in STAGES:
        v = world_to_camera_view(sc, cam, Vector(TOPS[st["key"]]))
        pts[st["key"]] = [round(v.x, 4), round(1 - v.y, 4), round(R[st["key"]].scale.z, 3)]
    labels[f] = pts
    sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print("кадр", f, flush=True)
(OUT / f"labels_{frames[0]:04d}.json").write_text(json.dumps(labels), encoding="utf-8")
(OUT / "stages.json").write_text(json.dumps(dict(stages=STAGES, fps=FPS, t_end=T_END), ensure_ascii=False), encoding="utf-8")
print("готово", len(frames))
