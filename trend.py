"""trend.py — новые форматы Beautiful Shorts (24.12.2026): mode=domino | pendulum | galton.
Запуск в GitHub Actions как ornament.py: blender -b -P trend.py -- name=<имя> mode=… [frames=1,100 | range=a-b] res=WxH samples=N
Физика считается каждый раз с 1-го кадра (детерминированно), поэтому чистовым частям не нужен anim.npz.
Каждый прогон пишет out/<имя>/events.json — события для звука (падения костяшек, удары о гвоздики, проходы маятников).
"""
import colorsys
import json
import math
import os
import sys

import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
A = dict(a.split("=", 1) for a in argv if "=" in a)
NAME = A.get("name", "test")
OUT = os.path.join("out", NAME)
os.makedirs(OUT, exist_ok=True)
MODE = A.get("mode", "domino")
W, H = [int(v) for v in A.get("res", "540x960").split("x")]
END = int(A.get("end", "300"))
if "range" in A:
    a_, b_ = [int(v) for v in A["range"].split("-")]
    FR = list(range(a_, b_ + 1))
else:
    FR = [int(v) for v in A.get("frames", "1").split(",")]
RNG = np.random.default_rng(int(A.get("seed", "7")))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", "24"))
sc.cycles.use_denoising = True
try:
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
sc.cycles.max_bounces = 6
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = 100
sc.render.fps = 30
sc.frame_start, sc.frame_end = 1, END
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 92
try:
    if A.get("vt", "AgX") == "Standard":
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.look = "Medium High Contrast"
    else:
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = "AgX - " + A.get("look", "Medium High Contrast").replace("_", " ")
except Exception as e_:
    print("view transform:", e_)
sc.view_settings.exposure = float(A.get("ev", "0"))


def hexcol(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c) + (1.0,)


def mat(name, col, rough=0.4, metal=0.0, coat=0.0, emit=None, es=0.0, trans=0.0, ior=1.45):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    if emit is not None:
        b.inputs["Emission Color"].default_value = emit
        b.inputs["Emission Strength"].default_value = es
    return m


