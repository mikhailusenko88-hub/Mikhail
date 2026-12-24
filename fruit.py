"""Стеклянные фрукты режут ножом по нотам (Beautiful Shorts, H89).
8 фруктов в ряд на доске, камера плавно едет вдоль. Длинная ось фрукта — к камере (−y). На каждую ноту нож опускается
в плоскости y=const и отрезает ломтик спереди; ломтик падает к камере срезом вверх и ложится «веером» на предыдущий.
После 4 разрезов остаётся половинка фрукта — её срез смотрит прямо в камеру. Сзади — тёплое боке гирлянды.
Без физики. blender -b -P fruit.py -- name=N [frames=…|range=S-E] [res=1080x1920] [samples=32]
"""
import json
import math
import random
import sys
from pathlib import Path

import bmesh
import bpy
import numpy as np
from mathutils import Vector

A = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 1:] if "=" in a)
NAME = A.get("name", "fruit")
W, H = map(int, A.get("res", "540x960").split("x"))
FPS = 30
OUT = Path("out") / NAME
OUT.mkdir(parents=True, exist_ok=True)
FRUITS = A.get("fruits", "orange,kiwi,lemon,strawberry,lime,watermelon,grapefruit,dragonfruit").split(",")
NCUT = int(A.get("ncut", "4"))
BPM = float(A.get("bpm", "150"))
BAR = float(A.get("bar", "3"))                                  # долей в такте (вальс 3/4)
INBAR = [float(v) for v in A.get("inbar", "0,1,1.5,2").split(",")]
BEATS = [i * BAR + d for i in range(len(FRUITS)) for d in INBAR[:NCUT]]
F0 = float(A.get("f0", "24"))
CUT = [F0 + b * 60 / BPM * FPS for b in BEATS]
NF = int(A.get("end", str(int(CUT[-1] + 54))))
GAP = float(A.get("gap", "0.20"))
GLOW = float(A.get("glow", "0.25"))
rng = random.Random(int(A.get("seed", "89")))

