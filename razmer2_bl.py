"""«Сравнение размеров» v2 (тест форматов «Почему так?», 12.12.2026): библиотека объектов + темы.
blender -b -P razmer2_bl.py -- name=N topic=neboskreby [frames=all|a,b] [range=S-E] [res=720x1280] [samples=20]
Объекты встают по очереди («вырастают» из земли), камера держит всё стоящее и отъезжает, когда появляется следующее.
Кадры -> out/<name>/f_XXXX.jpg; подписи -> labels_<S>.json; тексты -> stages.json (для post.py razmer).
"""
import bpy
import json
import math
import random
import sys
from pathlib import Path

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector, noise

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME, TOPIC = A.get("name", "razmer"), A.get("topic", "neboskreby")
W, H = map(int, A.get("res", "720x1280").split("x"))
FPS = 30
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)

# ---------------- темы ----------------
# объект: key, kind, x (центр), w (ширина для кадра), h (высота), label, size, t (с), y (глубина, необязательно)
TOPICS = {
    "akula": dict(env="city", t_end=17.0,
                  hook="НАСКОЛЬКО ОГРОМНА САМАЯ БОЛЬШАЯ ПОДЛОДКА?",
                  fin="Поставь «Акулу» на корму — она выше «Лондонского глаза» и втрое выше Пизанской башни",
                  objs=[dict(key="man", kind="man", x=0, w=2, h=1.8, label="Человек", size="1,8 м", t=0),
                        dict(key="house", kind="house9", x=14, w=20, h=27, label="Девятиэтажка", size="27 м", t=2.2),
                        dict(key="pisa", kind="pisa", x=40.5, w=17, h=56, label="Пизанская башня", size="56 м", t=4.7),
                        dict(key="eye", kind="eye", x=85, y=6, w=54, h=135, label="Колесо «Лондонский глаз»", size="135 м", t=7.2),
                        dict(key="sub", kind="sub", x=135, y=4, w=24, h=173, label="Подлодка «Акула»", size="173 м", t=10.2)]),
    "neboskreby": dict(env="city", t_end=18.0,
                       hook="НАСКОЛЬКО ВЫСОКА САМАЯ ВЫСОКАЯ БАШНЯ МИРА?",
                       fin="Бурдж-Халифа почти вдвое выше Лахта-центра — самого высокого здания Европы",
                       objs=[dict(key="house", kind="house9", x=0, w=20, h=27, label="Девятиэтажка", size="27 м", t=0),
                             dict(key="eiffel", kind="eiffel", x=110, w=125, h=330, label="Эйфелева башня", size="330 м", t=2.4),
                             dict(key="lakhta", kind="lakhta", x=230, w=80, h=462, label="Лахта-центр", size="462 м", t=5.0),
                             dict(key="ostankino", kind="ostankino", x=330, w=70, h=540, label="Останкинская башня", size="540 м", t=7.6),
                             dict(key="burj", kind="burj", x=450, w=110, h=828, label="Бурдж-Халифа", size="828 м", t=10.4)]),
    "giperion": dict(env="forest", t_end=16.0,
                     hook="НАСКОЛЬКО ВЫСОКО САМОЕ ВЫСОКОЕ ДЕРЕВО?",
                     fin="Секвойя «Гиперион» — 116 м: выше 40-этажного дома. Ей около 600–800 лет",
                     objs=[dict(key="man", kind="man", x=0, w=2, h=1.8, label="Человек", size="1,8 м", t=0),
                           dict(key="birch", kind="tree", x=8, w=8, h=20, label="Обычная берёза", size="20 м", t=2.2,
                                p=dict(kind="birch")),
                           dict(key="house", kind="house9", x=26, w=20, h=27, label="Девятиэтажка", size="27 м", t=4.4),
                           dict(key="pisa", kind="pisa", x=52, w=17, h=56, label="Пизанская башня", size="56 м", t=6.6),
                           dict(key="hyp", kind="tree", x=80, w=26, h=116, label="Секвойя «Гиперион»", size="116 м", t=9.0,
                                p=dict(kind="redwood"))]),
    "gory": dict(env="mountains", t_end=18.0,
                 hook="НАСКОЛЬКО ВЫСОК ЭВЕРЕСТ НА САМОМ ДЕЛЕ?",
                 fin="Самолёт летает на 10–11 км — выше Эвереста. Поэтому за бортом −50 °C",
                 objs=[dict(key="burj", kind="burj", x=-3300, w=110, h=828, label="Бурдж-Халифа", size="828 м", t=0),
                       dict(key="elbrus", kind="mountain", x=0, w=5000, h=5642, label="Эльбрус", size="5 642 м", t=2.6,
                            p=dict(r=3100, seed=3)),
                       dict(key="everest", kind="mountain", x=6200, w=6000, h=8849, label="Эверест", size="8 849 м", t=5.6,
                            p=dict(r=4300, seed=7)),
                       dict(key="plane", kind="plane", x=2500, w=2000, h=10600, label="Самолёт", size="10–11 км", t=8.8,
                            p=dict(z=10500))])}

