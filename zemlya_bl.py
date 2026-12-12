"""«Что будет, если…» (формат 3, проба 12.12.2026): прыгнуть в тоннель сквозь Землю.
Земля в разрезе (вырезана четверть): кора, мантия, внешнее и внутреннее ядро; по оси — тоннель, по нему падает светящаяся точка.
Blender 4.2, Cycles CPU. Параметры: frames=all|N,M  range=S-E  res=720x1280  samples=24
"""
import bpy
import json
import math
import sys
from pathlib import Path

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "zemlya")
W, H = map(int, A.get("res", "720x1280").split("x"))
FPS, T_END = 30, 19.0
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)
R = 10.0
T_JUMP, T_ARRIVE = 3.0, 11.0          # прыжок и прибытие на другую сторону (с), дальше — обратно

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 24))
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 3
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, int(T_END * FPS)
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 93
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"


def nodes_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    return m, m.node_tree, m.node_tree.nodes["Principled BSDF"]


def layer_mat(name, rgb, emit):
    m, nt, b = nodes_mat(name)
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = 0.8
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = emit
    # лёгкая «кипящая» неровность цвета слоя
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 3.0
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs["Factor"].default_value = 0.25
    mix.inputs[6].default_value = (*rgb, 1)
    nt.links.new(nz.outputs["Color"], mix.inputs[7])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    return m


def earth_mat():
    m, nt, b = nodes_mat("earth")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.6
    nz.inputs["Detail"].default_value = 8
    nz.inputs["Roughness"].default_value = 0.6
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.50, (0.02, 0.10, 0.32, 1)
    e[1].position, e[1].color = 0.56, (0.10, 0.30, 0.10, 1)
    e.new(0.53).color = (0.03, 0.18, 0.42, 1)
    e.new(0.66).color = (0.36, 0.30, 0.16, 1)
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.55
    return m


def cut(o, cutter):
    md = o.modifiers.new("cut", "BOOLEAN")
    md.operation = "DIFFERENCE"
    md.object = cutter
    md.solver = "EXACT"
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier="cut")
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))


# вырез: четверть x>0, y<0 (к камере)
bpy.ops.mesh.primitive_cube_add(size=1, location=(R, -R, 0), scale=(2 * R, 2 * R, 3 * R))
cutter = bpy.context.active_object
cutter.hide_render = True
cutter.display_type = "WIRE"
bpy.context.view_layer.update()

layers = [  # радиус (доля R), цвет, свечение
    (1.000, None, 0),
    (0.985, (0.42, 0.20, 0.08), 0.0),     # кора/верх мантии
    (0.90, (0.75, 0.22, 0.04), 0.6),      # мантия
    (0.546, (1.00, 0.45, 0.05), 2.0),     # внешнее ядро
    (0.192, (1.00, 0.85, 0.45), 6.0),     # внутреннее ядро
]
for k, (fr, rgb, em) in enumerate(layers):
    cutter.location = (R + 0.03 * k, -R - 0.03 * k, 0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=R * fr)
    s = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    s.data.materials.append(earth_mat() if rgb is None else layer_mat(f"l{k}", rgb, em))
    cut(s, cutter)

# тоннель — по оси z, на ребре выреза
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.12, depth=2 * R + 0.4)
tun = bpy.context.active_object
m, nt, b = nodes_mat("tunnel")
b.inputs["Base Color"].default_value = (0.02, 0.02, 0.03, 1)
b.inputs["Emission Color"].default_value = (0.3, 0.7, 1.0, 1)
b.inputs["Emission Strength"].default_value = 0.6
tun.data.materials.append(m)

# путешественник и его след
m, nt, b = nodes_mat("hero")
b.inputs["Emission Color"].default_value = (0.55, 0.9, 1.0, 1)
b.inputs["Emission Strength"].default_value = 25
hero_mat = m
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28)
hero = bpy.context.active_object
hero.data.materials.append(hero_mat)
TRAIL = 10
trail = []
for k in range(TRAIL):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.26 * (1 - k / TRAIL) + 0.04)
    t = bpy.context.active_object
    mt, ntt, bt = nodes_mat(f"tr{k}")
    bt.inputs["Emission Color"].default_value = (0.4, 0.8, 1.0, 1)
    bt.inputs["Emission Strength"].default_value = 12 * (1 - k / TRAIL)
    t.data.materials.append(mt)
    trail.append(t)

# космос: тёмный фон + звёзды
world = bpy.data.worlds.new("w")
sc.world = world
world.use_nodes = True
wn = world.node_tree
nz = wn.nodes.new("ShaderNodeTexNoise")
nz.inputs["Scale"].default_value = 900
ramp = wn.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position = 0.72
ramp.color_ramp.elements[0].color = (0.0, 0.0, 0.004, 1)
ramp.color_ramp.elements[1].position = 0.76
ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
wn.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
wn.links.new(ramp.outputs["Color"], wn.nodes["Background"].inputs["Color"])
wn.nodes["Background"].inputs["Strength"].default_value = 0.6
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), math.radians(10), math.radians(-60)))
bpy.context.active_object.data.energy = 3.5


# движение: колебание z = R cos(pi (t - T_JUMP)/(T_ARRIVE - T_JUMP)) — как без воздуха (идеальный случай)
def hero_z(t):
    if t < T_JUMP:
        return R + 0.25
    return R * math.cos(math.pi * (t - T_JUMP) / (T_ARRIVE - T_JUMP))


cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 40
cam_d.sensor_fit = "VERTICAL"
cam_d.sensor_height = 36
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam


def smooth(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def cam_pose(t):
    """0–3 с: близко к «дыре» на полюсе; 3–6 с: отъезд на всю Землю; дальше — общий план, лёгкий облёт."""
    az = math.radians(-24 + 8 * t / T_END)
    u = smooth((t - 2.5) / 3.5)
    dist = 7 + (46 - 7) * u
    tz = (R * 0.9) * (1 - u) + 0.0 * u
    el = math.radians(35 * (1 - u) + 12 * u)
    target = Vector((0, 0, tz))
    pos = target + Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el))) * dist
    return pos, target


for f in range(1, sc.frame_end + 1):
    t = (f - 1) / FPS
    z = hero_z(t)
    hero.location = (0, 0, z)
    hero.keyframe_insert("location", frame=f)
    for k, tr in enumerate(trail):
        tr.location = (0, 0, hero_z(max(0.0, t - (k + 1) * 0.04)))
        tr.keyframe_insert("location", frame=f)
    pos, target = cam_pose(t)
    cam.location = pos
    d = target - pos
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)

fr = A.get("frames", "all")
if "range" in A:
    s, e = map(int, A["range"].split("-"))
    frames = list(range(s, e + 1))
elif fr == "all":
    frames = list(range(1, sc.frame_end + 1))
else:
    frames = [int(x) for x in fr.split(",")]
pts = {}
for f in frames:
    sc.frame_set(f)
    v = world_to_camera_view(sc, cam, hero.matrix_world.translation)
    c = world_to_camera_view(sc, cam, Vector((0, 0, 0)))
    pts[f] = dict(hero=[round(v.x, 4), round(1 - v.y, 4)], core=[round(c.x, 4), round(1 - c.y, 4)])
    sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print("кадр", f, flush=True)
(OUT / f"pts_{frames[0]:04d}.json").write_text(json.dumps(pts), encoding="utf-8")
print("готово", len(frames))