if ("range" in A or "frames" in A) and A.get("one") != "1":
    # каждый кадр — в своём процессе Blender: на GitHub Blender 4.2 иногда падает (segfault) после нескольких кадров подряд
    import os
    import subprocess
    if "range" in A:
        s0, e0 = map(int, A["range"].split("-"))
        FL = list(range(s0, min(e0, NF) + 1))
    else:
        FL = [int(v) for v in A["frames"].split(",")]
    base = [a for a in sys.argv[sys.argv.index("--") + 1:] if not a.startswith(("range=", "frames="))]
    bad = []
    for f in FL:
        dst = OUT / f"f_{f:04d}.jpg"
        for attempt in range(3):
            if dst.exists():
                break
            r = subprocess.run([bpy.app.binary_path, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__),
                                "--", *base, f"frames={f}", "one=1"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            tail = [ln for ln in r.stdout.splitlines() if ln.startswith(("Time:", "кадр", "Error", "Traceback")) or "Segmentation" in ln]
            print(f"кадр {f} попытка {attempt + 1} код {r.returncode}", *tail[-3:], sep="\n  ", flush=True)
        if not dst.exists():
            bad.append(f)
    print("не вышли кадры:", bad if bad else "нет", flush=True)
    sys.stdout.flush()
    os._exit(1 if bad else 0)

sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = int(A.get("samples", 32))
sc.cycles.use_denoising = True
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = float(A.get("noise", "0.03"))
sc.cycles.max_bounces = int(A.get("mb", "10"))
sc.cycles.transmission_bounces = int(A.get("tb", "8"))
sc.cycles.glossy_bounces = 6
sc.cycles.caustics_reflective = False
sc.cycles.caustics_refractive = False
sc.cycles.blur_glossy = 1.0
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = 100
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, NF
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 94
sc.view_settings.view_transform = A.get("vt", "AgX")
try:
    sc.view_settings.look = A.get("look", "AgX - Punchy")
except Exception:
    pass
sc.view_settings.exposure = float(A.get("ev", "-0.3"))


def principled(name, rgb, rough=0.1, trans=0.0, ior=1.45, coat=0.0, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Metallic"].default_value = metal
    return m, b


class NB:
    """короткие узлы шейдера"""
    def __init__(self, m):
        self.nt = m.node_tree
        self.N, self.L = self.nt.nodes, self.nt.links

    def _in(self, sock, v):
        if isinstance(v, (int, float)):
            sock.default_value = v
        elif isinstance(v, tuple):
            sock.default_value = (*v, 1) if len(v) == 3 else v
        else:
            self.L.new(v, sock)

    def m(self, op, a, b=None):
        n = self.N.new("ShaderNodeMath")
        n.operation = op
        self._in(n.inputs[0], a)
        if b is not None:
            self._in(n.inputs[1], b)
        return n.outputs[0]

    def mix(self, fac, a, b):
        n = self.N.new("ShaderNodeMix")
        n.data_type = "RGBA"
        n.clamp_factor = True
        self._in(n.inputs[0], fac)
        self._in(n.inputs[6], a)
        self._in(n.inputs[7], b)
        return n.outputs[2]

    def band(self, x, lo, hi):            # 1 если lo < x < hi
        return self.m("MULTIPLY", self.m("GREATER_THAN", x, lo), self.m("LESS_THAN", x, hi))

    def objxyz(self):
        tc = self.N.new("ShaderNodeTexCoord")
        sep = self.N.new("ShaderNodeSeparateXYZ")
        self.L.new(tc.outputs["Object"], sep.inputs[0])
        return tc, sep.outputs[0], sep.outputs[1], sep.outputs[2]


SPEC = {  # r — полуоси (x вбок, y к камере — длинная, z вверх); кожура; срез
    "orange": dict(r=(0.043, 0.044, 0.041), skin=(1.0, 0.36, 0.01), kind="seg", n=10, c1=(1.0, 0.45, 0.03), c2=(1.0, 0.85, 0.55),
                   rind=(1.0, 0.40, 0.02), pith=(1.0, 0.92, 0.75), rr=0.86, bump=1),
    "kiwi": dict(r=(0.034, 0.047, 0.032), skin=(0.36, 0.22, 0.09), kind="seed", k=26, r0=0.42, w=0.07, c1=(0.40, 0.85, 0.06), c2=(0.015, 0.01, 0.005),
                 core=(0.92, 0.98, 0.70), cr=0.20, rind=(0.30, 0.55, 0.05), rr=0.93),
    "lemon": dict(r=(0.034, 0.050, 0.034), skin=(1.0, 0.80, 0.02), kind="seg", n=9, c1=(1.0, 0.88, 0.15), c2=(1.0, 0.98, 0.80),
                  rind=(1.0, 0.85, 0.05), pith=(1.0, 1.0, 0.88), rr=0.86, bump=1, tips=1),
    "strawberry": dict(r=(0.036, 0.044, 0.036), skin=(0.95, 0.02, 0.05), kind="core", c1=(0.95, 0.10, 0.14), c2=(1.0, 0.80, 0.80),
                       cr=0.38, rind=(0.85, 0.02, 0.05), rr=0.90, taper=1, dots=1),
    "lime": dict(r=(0.036, 0.040, 0.035), skin=(0.10, 0.55, 0.04), kind="seg", n=9, c1=(0.45, 0.85, 0.10), c2=(0.90, 1.0, 0.75),
                 rind=(0.10, 0.50, 0.03), pith=(0.92, 1.0, 0.82), rr=0.88, bump=1),
    "watermelon": dict(r=(0.050, 0.052, 0.048), skin=(0.04, 0.34, 0.05), kind="seed", k=7, r0=0.55, w=0.09, c1=(1.0, 0.07, 0.13), c2=(0.02, 0.01, 0.01),
                       core=None, rind=(0.12, 0.50, 0.08), pith=(0.92, 1.0, 0.80), rr=0.86, stripes=1),
    "grapefruit": dict(r=(0.048, 0.048, 0.045), skin=(1.0, 0.55, 0.20), kind="seg", n=12, c1=(1.0, 0.25, 0.25), c2=(1.0, 0.85, 0.75),
                       rind=(1.0, 0.55, 0.22), pith=(1.0, 0.92, 0.82), rr=0.87, bump=1),
    "swissroll": dict(r=(0.040, 0.055, 0.040), shape="cyl", skin=(0.35, 0.16, 0.06), kind="spiral", nt=3.0, cw=0.32,
                      c1=(0.55, 0.28, 0.10), c2=(1.0, 0.97, 0.90), rind=(0.25, 0.10, 0.04), rr=0.94),
    "rainbowcake": dict(r=(0.042, 0.055, 0.040), shape="box", skin=(1.0, 0.95, 0.97), kind="layers", c1=(1.0, 0.2, 0.2), c2=(1.0, 0.98, 0.95),
                        bands=[(0.55, 0.20, 0.85), (0.15, 0.45, 1.0), (0.20, 0.80, 0.30), (1.0, 0.85, 0.10), (1.0, 0.50, 0.05), (1.0, 0.15, 0.20)],
                        rind=(1.0, 0.96, 0.98), rr=0.90),
    "battenberg": dict(r=(0.038, 0.055, 0.038), shape="box", skin=(1.0, 0.88, 0.55), kind="checker", c1=(1.0, 0.55, 0.65), c3=(1.0, 0.85, 0.35),
                       c2=(0.95, 0.55, 0.15), rind=(1.0, 0.90, 0.62), rr=0.88),
    "strawroll": dict(r=(0.040, 0.055, 0.040), shape="cyl", skin=(1.0, 0.92, 0.94), kind="spiral", nt=2.6, cw=0.36,
                      c1=(1.0, 0.45, 0.55), c2=(1.0, 0.98, 0.96), rind=(1.0, 0.85, 0.90), rr=0.94),
    "rainbowroll": dict(r=(0.041, 0.055, 0.041), shape="cyl", skin=(1.0, 0.97, 0.97), kind="rings",
                        bands=[(1.0, 0.12, 0.15), (1.0, 0.45, 0.05), (1.0, 0.85, 0.08), (0.20, 0.80, 0.25), (0.10, 0.50, 1.0), (0.55, 0.20, 0.90)],
                        c1=(1.0, 0.2, 0.2), c2=(1.0, 1.0, 0.98), rind=(1.0, 0.97, 0.97), rr=0.97),
    "candyswirl": dict(r=(0.041, 0.055, 0.041), shape="cyl", skin=(1.0, 0.95, 0.97), kind="swirl", tw=0.7,
                       bands=[(1.0, 0.15, 0.35), (1.0, 0.95, 0.95), (0.10, 0.70, 0.95), (1.0, 0.95, 0.95), (1.0, 0.80, 0.10), (1.0, 0.95, 0.95)],
                       c1=(1.0, 0.2, 0.3), c2=(1.0, 1.0, 1.0), rind=(1.0, 0.93, 0.95), rr=0.96),
    "maki": dict(r=(0.040, 0.055, 0.040), shape="cyl", skin=(0.05, 0.12, 0.06), kind="maki", c1=(1.0, 0.45, 0.20), c2=(0.98, 0.98, 0.96),
                 c3=(0.40, 0.75, 0.20), c4=(0.80, 0.95, 0.60), rind=(0.03, 0.10, 0.05), rr=0.90),
    "dragonfruit": dict(r=(0.038, 0.050, 0.038), skin=(1.0, 0.05, 0.45), kind="speck", c1=(1.0, 0.98, 0.96), c2=(0.01, 0.01, 0.01),
                        rind=(0.95, 0.10, 0.50), rr=0.92),
}


def skin_mat(fn, sp):
    m, b = principled(f"{fn}_skin", sp["skin"], rough=float(A.get("srough", "0.05")), trans=float(A.get("strans", "0.9")), ior=1.45, coat=1.0)
    g = NB(m)
    tc, X, Y, Z = g.objxyz()
    col = sp["skin"]
    if sp.get("stripes"):                 # арбуз: тёмные полосы вдоль оси
        ang = g.m("ARCTAN2", Z, X)
        s = g.m("SINE", g.m("MULTIPLY", ang, 9.0))
        col = g.mix(g.m("GREATER_THAN", s, 0.25), sp["skin"], (0.01, 0.12, 0.02))
    if sp.get("dots"):                    # клубника: жёлтые семечки (вороной)
        vo = g.N.new("ShaderNodeTexVoronoi")
        vo.inputs["Scale"].default_value = 140
        g.L.new(tc.outputs["Object"], vo.inputs["Vector"])
        col = g.mix(g.m("LESS_THAN", vo.outputs["Distance"], 0.13), col, (1.0, 0.85, 0.15))
    if not isinstance(col, tuple):
        g.L.new(col, b.inputs["Base Color"])
    if sp.get("bump"):                    # цитрус: пупырышки кожуры
        nz = g.N.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 900
        g.L.new(tc.outputs["Object"], nz.inputs["Vector"])
        bp = g.N.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = 0.25
        bp.inputs["Distance"].default_value = 0.0004
        g.L.new(nz.outputs["Fac"], bp.inputs["Height"])
        g.L.new(bp.outputs["Normal"], b.inputs["Normal"])
        g.L.new(bp.outputs["Normal"], b.inputs["Coat Normal"])
    return m


def inner_mat(fn, sp):
    """срез: узор в плоскости x–z, по ρ (доля радиуса сечения) и углу"""
    m, b = principled(f"{fn}_in", sp["c1"], rough=float(A.get("irough", "0.18")), trans=float(A.get("itrans", "0.75")), ior=1.40, coat=0.8)
    g = NB(m)
    tc, X, Y, Z = g.objxyz()
    rx, ry, rz = sp["r"]
    R = (rx + rz) / 2
    if sp.get("shape", "ell") == "ell":
        yy = g.m("DIVIDE", Y, ry)
        s = g.m("MAXIMUM", g.m("SUBTRACT", 1.0, g.m("MULTIPLY", yy, yy)), 0.03)
        rsec = g.m("MULTIPLY", g.m("SQRT", s), R)
    else:
        rsec = R
    rad = g.m("SQRT", g.m("ADD", g.m("MULTIPLY", X, X), g.m("MULTIPLY", Z, Z)))
    rho = g.m("DIVIDE", rad, rsec)
    ang = g.m("ARCTAN2", Z, X)
    nz = g.N.new("ShaderNodeTexNoise")    # «сочные» пузырьки мякоти: лёгкая неровность цвета
    nz.inputs["Scale"].default_value = 260
    nz.inputs["Detail"].default_value = 2
    g.L.new(tc.outputs["Object"], nz.inputs["Vector"])
    c1d = tuple(v * 0.78 for v in sp["c1"])
    col = g.mix(g.m("MULTIPLY", g.m("SUBTRACT", nz.outputs["Fac"], 0.35), 2.2), sp["c1"], c1d)
    kind = sp["kind"]
    if kind == "seg":
        n = sp["n"]
        mem = g.m("LESS_THAN", g.m("ABSOLUTE", g.m("SINE", g.m("MULTIPLY", ang, n / 2))), 0.075)
        mem = g.m("MAXIMUM", mem, g.m("LESS_THAN", rho, 0.12))
        col = g.mix(mem, col, sp["c2"])
    elif kind == "seed":
        ring = g.m("LESS_THAN", g.m("ABSOLUTE", g.m("SUBTRACT", rho, sp["r0"])), sp["w"])
        dots = g.m("GREATER_THAN", g.m("SINE", g.m("MULTIPLY", ang, float(sp["k"]))), 0.55)
        col = g.mix(g.m("MULTIPLY", ring, dots), col, sp["c2"])
        if sp.get("core"):
            col = g.mix(g.m("LESS_THAN", rho, sp["cr"]), col, sp["core"])
            rays = g.m("MULTIPLY", g.m("LESS_THAN", g.m("ABSOLUTE", g.m("SINE", g.m("MULTIPLY", ang, 13.0))), 0.18), g.band(rho, sp["cr"], sp["r0"] - sp["w"]))
            col = g.mix(g.m("MULTIPLY", rays, 0.55), col, sp["core"])
    elif kind == "speck":
        vo = g.N.new("ShaderNodeTexVoronoi")
        vo.inputs["Scale"].default_value = 220
        g.L.new(tc.outputs["Object"], vo.inputs["Vector"])
        col = g.mix(g.m("LESS_THAN", vo.outputs["Distance"], 0.16), col, sp["c2"])
    elif kind == "spiral":                 # рулет: спираль крема в бисквите
        sv = g.m("SUBTRACT", g.m("MULTIPLY", rho, float(sp.get("nt", 3.2))), g.m("DIVIDE", ang, 2 * math.pi))
        fr = g.m("FRACT", sv)
        col = g.mix(g.m("LESS_THAN", fr, float(sp.get("cw", 0.30))), col, sp["c2"])
    elif kind == "layers":                 # торт слоями по высоте (z)
        nl = len(sp["bands"])
        zn = g.m("DIVIDE", g.m("ADD", g.m("DIVIDE", Z, rz), 1.0), 2.0)        # 0 внизу … 1 вверху
        bi = g.m("FLOOR", g.m("MULTIPLY", zn, float(nl)))
        col = sp["bands"][0]
        for i in range(1, nl):
            col = g.mix(g.m("GREATER_THAN", bi, i - 0.5), col, sp["bands"][i])
        fr = g.m("FRACT", g.m("MULTIPLY", zn, float(nl)))
        col = g.mix(g.m("MULTIPLY", g.m("LESS_THAN", fr, 0.10), g.m("GREATER_THAN", zn, 0.12)), col, sp["c2"])
    elif kind == "rings":                  # радужный рулет: кольца по радиусу (снаружи → внутрь)
        nb = len(sp["bands"])
        bi = g.m("FLOOR", g.m("MULTIPLY", g.m("MINIMUM", rho, 0.999), float(nb)))
        col = sp["bands"][0]
        for i in range(1, nb):
            col = g.mix(g.m("GREATER_THAN", bi, i - 0.5), col, sp["bands"][i])
        fr = g.m("FRACT", g.m("MULTIPLY", rho, float(nb)))
        col = g.mix(g.m("LESS_THAN", fr, 0.07), col, sp["c2"])
    elif kind == "swirl":                  # леденец-вертушка: цветные лопасти, закрученные к центру
        nb = len(sp["bands"])
        sv = g.m("ADD", g.m("DIVIDE", g.m("ADD", ang, math.pi), 2 * math.pi), g.m("MULTIPLY", rho, float(sp.get("tw", 0.6))))
        bi = g.m("FLOOR", g.m("MULTIPLY", g.m("FRACT", sv), float(nb)))
        col = sp["bands"][0]
        for i in range(1, nb):
            col = g.mix(g.m("GREATER_THAN", bi, i - 0.5), col, sp["bands"][i])
        col = g.mix(g.m("LESS_THAN", rho, 0.10), col, sp["c2"])
    elif kind == "checker":                # «Баттенберг»: шахматка 2×2 и прослойки джема
        qx = g.m("GREATER_THAN", X, 0.0)
        qz = g.m("GREATER_THAN", Z, 0.0)
        q = g.m("ABSOLUTE", g.m("SUBTRACT", qx, qz))
        col = g.mix(q, sp["c1"], sp["c3"])
        jam = g.m("MAXIMUM", g.m("LESS_THAN", g.m("ABSOLUTE", X), 0.05 * rx), g.m("LESS_THAN", g.m("ABSOLUTE", Z), 0.05 * rz))
        col = g.mix(jam, col, sp["c2"])
    elif kind == "maki":                   # ролл: нори, рис, начинка секторами
        sect = g.m("FLOOR", g.m("MULTIPLY", g.m("DIVIDE", g.m("ADD", ang, math.pi), 2 * math.pi), 3.0))
        fill = g.mix(g.m("GREATER_THAN", sect, 0.5), sp["c1"], sp["c3"])
        fill = g.mix(g.m("GREATER_THAN", sect, 1.5), fill, sp["c4"])
        col = g.mix(g.m("LESS_THAN", rho, 0.45), sp["c2"], fill)
    else:                                  # клубника: светлая сердцевина и белые лучи
        col = g.mix(g.m("LESS_THAN", rho, sp["cr"]), col, sp["c2"])
        rays = g.m("MULTIPLY", g.m("LESS_THAN", g.m("ABSOLUTE", g.m("SINE", g.m("MULTIPLY", ang, 4.0))), 0.10), g.m("LESS_THAN", rho, 0.85))
        col = g.mix(g.m("MULTIPLY", rays, 0.7), col, sp["c2"])
    if sp.get("shape") == "box":
        rho = g.m("MAXIMUM", g.m("DIVIDE", g.m("ABSOLUTE", X), rx), g.m("DIVIDE", g.m("ABSOLUTE", Z), rz))
    if sp.get("pith"):
        col = g.mix(g.band(rho, sp["rr"] - 0.07, sp["rr"]), col, sp["pith"])
    col = g.mix(g.m("GREATER_THAN", rho, sp["rr"]), col, sp["rind"])
    g.L.new(col, b.inputs["Base Color"])
    g.L.new(col, b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = GLOW
    return m


def fruit(fn, x0):
    sp = SPEC[fn]
    rx, ry, rz = sp["r"]
    shape = sp.get("shape", "ell")
    if shape == "cyl":                                       # рулет: цилиндр вдоль y
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1.0, depth=2.0, location=(0, 0, 0))
    elif shape == "box":                                     # торт-брусок
        bpy.ops.mesh.primitive_cube_add(size=2.0, location=(0, 0, 0))
    else:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=72, ring_count=36, radius=1.0, location=(0, 0, 0))
    base = bpy.context.active_object
    if shape != "box":
        base.rotation_euler = (math.radians(90), 0, 0)     # полюса (ось) — по y, к камере
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    for v in base.data.vertices:
        x, y, z = v.co
        k = 1.0
        if sp.get("taper"):                                  # клубника: носик к камере
            t = (y + 1) / 2
            k = 0.42 + 0.58 * t ** 0.6
        if sp.get("tips"):                                   # лимон: острые кончики
            k *= 1 - 0.30 * abs(y) ** 6
        v.co = (x * rx * k, y * ry, z * rz * k)
    sk, si = skin_mat(fn, sp), inner_mat(fn, sp)
    planes = list(np.linspace(-ry * float(A.get("y0", "0.70")), ry * float(A.get("y1", "0.06")), NCUT))
    bounds = [-ry * 1.02] + planes + [ry * 1.02]
    zc = rz * 0.985
    pieces = []
    for k in range(NCUT + 1):
        a, b_ = bounds[k], bounds[k + 1]
        bm = bmesh.new()
        bm.from_mesh(base.data)
        for f in bm.faces:
            f.material_index = 0
        for (co, no) in (((0, a, 0), (0, -1, 0)), ((0, b_, 0), (0, 1, 0))):
            if abs(co[1]) >= ry:
                continue
            geo = bm.verts[:] + bm.edges[:] + bm.faces[:]
            res = bmesh.ops.bisect_plane(bm, geom=geo, plane_co=co, plane_no=no, clear_outer=True)
            edges = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
            if edges:
                for f in bmesh.ops.holes_fill(bm, edges=edges, sides=0)["faces"]:
                    f.material_index = 1
        me = bpy.data.meshes.new(f"{fn}{k}")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(sk)
        me.materials.append(si)
        shp = sp.get("shape", "ell")
        for p in me.polygons:
            if shp == "box":
                p.use_smooth = False
            elif shp == "cyl":
                p.use_smooth = p.material_index == 0 and abs(p.normal.y) < 0.5
            else:
                p.use_smooth = p.material_index == 0
        o = bpy.data.objects.new(f"{fn}{k}", me)
        sc.collection.objects.link(o)
        pv = bpy.data.objects.new(f"{fn}_pv{k}", None)      # шарнир: передний нижний край ломтика
        sc.collection.objects.link(pv)
        pv.location = (x0, a, 0)
        o.parent = pv
        o.location = (0, -a, zc)
        pieces.append((pv, o, a, b_))
    if fn == "strawberry":                                   # зелёные листики сзади
        lm = principled("leaf", (0.05, 0.45, 0.05), rough=0.3, trans=0.6)[0]
        for i in range(6):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=1.0)
            lf = bpy.context.active_object
            ang = i / 6 * 2 * math.pi
            lf.scale = (0.006, 0.004, 0.018)
            lf.location = (x0 + 0.012 * math.cos(ang), ry * 0.98, zc + 0.012 * math.sin(ang))
            lf.rotation_euler = (math.radians(70), ang, 0)
            lf.data.materials.append(lm)
    bpy.data.objects.remove(base, do_unlink=True)
    return pieces, planes, zc


