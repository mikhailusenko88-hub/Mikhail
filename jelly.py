"""«0% vs 50% vs 100% softness» — ёлочные шары разной мягкости катятся по лестнице (Beautiful Shorts, 13.12.2026).
Красный 0% — твёрдый (rigid body, скачет), золотой 50% — мнётся, зелёный 100% — желе (ткань с давлением).
blender -b -P jelly.py -- name=N [frames=1,30,…|all] [range=S-E] [res=1080x1920] [samples=40] [dur=7]
Кадры -> out/<name>/f_XXXX.jpg; центры и «сплющенность» шаров -> out/<name>/track.npz (для звука).
"""
import bpy
import json
import math
import sys
from pathlib import Path

import numpy as np
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "jelly")
W, H = map(int, A.get("res", "1080x1920").split("x"))
FPS = 30
NF = int(float(A.get("dur", "6")) * FPS)
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)
EV = float(A.get("ev", "-1.7"))
LP = float(A.get("lp", "0.55"))
R = float(A.get("r", "0.09"))                # радиус шара, м
LANES = [-0.28, 0.0, 0.28]
NSTEP, STEP_H, STEP_D = 5, 0.12, 0.30
TILT = math.radians(float(A.get("tilt", "11")))   # ступени наклонены к зрителю — шары сами катятся
Z_TOP = NSTEP * STEP_H + 0.02                  # верх лестницы
Y_TOP = 0.75                                   # задний край верхней ступени

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 40))
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, NF
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 94
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = EV
sc.gravity = (0, 0, -9.81)


def mat(name, rgb, rough=0.3, metal=0.0, emit=0.0, trans=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def box(name, x0, x1, y0, y1, z0, z1, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.active_object
    o.name = name
    o.scale = (x1 - x0, y1 - y0, z1 - z0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(m)
    return o


def obstacle(o, rest=0.55, fric=0.5):
    """Препятствие и для твёрдого шара (пассивное тело), и для мягких (столкновение ткани)."""
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.rigidbody.object_add(type="PASSIVE")
    o.rigid_body.collision_shape = "MESH"
    o.rigid_body.restitution = rest
    o.rigid_body.friction = fric
    o.rigid_body.collision_margin = 0.001
    md = o.modifiers.new("col", "COLLISION")
    o.collision.thickness_outer = 0.004
    o.collision.cloth_friction = 4.0
    o.collision.damping = 0.1
    o.select_set(False)


# ---------------- мир и студия (светлая, как у канала) ----------------
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.56, 0.60, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
bpy.ops.rigidbody.world_add()
rbw = sc.rigidbody_world
rbw.point_cache.frame_start, rbw.point_cache.frame_end = 1, NF
rbw.substeps_per_frame = 20
rbw.solver_iterations = 20
TS = float(A.get("slow", "0.5"))               # замедление: спуск ~4 с вместо 2
rbw.time_scale = TS

m_floor = mat("floor", (0.42, 0.44, 0.48), 0.5)
floor = box("floor", -8, 8, -8, 8, -0.2, 0.0, m_floor)     # толстая плита — ничего не проваливается
obstacle(floor, 0.4, 0.6)
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 2.2, 1.5), rotation=(math.radians(90), 0, 0))
wall = bpy.context.active_object
wall.data.materials.append(m_floor)

# лестница: белый мрамор, наклонные ступени, три дорожки, невидимые перегородки
m_step = mat("marble", (0.80, 0.82, 0.86), 0.15, coat=0.5)
for k in range(NSTEP):
    z1 = Z_TOP - 0.02 - k * STEP_H
    y1 = Y_TOP - k * STEP_D
    st = box(f"step{k}", -0.42, 0.42, -STEP_D / 2, STEP_D / 2, -0.5, 0.0, m_step)
    bpy.ops.object.select_all(action="DESELECT")
    st.select_set(True)
    bpy.context.view_layer.objects.active = st
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)   # начало — в центре верхней грани
    st.rotation_euler = (TILT, 0, 0)
    st.location = (0, y1 - (STEP_D / 2) * math.cos(TILT), z1 - (STEP_D / 2) * math.sin(TILT))
    bpy.context.view_layer.update()
    obstacle(st, 0.55, 0.35)
    st.collision.cloth_friction = 0.6
