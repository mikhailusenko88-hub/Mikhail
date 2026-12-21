# fluffy_tree.py — настоящая пушистая ёлка для ornament.py (tree=1 fluffy=1), H80.
# Исполняется внутри ornament.py через exec: общее пространство имён (bpy, bmesh, math, np, Vector, Matrix,
# A, sc, SEQ_FIMP, SEQ_FR, ORN_R, FT_H, FT_R, FT_Z0, FT_R_AT, mat_principled). Всё здесь — без физики.
_rt = np.random.default_rng(int(A.get("ftseed", "7")))
_ZUP = Vector((0, 0, 1))


def _mat(name, **kw):
    return mat_principled(name, **kw)[0]


m_trunk = _mat("trunk", **{"Base Color": (0.15, 0.075, 0.032, 1), "Roughness": 0.85})
m_twig = _mat("twigs", **{"Base Color": (0.09, 0.055, 0.028, 1), "Roughness": 0.8})
m_stand = _mat("stand", **{"Base Color": (0.50, 0.012, 0.03, 1), "Roughness": 0.5, "Sheen Weight": 0.5, "Sheen Roughness": 0.4})

# иголки: цвет по случайному числу волоска — от тёмной хвои к светлой
m_nd = bpy.data.materials.new("needles")
m_nd.use_nodes = True
_nt = m_nd.node_tree
_bs = _nt.nodes["Principled BSDF"]
_hi = _nt.nodes.new("ShaderNodeHairInfo")
_mx = _nt.nodes.new("ShaderNodeMix")
_mx.data_type = "RGBA"
_c0 = [float(v) for v in A.get("ftc0", "0.008,0.065,0.020").split(",")]
_c1 = [float(v) for v in A.get("ftc1", "0.040,0.170,0.050").split(",")]
_mx.inputs[6].default_value = (*_c0, 1)
_mx.inputs[7].default_value = (*_c1, 1)
_nt.links.new(_hi.outputs["Random"], _mx.inputs[0])
_nt.links.new(_mx.outputs[2], _bs.inputs["Base Color"])
_bs.inputs["Roughness"].default_value = 0.42

# ствол и подставка
_ztop = FT_Z0 + FT_H
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.032, depth=_ztop * 0.92, location=(0, 0, _ztop * 0.46))
_tr = bpy.context.active_object
_tr.data.materials.append(m_trunk)
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=float(A.get("ftstand", "0.10")), depth=0.06, location=(0, 0, 0.03))
_st = bpy.context.active_object
bpy.ops.object.shade_smooth()
_st.data.materials.append(m_stand)

# ветки ярусами: веточки (видны в просветах) + полосы-«лапы», из которых растёт хвоя
bm_tw = bmesh.new()
bm_fr = bmesh.new()
NT = int(A.get("fttiers", "16"))
NB0 = int(A.get("ftnb", "16"))
for t in range(NT):
    u = t / (NT - 1)
    z = FT_Z0 + FT_H * 0.93 * (u ** 0.95)
    R = FT_R_AT(z)
    if R < 0.025:
        continue
    nb = max(5, int(round(NB0 * (R / FT_R) ** 0.65)))
    az0 = float(_rt.uniform(0, 2 * math.pi))
    for b in range(nb):
        az = az0 + 2 * math.pi * b / nb + float(_rt.uniform(-0.18, 0.18))
        L = R * float(_rt.uniform(0.9, 1.06))
        dz = float(_rt.uniform(-0.035, 0.0)) - 0.03 * L
        root = Vector((0.025 * math.cos(az), 0.025 * math.sin(az), z + 0.025))
        tip = Vector((L * math.cos(az), L * math.sin(az), z + dz))
        d = tip - root
        ln = d.length
        dn = d.normalized()
        M = Matrix.Translation((root + tip) / 2) @ dn.to_track_quat("Z", "Y").to_matrix().to_4x4()
        bmesh.ops.create_cone(bm_tw, cap_ends=False, segments=6, radius1=0.0065, radius2=0.002, depth=ln, matrix=M)
        side0 = dn.cross(_ZUP)
        side0 = side0.normalized() if side0.length > 1e-6 else Vector((1, 0, 0))
        W0 = float(A.get("ftw", "0.05")) * min(1.0, 0.45 + R / FT_R)
        NS = int(A.get("ftstrips", "4"))
        for si in range(NS):                     # несколько узких полос вокруг ветки: хвоя растёт по нормали каждой — во все стороны
            side = Matrix.Rotation(2 * math.pi * si / NS + float(_rt.uniform(-0.2, 0.2)), 3, dn) @ side0
            prev = None
            for q in range(6):                   # полоса сужается к кончику
                s_ = q / 5
                p = root.lerp(tip, 0.10 + 0.90 * s_)
                w = W0 * (1 - 0.7 * s_)
                pair = (bm_fr.verts.new(p), bm_fr.verts.new(p + side * w))
                if prev:
                    bm_fr.faces.new((prev[0], prev[1], pair[1], pair[0]))
                prev = pair