# ---------------- сцена ----------------
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (*[float(v) for v in A.get("bg", "0.05,0.035,0.025").split(",")], 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = float(A.get("wl", "1.0"))
XL = (len(FRUITS) - 1) * GAP
m_wood, b_wood = principled("wood", (0.55, 0.33, 0.16), rough=0.62, coat=0.0)
b_wood.inputs["Specular IOR Level"].default_value = 0.25
g = NB(m_wood)
tc, X, Y, Z = g.objxyz()
mp = g.N.new("ShaderNodeMapping")
mp.inputs["Scale"].default_value = (1.0, 22.0, 22.0)
wv = g.N.new("ShaderNodeTexWave")
wv.wave_type = "BANDS"
wv.inputs["Scale"].default_value = 3.0
wv.inputs["Distortion"].default_value = 7.0
wv.inputs["Detail"].default_value = 3.0
cr = g.N.new("ShaderNodeValToRGB")
cr.color_ramp.elements[0].color = (0.045, 0.022, 0.010, 1)
cr.color_ramp.elements[1].color = (0.13, 0.066, 0.028, 1)
g.L.new(tc.outputs["Object"], mp.inputs[0])
g.L.new(mp.outputs[0], wv.inputs[0])
g.L.new(wv.outputs["Fac"], cr.inputs[0])
g.L.new(cr.outputs[0], b_wood.inputs["Base Color"])
bpy.ops.mesh.primitive_cube_add(size=1, location=(XL / 2, -0.03, -0.011))
board = bpy.context.active_object
board.scale = (XL + 0.7, 0.36, 0.022)
board.data.materials.append(m_wood)
bv = board.modifiers.new("bev", "BEVEL")
bv.width = 0.006
bv.segments = 3
bpy.ops.mesh.primitive_plane_add(size=30, location=(XL / 2, 0, -0.0221))
tab = bpy.context.active_object
tab.data.materials.append(principled("table", tuple(float(v) for v in A.get("tablec", "0.03,0.022,0.018").split(",")), rough=0.5)[0])
# боке гирлянды: светящиеся шарики далеко сзади
NB_ = int(A.get("nbokeh", "90"))
if NB_:
    bcols = [(1.0, 0.62, 0.22), (1.0, 0.80, 0.45), (1.0, 0.25, 0.12), (0.35, 1.0, 0.35), (1.0, 0.70, 0.30)]
    mats = []
    for i, c in enumerate(bcols):
        mm = bpy.data.materials.new(f"bk{i}")
        mm.use_nodes = True
        nt = mm.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*c, 1)
        em.inputs["Strength"].default_value = float(A.get("bkpow", "14"))
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(em.outputs[0], out.inputs[0])
        mats.append(mm)
    for i in range(NB_):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=float(A.get("bkr", "0.02")),
                                             location=(rng.uniform(-0.6, XL + 0.6), rng.uniform(1.0, 2.6), rng.uniform(0.05, 0.9)))
        bpy.context.active_object.data.materials.append(mats[i % len(mats)])