m_glass = mat("acryl", (0.9, 0.95, 1.0), 0.03, trans=1.0)
for x in (-0.42, -0.14, 0.14, 0.42):
    g = box(f"div{x}", x - 0.004, x + 0.004, -1.2, Y_TOP + 0.3, 0.0, Z_TOP + 0.6, m_glass)
    g.visible_camera = False
    g.visible_shadow = False
    obstacle(g, 0.5, 0.2)
    g.collision.cloth_friction = 0.2
curb = box("curb", -0.5, 0.5, -1.25, -1.2, 0.0, 0.25, m_glass)   # невидимый бортик — шары не уезжают из кадра
curb.visible_camera = False
curb.visible_shadow = False
obstacle(curb, 0.3, 0.6)

# ---------------- шары ----------------
gold = mat("gold", (1.0, 0.72, 0.28), 0.22, 1.0)
BALLS = [dict(key="hard", x=LANES[0], col=(0.70, 0.02, 0.03), kind="rigid", label="0%"),
         dict(key="mid", x=LANES[1], col=(0.95, 0.62, 0.12), kind="cloth", t=float(A.get("tm", 12)),
              bend=float(A.get("bm", 2.0)), p=float(A.get("pm", 14.0)), label="50%"),
         dict(key="soft", x=LANES[2], col=(0.03, 0.42, 0.10), kind="cloth", t=float(A.get("ts", 1.5)),
              bend=float(A.get("bs", 0.5)), p=float(A.get("ps", 6.0)), jelly=True, label="100%")]
VMASS, AIR = float(A.get("vm", 0.06)), float(A.get("air", 0.2))
Y0, Z0 = Y_TOP - 0.08, Z_TOP + 0.2             # старт — уже в воздухе над верхней ступенью


def cap_for(parent, cloth, top_idx=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=R * 0.2, depth=R * 0.26)
    c = bpy.context.active_object
    c.data.materials.append(gold)
    bpy.ops.mesh.primitive_torus_add(major_radius=R * 0.1, minor_radius=R * 0.025, location=(0, 0, R * 0.2),
                                     rotation=(math.radians(90), 0, 0))
    lp = bpy.context.active_object
    lp.data.materials.append(gold)
    lp.parent = c
    c.location = parent.location + Vector((0, 0, R * 1.04))
    bpy.context.view_layer.update()
    M = c.matrix_world.copy()
    c.parent = parent
    if cloth:
        c.parent_type = "VERTEX_3"
        c.parent_vertices = top_idx
    bpy.context.view_layer.update()
    c.matrix_world = M                         # та же точка в мире при любом виде привязки
    return c


