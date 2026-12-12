"""«Что будет, если…» (тест форматов «Почему так?», 13.12.2026): сцены voda / kub / dyra / solnce.
blender -b -P esli_bl.py -- name=N topic=voda [frames=a,b|all] [range=S-E] [res=720x1280] [samples=20]
Кадры -> out/<name>/f_XXXX.jpg; подписи-метки -> pts_<S>.json; тексты -> caps.json (для post.py esli).
"""
import bpy
import json
import math
import random
import sys
from pathlib import Path

from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME, TOPIC = A.get("name", "esli"), A.get("topic", "voda")
W, H = map(int, A.get("res", "720x1280").split("x"))
FPS, T_END = 30, 18.0
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)

CAPS = {
    "voda": [(0.0, 3.0, "ЧТО БУДЕТ, ЕСЛИ СОБРАТЬ ВСЮ ВОДУ ЗЕМЛИ В ОДИН ШАР?"),
             (3.2, 7.0, "Океаны покрывают 71% планеты…"),
             (7.2, 11.0, "…но вся вода Земли — шар диаметром всего 1 385 км"),
             (11.2, 15.0, "Это в 2,5 раза меньше Луны"),
             (15.2, 18.0, "Удивил? Пиши в комментариях")],
    "kub": [(0.0, 3.0, "ЧТО БУДЕТ, ЕСЛИ СОБРАТЬ ВСЕХ ЛЮДЕЙ ЗЕМЛИ В ОДИН КУБ?"),
            (3.2, 7.0, "Нас больше 8 миллиардов…"),
            (7.2, 11.0, "…а поместимся в куб со стороной около 800 метров"),
            (11.2, 15.0, "Это почти высота Бурдж-Халифы — 828 м"),
            (15.2, 18.0, "Неожиданно? Пиши в комментариях")],
    "dyra": [(0.0, 3.0, "ЧТО БУДЕТ, ЕСЛИ СЖАТЬ ЗЕМЛЮ?"),
             (3.2, 7.0, "Сжимаем: 12 742 км… 1 000 км… 10 км…"),
             (7.2, 11.0, "…до размера горошины — около 1,8 см"),
             (11.2, 15.0, "И Земля станет чёрной дырой. А Луна будет кружить, как прежде"),
             (15.2, 18.0, "Знал? Пиши в комментариях")],
    "solnce": [(0.0, 3.0, "ЕСЛИ СОЛНЦЕ — ЭТО ФУТБОЛЬНЫЙ МЯЧ…"),
               (3.2, 7.4, "…то Земля — песчинка в 2 мм"),
               (7.6, 11.4, "…и лежит она в 24 метрах от мяча"),
               (11.6, 15.0, "А Нептун — в 700 метрах, далеко за стадионом"),
               (15.2, 18.0, "Космос почти пустой. Удивил? Пиши")],
}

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