# ---------------- фрукты, нарезка ----------------
EVENTS = []
ci = 0
KNIFE = []                      # (кадр, x, y_плоскости, верх)
for fi, fn in enumerate(FRUITS):
    sp = SPEC[fn]
    x0 = fi * GAP
    pieces, planes, zc = fruit(fn, x0)
    rz = sp["r"][2]
    prev_th = 0
    for k in range(NCUT):
        pv, o, a, b_ = pieces[k]
        hf = CUT[ci]
        ci += 1
        th = b_ - a if k else (b_ + sp["r"][1])
        lean = math.degrees(min(0.5, prev_th * 1.1 / (2 * zc))) if k else 0.0
        fin = 90 - lean
        pv.rotation_mode = "XYZ"
        for f, ang in ((1, 0), (hf, 0), (hf + 2, 3), (hf + 5, 30), (hf + 7, fin * 0.78), (hf + 8.5, fin), (hf + 10.5, fin - 6), (hf + 12.5, fin)):
            pv.rotation_euler = (math.radians(ang), 0, 0)
            pv.keyframe_insert("rotation_euler", frame=f)
        if k:                                   # ломтик чуть отъезжает от ножа вперёд, пока падает
            for f, dy in ((1, 0), (hf, 0), (hf + 3, -0.002)):
                pv.location = (x0, a + dy, 0)
                pv.keyframe_insert("location", frame=f)
        EVENTS.append([round(hf, 2), fn, k, round(hf + 8.5, 2)])
        KNIFE.append((hf, x0, planes[k], 2 * rz + float(A.get("klift", "0.03"))))
        prev_th = th