# макушка: вертикальная «лапа» над верхним ярусом
for k_ in range(3):
    a_ = k_ * math.pi / 3
    sd = Vector((math.cos(a_), math.sin(a_), 0)) * 0.025
    v0 = bm_fr.verts.new(Vector((0, 0, _ztop - 0.16)) - sd)
    v1 = bm_fr.verts.new(Vector((0, 0, _ztop - 0.16)) + sd)
    v2 = bm_fr.verts.new(Vector((0, 0, _ztop - 0.01)) + sd * 0.3)
    v3 = bm_fr.verts.new(Vector((0, 0, _ztop - 0.01)) - sd * 0.3)
    bm_fr.faces.new((v0, v1, v2, v3))
_me = bpy.data.meshes.new("twigs")
bm_tw.to_mesh(_me)
bm_tw.free()
_twigs = bpy.data.objects.new("twigs", _me)
sc.collection.objects.link(_twigs)
_twigs.data.materials.append(m_twig)
_mf = bpy.data.meshes.new("fronds")
bm_fr.to_mesh(_mf)
bm_fr.free()
_fr = bpy.data.objects.new("fronds", _mf)
sc.collection.objects.link(_fr)
_fr.data.materials.append(m_nd)
bpy.context.view_layer.objects.active = _fr
_pm = _fr.modifiers.new("needles", "PARTICLE_SYSTEM")
_psys = _fr.particle_systems[0]
_psys.seed = int(A.get("ftseed", "7"))
_pset = _psys.settings
_pset.type = "HAIR"
_pset.count = int(A.get("ftn", "180000"))
_pset.hair_length = float(A.get("ftnl", "0.045"))
_pset.emit_from = "FACE"
_pset.use_even_distribution = True
_pset.use_emit_random = True
_pset.use_advanced_hair = False                  # в режиме «advanced» длину задаёт скорость — волоски вырастали на метр через весь кадр
_pset.hair_step = 2
_pset.render_step = 2
_pset.display_step = 2
_fr.show_instancer_for_render = False            # полосы-«лапы» не рендерятся, только хвоя
_fr.show_instancer_for_viewport = False
_pset.root_radius = 1.0
_pset.tip_radius = 0.25
_pset.radius_scale = float(A.get("ftrad", "0.0024"))
_pset.material = 1
try:
    sc.cycles_curves.shape = "RIBBONS"
except Exception:
    pass

# гирлянда: разноцветные лампочки по спирали на кончиках веток; горят только в конце сборки (ролик идёт задом наперёд)
_lit_rev = A.get("litrev", "1") == "1"
_litf = int(A.get("litf", str(max(2, SEQ_FR[0] - 1))))      # кадр (вперёд), до которого огни горят
_lastf = SEQ_FIMP[-1]