def world(top, bottom, strength=1.0):
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], mr.inputs[0])
    mr.inputs[1].default_value, mr.inputs[2].default_value = 0.45, 0.75
    nt.links.new(mr.outputs[0], ramp.inputs[0])
    ramp.color_ramp.elements[0].color = bottom
    ramp.color_ramp.elements[1].color = top
    nt.links.new(ramp.outputs[0], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = strength


def area_light(loc, target, size, power, col=(1, 1, 1)):
    ld = bpy.data.lights.new("area", "AREA")
    ld.size = size
    ld.energy = power
    ld.color = col
    o = bpy.data.objects.new("area", ld)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def camera(loc, target, lens, ortho=0.0):
    cd = bpy.data.cameras.new("cam")
    cd.lens = lens
    if ortho:
        cd.type = "ORTHO"
        cd.ortho_scale = ortho
    cd.clip_end = 500
    cd.sensor_fit = "VERTICAL"
    cd.sensor_height = 24
    o = bpy.data.objects.new("cam", cd)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    sc.camera = o
    return o


def box(name, size, loc, mats=None, matidx=None):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= size[0]
        v.co.y *= size[1]
        v.co.z *= size[2]
    if matidx is not None:
        for f in bm.faces:
            f.material_index = matidx(f.normal)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for m in mats or []:
        me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    o.location = loc
    return o


def rb_world(ts=1.0, steps=10, iters=20):
    bpy.ops.rigidbody.world_add()
    rw = sc.rigidbody_world
    rw.time_scale = ts
    rw.substeps_per_frame = steps
    rw.solver_iterations = iters
    rw.point_cache.frame_start, rw.point_cache.frame_end = 1, END
    return rw


def add_rb(o, kind="ACTIVE", shape="BOX", mass=0.1, fric=0.5, rest=0.1, damp=(0.04, 0.1), margin=0.001, kin=False):
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.rigidbody.object_add(type=kind)
    rb = o.rigid_body
    rb.collision_shape = shape
    rb.mass = mass
    rb.friction = fric
    rb.restitution = rest
    rb.linear_damping, rb.angular_damping = damp
    rb.use_margin = True
    rb.collision_margin = margin
    rb.kinematic = kin
    o.select_set(False)
    return rb


EVENTS = []
TRACK = []        # (obj, kind, extra) — что смотреть покадрово для событий
STATE = {}


# ---------------------------------------------------------------- домино: волна открывает картинку
def pic_domino(C, R):
    """Пиксель-картинка из файла (рисуется заранее локально: tools/dom_*.json — idx R×C и цвета)."""
    d = json.load(open(A.get("pic", f"tools/dom_cat_{C}x{R}.json")))
    idx = np.array(d["idx"], int)
    assert idx.shape == (R, C), idx.shape
    return idx, d["cols"]


def scene_domino():
    C, R = int(A.get("cols", "24")), int(A.get("rows", "42"))
    K5 = float(A.get("k", "5"))                         # масштаб: крупнее — волна идёт медленнее и физика устойчивее
    dw, dt, dh = [K5 * float(A.get(a_, d_)) for a_, d_ in (("dw", "0.085"), ("dt", "0.018"), ("dh", "0.17"))]
    sx, sy = K5 * float(A.get("sx", "0.10")), K5 * float(A.get("sy", "0.105"))
    idx, cols = pic_domino(C, R)
    world(hexcol(A.get("top", "#dce9f5")), hexcol(A.get("bot", "#f3f6fa")), float(A.get("wstr", "0.5")))
    m_white = mat("dom_white", hexcol(A.get("dwhite", "#f7f4ee")), rough=0.35, coat=0.6)
    m_pix = [mat(f"pix{k}", hexcol(c), rough=0.3, coat=0.8) for k, c in enumerate(cols)]
    meshes = {}
    floor = box("floor", (20 * K5, 20 * K5, 0.05 * K5), (0, 0, -0.025 * K5), [mat("floor", hexcol(A.get("floor", "#1e2638")), rough=0.55)])
    rb_world(float(A.get("ts", "0.5")), int(A.get("steps", "20")), int(A.get("iters", "30")))
    add_rb(floor, "PASSIVE", "BOX", fric=0.8, margin=0.002 * K5)
    L = R * sy
    for r in range(R):
        for c in range(C):
            k = int(idx[r, c])
            x = (c - (C - 1) / 2) * sx                  # вид сверху: +x вправо, +y вверх кадра
            y = L / 2 - r * sy                          # верхняя строка картинки — вверху кадра
            o = box(f"d{r}_{c}", (dw, dt, dh), (x, y, dh / 2 + 0.0005),
                    [m_white, m_pix[k]], lambda n: 1 if n.y > 0.5 else 0)
            add_rb(o, "ACTIVE", "BOX", mass=0.08, fric=float(A.get("fric", "0.6")), rest=0.0, damp=(0.02, 0.05), margin=0.0008 * K5)
            TRACK.append((o, "dom", (r, c)))
    pusher = box("pusher", (C * sx + 0.2 * K5, 0.04 * K5, 0.06 * K5), (0, L / 2 + 0.06 * K5, dh * 0.85), [m_white])
    pusher.hide_render = True
    add_rb(pusher, "ACTIVE", "BOX", mass=1, kin=True)
    f0 = int(A.get("push", "12"))
    for f_, y_ in ((1, L / 2 + 0.06 * K5), (f0, L / 2 + 0.06 * K5), (f0 + 6, L / 2 - 0.03 * K5), (f0 + 40, L / 2 - 0.03 * K5)):
        pusher.location.y = y_
        pusher.keyframe_insert("location", index=1, frame=f_)
    area_light((-2.5 * K5, 1.5 * K5, 3.0 * K5), (0, 0, 0), 2.5 * K5, float(A.get("kpow", "700")) * K5 * K5)
    area_light((2.5 * K5, -1.0 * K5, 4.0 * K5), (0, 0, 0), 5.0 * K5, float(A.get("fpow", "250")) * K5 * K5)
    # вид строго сверху, ортографический: стоящие костяшки видны только торцом, цветная грань — лишь после падения
    cam = camera((0, 0, 30 * K5), (0, 0, -1), 50, ortho=float(A.get("oscale", str(L * 1.06 + 0.4 * K5))))
    cam.rotation_euler = (0, 0, 0)                     # строго вниз, +y — верх кадра
    STATE["dom_fallen"] = set()


# ---------------------------------------------------------------- маятниковая волна
def scene_pendulum():
    N = int(A.get("n", "15"))
    G = float(A.get("cycle", "15"))                     # через G секунд все снова в одну линию
    k0 = int(A.get("k0", "12"))
    amp = math.radians(float(A.get("amp", "24")))
    Z0 = float(A.get("z0", "0.9"))
    sp = float(A.get("sp", "0.075"))
    world(hexcol(A.get("top", "#1c2a44")), hexcol(A.get("bot", "#3a5378")), float(A.get("wstr", "0.6")))
    m_bar = mat("bar", hexcol("#c9a46a"), rough=0.25, metal=1.0)
    m_str = mat("str", hexcol("#e8e8e8"), rough=0.4)
    floor = box("floor", (10, 10, 0.02), (0, 0, -0.01), [mat("floor", hexcol(A.get("floor", "#1f2d47")), rough=0.85)])
    length = (N - 1) * sp
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=float(A.get("barr", "0.012")), depth=length + 0.16, location=(length / 2, 0, Z0), rotation=(0, math.pi / 2, 0))
    bpy.context.active_object.data.materials.append(m_bar)
    for sx_ in (-0.08, length + 0.08):                  # стойки
        if sx_ < 0 and A.get("nearstand", "1") == "0":   # при виде сверху ближняя стойка — тёмная полоса внизу кадра
            continue
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.01, depth=Z0, location=(sx_, 0, Z0 / 2))
        bpy.context.active_object.data.materials.append(m_bar)
    STATE["pend"] = []
    for n in range(N):
        T = G / (k0 + n)
        Ln = 9.81 * (T / (2 * math.pi)) ** 2
        hue = n / N
        rgb = colorsys.hsv_to_rgb(hue * 0.85, 0.75, 1.0)
        col = tuple(((v + 0.055) / 1.055) ** 2.4 for v in rgb) + (1.0,)
        mb = mat(f"ball{n}", col, rough=0.08, coat=1.0, emit=col, es=float(A.get("bglow", "0.6")))
        piv = bpy.data.objects.new(f"piv{n}", None)
        sc.collection.objects.link(piv)
        piv.location = (n * sp, 0, Z0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.0012, depth=Ln, location=(0, 0, 0))
        s_ = bpy.context.active_object
        s_.data.materials.append(m_str)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=float(A.get("br", "0.028")), location=(0, 0, 0))
        b_ = bpy.context.active_object
        bpy.ops.object.shade_smooth()
        b_.data.materials.append(mb)
        s_.parent = piv
        s_.location = (0, 0, -Ln / 2)
        b_.parent = piv
        b_.location = (0, 0, -Ln)
        for f in range(1, END + 1):
            t = (f - 1) / 30.0
            piv.rotation_euler = (amp * math.cos(2 * math.pi * t / T), 0, 0)
            piv.keyframe_insert("rotation_euler", index=0, frame=f)
        STATE["pend"].append((n, T, Ln))
        m_ = 0                                             # проходы через центр — ноты
        while True:
            tc = T / 4 + m_ * T / 2
            if tc * 30 + 1 > END:
                break
            EVENTS.append([round(tc * 30 + 1, 2), "pass", n])
            m_ += 1
    area_light((-0.6, -1.0, 1.8), (length / 2, 0, 0.5), 2.0, float(A.get("kpow", "120")))
    area_light((length + 0.8, -0.4, 1.2), (length / 2, 0, 0.5), 1.5, float(A.get("fpow", "60")), (0.8, 0.85, 1.0))
    if "ctop" in A:                                       # сверху вдоль перекладины: «змейка», перекладина — вертикально в кадре
        t_ = math.radians(float(A["ctop"]))
        D_ = float(A.get("cdist", "1.9"))
        zc = float(A.get("tgz", "0.62"))
        cam = camera((length / 2 - D_ * math.sin(t_), 0, zc + D_ * math.cos(t_)), (length / 2, 0, zc), float(A.get("lens", "40")))
        cam.rotation_euler = (t_, 0, -math.pi / 2)
    else:
        camera((float(A.get("camx", "-0.55")), float(A.get("camy", "-0.75")), float(A.get("camz", "1.25"))),
               (float(A.get("tgx", "0.55")), 0, float(A.get("tgz", "0.45"))), float(A.get("lens", "28")))