# нож: настоящий профиль — прямой обух, лезвие с изгибом к острию, клин в сечении; ручка тёмного дерева с заклёпками
m_steel = principled("steel", (0.92, 0.93, 0.95), rough=float(A.get("krough", "0.14")), metal=1.0)[0]
m_hand = principled("handle", (0.10, 0.05, 0.025), rough=0.35, coat=0.8)[0]
KH, KT = float(A.get("kh", "0.036")), 0.0022
NU, NV = 48, 8
bm = bmesh.new()
grid = {}
for iu in range(NU + 1):
    u = iu / NU
    x = 0.07 - 0.165 * u
    ztop = KH if u < 0.58 else KH * (1 - 0.86 * ((u - 0.58) / 0.42) ** 2)
    zbot = 0.0 if u < 0.52 else KH * 0.14 * ((u - 0.52) / 0.48) ** 1.6
    for iv in range(NV + 1):
        v = iv / NV
        z = zbot + (ztop - zbot) * v
        ht = KT / 2 * (0.03 + 0.97 * v ** 0.7) * (1 - 0.7 * max(0, u - 0.8) / 0.2)
        for sd in (-1, 1):
            grid[(iu, iv, sd)] = bm.verts.new((x, sd * ht, z))
for iu in range(NU):
    for iv in range(NV):
        for sd in (-1, 1):
            q = [grid[(iu, iv, sd)], grid[(iu + 1, iv, sd)], grid[(iu + 1, iv + 1, sd)], grid[(iu, iv + 1, sd)]]
            bm.faces.new(q if sd > 0 else q[::-1])
    for iv in (0, NV):                         # кромка и обух
        q = [grid[(iu, iv, -1)], grid[(iu + 1, iv, -1)], grid[(iu + 1, iv, 1)], grid[(iu, iv, 1)]]
        bm.faces.new(q if iv == NV else q[::-1])