def _lit_keys(inp, v_off, v_on):
    if _lit_rev:
        keys = ((1, v_on), (_litf, v_on), (_litf + 3, v_off))
    else:
        keys = ((1, v_off), (_lastf, v_off), (_lastf + 4, v_on))
    for f_, v_ in keys:
        inp.default_value = v_
        inp.keyframe_insert("default_value", frame=f_)


_cols = [tuple(float(x) for x in c.split(":")) for c in A.get("ftbulbs", "1:0.10:0.06,1:0.62:0.10,0.15:0.40:1,0.20:0.95:0.25").split(",")]
_bms = [bmesh.new() for _ in _cols]
NB = int(A.get("nbeads", "84"))
for q in range(NB):
    u = q / (NB - 1)
    z = FT_Z0 + 0.04 + (FT_H * 0.88 - 0.04) * u
    a_ = -math.pi / 2 + 2 * math.pi * float(A.get("turns", "4.5")) * u
    rr = FT_R_AT(z) * float(A.get("bulbr", "0.92"))
    bmesh.ops.create_uvsphere(_bms[q % len(_cols)], u_segments=12, v_segments=8, radius=float(A.get("bulbsz", "0.0085")),
                              matrix=Matrix.Translation((rr * math.cos(a_), rr * math.sin(a_), z)))
for ci, (bm_b, col) in enumerate(zip(_bms, _cols)):
    me_b = bpy.data.meshes.new(f"bulbs{ci}")
    bm_b.to_mesh(me_b)
    bm_b.free()
    ob_b = bpy.data.objects.new(f"bulbs{ci}", me_b)
    sc.collection.objects.link(ob_b)
    mb = bpy.data.materials.new(f"bulb{ci}")
    mb.use_nodes = True
    bb = mb.node_tree.nodes["Principled BSDF"]
    bb.inputs["Base Color"].default_value = (*col, 1)
    bb.inputs["Roughness"].default_value = 0.15
    bb.inputs["Emission Color"].default_value = (*col, 1)
    me_b.materials.append(mb)
    _lit_keys(bb.inputs["Emission Strength"], 0.15, float(A.get("bglow", "14")))

# звезда на макушке: гранёная, золотая; вспыхивает вместе с гирляндой
_zs = _ztop + float(A.get("sgap", "0.06"))
Ro, Ri, T = float(A.get("so", "0.085")), float(A.get("si", "0.036")), 0.024
bms = bmesh.new()
ring = []
for q in range(10):
    a_ = math.pi / 2 + q * math.pi / 5
    rr = Ro if q % 2 == 0 else Ri
    ring.append(bms.verts.new((rr * math.cos(a_), 0.0, rr * math.sin(a_))))
cf, cb = bms.verts.new((0, -T, 0)), bms.verts.new((0, T, 0))
for q in range(10):
    bms.faces.new((cf, ring[(q + 1) % 10], ring[q]))
    bms.faces.new((cb, ring[q], ring[(q + 1) % 10]))
bms.normal_update()
mst = bpy.data.meshes.new("star")
bms.to_mesh(mst)
bms.free()
star = bpy.data.objects.new("star", mst)
sc.collection.objects.link(star)
star.location = (0, 0, _zs)
msm = bpy.data.materials.new("star_gold")
msm.use_nodes = True
sbs = msm.node_tree.nodes["Principled BSDF"]
sbs.inputs["Base Color"].default_value = (1.0, 0.70, 0.22, 1)
sbs.inputs["Metallic"].default_value = 1.0
sbs.inputs["Roughness"].default_value = 0.18
sbs.inputs["Emission Color"].default_value = (1.0, 0.72, 0.25, 1)
mst.materials.append(msm)
_lit_keys(sbs.inputs["Emission Strength"], float(A.get("sglow0", "0.3")), float(A.get("sglow1", "7")))
print("пушистая ёлка: ярусов", NT, "иголок", _pset.count, "огни до кадра", _litf, flush=True)