TOPICS["statui"] = dict(env="city", t_end=16.0,
    hook="НАСКОЛЬКО ОГРОМНА САМАЯ ВЫСОКАЯ СТАТУЯ МИРА?",
    fin="Статуя Единства в Индии — 182 м: почти вдвое выше Статуи Свободы",
    objs=[dict(key="man", kind="man", x=0, w=2, h=1.8, label="Человек", size="1,8 м", t=0),
          dict(key="christ", kind="statue", x=12, w=30, h=38, label="Христос-Искупитель", size="38 м", t=2.2,
               p=dict(ped=8, arms="wide", rgb=(0.85, 0.84, 0.80))),
          dict(key="rodina", kind="statue", x=45, w=26, h=85, label="«Родина-мать зовёт!»", size="85 м", t=4.6,
               p=dict(ped=0, arms="up", rgb=(0.72, 0.70, 0.66))),
          dict(key="liberty", kind="statue", x=80, w=30, h=93, label="Статуя Свободы", size="93 м", t=7.0,
               p=dict(ped=47, arms="up", rgb=(0.35, 0.62, 0.52))),
          dict(key="unity", kind="statue", x=130, w=50, h=182, label="Статуя Единства", size="182 м", t=9.4,
               p=dict(ped=0, rgb=(0.45, 0.33, 0.22), metal=0.5))])

# 19.12.2026: темы автомата (банк razmer_bank.py, ключи A_<тема>)
import os
sys.path[:0] = [os.getcwd(), str(Path(__file__).resolve().parent)]
import razmer_bank  # noqa: E402
TOPICS.update(razmer_bank.blender_topics())

T = TOPICS[TOPIC]
OBJS, T_END = T["objs"], T["t_end"]
GROW = 0.8

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 20))
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, int(T_END * FPS)
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 93
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = -1.2