for iu in (0, NU):                             # пятка и остриё
    for iv in range(NV):
        q = [grid[(iu, iv, -1)], grid[(iu, iv + 1, -1)], grid[(iu, iv + 1, 1)], grid[(iu, iv, 1)]]
        bm.faces.new(q if iu == 0 else q[::-1])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
me = bpy.data.meshes.new("blade")
bm.to_mesh(me)
bm.free()
for p in me.polygons:
    p.use_smooth = True
me.materials.append(m_steel)
blade = bpy.data.objects.new("blade", me)
sc.collection.objects.link(blade)
parts = [blade]
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.0095, depth=0.10, location=(0.122, 0, KH * 0.62), rotation=(0, math.radians(90 - 5), 0))
hnd = bpy.context.active_object
hnd.scale = (1.35, 0.85, 1.0)
hnd.data.materials.append(m_hand)
parts.append(hnd)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.0105, depth=0.008, location=(0.072, 0, KH * 0.62), rotation=(0, math.radians(90), 0))
bol = bpy.context.active_object
bol.scale = (1.3, 0.9, 1.0)
bol.data.materials.append(m_steel)
parts.append(bol)
for rx_ in (0.10, 0.125, 0.15):                # заклёпки
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.0022, depth=0.0175, location=(rx_, 0, KH * 0.62 + (rx_ - 0.122) * 0.087), rotation=(math.radians(90), 0, 0))
    rv = bpy.context.active_object
    rv.data.materials.append(m_steel)
    parts.append(rv)