OBJ = {}
for b in BALLS:
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=18, radius=R, location=(b["x"], Y0, Z0))
    o = bpy.context.active_object
    o.name = b["key"]
    bpy.ops.object.shade_smooth()
    m = (mat(b["key"], b["col"], 0.04, 0.0, trans=0.9, coat=1.0) if b.get("jelly")
         else mat(b["key"], b["col"], 0.12, 0.85, coat=1.0))
    if b.get("jelly"):
        m.node_tree.nodes["Principled BSDF"].inputs["IOR"].default_value = 1.35
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sp.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.90, 0.905
    nt.links.new(sp.outputs["Z"], mr.inputs["Value"])
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    mx.inputs[6].default_value = (*b["col"], 1)
    mx.inputs[7].default_value = (1.0, 0.72, 0.28, 1)
    nt.links.new(mr.outputs["Result"], mx.inputs["Factor"])
    nt.links.new(mx.outputs[2], nt.nodes["Principled BSDF"].inputs["Base Color"])
    band = nt.nodes.new("ShaderNodeMapRange")              # тонкий золотой поясок по экватору
    band.inputs["From Min"].default_value, band.inputs["From Max"].default_value = 0.0, 1.0
    o.data.materials.append(m)
    if b["kind"] == "rigid":
        bpy.ops.rigidbody.object_add(type="ACTIVE")
        o.rigid_body.collision_shape = "SPHERE"
        o.rigid_body.mass = 0.25
        o.rigid_body.restitution = 0.62
        o.rigid_body.friction = 0.45
        o.rigid_body.angular_damping = 0.05
    else:
        md = o.modifiers.new("cloth", "CLOTH")
        s = md.settings
        s.quality = 12
        s.mass = VMASS
        s.air_damping = AIR
        s.tension_stiffness = s.compression_stiffness = b["t"]
        s.shear_stiffness = b["t"] * 0.6
        s.bending_stiffness = b["bend"]
        s.tension_damping = s.compression_damping = 3.0
        s.time_scale = TS
        s.use_pressure = True
        s.uniform_pressure_force = 0.0
        s.use_pressure_volume = True
        s.target_volume = 4 / 3 * math.pi * R ** 3
        s.pressure_factor = b["p"]
        md.collision_settings.use_collision = True
        md.collision_settings.distance_min = 0.003
        md.collision_settings.use_self_collision = False
        md.collision_settings.collision_quality = 4
        md.point_cache.frame_start, md.point_cache.frame_end = 1, NF
        sub = o.modifiers.new("sub", "SUBSURF")
        sub.levels, sub.render_levels = 0, 1          # в расчёте — точки ткани как есть, в рендере — гладко
    OBJ[b["key"]] = o

# ---------------- Рождество: огоньки гирлянды (размыты глубиной резкости) и снег ----------------
rng = np.random.default_rng(5)
warm = [mat(f"bulb{k}", c, 0.5, emit=45.0) for k, c in
        enumerate([(1.0, 0.75, 0.35), (1.0, 0.3, 0.2), (0.3, 1.0, 0.45), (0.4, 0.6, 1.0)])]
for i in range(70):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=0.02,
                                         location=(rng.uniform(-1.4, 1.4), rng.uniform(1.4, 2.1), rng.uniform(0.9, 2.6)))
    bl = bpy.context.active_object
    bl.data.materials.append(warm[i % 4])
    bl.visible_shadow = False
snow = mat("snow", (1, 1, 1), 0.6, emit=0.6)
for i in range(110):
    x, y, z = rng.uniform(-0.75, 0.75), rng.uniform(-0.7, 1.2), rng.uniform(0.0, 1.9)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=rng.uniform(0.0035, 0.007), location=(x, y, z))
    sn = bpy.context.active_object
    sn.data.materials.append(snow)
    sn.visible_shadow = False
    v = rng.uniform(0.08, 0.16)
    dx = rng.uniform(-0.03, 0.03)
    for f in (1, NF):
        t = (f - 1) / FPS
        zz = z - v * t
        sn.location = (x + dx * t + 0.01 * math.sin(3 * t + i), y, zz if zz > 0 else zz + 1.9)
        sn.keyframe_insert("location", frame=f)
    for fc in sn.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"

# ---------------- свет и камера ----------------
def area(name, loc, rot, size, power, color):
    d = bpy.data.lights.new(name, "AREA")
    d.shape = "DISK"
    d.size = size * 1.8
    d.energy = power * LP
    d.color = color
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    o.visible_camera = False
    return o


area("top", (0.05, -0.6, 2.1), (math.radians(25), 0, 0), 0.9, 170, (1.0, 0.95, 0.88))
area("rim", (0.9, 1.2, 1.4), (math.radians(-55), math.radians(35), math.radians(140)), 0.6, 60, (0.55, 0.7, 1.0))
area("fill", (-1.2, -1.0, 0.8), (math.radians(70), 0, math.radians(-50)), 0.7, 80, (1.0, 0.8, 0.7))