# ---------------- материалы ----------------
def mat(name, rgb, rough=0.6, metal=0.0, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def coords_xyz(nt, swap_walls=False):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    if not swap_walls:
        return tc.outputs["Object"]
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    ad = nt.nodes.new("ShaderNodeMath")
    cb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(tc.outputs["Object"], sp.inputs[0])
    nt.links.new(sp.outputs["X"], ad.inputs[0])
    nt.links.new(sp.outputs["Y"], ad.inputs[1])
    nt.links.new(ad.outputs[0], cb.inputs["X"])
    nt.links.new(sp.outputs["Z"], cb.inputs["Y"])
    return cb.outputs[0]


def windows_mat(name, wall, glass, bw=3.3, rh=3.0, mortar=0.75, glossy=False):
    m = mat(name, wall, 0.25 if glossy else 0.7, 0.3 if glossy else 0.0)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    br = nt.nodes.new("ShaderNodeTexBrick")
    nt.links.new(coords_xyz(nt, True), br.inputs["Vector"])
    br.offset = 0.0
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Brick Width"].default_value = bw
    br.inputs["Row Height"].default_value = rh
    br.inputs["Mortar Size"].default_value = mortar
    br.inputs["Color1"].default_value = (*glass, 1)
    br.inputs["Color2"].default_value = (*[c * 1.15 for c in glass], 1)
    br.inputs["Mortar"].default_value = (*wall, 1)
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    return m


def ground_mat(env):
    m = mat("ground", (0.2, 0.3, 0.15), 0.9)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.004 if env == "mountains" else 0.05
    nz.inputs["Detail"].default_value = 6
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cols = {"city": [(0.10, 0.17, 0.06), (0.16, 0.24, 0.09)], "forest": [(0.07, 0.14, 0.05), (0.13, 0.20, 0.07)],
            "mountains": [(0.17, 0.17, 0.11), (0.22, 0.21, 0.14)]}[env]
    ramp.color_ramp.elements[0].color = (*cols[0], 1)
    ramp.color_ramp.elements[1].color = (*cols[1], 1)
    nt.links.new(coords_xyz(nt), nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    return m


def rock_mat(snow_z):
    """Камень с осыпями, выше snow_z (м) — снег."""
    m = mat("rock", (0.3, 0.27, 0.24), 0.85)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sp.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 0.002
    nz.inputs["Detail"].default_value = 10
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    mz = nt.nodes.new("ShaderNodeMath")
    mz.operation = "MULTIPLY_ADD"
    nt.links.new(nz.outputs["Fac"], mz.inputs[0])
    mz.inputs[1].default_value = 900.0
    nt.links.new(sp.outputs["Z"], mz.inputs[2])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, (0.20, 0.19, 0.13, 1)       # как земля у подножия
    e[1].position, e[1].color = 1.0, (0.92, 0.94, 0.98, 1)       # снег
    e.new(0.20).color = (0.035, 0.03, 0.028, 1)                  # тёмные склоны
    e.new(0.95).color = (0.09, 0.085, 0.08, 1)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = 0.0
    mr.inputs["From Max"].default_value = snow_z + 900
    nt.links.new(mz.outputs[0], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    return m


# ---------------- построители ----------------
def add(fn, parent=None, m=None, smooth=False, **kw):
    fn(**kw)
    o = bpy.context.active_object
    if "scale" in kw:
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if m:
        o.data.materials.append(m)
    if smooth:
        bpy.ops.object.shade_smooth()
    if parent:
        o.parent = parent
    return o


def frustum(parent, m, z0, z1, r0, r1, sides=4, rot=0.0):
    """Усечённая пирамида/конус от z0 до z1."""
    o = add(bpy.ops.mesh.primitive_cone_add, parent, m, vertices=sides, radius1=r0, radius2=r1, depth=z1 - z0,
            location=(0, 0, (z0 + z1) / 2))
    o.rotation_euler = (0, 0, rot)
    return o


def b_man(r, p):
    cloth, skin = mat("cloth", (0.08, 0.16, 0.42), 0.6), mat("skin", (0.80, 0.55, 0.42), 0.5)
    for sx in (-0.1, 0.1):
        add(bpy.ops.mesh.primitive_cylinder_add, r, mat("jeans", (0.06, 0.07, 0.12), 0.7), radius=0.075, depth=0.85,
            location=(sx, 0, 0.425))
    add(bpy.ops.mesh.primitive_cylinder_add, r, cloth, radius=0.19, depth=0.62, location=(0, 0, 1.16), scale=(1, 0.65, 1))
    for sx in (-0.25, 0.25):
        a = add(bpy.ops.mesh.primitive_cylinder_add, r, cloth, radius=0.055, depth=0.62, location=(sx, 0, 1.12))
        a.rotation_euler = (0, math.copysign(0.12, sx), 0)
    add(bpy.ops.mesh.primitive_uv_sphere_add, r, skin, True, radius=0.12, location=(0, 0, 1.64))


def b_statue(r, p):
    """Стилизованная статуя: фигура человека в масштабе (камень/бронза) на постаменте."""
    h, ped = p["h"], p.get("ped", 0.0)
    stone = mat(f"st_{r.name}", p.get("rgb", (0.75, 0.73, 0.68)), 0.7, p.get("metal", 0.0))
    if ped:
        add(bpy.ops.mesh.primitive_cube_add, r, mat(f"ped_{r.name}", (0.55, 0.52, 0.48), 0.8), size=1,
            location=(0, 0, ped / 2), scale=(ped * 0.55, ped * 0.55, ped))
    fig = bpy.data.objects.new(f"fig_{r.name}", None)
    sc.collection.objects.link(fig)
    fig.parent = r
    fig.location = (0, 0, ped)
    k = (h - ped) / 1.76
    fig.scale = (k, k, k)
    for sx in (-0.1, 0.1):
        add(bpy.ops.mesh.primitive_cylinder_add, fig, stone, radius=0.08, depth=0.85, location=(sx, 0, 0.425))
    add(bpy.ops.mesh.primitive_cylinder_add, fig, stone, radius=0.2, depth=0.62, location=(0, 0, 1.16), scale=(1, 0.65, 1))
    if p.get("arms") == "up":                   # рука поднята (факел / меч)
        a = add(bpy.ops.mesh.primitive_cylinder_add, fig, stone, radius=0.055, depth=0.7, location=(0.3, 0, 1.68))
        a.rotation_euler = (0, -0.25, 0)
        add(bpy.ops.mesh.primitive_cylinder_add, fig, stone, radius=0.055, depth=0.62, location=(-0.25, 0, 1.12))
    elif p.get("arms") == "wide":               # руки в стороны
        for sx in (-1, 1):
            a = add(bpy.ops.mesh.primitive_cylinder_add, fig, stone, radius=0.055, depth=0.62, location=(sx * 0.48, 0, 1.38))
            a.rotation_euler = (0, math.radians(90), 0)
    else:
        for sx in (-0.25, 0.25):
            add(bpy.ops.mesh.primitive_cylinder_add, fig, stone, radius=0.055, depth=0.62, location=(sx, 0, 1.12))
    add(bpy.ops.mesh.primitive_uv_sphere_add, fig, stone, True, radius=0.12, location=(0, 0, 1.64))


def b_house9(r, p):
    add(bpy.ops.mesh.primitive_cube_add, r, windows_mat("house", (0.85, 0.82, 0.76), (0.12, 0.18, 0.28)), size=1,
        location=(0, 0, 13.5), scale=(20, 20, 27))
    add(bpy.ops.mesh.primitive_cube_add, r, mat("roof", (0.3, 0.3, 0.32), 0.8), size=1, location=(0, 0, 27.2),
        scale=(20.4, 20.4, 0.5))


def b_pisa(r, p):
    marble = mat("marble", (0.93, 0.91, 0.85), 0.45)
    pt = bpy.data.objects.new("pisa_tilt", None)
    sc.collection.objects.link(pt)
    pt.parent = r
    pt.rotation_euler = (0, math.radians(-4.0), 0)
    add(bpy.ops.mesh.primitive_cylinder_add, pt, marble, vertices=48, radius=7.7, depth=50, location=(0, 0, 25))
    add(bpy.ops.mesh.primitive_cylinder_add, pt, marble, vertices=48, radius=5.2, depth=6, location=(0, 0, 53))
    for k in range(8):
        add(bpy.ops.mesh.primitive_cylinder_add, pt, mat(f"ring{k}", (0.78, 0.75, 0.68), 0.5), vertices=48,
            radius=8.05, depth=0.7, location=(0, 0, 6.5 + k * 6.2))


def b_eye(r, p):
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
        add(bpy.ops.mesh.primitive_uv_sphere_add, ew, mat(f"cap{k}", (0.75, 0.85, 0.95), 0.1), radius=2.0,
            location=(62.5 * math.cos(a), 62.5 * math.sin(a), 0), scale=(1.4, 1.0, 1.0))
    for sx in (-1, 1):
        leg = add(bpy.ops.mesh.primitive_cylinder_add, r, white, vertices=12, radius=1.4, depth=80)
        leg.location = (sx * 14 * math.cos(math.radians(58)), sx * 14 * math.sin(math.radians(58)) + 18, 37)
        leg.rotation_euler = (math.radians(-14), sx * math.radians(10), math.radians(58))


def b_sub(r, p):
    hull, red = mat("hull", (0.035, 0.04, 0.045), 0.35, 0.2), mat("red", (0.45, 0.05, 0.04), 0.5)
    add(bpy.ops.mesh.primitive_cone_add, r, hull, vertices=64, radius1=3.0, radius2=11.5, depth=25, location=(0, 0, 12.5))
    add(bpy.ops.mesh.primitive_cylinder_add, r, hull, vertices=64, radius=11.5, depth=136.5, location=(0, 0, 93.25))
    add(bpy.ops.mesh.primitive_uv_sphere_add, r, hull, True, segments=64, ring_count=32, radius=11.5, location=(0, 0, 161.5))
    add(bpy.ops.mesh.primitive_cylinder_add, r, red, vertices=64, radius=11.6, depth=4, location=(0, 0, 30))
    add(bpy.ops.mesh.primitive_cube_add, r, hull, size=1, location=(0, -14, 118), scale=(6.5, 8, 30))
    for k in range(4):
        f = add(bpy.ops.mesh.primitive_cube_add, r, hull, size=1, location=(0, 0, 10), scale=(30, 1.0, 10))
        f.rotation_euler = (0, 0, k * math.pi / 4)


def b_eiffel(r, p):
    iron = mat("iron", (0.30, 0.20, 0.13), 0.6, 0.4)
    # четыре опоры сходятся к первому этажу (57 м), дальше — сужающийся ствол до 276 м и шпиль до 330
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = add(bpy.ops.mesh.primitive_cube_add, r, iron, size=1, scale=(9, 9, 62))
            leg.location = (sx * 44, sy * 44, 29)
            leg.rotation_euler = (math.radians(sy * 20), math.radians(-sx * 20), 0)
    add(bpy.ops.mesh.primitive_cube_add, r, iron, size=1, location=(0, 0, 57), scale=(72, 72, 4))
    frustum(r, iron, 57, 116, 38, 24, rot=math.pi / 4)
    add(bpy.ops.mesh.primitive_cube_add, r, iron, size=1, location=(0, 0, 116), scale=(42, 42, 3))
    frustum(r, iron, 116, 276, 22, 7, rot=math.pi / 4)
    add(bpy.ops.mesh.primitive_cube_add, r, iron, size=1, location=(0, 0, 276), scale=(14, 14, 4))
    frustum(r, iron, 278, 330, 3.5, 0.6, sides=8)


def b_lakhta(r, p):
    glass = windows_mat("lakhta", (0.55, 0.65, 0.75), (0.25, 0.38, 0.52), bw=4, rh=4.2, mortar=0.5, glossy=True)
    # пятигранная «игла» с закруткой: стопка коротких усечённых пирамид с поворотом
    n = 24
    for k in range(n):
        z0, z1 = 462 * k / n, 462 * (k + 1) / n
        rr = lambda z: 38 * (1 - z / 462) ** 0.85 + 1.2
        frustum(r, glass, z0, z1, rr(z0), rr(z1), sides=5, rot=math.radians(90 * k / n))


def b_ostankino(r, p):
    concrete = mat("ostank", (0.82, 0.80, 0.76), 0.6)
    red = mat("ostank_r", (0.6, 0.08, 0.06), 0.5)
    for k in range(10):                       # «ноги» основания
        a = 2 * math.pi * k / 10
        leg = add(bpy.ops.mesh.primitive_cube_add, r, concrete, size=1, scale=(4, 8, 66))
        leg.location = (17 * math.cos(a), 17 * math.sin(a), 30)
        leg.rotation_euler = (0, math.radians(-14), a)
    frustum(r, concrete, 60, 385, 9.5, 4.0, sides=32)
    add(bpy.ops.mesh.primitive_cylinder_add, r, concrete, vertices=32, radius=9, depth=12, location=(0, 0, 335))
    frustum(r, red, 385, 540, 2.4, 0.5, sides=12)


def b_burj(r, p):
    glass = windows_mat("burj", (0.70, 0.74, 0.78), (0.30, 0.38, 0.46), bw=4, rh=4, mortar=0.45, glossy=True)
    tiers = [(0, 160, 34), (160, 300, 28), (300, 420, 22), (420, 520, 17), (520, 600, 12), (600, 640, 8)]
    for z0, z1, rad in tiers:
        frustum(r, glass, z0, z1, rad, rad * 0.86, sides=6)
        for k in range(3):                    # «лепестки» Y-образного плана
            a = 2 * math.pi * k / 3
            o = frustum(r, glass, z0, z1 - (z1 - z0) * 0.25, rad * 0.55, rad * 0.4, sides=6)
            o.location = (rad * 0.9 * math.cos(a), rad * 0.9 * math.sin(a), (z0 + z1 - (z1 - z0) * 0.25) / 2)
    frustum(r, glass, 640, 828, 6, 0.4, sides=8)


def b_tree(r, p):
    kind = p.get("kind", "redwood")
    h = 116 if kind == "redwood" else 20
    bark = mat(f"bark_{kind}", (0.32, 0.14, 0.08) if kind == "redwood" else (0.85, 0.83, 0.78), 0.9)
    leaf = mat(f"leaf_{kind}", (0.05, 0.16, 0.05) if kind == "redwood" else (0.18, 0.32, 0.08), 0.8)
    if kind == "redwood":
        frustum(r, bark, 0, h * 0.97, 4.8, 0.5, sides=24)
        rnd = random.Random(5)
        for k in range(26):                   # узкая коническая крона в верхних 60 %
            z = h * (0.4 + 0.58 * k / 26)
            rad = 9 * (1 - (z - h * 0.4) / (h * 0.62)) + 2
            add(bpy.ops.mesh.primitive_ico_sphere_add, r, leaf, True, subdivisions=2, radius=rad,
                location=(rnd.uniform(-1.5, 1.5), rnd.uniform(-1.5, 1.5), z), scale=(1, 1, 0.55))
    else:
        frustum(r, bark, 0, 14, 0.35, 0.15, sides=12)
        rnd = random.Random(2)
        for k in range(9):
            add(bpy.ops.mesh.primitive_ico_sphere_add, r, leaf, True, subdivisions=2, radius=rnd.uniform(2.2, 3.4),
                location=(rnd.uniform(-1.8, 1.8), rnd.uniform(-1.8, 1.8), rnd.uniform(9, 17.5)))


def b_mountain(r, p):
    h, rad, seed = p["h"], p["r"], p.get("seed", 1)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=420, y_subdivisions=420, size=rad * 2.05)   # 16.12: гладче склоны
    o = bpy.context.active_object
    for v in o.data.vertices:
        x, y = v.co.x, v.co.y
        d = math.hypot(x, y) / rad
        base = max(0.0, 1 - d) ** 1.35
        n = noise.fractal(Vector((x / rad * 3 + seed * 10, y / rad * 3, seed)), 0.6, 2.2, 6)
        ridge = 1 - abs(noise.noise(Vector((x / rad * 1.6, y / rad * 1.6, seed * 3.1))))
        n2 = noise.fractal(Vector((x / rad * 14, y / rad * 14, seed + 5)), 0.55, 2.0, 5)
        zz = h * base * (0.70 + 0.30 * ridge) + h * 0.14 * n * base + h * 0.025 * n2 * base ** 0.5
        v.co.z = zz if zz > 1.0 else -5.0          # плоские края — под землю (без мерцания)
    o.data.update()
    o.data.materials.append(rock_mat(h * p.get("snow", 0.62)))
    bpy.ops.object.shade_smooth()
    o.parent = r


def b_plane(r, p):
    white = mat("plane", (0.92, 0.93, 0.95), 0.3, 0.2)
    z = p["z"]
    add(bpy.ops.mesh.primitive_cylinder_add, r, white, vertices=24, radius=3.2, depth=70, location=(0, 0, z),
        rotation=(0, math.radians(90), 0))
    add(bpy.ops.mesh.primitive_cube_add, r, white, size=1, location=(4, 0, z), scale=(10, 64, 0.8))
    add(bpy.ops.mesh.primitive_cube_add, r, white, size=1, location=(-32, 0, z + 6), scale=(8, 1, 12))
    trail = mat("trail", (1, 1, 1), 0.5, emit=0.6)
    add(bpy.ops.mesh.primitive_cylinder_add, r, trail, vertices=12, radius=14, depth=6000, location=(-3035, 0, z),
        rotation=(0, math.radians(90), 0))



# ---------------- построители автомата (19.12.2026) ----------------
def b_tower(r, p):
    """Небоскрёб: ярусы-усечённые призмы (sides, r, top — доля радиуса наверху, twist — закрутка, °), шпиль spire м."""
    h, sp = p["h"], p.get("spire", 0)
    body = h - sp
    m = windows_mat(f"tw_{r.name}", p.get("wall", (0.70, 0.74, 0.78)), p.get("glass", (0.30, 0.38, 0.46)),
                    bw=4, rh=4, mortar=0.45, glossy=True)
    rb, rt, n = p["r"], p["r"] * p.get("top", 0.6), max(1, p.get("tiers", 1))
    for k in range(n):
        z0, z1 = body * k / n, body * (k + 1) / n
        ra, rz = rb + (rt - rb) * k / n, rb + (rt - rb) * (k + 1) / n
        frustum(r, m, z0, z1, ra, rz * (0.94 if n > 1 else 1.0), sides=p.get("sides", 4),
                rot=math.radians(45 * (p.get("sides", 4) == 4) + p.get("twist", 0) * k / n))
    if sp:
        frustum(r, mat(f"sp_{r.name}", (0.82, 0.82, 0.84), 0.3, 0.7), body, h, max(rt * 0.22, 0.8), 0.25, sides=8)


def b_tvtower(r, p):
    """Телебашня: ствол shaft·h, «тарелка» на pod·h (gold — золотой шар, как у «Байтерека»), антенна до верха."""
    h, rad = p["h"], p["r"]
    conc, red = mat(f"tv_{r.name}", (0.82, 0.80, 0.76), 0.55), mat(f"tvr_{r.name}", (0.62, 0.10, 0.08), 0.5)
    sh = h * p.get("shaft", 0.75)
    frustum(r, conc, 0, sh, rad * 1.6, rad * 0.8, sides=32)
    pz = h * p.get("pod", 0.6)
    if p.get("gold"):
        add(bpy.ops.mesh.primitive_uv_sphere_add, r, mat(f"gold_{r.name}", (0.95, 0.70, 0.25), 0.25, 1.0), True,
            radius=p.get("podr", rad * 3), location=(0, 0, pz))
        for k in range(8):
            a = 2 * math.pi * k / 8
            s = add(bpy.ops.mesh.primitive_cylinder_add, r, conc, vertices=8, radius=rad * 0.25, depth=pz * 0.4,
                    location=(rad * 1.2 * math.cos(a), rad * 1.2 * math.sin(a), pz * 0.78))
            s.rotation_euler = (0, 0.25 * math.cos(a), 0)
        return
    pr = p.get("podr", rad * 2.6)
    add(bpy.ops.mesh.primitive_cylinder_add, r, conc, vertices=48, radius=pr, depth=h * 0.035, location=(0, 0, pz))
    add(bpy.ops.mesh.primitive_cylinder_add, r, windows_mat(f"tvw_{r.name}", (0.8, 0.8, 0.8), (0.2, 0.3, 0.4)),
        vertices=48, radius=pr * 0.85, depth=h * 0.02, location=(0, 0, pz + h * 0.027))
    frustum(r, red, sh, h, rad * 0.45, 0.25, sides=12)


def b_rocket(r, p):
    """Ракета: корпус, обтекатель, у «Союза» — четыре боковых блока; style: soyuz / saturn / steel."""
    h, rad, st = p["h"], p["r"], p.get("style", "saturn")
    body = mat(f"rk_{r.name}", (0.75, 0.76, 0.78) if st == "steel" else (0.93, 0.93, 0.92), 0.3, 0.9 if st == "steel" else 0.0)
    dark = mat(f"rkd_{r.name}", (0.05, 0.05, 0.06), 0.5)
    nose = 0.16 * h if st != "steel" else 0.10 * h
    add(bpy.ops.mesh.primitive_cylinder_add, r, body, vertices=40, radius=rad, depth=h - nose, location=(0, 0, (h - nose) / 2))
    add(bpy.ops.mesh.primitive_cone_add, r, body, vertices=40, radius1=rad, radius2=rad * 0.15, depth=nose,
        location=(0, 0, h - nose / 2))
    if st == "saturn":
        for z in (0.18, 0.47, 0.70):
            add(bpy.ops.mesh.primitive_cylinder_add, r, dark, vertices=40, radius=rad * 1.01, depth=h * 0.03, location=(0, 0, h * z))
    if st == "steel":
        for z in (0.33, 0.40):
            add(bpy.ops.mesh.primitive_cylinder_add, r, dark, vertices=40, radius=rad * 1.01, depth=h * 0.012, location=(0, 0, h * z))
        for k in range(2):
            f = add(bpy.ops.mesh.primitive_cube_add, r, body, size=1, location=(0, 0, h * 0.86), scale=(rad * 3.2, 0.4, h * 0.06))
            f.rotation_euler = (0, 0, k * math.pi / 2)
    for k in range(p.get("boosters", 0)):
        a = 2 * math.pi * k / p["boosters"]
        o = add(bpy.ops.mesh.primitive_cone_add, r, body, vertices=24, radius1=rad * 0.9, radius2=rad * 0.35, depth=h * 0.42,
                location=(rad * 1.55 * math.cos(a), rad * 1.55 * math.sin(a), h * 0.21))
        add(bpy.ops.mesh.primitive_cylinder_add, r, dark, vertices=24, radius=rad * 0.92, depth=h * 0.02,
            location=(rad * 1.55 * math.cos(a), rad * 1.55 * math.sin(a), h * 0.02))


def b_pyramid(r, p):
    h = p["h"]
    half = p.get("base", h * 1.65) / 2
    sand = mat(f"py_{r.name}", (0.78, 0.64, 0.42), 0.85)
    frustum(r, sand, 0, h, half * math.sqrt(2), 0.4, sides=4, rot=math.pi / 4)


def b_ship(r, p):
    """Корабль, поставленный на корму: корпус, нос вверх, красная подводная часть, белые надстройки."""
    h, bm, st = p["h"], p["beam"], p.get("style", "cruise")
    hullc = (0.04, 0.04, 0.05) if st == "titanic" else (0.92, 0.93, 0.95)
    hull, red = mat(f"sh_{r.name}", hullc, 0.4), mat(f"shr_{r.name}", (0.55, 0.08, 0.06), 0.5)
    hb = h * 0.9
    add(bpy.ops.mesh.primitive_cube_add, r, hull, size=1, location=(0, 0, hb / 2), scale=(bm, bm * 0.55, hb))
    bow = add(bpy.ops.mesh.primitive_cone_add, r, hull, vertices=4, radius1=bm * 0.62, radius2=0.3, depth=h - hb,
              location=(0, 0, hb + (h - hb) / 2))
    bow.rotation_euler = (0, 0, math.pi / 4)
    add(bpy.ops.mesh.primitive_cube_add, r, red, size=1, location=(bm * 0.40, 0, hb / 2), scale=(bm * 0.22, bm * 0.56, hb * 0.98))
    sup = windows_mat(f"sw_{r.name}", (0.95, 0.95, 0.95), (0.15, 0.25, 0.38), bw=3, rh=3, mortar=0.6)
    add(bpy.ops.mesh.primitive_cube_add, r, sup, size=1, location=(-bm * 0.62, 0, h * 0.45),
        scale=(bm * (0.35 if st == "titanic" else 0.6), bm * 0.45, h * (0.45 if st == "titanic" else 0.7)))
    if st == "titanic":
        for k in range(4):
            add(bpy.ops.mesh.primitive_cylinder_add, r, mat(f"fu{k}_{r.name}", (0.85, 0.55, 0.15), 0.5), vertices=16,
                radius=bm * 0.16, depth=bm * 0.5, location=(-bm * 0.95, 0, h * (0.28 + 0.12 * k)), rotation=(0, math.radians(90), 0))


def b_wheel(r, p):
    """Колесо обозрения любого роста — «Лондонский глаз» (135 м) в масштабе."""
    e = bpy.data.objects.new(f"wsc_{r.name}", None)
    sc.collection.objects.link(e)
    e.parent = r
    k = p["h"] / 135
    e.scale = (k, k, k)
    b_eye(e, p)


def b_chimney(r, p):
    """Дымовая труба: бетон снизу, красно-белые пояса в верхней трети."""
    h, rb, rt = p["h"], p["r"], p.get("rt", p["r"] * 0.4)
    conc = mat(f"ch_{r.name}", (0.70, 0.69, 0.66), 0.7)
    red, white = mat(f"chr_{r.name}", (0.65, 0.08, 0.06), 0.6), mat(f"chw_{r.name}", (0.92, 0.92, 0.90), 0.6)
    z0 = h * 0.62
    frustum(r, conc, 0, z0, rb, rb + (rt - rb) * 0.62, sides=40)
    n = 7
    for k in range(n):
        za, zb = z0 + (h - z0) * k / n, z0 + (h - z0) * (k + 1) / n
        ra, rbb = rb + (rt - rb) * za / h, rb + (rt - rb) * zb / h
        frustum(r, red if k % 2 == 0 else white, za, zb, ra, rbb, sides=40)


def b_flag(r, p):
    """Флагшток с полотнищем: stripes — цвета горизонтальных полос сверху вниз."""
    h, fw = p["h"], p["fw"]
    fh = fw * 0.66
    pole = mat(f"fp_{r.name}", (0.85, 0.85, 0.87), 0.3, 0.8)
    frustum(r, pole, 0, h, max(1.2, h * 0.012), max(0.5, h * 0.005), sides=16)
    cols = p.get("stripes", [(0.8, 0.1, 0.1)])
    for k, c in enumerate(cols):
        sh = fh / len(cols)
        add(bpy.ops.mesh.primitive_cube_add, r, mat(f"fl{k}_{r.name}", c, 0.7), size=1,
            location=(fw / 2 + 1, 0, h - 1 - sh * (k + 0.5)), scale=(fw, 0.3, sh))


def b_snowman(r, p):
    h = p["h"]
    snow = mat(f"sn_{r.name}", (0.94, 0.96, 0.99), 0.6)
    r1, r2, r3 = 0.19 * h, 0.13 * h, 0.09 * h
    z1, z2 = r1, 2 * r1 + r2 * 0.75
    z3 = z2 + r2 * 0.8 + r3 * 0.8
    for z, rr in ((z1, r1), (z2, r2), (z3, r3)):
        add(bpy.ops.mesh.primitive_uv_sphere_add, r, snow, True, segments=48, ring_count=24, radius=rr, location=(0, 0, z))
    hat_h = h - (z3 + r3 * 0.85)
    blk = mat(f"snb_{r.name}", (0.03, 0.03, 0.03), 0.5)
    add(bpy.ops.mesh.primitive_cylinder_add, r, blk, vertices=32, radius=r3 * 0.7, depth=max(hat_h, 0.5),
        location=(0, 0, z3 + r3 * 0.85 + hat_h / 2))
    add(bpy.ops.mesh.primitive_cylinder_add, r, blk, vertices=32, radius=r3 * 1.0, depth=r3 * 0.08, location=(0, 0, z3 + r3 * 0.8))
    add(bpy.ops.mesh.primitive_cone_add, r, mat(f"snc_{r.name}", (0.95, 0.45, 0.08), 0.5), vertices=16, radius1=r3 * 0.16,
        radius2=0.01, depth=r3 * 0.9, location=(0, -r3 * 1.3, z3), rotation=(math.radians(90), 0, 0))
    for sx in (-1, 1):
        add(bpy.ops.mesh.primitive_uv_sphere_add, r, blk, True, radius=r3 * 0.1, location=(sx * r3 * 0.35, -r3 * 0.88, z3 + r3 * 0.3))
    add(bpy.ops.mesh.primitive_torus_add, r, mat(f"sns_{r.name}", (0.75, 0.08, 0.08), 0.8), major_radius=r2 * 0.78,
        minor_radius=r2 * 0.14, location=(0, 0, z2 + r2 * 0.68))


def b_cliff(r, p):
    """Скала с водопадом: каменный уступ cw шириной и струя воды ww шириной по фасаду."""
    h, cw, ww = p["h"], p["cw"], p.get("ww", p["cw"] * 0.2)
    rock = rock_mat(h * 5)
    add(bpy.ops.mesh.primitive_cube_add, r, rock, size=1, location=(0, cw * 0.3, h / 2), scale=(cw, cw * 0.6, h))
    water = mat(f"wf_{r.name}", (0.85, 0.92, 0.98), 0.2, emit=0.15)
    add(bpy.ops.mesh.primitive_cube_add, r, water, size=1, location=(0, -0.6, h / 2), scale=(ww, 1.0, h))
    add(bpy.ops.mesh.primitive_uv_sphere_add, r, mat(f"wm_{r.name}", (0.95, 0.97, 1.0), 0.3, emit=0.1), True,
        radius=min(ww * 0.5, h * 0.5), location=(0, -ww * 0.3, 0), scale=(1.2, 0.8, 0.45))


BUILD = dict(statue=b_statue, man=b_man, house9=b_house9, pisa=b_pisa, eye=b_eye, sub=b_sub, eiffel=b_eiffel, lakhta=b_lakhta,
             ostankino=b_ostankino, burj=b_burj, tree=b_tree, mountain=b_mountain, plane=b_plane,
             tower=b_tower, tvtower=b_tvtower, rocket=b_rocket, pyramid=b_pyramid, ship=b_ship, wheel=b_wheel,
             chimney=b_chimney, flag=b_flag, snowman=b_snowman, cliff=b_cliff)

# ---------------- сцена ----------------
env = T["env"]
gsize = 300000 if env == "mountains" else 8000
add(bpy.ops.mesh.primitive_plane_add, None, ground_mat(env), size=gsize)
world = bpy.data.worlds.new("w")
sc.world = world
world.use_nodes = True
wn = world.node_tree
sky = wn.nodes.new("ShaderNodeTexSky")
sky.sky_type = "NISHITA"
sky.sun_elevation = math.radians(30)
sky.sun_rotation = math.radians(200)
sky.altitude = 0
wn.links.new(sky.outputs["Color"], wn.nodes["Background"].inputs["Color"])
wn.nodes["Background"].inputs["Strength"].default_value = 0.25
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(55), 0, math.radians(-30)))
sun = bpy.context.active_object
sun.data.energy = 2.4
sun.data.angle = math.radians(1.5)