# ---------------------------------------------------------------- плинко (доска Гальтона)
def galton_kin(nb, br, pr, gx, gz, rows, ztop, wid, cols):
    """Плинко без физики: у каждого шарика случайный путь «влево/вправо» на каждом ряду гвоздиков,
    прыжки по параболе, в корзине — в стопку. Распределение — честное биномиальное (колокол)."""
    fps = 30.0
    rate = float(A.get("rate", "1.6"))
    f0 = float(A.get("feed0", "4"))
    Trow = float(A.get("trow", "0.12"))                   # время прыжка между рядами, с
    gk = float(A.get("geff", "14"))                       # «тяжесть» прыжков
    zc = lambda r: ztop - r * gz + pr + br                # центр шарика, лежащего на гвоздике ряда r
    zs = ztop + float(A.get("kspawn", "0.8"))          # выше верхнего края кадра
    nbins = rows + 1
    stack = {}
    Fn = END
    pos = np.zeros((Fn, nb, 3), np.float32)
    rot = np.zeros((Fn, nb, 4), np.float32)
    rot[..., 0] = 1
    rngk = np.random.default_rng(int(A.get("kseed", "11")))
    for k in range(nb):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=br, location=(0, 0, zs + 5))
        b_ = bpy.context.active_object
        bpy.ops.object.shade_smooth()
        b_.data.materials.append(cols[(k * 8 // nb) % 8])
        TRACK.append((b_, "ball", k))
        # узлы пути: (время, x, z, vz0 для участка до следующего узла)
        t0 = (f0 + k * rate - 1) / fps
        x = 0.0
        jit = rngk.uniform(-0.12, 0.12) * pr
        pts = [(t0, x + jit, zs)]
        t1 = t0 + math.sqrt(2 * (zs - zc(0)) / gk)          # падение на верхний гвоздик
        pts.append((t1, x + jit, zc(0)))
        t = t1
        for r in range(rows):
            x += gx / 2 * (1 if rngk.random() < 0.5 else -1)
            jit = rngk.uniform(-0.12, 0.12) * pr
            if r < rows - 1:
                t += Trow * rngk.uniform(0.9, 1.1)
                pts.append((t, x + jit, zc(r + 1)))
        # в корзину: x — центр корзины, стопка по 2 в ряд
        b = int(round(x / gx))
        n = stack.get(b, 0)
        stack[b] = n + 1
        xs = b * gx + (-1 if n % 2 == 0 else 1) * float(A.get("zig", "0.0185")) + rngk.uniform(-0.001, 0.001)
        zb = br + 0.001 + n * float(A.get("zdz", "0.0202"))      # «ёлочкой» в два столбика: соседи не пересекаются
        tl = t + math.sqrt(2 * max(0.01, pts[-1][2] - zb) / gk) + 0.03
        pts.append((tl, xs, zb))
        EVENTS.append([round(tl * fps + 1, 2), "bin", k, round(xs, 3), round(zb, 3)])
        for (ta, xa, za), (tb, xb, zb_) in zip(pts[1:-1], pts[2:]):
            EVENTS.append([round(ta * fps + 1, 2), "hit", k, round(xa, 3), round(za, 3)])
        # покадрово
        for fi in range(Fn):
            tt = fi / fps
            if tt < pts[0][0]:
                pos[fi, k] = (pts[0][1], 0, zs + 5)               # ещё не выпущен — далеко вверху, вне кадра
                continue
            if tt >= pts[-1][0]:
                pos[fi, k] = (pts[-1][1], 0, pts[-1][2])
                continue
            for (ta, xa, za), (tb, xb, zb_) in zip(pts[:-1], pts[1:]):
                if ta <= tt < tb:
                    T_ = tb - ta
                    u = tt - ta
                    vz0 = (zb_ - za + 0.5 * gk * T_ * T_) / T_
                    pos[fi, k] = (xa + (xb - xa) * u / T_, 0, za + vz0 * u - 0.5 * gk * u * u)
                    break
    STATE["kinanim"] = (pos, rot)


def scene_galton():
    br = float(A.get("br", "0.02"))
    pr = float(A.get("pr", "0.016"))
    gx, gz = float(A.get("gx", "0.085")), float(A.get("gz", "0.085"))
    rows = int(A.get("prow", "12"))
    nb = int(A.get("balls", "220"))
    world(hexcol(A.get("top", "#1b2740")), hexcol(A.get("bot", "#2a3b5c")), float(A.get("wstr", "0.5")))
    m_board = mat("board", hexcol(A.get("board", "#1d2b47")), rough=0.45, coat=0.3)
    m_peg = mat("peg", hexcol("#e0b65a"), rough=0.15, metal=1.0)
    m_div = mat("div", hexcol(A.get("divc", "#dfe8f5")), rough=0.15, coat=1.0)
    rb_world(float(A.get("ts", "0.8")), int(A.get("steps", "25")), int(A.get("iters", "25")))
    zpeg0 = float(A.get("zpeg0", "1.15"))                 # нижний ряд гвоздиков
    ztop = zpeg0 + (rows - 1) * gz
    wid = (rows + 1) * gx
    back = box("back", (wid + 0.16, 0.02, ztop + 0.9), (0, br + 0.012, (ztop + 0.9) / 2), [m_board])
    add_rb(back, "PASSIVE", "BOX", fric=0.1, rest=0.2)
    front = box("front", (wid + 0.16, 0.02, ztop + 0.9), (0, -br - 0.012, (ztop + 0.9) / 2), [m_board])
    front.hide_render = True
    add_rb(front, "PASSIVE", "BOX", fric=0.1, rest=0.2)
    floor = box("floor", (wid + 0.2, 0.12, 0.04), (0, 0, -0.02), [m_div])
    add_rb(floor, "PASSIVE", "BOX", fric=0.4, rest=0.1)
    for sx_ in (-1, 1):
        wl = box(f"wall{sx_}", (0.03, 0.1, ztop + 0.9), (sx_ * (wid / 2 + 0.015), 0, (ztop + 0.9) / 2), [m_div])
        add_rb(wl, "PASSIVE", "BOX", fric=0.1, rest=0.2)
    for r in range(rows):                                # гвоздики треугольником: верхний ряд узкий
        z = ztop - r * gz
        n = r + 3
        for j in range(n):
            x = (j - (n - 1) / 2) * gx
            if abs(x) > wid / 2 - (2 * br + pr + 0.006):         # у стенки шарик застревал между гвоздиком и стенкой
                continue
            bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=pr, depth=2 * br + 0.022, location=(x, 0, z), rotation=(math.pi / 2, 0, 0))
            p = bpy.context.active_object
            p.data.materials.append(m_peg)
            add_rb(p, "PASSIVE", "CYLINDER", fric=float(A.get("pfric", "0.3")), rest=float(A.get("prest", "0.0")))
    nbins = rows + 1
    zb_top = zpeg0 - gz * 0.6
    for j in range(nbins + 1):                           # перегородки корзин
        x = (j - nbins / 2) * gx
        d_ = box(f"div{j}", (0.008, 2 * br + 0.02, zb_top), (x, 0, zb_top / 2), [m_div])
        add_rb(d_, "PASSIVE", "BOX", fric=0.1, rest=0.1)
    import colorsys
    cols = []
    for k in range(8):
        rgb = colorsys.hsv_to_rgb(k / 8, 0.78, 1.0)
        c = tuple(((v + 0.055) / 1.055) ** 2.4 for v in rgb) + (1.0,)
        cols.append(mat(f"ball{k}", c, rough=0.12, coat=1.0))
    if A.get("kin", "1") == "1":
        galton_kin(nb, br, pr, gx, gz, rows, ztop, wid, cols)
    else:
        # подача по одному: «конвейер» — шарики (анимированные) спускаются цепочкой сверху над центром
        # и на своём кадре становятся настоящими (динамика). Ни воронки, ни заторов, разброс — только от гвоздиков.
        zs = ztop + float(A.get("spawn", "0.10"))
        rate = float(A.get("rate", "1.4"))                    # кадров между шариками
        f0 = int(A.get("feed0", "6"))
        spc = float(A.get("spc", "0.06"))                     # расстояние между шариками в цепочке
        vz = spc / (rate * int(A.get("lanes", "3")))           # скорость спуска цепочки (в своей дорожке), м/кадр
        for k in range(nb):
            fr_k = int(round(f0 + k * rate))
            # три дорожки по очереди: отпущенный шарик успевает отлететь, пока следующий в его дорожке не спустился
            # (иначе анимированный сосед сверху бил его вбок — шарики летели к стенкам)
            nl = int(A.get("lanes", "3"))
            x = (k % nl - (nl - 1) / 2) * float(A.get("lanedx", "0.046")) + RNG.uniform(-0.08, 0.08) * br
            bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=br, location=(x, 0, zs + (fr_k - 1) * vz))
            b_ = bpy.context.active_object
            bpy.ops.object.shade_smooth()
            b_.data.materials.append(cols[(k * 8 // nb) % 8])           # цвет по очереди: в корзинах ляжет радугой слоями
            add_rb(b_, "ACTIVE", "SPHERE", mass=0.02, fric=float(A.get("bfric", "0.02")), rest=float(A.get("brest", "0.0")),
                   damp=(float(A.get("bdamp", "0.5")), 0.3), margin=0.0005)
            rb_ = b_.rigid_body
            b_.location = (x, 0, zs + (fr_k - 1) * vz)
            b_.keyframe_insert("location", frame=1)
            b_.location = (x, 0, zs)
            b_.keyframe_insert("location", frame=fr_k)
            for fc in b_.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
            rb_.kinematic = True
            rb_.keyframe_insert("kinematic", frame=1)
            rb_.keyframe_insert("kinematic", frame=fr_k - 1 if fr_k > 1 else 1)
            rb_.kinematic = False
            rb_.keyframe_insert("kinematic", frame=fr_k)
            TRACK.append((b_, "ball", k))
    area_light((-0.8, -2.0, ztop + 0.6), (0, 0, ztop / 2), 3.0, float(A.get("kpow", "260")))
    area_light((1.2, -1.5, 0.4), (0, 0, ztop / 2), 3.0, float(A.get("fpow", "90")))
    camera((0, -float(A.get("camd", "6.5")), float(A.get("camz", str((ztop + 0.5) / 2)))),
           (0, 0, float(A.get("tgz", str((ztop + 0.5) / 2)))), float(A.get("lens", "50")))
    STATE["ball_v"] = {}
    STATE["gz"], STATE["ztop"], STATE["gx"] = gz, ztop, gx
    STATE["zpeg0"] = zpeg0


# ---------------------------------------------------------------- «perfect fit»: фигуры падают точно в свои гнёзда
def shape_poly(kind, n=64):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    if kind == "circle":
        P = np.c_[np.cos(t), np.sin(t)]
    elif kind == "oval":
        P = np.c_[0.72 * np.cos(t), np.sin(t)]
    elif kind in ("triangle", "square", "pentagon", "hexagon", "octagon", "diamond"):
        k = {"triangle": 3, "square": 4, "pentagon": 5, "hexagon": 6, "octagon": 8, "diamond": 4}[kind]
        a = np.arange(k) * 2 * np.pi / k + np.pi / 2 + (np.pi / 4 if kind == "square" else 0) + (np.pi / 8 if kind == "octagon" else 0)
        P = np.c_[np.cos(a), np.sin(a)]
        if kind == "diamond":
            P[:, 0] *= 0.68
        if kind == "square":
            P *= 1.2
        if kind == "triangle":
            P[:, 1] -= 0.18
            P *= 1.12
    elif kind == "star":
        a = np.arange(10) * np.pi / 5 + np.pi / 2
        r = np.where(np.arange(10) % 2 == 0, 1.0, 0.45)
        P = np.c_[r * np.cos(a), r * np.sin(a)]
    elif kind == "heart":
        x = 16 * np.sin(t) ** 3
        y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
        P = np.c_[x, y + 2.5] / 16.5
        P = P[::-1]
    elif kind == "cross":
        w = 0.34
        P = np.array([[w, -1], [w, -w], [1, -w], [1, w], [w, w], [w, 1], [-w, 1], [-w, w], [-1, w], [-1, -w], [-w, -w], [-w, -1]])[::-1] * 0.95
    elif kind == "semicircle":
        a = np.linspace(0, np.pi, n // 2)
        P = np.c_[np.cos(a), np.sin(a) - 0.42] * 1.1
    else:
        raise ValueError(kind)
    # против часовой стрелки
    area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])
    return P if area > 0 else P[::-1]


def prism(name, P, z0, z1, mats=None):
    bm = bmesh.new()
    bot = [bm.verts.new((x, y, z0)) for x, y in P]
    top = [bm.verts.new((x, y, z1)) for x, y in P]
    bm.faces.new(bot[::-1])
    bm.faces.new(top)
    n = len(P)
    for i in range(n):
        bm.faces.new((bot[i], bot[(i + 1) % n], top[(i + 1) % n], top[i]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for m in mats or []:
        me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    return o


def ease_out(x):
    return 1 - (1 - x) ** 3


def scene_fit():
    kinds = A.get("shapes", "star,heart,circle,triangle,hexagon,square,cross,diamond,pentagon,oval,octagon,semicircle").split(",")
    nc = int(A.get("fcols", "3"))
    nr = (len(kinds) + nc - 1) // nc
    gx, gy = float(A.get("fgx", "0.60")), float(A.get("fgy", "0.66"))
    rad = float(A.get("frad", "0.23"))
    bt, depth = 0.14, 0.10
    bw, bh = nc * gx + 0.22, nr * gy + 0.22
    world(hexcol(A.get("top", "#e6eef7")), hexcol(A.get("bot", "#f4f1ec")), float(A.get("wstr", "0.7")))
    m_board = mat("board", hexcol(A.get("board", "#c08a58")), rough=0.45, coat=0.25)
    floor = box("floor", (40, 40, 0.05), (0, 0, -0.025), [mat("floor", hexcol(A.get("floor", "#6f97c4")), rough=0.6)])
    board = box("board", (bw, bh, bt), (0, 0, bt / 2), [m_board])
    order = [int(v) for v in A.get("order", "4,9,1,6,11,3,8,0,10,5,2,7").split(",")][:len(kinds)]
    cells = []
    for i, k in enumerate(kinds):
        r, c = divmod(i, nc)
        cells.append(((c - (nc - 1) / 2) * gx, ((nr - 1) / 2 - r) * gy))
    # гнёзда: один резец из всех призм, булево вычитание
    bmc = bmesh.new()
    for (cx_, cy_), k in zip(cells, kinds):
        P = shape_poly(k) * rad * 1.0 + np.array([cx_, cy_])
        bot = [bmc.verts.new((x, y, bt - depth)) for x, y in P]
        top = [bmc.verts.new((x, y, bt + 0.2)) for x, y in P]
        bmc.faces.new(bot[::-1]); bmc.faces.new(top)
        n = len(P)
        for i in range(n):
            bmc.faces.new((bot[i], bot[(i + 1) % n], top[(i + 1) % n], top[i]))
    mec = bpy.data.meshes.new("cutter"); bmc.to_mesh(mec); bmc.free()
    cutter = bpy.data.objects.new("cutter", mec); sc.collection.objects.link(cutter)
    cutter.hide_render = True; cutter.display_type = "WIRE"
    bo = board.modifiers.new("holes", "BOOLEAN"); bo.operation = "DIFFERENCE"; bo.object = cutter; bo.solver = "EXACT"
    bv = board.modifiers.new("bev", "BEVEL"); bv.width = 0.008; bv.segments = 3; bv.limit_method = "ANGLE"
    import colorsys
    fps = 30
    t0 = float(A.get("t0", "0.6"))
    gap0, gap1 = float(A.get("gap0", "0.85")), float(A.get("gap1", "0.42"))
    td, th = 0.30, 0.28                       # падение и «прицеливание» над гнездом
    land = []
    tcur = t0 + th + td
    for j in range(len(order)):
        land.append(tcur)
        g = gap0 + (gap1 - gap0) * j / max(1, len(order) - 2)
        if j == len(order) - 2:
            g = float(A.get("lastgap", "1.25"))          # последняя фигура: пауза и долгий поворот — интрига
        tcur += g
    hue0 = float(A.get("hue0", "0.0"))
    for j, idx in enumerate(order):
        k, (cx_, cy_) = kinds[idx], cells[idx]
        col = colorsys.hsv_to_rgb((hue0 + j / len(order)) % 1.0, float(A.get("sat", "0.85")), 0.95)
        col = tuple(((v + 0.055) / 1.055) ** 2.4 for v in col) + (1.0,)
        mp = mat(f"piece{j}", col, rough=0.22, coat=0.6)
        P = shape_poly(k) * rad * float(A.get("fitk", "0.965"))
        o = prism(f"p_{k}", P, -depth / 2, depth / 2, [mp])
        b2 = o.modifiers.new("bev", "BEVEL"); b2.width = 0.012; b2.segments = 4; b2.limit_method = "ANGLE"
        zf = bt - depth / 2                                    # верх фигуры вровень с доской
        tl = land[j]
        last = j == len(order) - 1
        thj = th * (3.2 if last else 1.0)
        rot0 = math.radians((140 if last else 28) * (1 if j % 2 else -1))
        hz = float(A.get("hover", "0.75"))
        for f in range(1, END + 1):
            t = (f - 1) / fps
            ts_, tdrop = tl - td - thj, tl - td
            if t < ts_ - 0.12:
                sca, z, rz = 0.0, zf + hz, rot0
            elif t < ts_:
                sca, z, rz = ease_out((t - ts_ + 0.12) / 0.12), zf + hz, rot0
            elif t < tdrop:
                u = (t - ts_) / thj
                sca, z, rz = 1.0, zf + hz, rot0 * (1 - ease_out(u))
            elif t < tl:
                u = (t - tdrop) / td
                sca, z, rz = 1.0, zf + hz * (1 - u * u), 0.0
            else:
                sca, z, rz = 1.0, zf, 0.0
            o.location = (cx_, cy_, z)
            o.rotation_euler = (0, 0, rz)
            o.scale = (sca, sca, sca)
            o.keyframe_insert("location", frame=f)
            o.keyframe_insert("rotation_euler", index=2, frame=f)
            o.keyframe_insert("scale", frame=f)
        EVENTS.append([round(tl * fps + 1, 2), "land", j, k, int(last)])
    area_light((-1.4, -1.6, 3.2), (0, 0, 0), 2.2, float(A.get("kpow", "420")))
    area_light((1.8, 0.6, 2.6), (0, 0, 0), 3.0, float(A.get("fpow", "160")), (0.9, 0.95, 1.0))
    camera((0, float(A.get("camy", "-1.4")), float(A.get("camz", "4.6"))), (0, float(A.get("tgy", "0.0")), 0), float(A.get("lens", "28")))


# ---------------------------------------------------------------- «ball sort»: шарики сами раскладываются по пробиркам
def tube_mesh(name, r, h, thick, mats):
    """пробирка: полусферическое дно + цилиндр, открыта сверху; стекло — solidify по центру поверхности"""
    seg = 40
    prof = []
    for k in range(1, 9):
        a = -math.pi / 2 + k * (math.pi / 2) / 8
        prof.append((r * math.cos(a), r + r * math.sin(a)))
    prof.append((r, h))
    bm = bmesh.new()
    pole = bm.verts.new((0, 0, 0))
    rings = [[bm.verts.new((pr * math.cos(2 * math.pi * i / seg), pr * math.sin(2 * math.pi * i / seg), pz)) for i in range(seg)]
             for pr, pz in prof]
    for i in range(seg):
        bm.faces.new((pole, rings[0][(i + 1) % seg], rings[0][i]))
    for a_, b_ in zip(rings[:-1], rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((a_[i], a_[j], b_[j], b_[i]))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    so = o.modifiers.new("solid", "SOLIDIFY")
    so.thickness = thick
    so.offset = 0.0
    for pg in me.polygons:
        pg.use_smooth = True
    return o


def scene_sort():
    d = json.load(open(A.get("puzzle", "tools/sort_6_8.json")))
    CAP = d["cap"]
    start = [list(t) for t in d["start"]]
    moves = d["moves"]
    NT = len(start)
    per = int(A.get("perrow", "4"))
    rb = float(A.get("rb", "0.034"))
    rt = rb * 1.16
    ht = rt + (2 * CAP - 1) * rb + rb * 1.5
    gx, gz = float(A.get("sgx", "0.165")), float(A.get("sgz", "0.52"))
    nrow = (NT + per - 1) // per
    world(hexcol(A.get("top", "#6a54b8")), hexcol(A.get("bot", "#b08ae0")), float(A.get("wstr", "0.9")))
    m_glass = bpy.data.materials.new("glass")            # тонкое стекло без преломления: прозрачность + блик по Френелю
    m_glass.use_nodes = True
    nt_ = m_glass.node_tree
    nt_.nodes.remove(nt_.nodes["Principled BSDF"])
    tr_ = nt_.nodes.new("ShaderNodeBsdfTransparent")
    tr_.inputs["Color"].default_value = (0.93, 0.96, 1.0, 1)
    gl_ = nt_.nodes.new("ShaderNodeBsdfGlossy")
    gl_.inputs["Roughness"].default_value = 0.03
    fr_ = nt_.nodes.new("ShaderNodeLayerWeight")
    fr_.inputs["Blend"].default_value = float(A.get("gblend", "0.08"))
    mx_ = nt_.nodes.new("ShaderNodeMixShader")
    nt_.links.new(fr_.outputs["Fresnel"], mx_.inputs[0])
    nt_.links.new(tr_.outputs[0], mx_.inputs[1])
    nt_.links.new(gl_.outputs[0], mx_.inputs[2])
    nt_.links.new(mx_.outputs[0], nt_.nodes["Material Output"].inputs["Surface"])
    m_shelf = mat("shelf", hexcol(A.get("shelf", "#c89a6a")), rough=0.4, coat=0.3)
    COLS = A.get("bcols", "#ff3b3b,#ff9f1c,#ffe14d,#3ddc57,#2f8cff,#b45cff,#ff6fc8,#33e0d0").split(",")
    m_ball = [mat(f"b{k}", hexcol(c), rough=0.12, coat=1.0, emit=hexcol(c), es=0.0) for k, c in enumerate(COLS)]
    pos = []
    for t in range(NT):
        r_, c_ = divmod(t, per)
        n_in = min(per, NT - r_ * per)
        x = (c_ - (n_in - 1) / 2) * gx
        z = ((nrow - 1) / 2 - r_) * gz
        pos.append((x, z))
        tb = tube_mesh(f"tube{t}", rt, ht, 0.004, [m_glass])
        tb.location = (x, 0, z)
    for r_ in range(nrow):
        z = ((nrow - 1) / 2 - r_) * gz
        box(f"shelf{r_}", (per * gx + 0.06, 0.12, 0.025), (0, 0.0, z - 0.0125 - 0.002), [m_shelf])
    fps = 30

    def slot(t, k):
        return Vector((pos[t][0], 0, pos[t][1] + rb + 0.004 + k * 2 * rb))
    # шарики: объект на каждый, движение по ходам
    balls = []
    tubes = [[] for _ in range(NT)]
    for t, col in enumerate(start):
        for k, c in enumerate(col):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=rb, location=tuple(slot(t, k)))
            o = bpy.context.active_object
            bpy.ops.object.shade_smooth()
            o.data.materials.append(m_ball[c])
            balls.append({"o": o, "c": c, "keys": [(1, slot(t, k))]})
            tubes[t].append(len(balls) - 1)
    t0 = float(A.get("t0", "0.7"))
    d0, d1 = float(A.get("mv0", "0.62")), float(A.get("mv1", "0.30"))
    tcur = t0
    ups = ht + rb * 1.8
    done_tubes = set()
    for mi, (a, b) in enumerate(moves):
        D = d0 + (d1 - d0) * min(1.0, mi / max(1, len(moves) * 0.6))
        bi = tubes[a].pop()
        k_to = len(tubes[b])
        tubes[b].append(bi)
        p0 = slot(a, len(tubes[a]))
        p3 = slot(b, k_to)
        p1 = Vector((p0.x, 0, pos[a][1] + ups))
        p2 = Vector((p3.x, 0, pos[b][1] + ups))
        if abs(pos[a][1] - pos[b][1]) > 1e-6:                    # между рядами — подъём выше верхнего
            top = max(pos[a][1], pos[b][1]) + ups
            p1.z = p2.z = top
        ta, tb_, tc, td_ = tcur, tcur + 0.30 * D, tcur + 0.62 * D, tcur + D
        balls[bi]["keys"] += [(ta * fps + 1, p0), (tb_ * fps + 1, p1), (tc * fps + 1, p2), (td_ * fps + 1, p3)]
        EVENTS.append([round(td_ * fps + 1, 2), "drop", mi, balls[bi]["c"], k_to])
        if len(tubes[b]) == CAP and len({balls[i]["c"] for i in tubes[b]}) == 1 and b not in done_tubes:
            done_tubes.add(b)
            EVENTS.append([round(td_ * fps + 1, 2), "done", b, balls[bi]["c"], len(done_tubes)])
            for i in tubes[b]:
                balls[i].setdefault("glow", []).append(td_)
        tcur = td_ + float(A.get("pause", "0.04"))
    EVENTS.append([round(tcur * fps + 1, 2), "solved", 0, 0, 0])
    STATE["sort_end"] = tcur
    for bdat in balls:
        o = bdat["o"]
        ks = bdat["keys"]
        for f in range(1, END + 1):
            # кусочно: подъём и спуск — с плавностью, перенос — плавно
            p = ks[0][1]
            for (fa, pa), (fb, pb) in zip(ks[:-1], ks[1:]):
                if f >= fb:
                    p = pb
                elif f > fa:
                    u = (f - fa) / (fb - fa)
                    u = u * u * (3 - 2 * u)
                    p = pa.lerp(pb, u)
                    break
                else:
                    break
            o.location = p
            o.keyframe_insert("location", frame=f)
    for k, m in enumerate(m_ball):                      # вспышка собранной пробирки: свечение этого цвета
        node = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        tg = sorted({g for bd in balls if bd["c"] == k for g in bd.get("glow", [])})
        node.default_value = 0.0
        node.keyframe_insert("default_value", frame=1)
        for g in tg:
            f0 = g * fps + 1
            for df, v in ((0, 0.0), (2, 2.5), (14, 0.0)):
                node.default_value = v
                node.keyframe_insert("default_value", frame=f0 + df)
    area_light((-0.6, -1.2, 1.2), (0, 0, 0.1), 1.2, float(A.get("kpow", "90")))
    area_light((0.8, -0.8, 0.6), (0, 0, 0.1), 1.6, float(A.get("fpow", "40")), (0.85, 0.9, 1.0))
    area_light((0, 0.8, 0.8), (0, 0, 0.2), 1.5, float(A.get("bpow", "60")))
    camera((0, float(A.get("camy", "-2.2")), float(A.get("camz", "0.5"))), (0, 0, float(A.get("tgz", "0.2"))), float(A.get("lens", "42")))


{"domino": scene_domino, "pendulum": scene_pendulum, "galton": scene_galton, "fit": scene_fit, "sort": scene_sort}[MODE]()


def track_events(f):
    if MODE == "domino":
        for o, kind, rc in TRACK:
            if rc in STATE["dom_fallen"]:
                continue
            z = o.matrix_world.to_3x3() @ Vector((0, 0, 1))
            if z.z < math.cos(math.radians(25)):
                STATE["dom_fallen"].add(rc)
                EVENTS.append([f, "fall", rc[0], rc[1]])
    elif MODE == "galton":
        for o, kind, k in TRACK:
            p = o.matrix_world.translation.copy()
            pv = STATE["ball_v"].get(k)
            if pv is not None:
                p0, v0 = pv
                v = p - p0
                gfr = Vector((0, 0, -9.81 * (sc.rigidbody_world.time_scale / 30.0) ** 2))
                if v0 is not None and (v - v0 - gfr).length > float(A.get("hitdv", "0.005")):
                    EVENTS.append([f, "hit", k, round(p.x, 3), round(p.z, 3)])
                STATE["ball_v"][k] = (p, v)
            else:
                STATE["ball_v"][k] = (p, None)


last = max(FR)
ANIM = None
if "kinanim" in STATE:                                   # движение посчитано заранее (без физики)
    ANIM = STATE.pop("kinanim")
    if sc.rigidbody_world:
        sc.rigidbody_world.enabled = False
elif "anim" in A and TRACK:                              # чистовая часть: движение из готовой физики, без пересчёта
    _d = np.load(A["anim"])
    ANIM = (_d["pos"], _d["rot"])
    sc.rigidbody_world.enabled = False
BAKE = A.get("bake", "0") == "1" and TRACK
bpos, brot = [], []
for f in range(1, last + 1):
    if ANIM is not None and f not in FR:
        continue
    sc.frame_set(f)
    if ANIM is not None:
        from mathutils import Quaternion
        P_, Q_ = ANIM[0][f - 1], ANIM[1][f - 1]
        for j, (o, kind, extra) in enumerate(TRACK):
            o.matrix_world = Matrix.LocRotScale(Vector(P_[j]), Quaternion(Q_[j]), Vector((1, 1, 1)))
        bpy.context.view_layer.update()
    else:
        track_events(f)
    if BAKE:
        bpos.append([tuple(o.matrix_world.to_translation()) for o, _, _ in TRACK])
        brot.append([tuple(o.matrix_world.to_quaternion()) for o, _, _ in TRACK])
    if f in FR:
        sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
        bpy.ops.render.render(write_still=True)
        print("кадр", f, flush=True)
if ANIM is None or MODE == "galton":
    json.dump({"mode": MODE, "end": END, "last": last, "events": EVENTS,
               "meta": {k: v for k, v in STATE.items() if isinstance(v, (int, float))}}, open(os.path.join(OUT, "events.json"), "w"))
if BAKE:
    np.savez_compressed(os.path.join(OUT, "anim.npz"), pos=np.array(bpos, np.float32), rot=np.array(brot, np.float32))
print("событий", len(EVENTS), "до кадра", last, flush=True)