cd = bpy.data.cameras.new("cam")
cd.lens = float(A.get("lens", 30))
cd.sensor_fit = "VERTICAL"
cd.sensor_height = 36
cd.dof.use_dof = True
cd.dof.aperture_fstop = 2.4
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
sc.camera = cam
CAM0, CAM1 = Vector((0.0, -1.1, 1.12)), Vector((0.0, -2.2, 0.72))
TGT0, TGT1 = Vector((0, 0.42, 0.48)), Vector((0, -0.98, 0.1))
for f in range(1, NF + 1):
    u = min(1.0, max(0.0, (f - 8) / (NF * 0.6)))   # камера едет вниз вслед за шарами и встаёт к концу
    u = u * u * (3 - 2 * u)
    p = CAM0.lerp(CAM1, u)
    t = TGT0.lerp(TGT1, u)
    cam.location = p
    cam.rotation_euler = (t - p).to_track_quat("-Z", "Y").to_euler()
    cd.dof.focus_distance = (t - p).length
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
    cd.dof.keyframe_insert("focus_distance", frame=f)

# ---------------- расчёт и рендер ----------------
fr = A.get("frames", "all")
if "range" in A:
    s0, e0 = map(int, A["range"].split("-"))
    frames = list(range(s0, min(e0, NF) + 1))
elif fr == "all":
    frames = list(range(1, NF + 1))
else:
    frames = [int(x) for x in fr.split(",")]
want = set(frames)
ANIM = A.get("anim")
if ANIM:                                              # рендер по записи: физику выключить, точки — из файла
    AN = np.load(ANIM)
    for k, b in enumerate(BALLS):
        o = OBJ[b["key"]]
        if b["kind"] == "rigid":
            bpy.context.view_layer.objects.active = o
            bpy.ops.object.select_all(action="DESELECT")
            o.select_set(True)
            bpy.ops.rigidbody.object_remove()
        else:
            o.modifiers.remove(o.modifiers["cloth"])
            o.location = (0, 0, 0)
last = NF if ("sim" in A and not ANIM) else max(frames)
track = np.zeros((NF, len(BALLS), 4), np.float32)     # x, y, z, сплющенность (0 — круглый)
rec = {b["key"]: [] for b in BALLS}
for f in range(1, last + 1):
    if ANIM and f not in want:
        continue
    sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    for k, b in enumerate(BALLS):
        o0 = OBJ[b["key"]]
        if ANIM:
            if b["kind"] == "rigid":
                o0.matrix_world = __import__("mathutils").Matrix(AN[b["key"]][f - 1].tolist())
            else:
                o0.data.vertices.foreach_set("co", AN[b["key"]][f - 1].astype(np.float32).ravel())
                o0.data.update()
            continue
        o = o0.evaluated_get(dg)
        if b["kind"] == "rigid":
            c = o.matrix_world.translation
            track[f - 1, k] = (c.x, c.y, c.z, 0.0)
            rec[b["key"]].append(np.array(o.matrix_world, np.float32))
        else:
            me = o.to_mesh()
            n = len(o0.data.vertices)
            P = np.empty(len(me.vertices) * 3, np.float32)
            me.vertices.foreach_get("co", P)
            P = P.reshape(-1, 3) @ np.array(o.matrix_world.to_3x3()).T + np.array(o.matrix_world.translation)
            o.to_mesh_clear()
            c = P.mean(0)
            ext = P.max(0) - P.min(0)
            track[f - 1, k] = (*c, float(1 - ext[2] / max(ext[0], ext[1], 1e-4)))
            rec[b["key"]].append(P[:n].astype(np.float32))
    if f in want:
        sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
        bpy.ops.render.render(write_still=True)
        print("кадр", f, flush=True)
if "sim" in A and not ANIM:
    np.savez_compressed(OUT / "anim.npz", **{k: np.array(v) for k, v in rec.items()})
if not ANIM:
    np.savez(OUT / "track.npz", track=track[:last], fps=FPS, keys=np.array([b["key"] for b in BALLS]))
# экранные точки подписей «0% / 50% / 100%» (над верхом лестницы) — для сборки
from bpy_extras.object_utils import world_to_camera_view
sc.frame_set(1)
lab = {}
for b in BALLS:
    v = world_to_camera_view(sc, cam, Vector((b["x"], Y_TOP, Z_TOP + 0.42)))
    lab[b["label"]] = [round(v.x, 4), round(1 - v.y, 4)]
(OUT / "labels.json").write_text(json.dumps(lab), encoding="utf-8")
print("готово", len(frames), "кадров; расчёт до", last)