R = {}
for ob in OBJS:
    e = bpy.data.objects.new(ob["key"], None)
    sc.collection.objects.link(e)
    e.location = (ob["x"], ob.get("y", 0), 0)
    p = dict(ob.get("p", {}))
    p.setdefault("h", ob["h"])
    BUILD[ob["kind"]](e, p)
    R[ob["key"]] = e
    if env == "city" and ob["kind"] not in ("man",):
        pass


def ease(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


for ob in OBJS:
    o = R[ob["key"]]
    f0 = 1 + int(ob["t"] * FPS)
    if ob["kind"] == "plane":                  # самолёт не растёт, а влетает
        for f in range(1, sc.frame_end + 1):
            u = ease((f - f0) / (2.0 * FPS))
            o.location = (ob["x"] - 6000 * (1 - u), 0, 0)
            o.keyframe_insert("location", frame=f)
    else:
        for f in range(max(1, f0 - 1), f0 + int(GROW * FPS) + 2):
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

# ---------------- камера ----------------
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 35
cam_d.sensor_fit = "VERTICAL"
cam_d.sensor_height = 36
cam_d.clip_end = 1e6
cam_d.clip_start = 0.05
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
VF = 2 * math.atan(18 / 35)
HF = 2 * math.atan(18 * W / H / 35)


def frame_for(k):
    vis = OBJS[:k + 1]
    x0 = min(o["x"] - o["w"] / 2 for o in vis)
    x1 = max(o["x"] + o["w"] / 2 for o in vis)
    h = max(o["h"] for o in vis)
    if k == 0 and OBJS[0]["kind"] == "man":
        x0, x1, h = -1.3, 1.3, 2.4
    pad = (x1 - x0) * 0.16   # 16.12 Михаил: «слишком близко, Бурдж-Халифу не видно» — шире, чтобы крайние ориентиры и их подписи были в кадре
    x0, x1 = x0 - pad, x1 + pad
    d = max((x1 - x0) / 2 / math.tan(HF / 2), h / (2 * math.tan(VF / 2)) / 0.60)
    vis_h = 2 * d * math.tan(VF / 2)
    return Vector(((x0 + x1) / 2, -d, vis_h * 0.42))


keys = [(0.0, frame_for(0))]
for k in range(1, len(OBJS)):
    keys += [(OBJS[k]["t"], frame_for(k - 1)), (OBJS[k]["t"] + 1.5, frame_for(k))]
keys.append((T_END, frame_for(len(OBJS) - 1)))


def cam_at(t):
    for (ta, pa), (tb, pb) in zip(keys, keys[1:]):
        if ta <= t <= tb:
            u = (t - ta) / max(1e-6, tb - ta)
            u = u * u * (3 - 2 * u)
            d = math.exp(math.log(-pa.y) * (1 - u) + math.log(-pb.y) * u)
            zr = math.exp(math.log(pa.z) * (1 - u) + math.log(pb.z) * u)
            return Vector((pa.x + (pb.x - pa.x) * u, -d, zr))
    return keys[-1][1]


for f in range(1, sc.frame_end + 1):
    cam.location = cam_at((f - 1) / FPS)
    cam.rotation_euler = (math.radians(88), 0, 0)
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)