for p in parts:
    if p.type == "MESH" and p.data.polygons and p is not blade:
        for pl in p.data.polygons:
            pl.use_smooth = True
bpy.ops.object.select_all(action="DESELECT")
for p in parts:
    p.select_set(True)
bpy.context.view_layer.objects.active = blade
bpy.ops.object.join()
knife = blade
off = float(A.get("kx", "0.008"))
HIGH = float(A.get("khigh", "0.17"))                       # между разрезами нож уходит за верх кадра
knife.location = (KNIFE[0][1] + off, KNIFE[0][2] - 0.0009, HIGH)
knife.keyframe_insert("location", frame=1)
EASE = {}
prev_end = 1.0
for (hf, x, y, top) in KNIFE:
    t0 = max(prev_end + 1.0, hf - float(A.get("kdown", "3.5")))
    for f, z, ip in ((t0, HIGH, ("QUAD", "EASE_IN")), (hf, 0.0005, ("LINEAR", "AUTO")), (hf + 1.5, 0.0005, ("QUAD", "EASE_OUT"))):
        knife.location = (x + off, y - 0.0009, z)
        knife.keyframe_insert("location", frame=f)
        EASE[round(f, 3)] = ip
    prev_end = hf + 1.5
knife.location = (KNIFE[-1][1] + off, KNIFE[-1][2] - 0.0009, HIGH)      # после последнего разреза нож уходит вверх
knife.keyframe_insert("location", frame=prev_end + 6)
EASE[round(prev_end, 3)] = ("QUAD", "EASE_OUT")
for fc in knife.animation_data.action.fcurves:
    for kp in fc.keyframe_points:
        ip = EASE.get(round(kp.co[0], 3), ("LINEAR", "AUTO"))
        kp.interpolation = ip[0]
        kp.easing = ip[1]


