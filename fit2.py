"""Perfect fit — бесшовная петля (Beautiful Shorts, H91). Бесконечный пол с дырами, камера медленно едет вперёд;
кусочки по одному заходят в дыру и закрывают её «в ноль». За один круг камера проезжает ровно один шаг P:
дыры позади уже закрыты, впереди ещё пустые — последний кадр стыкуется с первым.
mode=tiles  — 8 стеклянных плиток въезжают с боков и падают в паз;
mode=gifts  — 6 коробок-подарков падают сверху в гнёзда;
mode=cake   — 6 кусочков торта падают сверху в противень;
mode=orn    — 8 стеклянных ёлочных шаров падают в коробку с золотыми перегородками (26.12, к Новому году);
mode=digits — золотые цифры «20 / 27» падают с поворотом в прорези той же формы в чёрном мраморе (26.12).
mode=flutes — 6 бокалов для шампанского (цветной хрусталь, золотой ободок) ложатся в бархатный футляр по форме (27.12).
  tpal=gem — плитки-самоцветы (рубин, сапфир, изумруд, аметист…), tpal=jewel — через одну золото и самоцвет (31.12 вечер).
mode=dice   — 6 радужных стеклянных кубиков-костей перекатываются по камню с боков и падают в гнёзда; сверху 1…6 (28.12).
mode=bricks — игрушечные кирпичики 1×1 с шипом падают сверху, отскакивают дважды и щёлкают в дыру-надпись «20/27» (пиксельный шрифт 3×5) (28.12);
  shape=heart|star|cat — дыра-картинка вместо надписи (29.12; cat — рыжий кот, цвет по букве).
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
sc.view_settings.view_transform = A.get("vt", "AgX")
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


def marble(name, base, vein, scale=6.0, rough=0.3, w=0.045, coat=0.12):
    m, b = mat(name, base, rough=rough, coat=coat)
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 8
    nz.inputs["Distortion"].default_value = 4.0
    rp = nt.nodes.new("ShaderNodeValToRGB")
    els = rp.color_ramp.elements
    els[0].position, els[0].color = 0.5 - w, (*base, 1)
    els[1].position, els[1].color = 0.5 + w, (*base, 1)
    mid = els.new(0.5)
    mid.color = (*vein, 1)
    if A.get("per") == "1":                   # мрамор периодичен по y с шагом P: (x, y, z) → (x, R·cos θ, R·sin θ + z), θ = 2πy/P —
        sp_ = nt.nodes.new("ShaderNodeSeparateXYZ")   # на стыке петли (кадр 240 → 1) жилки больше не перескакивают
        nt.links.new(tc.outputs["Position"], sp_.inputs[0])
        R_ = P / (2 * math.pi)

        def mth(op, a, b):
            n_ = nt.nodes.new("ShaderNodeMath")
            n_.operation = op
            for j_, v_ in enumerate((a, b)):
                if isinstance(v_, (int, float)):
                    n_.inputs[j_].default_value = v_
                else:
                    nt.links.new(v_, n_.inputs[j_])
            return n_.outputs[0]

        th = mth("MULTIPLY", sp_.outputs["Y"], 2 * math.pi / P)
        cb = nt.nodes.new("ShaderNodeCombineXYZ")
        nt.links.new(sp_.outputs["X"], cb.inputs["X"])
        nt.links.new(mth("MULTIPLY", mth("COSINE", th, 0.0), R_), cb.inputs["Y"])
        nt.links.new(mth("ADD", mth("MULTIPLY", mth("SINE", th, 0.0), R_), sp_.outputs["Z"]), cb.inputs["Z"])
        nt.links.new(cb.outputs["Vector"], nz.inputs["Vector"])
    else:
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


FLAT = MODE in ("orn", "digits", "flutes", "dice", "bricks")             # пол — плоское затенение: гладкое на кубе гнёт нормали у краёв (швы и «горы» в отражениях)


def box(name, size, loc, m, bevel=0.002, segs=3, smooth=True):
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
        p.use_smooth = smooth
    return o


# ---------------- размеры ----------------
if MODE == "tiles":
    HW, HD, DEP = 0.16, 0.24, 0.02          # дыра (x, y), глубина = толщина плитки
    NX, NY = 1, 8
elif MODE == "gifts":
    HW, HD, DEP = 0.17, 0.25, 0.06
    NX, NY = 2, 3
elif MODE == "orn":                         # ячейка = диаметр шара
    HW, HD, DEP = 0.17, 0.34, 0.045
    NX, NY = 2, 4
elif MODE == "digits":                      # блок 2×2 цифры
    HW, HD, DEP = 0.30, 0.40, 0.03
    NX, NY = 2, 2
elif MODE == "flutes":                      # футляр: 6 бокалов лёжа поперёк кадра, ножкой то влево, то вправо
    HW, HD, DEP = float(A.get("fw", "0.25")), float(A.get("fd", "0.384")), 0.03
    NX, NY = 1, 6
elif MODE == "dice":                        # кость = ячейка, утоплена целиком (верх вровень с полом)
    DS = float(A.get("ds", "0.075"))
    NX, NY = 2, 3
    HW, HD, DEP = NX * DS, NY * DS, DS
elif MODE == "bricks":                      # кирпичик 1×1 = клетка; дыра — надпись пиксельным шрифтом 3×5, строки через запятую («20,27» — «20» над «27»)
    CS = float(A.get("cs", "0.03"))
    F35 = {"0": ("###", "#.#", "#.#", "#.#", "###"), "1": (".#.", "##.", ".#.", ".#.", "###"), "2": ("###", "..#", "###", "#..", "###"),
           "3": ("###", "..#", ".##", "..#", "###"), "4": ("#.#", "#.#", "###", "..#", "..#"), "5": ("###", "#..", "###", "..#", "###"),
           "6": ("###", "#..", "###", "#.#", "###"), "7": ("###", "..#", "..#", ".#.", ".#."), "8": ("###", "#.#", "###", "#.#", "###"),
           "9": ("###", "#.#", "###", "..#", "###")}
    SHAPES = {                               # shape= — дыра-картинка вместо надписи (29.12)
        "heart": (".##...##.", "####.####", "#########", "#########", ".#######.", "..#####..", "...###...", "....#...."),
        "star": ("....#....", "...###...", "#########", ".#######.", "..#####..", "..##.##..", ".##...##."),
        "cat": ("o.........o", "oo.......oo", "opo.....opo", "oppoOoOoppo", "ooggoOoggoo", "oogkooogkoo",
                "ooooopooooo", "ooowwkwwooo", ".ooowwwooo.", "..ooooooo.."),   # рыжий кот: буквы — цвета CPAL, # — радуга
    }
    CPAL = {"o": (1.0, 0.55, 0.10), "O": (0.70, 0.33, 0.05), "w": (1.0, 1.0, 1.0), "k": (0.06, 0.06, 0.07),
            "p": (1.0, 0.55, 0.70), "g": (0.35, 0.88, 0.25), "y": (1.0, 0.85, 0.15)}
    GROWS = []
    if A.get("shape") in SHAPES:
        GROWS = list(SHAPES[A["shape"]])
    for ln in ([] if GROWS else A.get("text", "20,27").split(",")):
        r5 = [".".join(F35[ch][rr] for ch in ln) for rr in range(5)]
        if GROWS:
            GROWS.append("")
        GROWS.extend(r5)
    NX = max(len(r) for r in GROWS)
    GROWS = [r.ljust(NX, ".") for r in GROWS]
    NY = len(GROWS)
    BH = CS * float(A.get("bh", "1.15"))      # высота тела кирпичика = глубина дыры (шип торчит над полом)
    HW, HD, DEP = NX * CS, NY * CS, BH
    CELLCH = {(ix, NY - 1 - r): ch for r, row in enumerate(GROWS) for ix, ch in enumerate(row) if ch != "."}
    BCELLS = set(CELLCH)
else:                                       # cake
    HW, HD, DEP = 0.17, 0.25, 0.045
    NX, NY = 2, 3
P = float(A.get("pitch", str(HD + 0.36)))   # шаг дыр по y = путь камеры за круг
GAP = 0.0015                                # щель между кусочками
WF = 0.9
KS = range(-3, 5)                           # дыры от −3 до 4 (−: закрыты, 0: закрывается, +: пустые)

# ---------------- пол ----------------
if MODE in ("tiles", "dice", "bricks"):
    fb = tuple(float(v) for v in A.get("fbase", "0.11,0.11,0.12").split(","))
    fv = tuple(float(v) for v in A.get("fvein", "0.30,0.30,0.32").split(","))
    m_floor = marble("floor", fb, fv, scale=2.5, rough=float(A.get("frough", "0.35")), w=0.03)   # тёмный камень — радуга ярче
    m_pit = mat("pit", (0.005, 0.005, 0.006), rough=0.8)[0]
elif MODE == "gifts":
    m_floor = marble("floor", (0.02, 0.09, 0.05), (0.80, 0.60, 0.22), scale=3.0, rough=0.3, w=0.012)   # тёмно-зелёный мрамор с тонкими золотыми жилками
    m_pit = mat("pit", (0.35, 0.02, 0.04), rough=0.8)[0]                                       # красный бархат внутри
elif MODE == "orn":
    m_floor = marble("floor", (0.012, 0.022, 0.065), (0.70, 0.52, 0.20), scale=2.5, rough=float(A.get("frough", "0.45")), w=0.008,
                     coat=float(A.get("fcoat", "0")))  # тёмно-синий мрамор с золотом
    m_pit = mat("pit", (0.72, 0.58, 0.40), rough=0.6)[0]                                       # шампань-атлас внутри коробки
elif MODE == "digits":
    m_floor = marble("floor", (0.010, 0.010, 0.012), (0.75, 0.58, 0.25), scale=2.2, rough=float(A.get("frough", "0.4")), w=0.006,
                     coat=float(A.get("fcoat", "0")))  # чёрный мрамор с золотом
    m_pit = mat("pit", (0.40, 0.02, 0.04), rough=0.8)[0]                                       # красный бархат в прорезях
elif MODE == "flutes":
    m_floor = marble("floor", (0.010, 0.010, 0.012), (0.75, 0.58, 0.25), scale=2.2, rough=float(A.get("frough", "0.4")), w=0.006,
                     coat=float(A.get("fcoat", "0")))  # чёрный мрамор с золотом
    vc = tuple(float(v) for v in A.get("vcol", "0.30,0.012,0.03").split(","))
    m_pit = mat("velvet", vc, rough=0.9)[0]                                                    # бархат футляра (бордо)
    bs = m_pit.node_tree.nodes["Principled BSDF"]
    try:
        bs.inputs["Sheen Weight"].default_value = 0.8                                          # бархатный отлив по краям
        bs.inputs["Sheen Tint"].default_value = (1.0, 0.55, 0.55, 1)
    except Exception:
        pass
else:
    m_floor = wood("floor")                                                                    # стол тёмного ореха
    m_pit = mat("pit", (0.05, 0.05, 0.055), rough=0.6)[0]                                       # противень — тёмный
TH = 0.08                                    # толщина пола
yl, yh = KS[0] * P - P / 2, KS[-1] * P + P / 2
segs = []
for k in KS:                                 # пол собирается полосами вокруг дыр (без булевых операций)
    yc = k * P
    segs.append((yc + HD / 2, yc + P - HD / 2, -WF / 2, WF / 2))          # между дырами — во всю ширину
    if MODE == "bricks":                      # по бокам блока — полосы; внутри блока пол — клетки без кирпичика (полосами по рядам)
        segs.append((yc - HD / 2, yc + HD / 2, -WF / 2, -HW / 2))
        segs.append((yc - HD / 2, yc + HD / 2, HW / 2, WF / 2))
        for iy in range(NY):
            ix = 0
            while ix < NX:
                if (ix, iy) in BCELLS:
                    ix += 1
                    continue
                j = ix
                while j < NX and (j, iy) not in BCELLS:
                    j += 1
                segs.append((yc - HD / 2 + iy * CS, yc - HD / 2 + (iy + 1) * CS, -HW / 2 + ix * CS, -HW / 2 + j * CS))
                ix = j
        continue
    if MODE == "digits":
        continue                              # у цифр полоса с прорезями — отдельно, булевой разностью
    if MODE == "flutes":                      # по бокам футляра — мрамор с отступом под золотую рамку
        segs.append((yc - HD / 2, yc + HD / 2, -WF / 2, -HW / 2))
        segs.append((yc - HD / 2, yc + HD / 2, HW / 2, WF / 2))
        continue
    segs.append((yc - HD / 2, yc + HD / 2, -WF / 2, -HW / 2))             # слева от дыры
    segs.append((yc - HD / 2, yc + HD / 2, HW / 2, WF / 2))               # справа
for i, (y0, y1, x0, x1) in enumerate(segs):
    box(f"fl{i}", (x1 - x0, y1 - y0, TH), ((x0 + x1) / 2, (y0 + y1) / 2, -TH / 2), m_floor, bevel=0, smooth=not FLAT)
for k in KS:                                 # дно дыры
    if MODE == "flutes":
        continue                              # у футляра дна нет: бархатный брусок с ложементами (ниже)
    box(f"pit{k}", (HW, HD, 0.004), (0, k * P, -DEP - 0.002), m_pit, bevel=0, smooth=not FLAT)

# ---------------- бокалы для шампанского: тело вращения ----------------
FL = {}
if MODE == "flutes":
    FLEN = float(A.get("flen", "0.205"))      # длина бокала (ножка + чаша)
    # профиль (r, u) снаружи от дна ножки к ободку и обратно по внутренней стенке чаши; u — доля длины
    OUTER = [(0.0, 0.0), (0.118, 0.0), (0.118, 0.018), (0.100, 0.025), (0.040, 0.038), (0.021, 0.062), (0.020, 0.420),
             (0.022, 0.445), (0.040, 0.470), (0.066, 0.520), (0.088, 0.600), (0.100, 0.700), (0.104, 0.800),
             (0.102, 0.900), (0.098, 1.0)]
    INNER = [(0.092, 1.0), (0.096, 0.900), (0.098, 0.800), (0.094, 0.700), (0.082, 0.605), (0.060, 0.535),
             (0.034, 0.492), (0.0, 0.482)]
    RMAX = 0.118 * FLEN

    def lathe(prof, sign, grow=0.0, seg=56):
        """тело вращения вдоль x (sign — куда смотрит чаша), центр — середина длины"""
        verts, faces, rings = [], [], []
        for r, u in prof:
            x = sign * (u - 0.5) * FLEN * (1 + grow * 0.25)
            rr = r * FLEN * (1 + grow) + (grow * 0.02 if r > 0 else 0.0)
            if rr <= 1e-9:
                verts.append((x, 0.0, 0.0))
                rings.append([len(verts) - 1])
            else:
                ring = []
                for j in range(seg):
                    a = 2 * math.pi * j / seg
                    verts.append((x, rr * math.cos(a), rr * math.sin(a)))
                    ring.append(len(verts) - 1)
                rings.append(ring)
        for ra, rb in zip(rings, rings[1:]):
            if len(ra) == 1 and len(rb) == 1:
                continue
            if len(ra) == 1:
                for j in range(seg):
                    faces.append((ra[0], rb[(j + 1) % seg], rb[j]))
            elif len(rb) == 1:
                for j in range(seg):
                    faces.append((ra[j], ra[(j + 1) % seg], rb[0]))
            else:
                for j in range(seg):
                    faces.append((ra[j], ra[(j + 1) % seg], rb[(j + 1) % seg], rb[j]))
        if sign < 0:
            faces = [tuple(reversed(f)) for f in faces]
        me = bpy.data.meshes.new("flute")
        me.from_pydata(verts, [], faces)
        me.update()
        me.validate()
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        for pg in me.polygons:
            pg.use_smooth = True
        return me

    SOLID = OUTER + [(0.0, 1.0)]              # для ложемента — сплошной силуэт с запасом
    for sgn in (1, -1):
        FL[sgn] = (lathe(OUTER + INNER, sgn), lathe(SOLID, sgn, grow=float(A.get("grow", "0.06"))))
    FZ = float(A.get("fz", "0.002"))          # ось бокала чуть выше бархата: ножка видна целиком, чаша и подставка утоплены почти наполовину
    m_frame = mat("frame", (1.0, 0.75, 0.30), rough=0.22, metal=1.0)[0]
    FWID = 0.006
    for k in KS:                              # бархатный брусок футляра с ложементами по форме бокалов + золотая рамка
        yc = k * P
        reg = box(f"case{k}", (HW, HD, TH), (0, yc, -TH / 2), m_pit, bevel=0, smooth=False)
        for iy in range(NY):
            sgn = 1 if iy % 2 == 0 else -1
            y = yc - HD / 2 + (HD / NY) * (iy + 0.5)
            co = bpy.data.objects.new(f"cut{k}_{iy}", FL[sgn][1])
            sc.collection.objects.link(co)
            co.location = (0.0, y, FZ)
            co.hide_render = True
            co.display_type = "WIRE"
            md = reg.modifiers.new(f"b{iy}", "BOOLEAN")
            md.operation = "DIFFERENCE"
            md.solver = "EXACT"
            md.object = co
        for (sx_, sy_, x_, y_) in ((HW + 2 * FWID, FWID, 0, yc - HD / 2 - FWID / 2), (HW + 2 * FWID, FWID, 0, yc + HD / 2 + FWID / 2),
                                   (FWID, HD, -HW / 2 - FWID / 2, yc), (FWID, HD, HW / 2 + FWID / 2, yc)):
            box(f"fr{k}_{x_:.2f}_{y_:.2f}", (sx_, sy_, 0.004), (x_, y_, 0.0005), m_frame, bevel=0.0012, segs=2)

# ---------------- цифры: меши из текста ----------------
FONT = None
DIG = {}
if MODE == "digits":
    for fp in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
               "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"):
        if os.path.exists(fp):
            FONT = bpy.data.fonts.load(fp)
            break
    print("шрифт:", FONT.filepath if FONT else "встроенный", flush=True)

    def text_mesh(ch, size, extrude, offset=0.0, bevel=0.0):
        cu = bpy.data.curves.new("txt", "FONT")
        cu.body = ch
        if FONT:
            cu.font = FONT
        cu.size = size
        cu.extrude = extrude
        cu.offset = offset
        cu.bevel_depth = bevel
        cu.bevel_resolution = 2
        cu.resolution_u = 16
        try:
            cu.fill_mode = "BOTH"
        except Exception:
            pass
        ob = bpy.data.objects.new("txt", cu)
        sc.collection.objects.link(ob)
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        bpy.data.objects.remove(ob, do_unlink=True)
        return me

    def bbox(me):
        xs = [v.co.x for v in me.vertices]
        ys = [v.co.y for v in me.vertices]
        return min(xs), max(xs), min(ys), max(ys)

    DH = float(A.get("dh", "0.16"))           # высота цифры
    _r = text_mesh("0", 1.0, 0.0)
    x0_, x1_, y0_, y1_ = bbox(_r)
    FS = DH / (y1_ - y0_)
    BEV = 0.0012
    for ch in "027":
        ref = text_mesh(ch, FS, 0.0)
        a0, a1, b0, b1 = bbox(ref)
        cx_, cy_ = (a0 + a1) / 2, (b0 + b1) / 2
        piece = text_mesh(ch, FS, DEP / 2 - BEV, offset=-BEV, bevel=BEV)
        cut = text_mesh(ch, FS, 0.05, offset=0.0012)
        for me in (piece, cut):
            for v in me.vertices:
                v.co.x -= cx_
                v.co.y -= cy_
        for pg in piece.polygons:
            pg.use_smooth = False
        DIG[ch] = (piece, cut)
    CHARS = {(0, 1): "2", (1, 1): "0", (0, 0): "2", (1, 0): "7"}
    for k in KS:                              # полоса с прорезями: брусок минус четыре цифры
        yc = k * P
        reg = box(f"reg{k}", (WF, HD, TH), (0, yc, -TH / 2), m_floor, bevel=0, smooth=False)
        for (ix, iy), ch in CHARS.items():
            x = -HW / 2 + (HW / NX) * (ix + 0.5)
            y = yc - HD / 2 + (HD / NY) * (iy + 0.5)
            co = bpy.data.objects.new(f"cut{k}_{ix}{iy}", DIG[ch][1])
            sc.collection.objects.link(co)
            co.location = (x, y, 0.0)
            co.hide_render = True
            co.display_type = "WIRE"
            md = reg.modifiers.new(f"b{ix}{iy}", "BOOLEAN")
            md.operation = "DIFFERENCE"
            md.solver = "EXACT"
            md.object = co

# ---------------- коробка для шаров: золотые перегородки ----------------
if MODE == "orn":
    m_wall = mat("wall", (1.0, 0.75, 0.30), rough=0.25, metal=1.0)[0]
    WT = 0.003
    for k in KS:
        yc = k * P
        for j in range(1, NX):                # вдоль y
            x = -HW / 2 + HW / NX * j
            box(f"wy{k}_{j}", (WT, HD, DEP - 0.006), (x, yc, -DEP / 2 - 0.003), m_wall, bevel=0.0008, segs=2)
        for j in range(1, NY):                # вдоль x
            y = yc - HD / 2 + HD / NY * j
            box(f"wx{k}_{j}", (HW, WT, DEP - 0.006), (0, y, -DEP / 2 - 0.003), m_wall, bevel=0.0008, segs=2)
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -TH - 0.001))
bpy.context.active_object.data.materials.append(mat("under", (0.02, 0.02, 0.02), rough=0.9)[0])

# ---------------- кирпичик: тело с фаской + шип сверху, одна сетка на все ----------------
BR = {}
if MODE == "bricks":
    _bs = CS - GAP
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    _c = bpy.context.active_object
    _c.scale = (_bs, _bs, BH - GAP)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    _bv = _c.modifiers.new("bev", "BEVEL")
    _bv.width = _bs * float(A.get("bbev", "0.08"))
    _bv.segments = 3
    _bv.limit_method = "NONE"
    try:
        _bv.harden_normals = True
    except Exception:
        pass
    bpy.ops.object.shade_smooth()
    bpy.ops.object.modifier_apply(modifier="bev")
    SH = _bs * float(A.get("sh", "0.20"))     # высота шипа
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=_bs * float(A.get("sr", "0.31")), depth=SH,
                                        location=(0, 0, (BH - GAP) / 2 + SH / 2 - 0.0003))
    _s = bpy.context.active_object
    _sv = _s.modifiers.new("bev", "BEVEL")
    _sv.width = SH * 0.3
    _sv.segments = 3
    _sv.limit_method = "ANGLE"
    try:
        _sv.harden_normals = True
    except Exception:
        pass
    bpy.ops.object.shade_smooth()
    bpy.ops.object.modifier_apply(modifier="bev")
    bpy.ops.object.select_all(action="DESELECT")
    _c.select_set(True)
    _s.select_set(True)
    bpy.context.view_layer.objects.active = _c
    bpy.ops.object.join()
    BR["mesh"] = _c.data
    BR["mesh"].materials.append(mat("tmp_brick", (1, 1, 1))[0])
    bpy.data.objects.remove(_c, do_unlink=True)
    BRM = {}
    _rows = sorted({c_[1] for c_ in BCELLS}, reverse=True)     # ряды сверху (дальний край) вниз — радуга от красного к фиолетовому

    def brick_mat(iy, ix=None):
        ch_ = CELLCH.get((ix, iy), "#")
        key = iy if ch_ == "#" else ch_
        if key in BRM:
            return BRM[key]
        import colorsys
        h_ = float(A.get("hue1", "0.80")) * _rows.index(iy) / max(1, len(_rows) - 1)
        c_ = tuple(v ** 2.2 for v in colorsys.hsv_to_rgb(h_, float(A.get("bsat", "0.88")), 1.0))
        if ch_ != "#":                        # картинка: цвет по букве
            c_ = tuple(v ** 2.2 for v in CPAL[ch_])
        if A.get("bmat", "plastic") == "glass":
            m_ = mat(f"bglass{iy}", c_, rough=0.04, trans=0.5, coat=1.0, ior=1.5, emit=float(A.get("temit", "0.25")))[0]
        else:                                 # глянцевый пластик игрушки
            m_ = mat(f"bplast{iy}", c_, rough=float(A.get("brough", "0.16")), coat=0.5, emit=float(A.get("temit", "0.25")))[0]
        BRM[key] = m_
        return m_

# ---------------- кусочки ----------------
cw, cd = HW / NX, HD / NY
cells = []                                   # (ix, iy) в порядке заполнения: от дальнего края к ближнему
DROLL = A.get("droll", "y")                  # кости: y — катятся снизу кадра вверх (ближний ряд первым), x — с боков
for iy in (range(NY) if MODE == "dice" and DROLL == "y" else reversed(range(NY))):
    for ix in range(NX):
        if MODE != "bricks" or (ix, iy) in BCELLS:
            cells.append((ix, iy))
N = len(cells)
t_first = float(A.get("t0", {"dice": "1.1", "bricks": "0.55"}.get(MODE, "0.75")))
t_step = float(A.get("step", {"orn": "0.72", "digits": "1.35", "dice": "1.03", "bricks": "0.138"}.get(MODE, str(6.4 / N))))
TIMES = [round((t_first + i * t_step) * FPS) for i in range(N)]    # кадр «посадки» каждого кусочка
PAL = {
    "tiles": [(0.95, 0.15, 0.20), (1.0, 0.45, 0.05), (1.0, 0.80, 0.10), (0.25, 0.80, 0.25),
              (0.10, 0.70, 0.75), (0.15, 0.35, 0.95), (0.50, 0.20, 0.90), (0.95, 0.30, 0.65)],
    "gifts": [(0.80, 0.04, 0.06), (0.95, 0.70, 0.20), (0.06, 0.40, 0.18), (0.12, 0.25, 0.70), (0.95, 0.95, 0.95), (0.60, 0.08, 0.35)],
    "cake": [(0.40, 0.20, 0.08), (0.95, 0.75, 0.80), (0.98, 0.95, 0.85), (0.55, 0.85, 0.55), (0.95, 0.85, 0.40), (0.60, 0.35, 0.65)],
    "orn": [(0.62, 0.012, 0.02)] * 8,
    "digits": [tuple(float(v) for v in A.get("gcol", "0.92,0.58,0.16").split(","))] * 4,
    "bricks": [(1, 1, 1)],
    "dice": [(0.95, 0.10, 0.15), (1.0, 0.42, 0.03), (1.0, 0.80, 0.08), (0.15, 0.80, 0.25), (0.10, 0.40, 0.98), (0.55, 0.15, 0.95)],
    "flutes": [(1.0, 0.72, 0.30), (1.0, 0.45, 0.58), (0.35, 0.92, 0.55), (0.40, 0.60, 1.0), (0.75, 0.45, 1.0), (0.96, 0.96, 0.98)],
}[MODE]
# ёлочные шары: (основа, металл основы, узор, металл узора, рисунок) — как LOOKS в ornament.py
ORN_LOOKS = [
    ((0.62, 0.012, 0.02), 0.55, (1.0, 0.68, 0.18), 0.85, "bands"),     # красный с золотыми поясками
    ((0.80, 0.42, 0.05), 0.70, (0.60, 0.008, 0.03), 0.30, "swirl"),    # золото с рубиновой спиралью
    ((0.008, 0.26, 0.07), 0.60, (1.0, 0.68, 0.18), 0.60, "equator"),   # изумруд с золотым поясом
    ((0.010, 0.040, 0.42), 0.60, (0.92, 0.93, 0.96), 1.0, "swirl"),    # сапфир с серебром
    ((0.92, 0.42, 0.40), 0.35, (0.95, 0.93, 0.90), 0.0, "bands"),      # розовое золото с белым
    ((0.80, 0.80, 0.83), 0.25, (1.0, 0.68, 0.18), 0.85, "equator"),    # жемчуг с золотом
    ((0.22, 0.03, 0.55), 0.55, (1.0, 0.68, 0.18), 0.85, "swirl"),      # фиолетовый с золотом
    ((0.30, 0.55, 0.92), 0.60, (0.95, 0.95, 0.97), 0.0, "bands"),      # морозно-голубой с белым
]
TPAL = A.get("tpal", "rainbow")
GEMS = [(0.62, 0.010, 0.040), (0.010, 0.10, 0.62), (0.015, 0.45, 0.12), (0.30, 0.03, 0.62),   # рубин, сапфир, изумруд, аметист
        (0.95, 0.42, 0.02), (0.01, 0.40, 0.48), (0.80, 0.08, 0.30), (0.85, 0.65, 0.05)]      # янтарь, бирюза, розовый турмалин, цитрин
mats = {}


def piece_mat(i):
    if i in mats:
        return mats[i]
    c = PAL[i % len(PAL)]
    if MODE == "tiles" and TPAL in ("gem", "jewel"):   # 31.12 вечер: плитки-самоцветы (gem) / через одну — золото (jewel)
        if TPAL == "jewel" and i % 2 == 0:
            m = mat(f"gold{i}", (1.0, 0.71, 0.29), rough=float(A.get("grough", "0.18")), metal=1.0, coat=0.3)[0]
        else:
            g = GEMS[(i // (2 if TPAL == "jewel" else 1)) % len(GEMS)]
            m = mat(f"gem{i}", g, rough=0.02, trans=float(A.get("gtrans", "0.7")), coat=1.0, ior=1.6, emit=float(A.get("temit", "0.25")))[0]
    elif MODE in ("tiles", "dice"):
        m = mat(f"glass{i}", c, rough=0.04, trans=0.5, coat=1.0, ior=1.5, emit=float(A.get("temit", "0.25")))[0]
    elif MODE == "orn":
        m = orn_mat(i)
    elif MODE == "digits":
        m = mat(f"goldd{i}", c, rough=float(A.get("grough", "0.18")), metal=1.0, coat=0.3)[0]
    elif MODE == "flutes":
        m = mat(f"crystal{i}", c, rough=0.0, trans=1.0, ior=1.5)[0]
    elif MODE == "gifts":
        m = mat(f"paper{i}", c, rough=0.35, coat=0.4)[0]
    else:
        m = cake_mat(i, c)
    mats[i] = m
    return m


def orn_mat(i):
    """глянцевый шар + узор по направлению точки на сфере (Object-координаты — узор едет вместе с шаром)"""
    base, bm, pat, pm, kind = ORN_LOOKS[i % len(ORN_LOOKS)]
    m = bpy.data.materials.new(f"orn{i}")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    out = nt.nodes["Material Output"]

    def bsdf(rgb, metal):
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        b.inputs["Base Color"].default_value = (*rgb, 1)
        b.inputs["Metallic"].default_value = metal
        b.inputs["Roughness"].default_value = 0.12 if metal < 0.9 else 0.16
        b.inputs["Coat Weight"].default_value = 1.0
        b.inputs["Coat Roughness"].default_value = 0.03
        return b

    def mth(op, a, b=None):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        for j, x in enumerate((a, b)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                n.inputs[j].default_value = x
            else:
                nt.links.new(x, n.inputs[j])
        return n.outputs[0]

    def smooth(x, lo, hi):
        n = nt.nodes.new("ShaderNodeMapRange")
        n.interpolation_type = "SMOOTHSTEP"
        nt.links.new(x, n.inputs["Value"])
        n.inputs["From Min"].default_value = lo
        n.inputs["From Max"].default_value = hi
        return n.outputs["Result"]

    tc = nt.nodes.new("ShaderNodeTexCoord")
    nv = nt.nodes.new("ShaderNodeVectorMath")
    nv.operation = "NORMALIZE"
    nt.links.new(tc.outputs["Object"], nv.inputs[0])
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(nv.outputs["Vector"], sp.inputs[0])
    X, Y, Z = sp.outputs["X"], sp.outputs["Y"], sp.outputs["Z"]
    if kind == "swirl":
        ang = mth("ARCTAN2", Y, X)
        v = mth("SINE", mth("ADD", mth("MULTIPLY", ang, 6.0), mth("MULTIPLY", Z, 5.5)))
        mk = smooth(v, 0.55, 0.68)
    elif kind == "bands":
        v = mth("ABSOLUTE", mth("SINE", mth("MULTIPLY", Z, 7.0)))
        mk = smooth(v, 0.84, 0.90)
    else:                                     # equator: широкий пояс + две тонкие линии
        az = mth("ABSOLUTE", Z)
        mk = mth("MAXIMUM", mth("SUBTRACT", 1.0, smooth(az, 0.20, 0.23)),
                 mth("SUBTRACT", 1.0, smooth(mth("ABSOLUTE", mth("SUBTRACT", az, 0.34)), 0.02, 0.035)))
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mk, mx.inputs[0])
    nt.links.new(bsdf(base, bm).outputs[0], mx.inputs[1])
    nt.links.new(bsdf(pat, pm).outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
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


# ---------------- кости: одно тело со скруглёнными рёбрами + один меш точек на все кости ----------------
DICE = {}
if MODE == "dice":
    import bmesh
    from mathutils import Matrix, Quaternion
    _s = DS - GAP
    bpy.ops.mesh.primitive_cube_add(size=_s, location=(0, 0, 0))
    _c = bpy.context.active_object
    _bv = _c.modifiers.new("bev", "BEVEL")
    _bv.width = _s * float(A.get("dbev", "0.14"))
    _bv.segments = 5
    _bv.limit_method = "NONE"
    try:
        _bv.harden_normals = True             # плоские грани остаются плоскими, скругления — гладкие
    except Exception:
        pass
    bpy.ops.object.shade_smooth()
    bpy.ops.object.modifier_apply(modifier="bev")
    DICE["body"] = _c.data
    bpy.data.objects.remove(_c, do_unlink=True)
    # грани: значение → (нормаль, ось u, ось v); противоположные дают 7
    FACES = {1: ((0, 0, 1), (1, 0, 0), (0, 1, 0)), 6: ((0, 0, -1), (1, 0, 0), (0, -1, 0)),
             2: ((1, 0, 0), (0, 1, 0), (0, 0, 1)), 5: ((-1, 0, 0), (0, -1, 0), (0, 0, 1)),
             3: ((0, 1, 0), (-1, 0, 0), (0, 0, 1)), 4: ((0, -1, 0), (1, 0, 0), (0, 0, 1))}
    q_ = _s * 0.27
    PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (-1, 1), (1, -1), (1, 1)],
            5: [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}
    bm = bmesh.new()
    pr, pd = _s * float(A.get("pipr", "0.085")), 0.002
    for v, (nrm, ua, va) in FACES.items():
        n_, u_, w_ = Vector(nrm), Vector(ua), Vector(va)
        for a_, b_ in PIPS[v]:
            pos = n_ * (_s / 2 - pd / 2 + 0.0006) + u_ * (a_ * q_) + w_ * (b_ * q_)
            M = Matrix.Translation(pos) @ n_.to_track_quat("Z", "Y").to_matrix().to_4x4()
            bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=24, radius1=pr, radius2=pr, depth=pd, matrix=M)
    _pm = bpy.data.meshes.new("pips")
    bm.to_mesh(_pm)
    bm.free()
    for pg in _pm.polygons:
        pg.use_smooth = True
    m_pip = mat("pip", (0.95, 0.95, 0.93), rough=0.3, coat=0.5, emit=float(A.get("pemit", "0.3")))[0]
    _pm.materials.append(m_pip)
    DICE["pips"] = _pm
    _pb = mat("tmp_body", (1, 1, 1))[0]
    DICE["body"].materials.append(_pb)

    def qy(deg):
        return Quaternion((0.0, 1.0, 0.0), math.radians(deg))

    def q_top(v):
        """поворот, который ставит грань v наверх"""
        n_ = Vector(FACES[v][0])
        if v == 6:
            return Quaternion((1.0, 0.0, 0.0), math.pi)
        if v == 1:
            return Quaternion()
        return n_.rotation_difference(Vector((0, 0, 1)))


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
    if MODE == "bricks":                      # кирпичик: тело утоплено вровень с полом, шип торчит
        o = bpy.data.objects.new(f"p{k}_{i}", BR["mesh"])
        sc.collection.objects.link(o)
        o.material_slots[0].link = "OBJECT"
        o.material_slots[0].material = brick_mat(iy, ix)
        zf = -DEP + BH / 2
        o.location = (x, y, zf)
        return o, (x, y, zf)
    if MODE == "dice":                        # стеклянная кость + белые точки (дочерний объект)
        o = bpy.data.objects.new(f"p{k}_{i}", DICE["body"])
        sc.collection.objects.link(o)
        o.material_slots[0].link = "OBJECT"
        o.material_slots[0].material = m
        pp = bpy.data.objects.new(f"pp{k}_{i}", DICE["pips"])
        sc.collection.objects.link(pp)
        pp.parent = o
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = q_top(i % 6 + 1)   # закрытые гнёзда: та же цифра сверху, что ляжет в кадре
        o.location = (x, y, zf)
        return o, (x, y, zf)
    if MODE == "flutes":                      # бокал + золотой ободок
        sgn = 1 if iy % 2 == 0 else -1
        zf = FZ
        o = bpy.data.objects.new(f"p{k}_{i}", FL[sgn][0])
        sc.collection.objects.link(o)
        o.data = FL[sgn][0].copy()
        o.data.materials.append(m)
        o.location = (x, y, zf)
        rx = sgn * 0.5 * FLEN
        rr = 0.095 * FLEN
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.0011, major_segments=56, minor_segments=8,
                                         location=(x + rx, y, zf), rotation=(0, math.radians(90), 0))
        rim = bpy.context.active_object
        bpy.ops.object.shade_smooth()
        rim.data.materials.append(m_gold)
        rim.parent = o
        rim.matrix_parent_inverse = o.matrix_world.inverted()
        return o, (x, y, zf)
    if MODE == "digits":
        ch = CHARS[(ix, iy)]
        o = bpy.data.objects.new(f"p{k}_{i}", DIG[ch][0])
        sc.collection.objects.link(o)
        if not o.data.materials:
            o.data.materials.append(m)
        o.location = (x, y, zf)
        return o, (x, y, zf)
    if MODE == "orn":                         # шар во всю ячейку + колпачок с петелькой
        r = min(cw, cd) / 2 - 0.0035
        zf = -DEP + r
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r, location=(x, y, zf))
        o = bpy.context.active_object
        o.name = f"p{k}_{i}"
        bpy.ops.object.shade_smooth()
        o.data.materials.append(m)
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r * 0.33, depth=r * 0.42, location=(x, y, zf + r * 0.98))
        cap = bpy.context.active_object
        bpy.ops.object.shade_smooth()
        cap.data.materials.append(m_gold)
        bpy.ops.mesh.primitive_torus_add(major_radius=r * 0.16, minor_radius=r * 0.035, location=(x, y, zf + r * 1.32),
                                         rotation=(math.radians(90), 0, 0))
        lp = bpy.context.active_object
        lp.data.materials.append(m_gold)
        for c in (cap, lp):
            c.parent = o
            c.matrix_parent_inverse = o.matrix_world.inverted()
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
ROLLS = []                                   # удары перекатов (кости) — для звука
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
        elif MODE == "dice":                  # кость катится по камню (ребро за ребром) и падает в своё гнездо
            RF = int(A.get("rf", "5"))        # кадров на перекат
            DROP = int(A.get("drop", "4"))
            zr = DS / 2                       # центр кости, лежащей на полу
            qf = q_top(i % 6 + 1)            # сверху 1, 2, 3 … 6 — по порядку посадки
            if DROLL == "y":                  # снизу кадра вверх, по уже заполненным гнёздам ряда ближе
                NR = int(A.get("nroll", "4")) + iy
                ax0, axe = y - DS * NR, y
                qr = lambda deg: Quaternion((1.0, 0.0, 0.0), math.radians(-deg))
            else:                             # с боков: левая колонка слева направо, правая — справа налево
                dr = 1 if ix == 0 else -1
                NR = int(A.get("nroll", "4")) + 1
                ax0, axe = x - dr * DS * NR, x
                qr = lambda deg, dr=dr: qy(dr * deg)
            sg = 1 if axe > ax0 else -1
            q0 = qr(-90 * NR) @ qf
            te = tl - DROP                    # кость над гнездом
            starts = [te - (NR - j) * RF for j in range(NR)]

            def pose(f):
                if f <= starts[0]:
                    return ax0, zr, q0
                for j, s0_ in enumerate(starts):
                    if s0_ < f <= s0_ + RF:
                        u = (f - s0_) / RF
                        ph = math.radians(90 * (0.3 * u + 0.7 * u * u))
                        pv = ax0 + sg * DS * j + sg * DS / 2
                        return (pv + sg * (-DS / 2 * math.cos(ph) + DS / 2 * math.sin(ph)),
                                DS / 2 * (math.sin(ph) + math.cos(ph)), qr(math.degrees(ph)) @ (qr(90 * j) @ q0))
                if f <= tl:
                    u = (f - te) / DROP
                    return axe, zr - DS * u * u, qf
                return axe, zf + {2: 0.0025, 3: 0.0018, 4: 0.0, 6: 0.0007}.get(f - tl, 0.0), qf

            def place(f):
                a_, z_, q_ = pose(f)
                o.location = (x, a_, z_) if DROLL == "y" else (a_, y, z_)
                o.rotation_quaternion = q_

            if k >= 1:                        # следующие гнёзда: кости ещё за кадром (в кадре 241 они там же, где кости дыры 0 в кадре 1)
                place(1)
                o.hide_render = True
                for ch_ in o.children:
                    ch_.hide_render = True
                continue
            for f in range(1, T + 1):
                place(f)
                o.keyframe_insert("location", frame=f)
                o.keyframe_insert("rotation_quaternion", frame=f)
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
            ROLLS.extend([[s0_ + RF, i] for s0_ in starts[:-1]])
        elif MODE == "bricks":                # падает сверху, крутясь, отскакивает дважды и щёлкает на место
            o.rotation_mode = "XYZ"
            if k >= 1:                        # следующие дыры: кирпичики над кадром (в кадре 241 — как у дыры 0 в кадре 1)
                o.location = (x, y, 0.9)
                o.hide_render = True
                continue
            FALL, B1, B2 = int(A.get("fall", "14")), int(A.get("b1", "8")), int(A.get("b2", "5"))
            _pt = math.radians(float(A.get("pitch_deg", "62")))
            _dist = float(A.get("dist", "0.85"))
            _yc = float(A.get("ty0", "0.03")) - _dist * math.cos(_pt)
            _top = _pt - math.atan(12.0 / float(A.get("lens", "30")))     # верхний край кадра: угол под горизонтом
            h0 = _dist * math.sin(_pt) - (y - _yc) * math.tan(_top) + float(A.get("hpad", "0.06"))   # входит из-за верхнего края
            hb1, hb2 = BH * float(A.get("hb1", "0.55")), BH * float(A.get("hb2", "0.16"))
            r0 = (rng.uniform(-28, 28), rng.uniform(-28, 28), rng.choice([-1, 1]) * rng.uniform(90, 200))
            ts = tl - FALL

            def bpose(f):
                if f < ts:
                    return h0, 1.0, 0.001
                if f <= tl:
                    u = (f - ts) / FALL
                    ra = max(0.0, 1.0 - u / 0.85)
                    return h0 + (zf - h0) * u * u, ra * ra * (3 - 2 * ra), 1.0
                if f <= tl + B1:
                    s_ = (f - tl) / B1
                    return zf + hb1 * 4 * s_ * (1 - s_), 0.0, 1.0
                if f <= tl + B1 + B2:
                    s_ = (f - tl - B1) / B2
                    return zf + hb2 * 4 * s_ * (1 - s_), 0.0, 1.0
                return zf, 0.0, 1.0

            for f in sorted({1, max(1, ts - 1), T} | set(range(max(1, ts), min(T, tl + B1 + B2 + 1) + 1))):   # ключи только там, где движется
                zz, ra, s_ = bpose(f)
                o.location = (x, y, zz)
                o.rotation_euler = tuple(math.radians(v) * ra for v in r0)
                o.scale = (s_, s_, s_)
                o.keyframe_insert("location", frame=f)
                o.keyframe_insert("rotation_euler", frame=f)
                o.keyframe_insert("scale", frame=f)
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
        elif MODE in ("orn", "digits", "flutes"):
            if k >= 1:
                o.location = (x, y, 0.6)      # над кадром — не видно
                continue
            h0 = float(A.get("h0", "0.5")) + 0.02 * (i % 3)     # входит из-за верхнего края кадра
            fall = int(A.get("fall", "12" if MODE == "orn" else "16"))
            if MODE == "flutes":
                h0 = float(A.get("h0", "0.42")) + 0.02 * (i % 3)
            if MODE == "orn":
                r0 = (math.radians(rng.uniform(-35, 35)), math.radians(rng.uniform(-35, 35)), math.radians(rng.uniform(-60, 60)))
                bounce = ((tl, zf), (tl + 4, zf + 0.012), (tl + 8, zf), (tl + 11, zf + 0.003), (tl + 14, zf))
            elif MODE == "flutes":            # бокал плывёт вниз, разворачиваясь, и мягко ложится в бархат
                sgn = 1 if i % 2 == 0 else -1
                r0 = (math.radians(rng.uniform(-40, 40)), math.radians(rng.uniform(-15, 15)), sgn * math.radians(rng.uniform(60, 110)))
                bounce = ((tl, zf), (tl + 3, zf + 0.004), (tl + 6, zf), (tl + 8, zf + 0.001), (tl + 10, zf))
            else:                             # цифра крутится в воздухе и встаёт точно по прорези
                sgn = 1 if i % 2 == 0 else -1
                r0 = (math.radians(rng.uniform(-12, 12)), math.radians(rng.uniform(-12, 12)), sgn * math.radians(rng.uniform(100, 190)))
                bounce = ((tl, zf), (tl + 3, zf + 0.005), (tl + 6, zf), (tl + 8, zf + 0.0012), (tl + 10, zf))
            o.rotation_mode = "XYZ"
            o.scale = (0.001, 0.001, 0.001)
            o.location = (x, y, h0)
            o.rotation_euler = r0
            for f in (1, tl - fall - 1):
                o.keyframe_insert("scale", frame=f)
                o.keyframe_insert("location", frame=f)
                o.keyframe_insert("rotation_euler", frame=f)
            o.scale = (1, 1, 1)
            o.keyframe_insert("scale", frame=tl - fall)
            o.location = (x, y, h0)
            o.keyframe_insert("location", frame=tl - fall)
            o.keyframe_insert("rotation_euler", frame=tl - fall)
            o.rotation_euler = (0, 0, 0)
            o.keyframe_insert("rotation_euler", frame=tl - (4 if MODE in ("digits", "flutes") else 2))   # выровнена ещё над прорезью
            for f, zz in bounce:
                o.location = (x, y, zz)
                o.keyframe_insert("location", frame=f)
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR" if fc.data_path == "scale" else "BEZIER"
                    if fc.data_path == "location" and fc.array_index == 2 and abs(kp.co[0] - (tl - fall)) < 0.5:
                        kp.interpolation = "QUAD"
                        kp.easing = "EASE_IN"
                    if fc.data_path == "location" and fc.array_index == 2 and abs(kp.co[0] - tl) < 0.5:
                        kp.interpolation = "QUAD"
                        kp.easing = "EASE_OUT"
                    if fc.data_path == "rotation_euler" and abs(kp.co[0] - (tl - fall)) < 0.5:
                        kp.interpolation = "SINE"
                        kp.easing = "EASE_OUT"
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
RPOW = float(A.get("rpow", {"digits": "4", "orn": "20", "flutes": "6"}.get(MODE, "0")))
if RPOW > 0:                                  # софтбокс по зеркальному направлению от камеры — золото и глянец шаров светятся
    LIGHTS.append(area("soft", (0.0, 0.55, 0.95), (0, 0, 0), float(A.get("rsize", "1.0")), RPOW, (1.0, 0.97, 0.92)))
cd_ = bpy.data.cameras.new("cam")
cd_.lens = float(A.get("lens", "30"))
cd_.sensor_fit = "VERTICAL"
cd_.sensor_height = 24
cd_.dof.use_dof = True
cd_.dof.aperture_fstop = float(A.get("fstop", "8"))
cam = bpy.data.objects.new("cam", cd_)
sc.collection.objects.link(cam)
sc.camera = cam
PITCH = math.radians(float(A.get("pitch_deg", "60" if MODE == "orn" else "62")))
DIST = float(A.get("dist", "0.76" if MODE == "orn" else "0.85"))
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

if A.get("glow") == "1":                      # неоновое свечение: Fog Glow в композиторе (ореол вокруг ярких плиток)
    sc.use_nodes = True
    nt_ = sc.node_tree
    for nd in list(nt_.nodes):
        nt_.nodes.remove(nd)
    rl = nt_.nodes.new("CompositorNodeRLayers")
    gl = nt_.nodes.new("CompositorNodeGlare")
    gl.glare_type = "FOG_GLOW"
    gl.quality = "HIGH"
    gl.threshold = float(A.get("gthr", "0.8"))
    gl.size = int(A.get("gsize", "7"))
    co_ = nt_.nodes.new("CompositorNodeComposite")
    nt_.links.new(rl.outputs["Image"], gl.inputs["Image"])
    nt_.links.new(gl.outputs["Image"], co_.inputs["Image"])
    sc.render.use_compositing = True
json.dump({"events": EVENTS, "rolls": ROLLS, "loop": T, "mode": MODE, "n": N,
           "b": [int(A.get("b1", "8")), int(A.get("b2", "5"))]}, open(OUT / "events.json", "w"))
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