# ---------------- рендер ----------------
fr = A.get("frames", "all")
if "range" in A:
    s, e = map(int, A["range"].split("-"))
    frames = list(range(s, min(e, sc.frame_end) + 1))
elif fr == "all":
    frames = list(range(1, sc.frame_end + 1))
else:
    frames = [int(x) for x in fr.split(",")]
labels = {}
for f in frames:
    sc.frame_set(f)
    pts = {}
    for ob in OBJS:
        top = R[ob["key"]].matrix_world.translation.copy()
        top.z = ob.get("p", {}).get("z", ob["h"]) + ob["h"] * 0.02
        v = world_to_camera_view(sc, cam, top)
        pts[ob["key"]] = [round(v.x, 4), round(1 - v.y, 4), round(R[ob["key"]].scale.z, 3)]
    labels[f] = pts
    sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print("кадр", f, flush=True)
(OUT / f"labels_{frames[0]:04d}.json").write_text(json.dumps(labels), encoding="utf-8")
(OUT / "stages.json").write_text(json.dumps(dict(
    stages=[dict(key=o["key"], label=o["label"], size=o["size"], t=o["t"]) for o in OBJS],
    fps=FPS, t_end=T_END, hook=T["hook"], fin=T["fin"]), ensure_ascii=False), encoding="utf-8")
print("готово", len(frames))