def nm(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    return m, m.node_tree, m.node_tree.nodes["Principled BSDF"]


def solid(name, rgb, rough=0.6, metal=0.0, emit=0.0, ecol=None):
    m, nt, b = nm(name)
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*(ecol or rgb), 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def space_world(strength=0.6):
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
    wn.nodes["Background"].inputs["Strength"].default_value = strength


def sky_world(strength=0.25):
    world = bpy.data.worlds.new("w")
    sc.world = world
    world.use_nodes = True
    wn = world.node_tree
    sky = wn.nodes.new("ShaderNodeTexSky")
    sky.sky_type = "NISHITA"
    sky.sun_elevation = math.radians(28)
    sky.sun_rotation = math.radians(200)
    wn.links.new(sky.outputs["Color"], wn.nodes["Background"].inputs["Color"])
    wn.nodes["Background"].inputs["Strength"].default_value = strength


def sun(energy=3.0, rot=(50, 10, -60)):
    bpy.ops.object.light_add(type="SUN", rotation=tuple(math.radians(a) for a in rot))
    bpy.context.active_object.data.energy = energy


def earth(radius, dry_value=None):
    """Земля: материки из шума; океан можно «осушить» (dry_value — узел Value, 0..1)."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=radius)
    e = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    m, nt, b = nm("earth")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.6 * 10 / radius
    nz.inputs["Detail"].default_value = 8
    nz.inputs["Roughness"].default_value = 0.6
    land = nt.nodes.new("ShaderNodeValToRGB")         # суша/океан по высоте шума
    le = land.color_ramp.elements
    le[0].position, le[0].color = 0.535, (0, 0, 0, 1)
    le[1].position, le[1].color = 0.545, (1, 1, 1, 1)
    nt.links.new(nz.outputs["Fac"], land.inputs["Fac"])
    landc = nt.nodes.new("ShaderNodeValToRGB")
    lc = landc.color_ramp.elements
    lc[0].position, lc[0].color = 0.55, (0.10, 0.28, 0.08, 1)
    lc[1].position, lc[1].color = 0.68, (0.38, 0.32, 0.18, 1)
    nt.links.new(nz.outputs["Fac"], landc.inputs["Fac"])
    ocean = nt.nodes.new("ShaderNodeMix")
    ocean.data_type = "RGBA"
    ocean.inputs[6].default_value = (0.02, 0.09, 0.30, 1)
    ocean.inputs[7].default_value = (0.24, 0.22, 0.20, 1)          # дно без воды
    if dry_value is not None:
        nt.links.new(dry_value(nt), ocean.inputs["Factor"])
    else:
        ocean.inputs["Factor"].default_value = 0.0
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(land.outputs["Color"], mix.inputs["Factor"])
    nt.links.new(ocean.outputs[2], mix.inputs[6])
    nt.links.new(landc.outputs["Color"], mix.inputs[7])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.5
    e.data.materials.append(m)
    # атмосфера — тонкая светящаяся оболочка
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=radius * 1.015)
    at = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    ma, nta, ba = nm("atmo")
    ba.inputs["Base Color"].default_value = (0.4, 0.6, 1.0, 1)
    ba.inputs["Alpha"].default_value = 0.12
    ba.inputs["Emission Color"].default_value = (0.35, 0.55, 1.0, 1)
    ba.inputs["Emission Strength"].default_value = 0.25
    at.data.materials.append(ma)
    at.parent = e
    return e


cam_d = bpy.data.cameras.new("cam")
cam_d.lens = 40
cam_d.sensor_fit = "VERTICAL"
cam_d.sensor_height = 36
cam_d.clip_start = 0.0005
cam_d.clip_end = 1e5
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
ANCH = {}            # имя метки -> (функция точки, t0, t1, текст)


def look(pos, target):
    cam.location = pos
    cam.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()


# ---------------- сцены ----------------
def scene_voda():
    space_world()
    sun(3.2, (40, 10, -70))
    R = 10.0
    dry_node = {}

    def dry(nt):
        v = nt.nodes.new("ShaderNodeValue")
        dry_node["v"] = v
        return v.outputs[0]

    e = earth(R, dry)
    rw = R * 1385 / 12742                     # радиус водяного шара в тех же единицах
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=rw)
    ws = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    mw, ntw, bw = nm("water")
    bw.inputs["Base Color"].default_value = (0.05, 0.25, 0.6, 1)
    bw.inputs["Roughness"].default_value = 0.05
    bw.inputs["Transmission Weight"].default_value = 0.7
    bw.inputs["IOR"].default_value = 1.33
    bw.inputs["Emission Color"].default_value = (0.1, 0.35, 0.8, 1)
    bw.inputs["Emission Strength"].default_value = 0.15
    ws.data.materials.append(mw)
    top = Vector((0, -0.35, 0.94)).normalized()
    wc = top * (R + rw)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=R * 3474 / 12742, location=(-24, 30, 6))
    moon = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    moon.data.materials.append(solid("moon", (0.45, 0.44, 0.42), 0.9))
    v = dry_node["v"].outputs[0]
    for f in range(1, sc.frame_end + 1):
        t = (f - 1) / FPS
        u = ease((t - 7.0) / 3.5)
        v.default_value = u
        v.keyframe_insert("default_value", frame=f)
        ws.scale = (max(1e-4, u),) * 3
        ws.location = top * (R + rw * max(1e-4, u))
        ws.keyframe_insert("scale", frame=f)
        ws.keyframe_insert("location", frame=f)
        moon.hide_render = t < 10.8
        moon.keyframe_insert("hide_render", frame=f)
        a = ease((t - 2.5) / 4.0)
        b2 = ease((t - 10.8) / 3.0)
        dist = 13 + (44 - 13) * a + 22 * b2
        az = math.radians(-80 + 20 * t / T_END) + math.radians(35) * b2
        el = math.radians(55 - 25 * a)
        tgt = top * R * (1 - a) + Vector((-8, 10, 2)) * b2
        pos = tgt + Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el))) * dist
        look(pos, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    ANCH["ws"] = (lambda: ws.matrix_world.translation + top * rw * 1.25, 8.6, 18.0, "Вся вода · 1 385 км")
    ANCH["moon"] = (lambda: moon.matrix_world.translation + Vector((0, 0, R * 3474 / 12742 * 1.2)), 11.4, 18.0,
                    "Луна · 3 474 км")
    ANCH["earth"] = (lambda: Vector((0, 0, -R * 1.05)), 11.4, 18.0, "Земля · 12 742 км")


def tower(x, y, h, r, sides=4, mat=None, steps=5):
    for k in range(steps):
        z0, z1 = h * k / steps, h * (k + 1) / steps
        rr0, rr1 = r * (1 - 0.65 * k / steps), r * (1 - 0.65 * (k + 1) / steps)
        bpy.ops.mesh.primitive_cone_add(vertices=sides, radius1=rr0, radius2=rr1, depth=z1 - z0,
                                        location=(x, y, (z0 + z1) / 2))
        bpy.context.active_object.data.materials.append(mat)


def scene_kub():
    sky_world(0.25)
    sun(2.4, (55, 0, -30))
    sc.view_settings.exposure = -1.2
    bpy.ops.mesh.primitive_plane_add(size=20000)
    bpy.context.active_object.data.materials.append(solid("ground", (0.12, 0.18, 0.08), 0.9))
    glass = solid("glass", (0.16, 0.26, 0.38), 0.12, 0.6)
    rnd = random.Random(4)
    for k in range(14):                       # город вокруг
        x, y = rnd.uniform(-900, 1600), rnd.uniform(500, 1600)
        tower(x, y, rnd.uniform(60, 250), rnd.uniform(18, 35), 4, glass, 3)
    tower(1250, 450, 640, 50, 6, glass, 7)    # Бурдж-Халифа
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=8, radius2=0.5, depth=188, location=(1250, 450, 734))
    bpy.context.active_object.data.materials.append(glass)
    # куб из людей: пёстрая «толпа» (ячейки разных цветов)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.5))
    cube = bpy.context.active_object
    bpy.ops.object.transform_apply(location=True, scale=True)
    m, nt, b = nm("crowd")
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 90
    hue = nt.nodes.new("ShaderNodeHueSaturation")
    nt.links.new(vor.outputs["Color"], hue.inputs["Color"])
    hue.inputs["Saturation"].default_value = 1.6
    hue.inputs["Value"].default_value = 0.9
    nt.links.new(hue.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.8
    cube.data.materials.append(m)
    # человек в начале
    man = bpy.data.objects.new("man", None)
    sc.collection.objects.link(man)
    man.location = (-6, -8, 0)
    cl = solid("cloth", (0.08, 0.16, 0.42))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=1.5, location=(-6, -8, 0.75))
    bpy.context.active_object.data.materials.append(cl)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, location=(-6, -8, 1.65))
    bpy.context.active_object.data.materials.append(solid("skin", (0.8, 0.55, 0.42)))
    SIDE = 800.0
    for f in range(1, sc.frame_end + 1):
        t = (f - 1) / FPS
        u = ease((t - 3.5) / 6.5) ** 1.5
        s = max(0.002, SIDE * u)
        cube.scale = (s, s, s)
        cube.location = (0, 25 + s / 2, 0)           # растёт от зрителя вглубь, не накрывает человека
        cube.keyframe_insert("scale", frame=f)
        cube.keyframe_insert("location", frame=f)
        a = ease((t - 2.8) / 7.5)
        b2 = ease((t - 10.8) / 2.5)
        d = math.exp(math.log(9) * (1 - a) + math.log(2900) * a) + 600 * b2
        tgt = Vector((-6 + 6 * a + 600 * b2, -8 + 433 * a, 1.0 + 420 * a))
        pos = tgt + Vector((-0.25, -1, 0.08 + 0.1 * a)).normalized() * d
        look(pos, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    ANCH["man"] = (lambda: Vector((-6, -8, 2.1)), 0.3, 3.4, "Это ты · 1,8 м")
    ANCH["cube"] = (lambda: Vector((0, 25 + cube.scale.z / 2, cube.scale.z * 1.03)), 8.0, 18.0, "8 млрд человек · ~800 м")
    ANCH["burj"] = (lambda: Vector((1250, 450, 840)), 11.2, 18.0, "Бурдж-Халифа · 828 м")


def scene_dyra():
    space_world(0.7)
    sun(3.0, (40, 10, -70))
    R = 10.0
    e = earth(R)
    bh = bpy.data.objects.new("bh", None)
    sc.collection.objects.link(bh)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.6)
    core = bpy.context.active_object
    core.data.materials.append(solid("void", (0, 0, 0), 1.0))
    core.parent = bh
    bpy.ops.mesh.primitive_torus_add(major_radius=1.6, minor_radius=0.45, major_segments=96, minor_segments=24)
    disk = bpy.context.active_object
    disk.scale = (1, 1, 0.12)
    disk.data.materials.append(solid("disk", (1.0, 0.45, 0.08), 0.5, emit=2.2))
    disk.parent = bh
    disk.rotation_euler = (math.radians(12), 0, 0)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.75, minor_radius=0.06, major_segments=96, minor_segments=12)
    ring = bpy.context.active_object
    ring.rotation_euler = (math.radians(90), 0, 0)
    ring.data.materials.append(solid("ring", (1.0, 0.65, 0.3), 0.5, emit=3.0))
    ring.parent = bh
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.35)
    moon = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    moon.data.materials.append(solid("moon", (0.5, 0.49, 0.47), 0.9))
    for f in range(1, sc.frame_end + 1):
        t = (f - 1) / FPS
        u = ease((t - 3.0) / 6.5)
        s = math.exp(math.log(1.0) * (1 - u) + math.log(0.003) * u)
        e.scale = (s, s, s)
        e.hide_render = t > 10.2
        e.keyframe_insert("scale", frame=f)
        e.keyframe_insert("hide_render", frame=f)
        on = t > 10.2
        for o in (bh, core, disk, ring):
            o.hide_render = not on
            o.keyframe_insert("hide_render", frame=f)
        bh.scale = (ease((t - 10.2) / 0.8) + 1e-3,) * 3
        bh.keyframe_insert("scale", frame=f)
        ma = 2 * math.pi * (t - 10.2) / 7.0
        moon.location = (9 * math.cos(ma), 9 * math.sin(ma) * 0.4 + 3, 9 * math.sin(ma) * 0.3)
        moon.hide_render = t < 11.0
        moon.keyframe_insert("location", frame=f)
        moon.keyframe_insert("hide_render", frame=f)
        d = 46 if t < 10.2 else 46 - 30 * ease((t - 10.2) / 2.0)
        az = math.radians(-60 + 15 * t / T_END)
        pos = Vector((math.cos(az) * d, math.sin(az) * d, 0.25 * d))
        look(pos, (0, 0, 0))
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    ANCH["moon"] = (lambda: moon.matrix_world.translation + Vector((0, 0, 0.7)), 11.6, 15.0, "Луна")


def scene_solnce():
    sky_world(0.22)
    sun(2.2, (55, 0, 140))
    sc.view_settings.exposure = -1.0
    bpy.ops.mesh.primitive_plane_add(size=4000)
    bpy.context.active_object.data.materials.append(solid("grass_out", (0.10, 0.16, 0.07), 0.9))
    m, nt, b = nm("field")
    br = nt.nodes.new("ShaderNodeTexBrick")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    br.offset = 0
    br.inputs["Scale"].default_value = 1
    br.inputs["Brick Width"].default_value = 10.5
    br.inputs["Row Height"].default_value = 300
    br.inputs["Mortar Size"].default_value = 0
    br.inputs["Color1"].default_value = (0.09, 0.25, 0.07, 1)
    br.inputs["Color2"].default_value = (0.12, 0.31, 0.09, 1)
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.002))
    fld = bpy.context.active_object
    fld.scale = (105, 68, 1)
    bpy.ops.object.transform_apply(scale=True)
    fld.data.materials.append(m)
    white = solid("line", (0.95, 0.95, 0.95), 0.6)
    for (x, y, sx, sy) in [(0, 34, 105, 0.12), (0, -34, 105, 0.12), (52.5, 0, 0.12, 68), (-52.5, 0, 0.12, 68),
                           (0, 0, 0.12, 68)]:
        bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, 0.004))
        o = bpy.context.active_object
        o.scale = (sx, sy, 1)
        o.data.materials.append(white)
    bpy.ops.mesh.primitive_torus_add(major_radius=9.15, minor_radius=0.06, location=(0, 0, 0.004))
    t = bpy.context.active_object
    t.scale = (1, 1, 0.05)
    t.data.materials.append(white)
    # «Солнце» — мяч 22 см
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.11, location=(0, 0, 0.11))
    sunb = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    sunb.data.materials.append(solid("sunball", (1.0, 0.75, 0.3), 0.4, emit=12.0, ecol=(1.0, 0.7, 0.25)))
    bpy.ops.object.light_add(type="POINT", location=(0, 0, 0.11))
    bpy.context.active_object.data.energy = 40
    bpy.context.active_object.data.color = (1.0, 0.7, 0.35)
    # Земля 2 мм в 23,6 м, Луна 0,5 мм в 6 см от неё
    EX = 23.6
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.001, location=(EX, 0, 0.001))
    ea = bpy.context.active_object
    ea.data.materials.append(solid("earth_s", (0.08, 0.3, 0.85), 0.4, emit=0.4))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.00027, location=(EX + 0.06, 0, 0.00027))
    bpy.context.active_object.data.materials.append(solid("moon_s", (0.7, 0.7, 0.7), 0.6, emit=0.5))
    for f in range(1, sc.frame_end + 1):
        tt = (f - 1) / FPS
        if tt < 3.2:                                  # мяч крупно
            u = ease(tt / 3.2)
            pos, tgt = Vector((-0.9 + 0.3 * u, -0.9, 0.25)), Vector((0, 0, 0.1))
        elif tt < 7.5:                                # к Земле — макро
            u = ease((tt - 3.2) / 4.3)
            pos = Vector((EX - 0.009 - 0.6 * (1 - u), -0.011 - 0.5 * (1 - u), 0.0035 + 0.3 * (1 - u)))
            tgt = Vector((EX, 0, 0.001)) * u + Vector((EX * 0.5, 0, 0.05)) * (1 - u)
        elif tt < 11.5:                               # отъезд: видно и мяч, и Землю
            u = ease((tt - 7.5) / 4.0)
            pos = Vector((EX - 0.009 + 4 * u, -0.011 - 18 * u, 0.0035 + 6 * u))
            tgt = Vector((EX - 11.8 * u, 0, 0.001))
        else:                                         # высоко над стадионом
            u = ease((tt - 11.5) / 3.5)
            pos = Vector((EX + 4 - 16 * u, -18 - 110 * u, 6 + 90 * u))
            tgt = Vector((11.8 - 11.8 * u, 0, 0))
        look(pos, tgt)
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_euler", frame=f)
    ANCH["ball"] = (lambda: Vector((0, 0, 0.3)), 7.8, 18.0, "Солнце · мяч 22 см")
    ANCH["earth"] = (lambda: Vector((EX, 0, 0.004)), 4.8, 18.0, "Земля · 2 мм")


{"voda": scene_voda, "kub": scene_kub, "dyra": scene_dyra, "solnce": scene_solnce}[TOPIC]()

fr = A.get("frames", "all")
if "range" in A:
    s, e = map(int, A["range"].split("-"))
    frames = list(range(s, min(e, sc.frame_end) + 1))
elif fr == "all":
    frames = list(range(1, sc.frame_end + 1))
else:
    frames = [int(x) for x in fr.split(",")]
pts = {}
for f in frames:
    sc.frame_set(f)
    t = (f - 1) / FPS
    pp = {}
    for k, (fn, t0, t1, txt) in ANCH.items():
        if t0 <= t <= t1:
            v = world_to_camera_view(sc, cam, fn())
            if v.z > 0:
                pp[k] = [round(v.x, 4), round(1 - v.y, 4), txt, t0]
    pts[f] = pp
    sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print("кадр", f, flush=True)
(OUT / f"pts_{frames[0]:04d}.json").write_text(json.dumps(pts, ensure_ascii=False), encoding="utf-8")
(OUT / "caps.json").write_text(json.dumps(dict(caps=CAPS[TOPIC], t_end=T_END), ensure_ascii=False), encoding="utf-8")
print("готово", len(frames))