# ---------------- свет ----------------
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


key = area("key", (-0.30, -0.40, 0.45), (0, 0, 0.03), 0.30, float(A.get("kpow", "30")), (1.0, 0.95, 0.88))
rim = area("rim", (0.15, 0.35, 0.30), (0, 0, 0.04), 0.35, float(A.get("rpow", "70")), (1.0, 0.85, 0.65))
kick = area("kick", (0.35, -0.10, 0.20), (0, 0, 0.04), 0.25, float(A.get("kkpow", "20")), (0.85, 0.92, 1.0))
top = area("top", (0.0, -0.05, 0.6), (0, 0, 0.0), 0.8, float(A.get("tpow", "8")))
for L in (key, rim, top, kick):                                  # свет едет вместе с камерой
    L["dx"] = L.location.x

# ---------------- камера: плавно едет вдоль ряда ----------------
cd = bpy.data.cameras.new("cam")
cd.lens = float(A.get("lens", "26"))
cd.sensor_fit = "VERTICAL"
cd.sensor_height = 24
cd.dof.use_dof = True
cd.dof.aperture_fstop = float(A.get("fstop", "8"))
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
sc.camera = cam
CY, CZ = float(A.get("camy", "-0.20")), float(A.get("camz", "0.17"))
TY, TZ = float(A.get("ty", "-0.035")), float(A.get("tz", "0.03"))
keys = [(1, 0.0)]
for fi in range(len(FRUITS)):                      # стоим у фрукта, пока режем; между тактами — быстрый перевод (с размытием)
    keys.append((CUT[fi * NCUT] - 1, fi * GAP))
    keys.append((CUT[fi * NCUT + NCUT - 1] + 1, fi * GAP + float(A.get("drift", "0.008"))))
keys.append((NF, keys[-1][1] + 0.006))
for f, x in keys:
    cam.location = (x, CY, CZ)
    tgt = Vector((x, TY, TZ))
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.dof.focus_distance = (tgt - cam.location).length
    cam.keyframe_insert("location", frame=f)
    cam.keyframe_insert("rotation_euler", frame=f)
    for L in (key, rim, top, kick):
        L.location.x = x + L["dx"]
        L.keyframe_insert("location", frame=f)
sc.render.use_motion_blur = A.get("mblur", "1") == "1"
sc.render.motion_blur_shutter = 0.5
cd.dof.keyframe_insert("focus_distance", frame=1)

# ---------------- рендер ----------------
if "range" in A:
    s0, e0 = map(int, A["range"].split("-"))
    frames = list(range(s0, min(e0, NF) + 1))
else:
    frames = [int(x) for x in A.get("frames", "1").split(",")]
json.dump({"cut": CUT, "events": EVENTS, "end": NF, "bpm": BPM, "beats": BEATS, "fruits": FRUITS, "ncut": NCUT},
          open(OUT / "events.json", "w"))
for f in frames:
    sc.frame_set(f)
    sc.render.filepath = str(OUT / f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print("кадр", f, flush=True)
