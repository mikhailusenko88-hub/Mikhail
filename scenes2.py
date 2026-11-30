# Новые упаковки: house (Вау-бокс в жестяном домике), suitcase (Подарок в чемоданчике),
# sheep (Барашек — мягкий рюкзак), candy (мини в коробке-конфете). Выполняется из boxes.py через exec.
import bpy, bmesh, math, random, os
from mathutils import Vector

R = math.radians

def tex_path(f): return os.path.abspath('tex/' + f + '.png')

def pat_mat(name, f, scale=7.0, rough=0.5, coat=0.0, spec=0.4, bump=True):
    m, b = principled(name, None, rough, **{'Coat Weight': coat, 'Specular IOR Level': spec})
    nt = m.node_tree
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale)
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(tex_path(f))
    im.projection = 'BOX'; im.projection_blend = 0.2; im.extension = 'REPEAT'
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], im.inputs['Vector'])
    nt.links.new(im.outputs['Color'], b.inputs['Base Color'])
    if bump: paper_bump(m, b, 1400, 0.04)
    return m

def uv_mat(name, f, rough=0.3, coat=0.5, spec=0.5):
    m, b = principled(name, None, rough, **{'Coat Weight': coat, 'Specular IOR Level': spec})
    nt = m.node_tree
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(tex_path(f)); im.extension = 'EXTEND'; im.interpolation = 'Cubic'
    nt.links.new(im.outputs['Color'], b.inputs['Base Color'])
    return m

def uv_poly(name, pts, mat, uvs=((0, 0), (1, 0), (1, 1), (0, 1))):
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in pts]; f = bm.faces.new(vs)
    uvl = bm.loops.layers.uv.new('UVMap')
    for lp, uv in zip(f.loops, uvs): lp[uvl].uv = uv
    return mesh_obj(name, bm, mat)

def plain(name, hexcol, rough=0.4, **kw):
    m, b = principled(name, srgb(hexcol), rough, **kw); return m

def camera(tgt, el, az, dist, lens=60, fstop=11):
    el = R(float(A.get('cam_el', el))); az = R(float(A.get('cam_az', az))); dist = float(A.get('cam_d', dist))
    tgt = Vector((tgt[0], tgt[1] + float(A.get('tgt_dy', 0)), tgt[2] + float(A.get('tgt_dz', 0))))
    cpos = tgt + Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))) * dist
    cd = bpy.data.cameras.new('cam'); cd.lens = float(A.get('lens', lens))
    cam = bpy.data.objects.new('cam', cd); link(cam); cam.location = cpos
    cam.rotation_euler = (tgt - cpos).to_track_quat('-Z', 'Y').to_euler()
    cd.dof.use_dof = True; cd.dof.focus_distance = (tgt - cpos).length; cd.dof.aperture_fstop = float(A.get('fstop', fstop))
    sc.camera = cam

def lights(s=1.0, z=0.05):
    area('key', (-0.6 * s, -0.5 * s, 0.8 * s), (0, 0, z), 0.9 * s, float(A.get('key', 30)) * s * s)
    area('fill', (0.7 * s, -0.4 * s, 0.4 * s), (0, 0, z), 0.7 * s, float(A.get('fill', 8)) * s * s, (1, 0.97, 0.94))
    area('rim', (0.1 * s, 0.7 * s, 0.6 * s), (0, 0, z), 0.6 * s, float(A.get('rim', 10)) * s * s)

def bauble(x, y, r, hexcol):
    phi = random.uniform(-1.2, 1.2)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=(x, y, r))
    ob = bpy.context.active_object; bpy.ops.object.shade_smooth()
    ob.data.materials.append(plain('bau' + hexcol, hexcol, 0.12, **{'Metallic': 0.9, 'Coat Weight': 0.8}))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=r * 0.28, depth=r * 0.3, location=(x + math.sin(phi) * r * 1.02, y - math.cos(phi) * r * 1.02, r))
    c = bpy.context.active_object; c.rotation_euler = (R(90), 0, phi)
    c.data.materials.append(plain('cap', 'D8B25A', 0.25, **{'Metallic': 1.0}))

def fill_shred_rect(wx, wy, top, mat, count, mound=0.012, bottom=0.003, margin=0.004, x0=0.0, y0=0.0):
    global SHRED_MES
    if SHRED_MES is None:
        SHRED_MES = shred_meshes(6)
        for me in SHRED_MES: me.materials.append(mat)
    col = bpy.data.collections.new('shred'); sc.collection.children.link(col)
    hx, hy = wx / 2 - margin, wy / 2 - margin
    for i in range(count):
        me = random.choice(SHRED_MES)
        hl = max(v.co.x for v in me.vertices) * 1.25 + 0.003
        lx, ly = hx - hl, hy - hl
        if lx <= 0.004 or ly <= 0.004: continue
        x, y = random.uniform(-lx, lx), random.uniform(-ly, ly)
        r = max(abs(x) / hx, abs(y) / hy)
        zmax = top + mound * (1 - r * r)
        z = random.uniform(bottom, zmax) if random.random() < 0.3 else random.uniform(zmax - 0.012, zmax)
        ob = bpy.data.objects.new('s', me); col.objects.link(ob)
        ob.location = (x0 + x, y0 + y, z)
        ob.rotation_euler = (random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), random.uniform(0, math.tau))
        s = random.uniform(0.8, 1.25); ob.scale = (s, s, s)
    return col

def stand(key, x, y, zb, yaw, lean, scale=1.0):
    """плоская пачка стоит лицом к камере (-Y), низ на высоте zb"""
    ob, W, H, D = product(key, scale)
    kind = SIZE[key][2]
    if kind in ('egg', 'drum'):
        ob.rotation_euler = (R(-lean), 0, R(yaw)); ob.location = (x, y, zb + H / 2 * math.cos(R(lean)))
    else:
        ob.rotation_euler = (R(90 - lean), 0, R(yaw)); ob.location = (x, y, zb + H / 2 * math.cos(R(lean)))
    return ob

def lay(key, x, y, z, yaw, tilt, scale=1.0):
    ob, W, H, D = product(key, scale); place_flat(ob, x, y, z + math.sin(R(tilt)) * H * 0.3, yaw, tilt); return ob

SHRED_RED = ['F4EFE6', 'E8C27A', 'FFFFFF', 'D9343F', 'F6E7C8']
SHRED_GREEN = ['2E7D3A', 'E8C27A', 'FFFFFF', '8FC79A', 'F6E7C8']

# =============================================================== Вау-бокс: жестяной пряничный домик
def scene_house():
    world(); backdrop(A.get('bg', 'EBDCCB'))
    W, D, H = 0.22, 0.15, 0.10
    front = uv_mat('h_front', 'house_front', 0.28, 0.6); side = uv_mat('h_side', 'house_side', 0.28, 0.6)
    inner = plain('tin_in', 'C9CCD0', 0.3, **{'Metallic': 1.0})
    e = 0.0009
    uv_poly('wf', [(-W / 2, -D / 2, 0), (W / 2, -D / 2, 0), (W / 2, -D / 2, H), (-W / 2, -D / 2, H)], front)
    uv_poly('wb', [(W / 2, D / 2, 0), (-W / 2, D / 2, 0), (-W / 2, D / 2, H), (W / 2, D / 2, H)], front)
    uv_poly('wl', [(-W / 2, D / 2, 0), (-W / 2, -D / 2, 0), (-W / 2, -D / 2, H), (-W / 2, D / 2, H)], side)
    uv_poly('wr', [(W / 2, -D / 2, 0), (W / 2, D / 2, 0), (W / 2, D / 2, H), (W / 2, -D / 2, H)], side)
    for sx, sy, lx, ly in ((W - 2 * e, 0.0005, 0, -D / 2 + e), (W - 2 * e, 0.0005, 0, D / 2 - e), (0.0005, D - 2 * e, -W / 2 + e, 0), (0.0005, D - 2 * e, W / 2 - e, 0)):
        cuboid('in', sx, sy, H - 0.002, (lx, ly, H / 2), inner, bevel=0)
    cuboid('floor', W, D, 0.002, (0, 0, 0.001), inner, bevel=0)
    rim = plain('rim', 'FFF8EE', 0.25, **{'Coat Weight': 0.6})
    rr = 0.0035
    for sx, sy, lx, ly in ((W + rr, rr, 0, -D / 2), (W + rr, rr, 0, D / 2), (rr, D + rr, -W / 2, 0), (rr, D + rr, W / 2, 0)):
        cuboid('rim', sx, sy, rr, (lx, ly, H), rim, bevel=0.0015)
    # начинка
    top = H - 0.012
    fill_shred_rect(W - 0.004, D - 0.004, top, shred_mat(SHRED_GREEN), int(A.get('shred', 7000)), mound=0.014)
    stand('BB', -0.064, 0.040, 0.035, 8, 12)
    stand('PCHOC', 0.004, 0.046, 0.040, -3, 10)
    stand('HAR', 0.068, 0.036, 0.032, -9, 12)
    stand('TW42', -0.072, -0.030, top - 0.035, 10, 4)
    stand('PMINI', 0.068, -0.026, top - 0.030, -12, 16)
    stand('KJ', -0.008, -0.034, top - 0.012, 14, 22)
    lay('TW20', 0.018, -0.050, top + 0.010, -7, 12)
    fill_shred_rect(W - 0.01, D - 0.01, top + 0.004, shred_mat(SHRED_GREEN), 260, mound=0.004, bottom=top)
    # крыша-крышка стоит рядом
    root = bpy.data.objects.new('roof', None); link(root)
    Wr, Dr, Rh = W + 0.014, D + 0.014, 0.075
    rf = uv_mat('h_roof', 'house_roof', 0.25, 0.6); gb = uv_mat('h_gable', 'house_gable', 0.28, 0.6)
    parts = [uv_poly('rf1', [(-Wr / 2, -Dr / 2, 0), (Wr / 2, -Dr / 2, 0), (Wr / 2, 0, Rh), (-Wr / 2, 0, Rh)], rf),
             uv_poly('rf2', [(Wr / 2, Dr / 2, 0), (-Wr / 2, Dr / 2, 0), (-Wr / 2, 0, Rh), (Wr / 2, 0, Rh)], rf),
             uv_poly('g1', [(-Wr / 2, Dr / 2, 0), (-Wr / 2, -Dr / 2, 0), (-Wr / 2, 0, Rh)], gb, ((0, 0), (1, 0), (0.5, 1))),
             uv_poly('g2', [(Wr / 2, -Dr / 2, 0), (Wr / 2, Dr / 2, 0), (Wr / 2, 0, Rh)], gb, ((0, 0), (1, 0), (0.5, 1)))]
    for p in parts:
        md = p.modifiers.new('sol', 'SOLIDIFY'); md.thickness = 0.0008; md.offset = -1
    ch = cuboid('chim', 0.026, 0.026, 0.05, (Wr * 0.26, Dr * 0.22, 0.045), plain('brick', 'A23A2E', 0.5))
    cap = cuboid('chimcap', 0.034, 0.034, 0.012, (Wr * 0.26, Dr * 0.22, 0.072), plain('snow', 'FFFFFF', 0.6, **{'Subsurface Weight': 0.2}), bevel=0.005)
    for o in parts + [ch, cap]: o.parent = root
    root.location = (float(A.get('roof_x', 0.19)), float(A.get('roof_y', 0.235)), 0)
    root.rotation_euler = (0, 0, R(float(A.get('roof_yaw', 60))))
    bauble(-0.17, -0.07, 0.024, 'C7202F'); bauble(-0.215, 0.0, 0.019, 'D8B25A'); bauble(0.13, -0.12, 0.02, '1F4E9C')
    lights(1.1, 0.08)
    camera((0.06, 0.06, 0.09), 24, -14, 1.05)

# =============================================================== Подарок: чемоданчик
def scene_suitcase():
    world(); backdrop(A.get('bg', 'EFE0CF'))
    W, D, h, t, lh = 0.25, 0.17, 0.07, 0.0024, 0.024
    pm = pat_mat('case', A.get('pat', 'pat_red'), 6.5, 0.45, 0.15)
    cuboid('bot', W, D, t, (0, 0, t / 2), pm)
    for sx, sy, lx, ly in ((W, t, 0, -D / 2 + t / 2), (W, t, 0, D / 2 - t / 2), (t, D - 2 * t, -W / 2 + t / 2, 0), (t, D - 2 * t, W / 2 - t / 2, 0)):
        cuboid('wall', sx, sy, h, (lx, ly, h / 2), pm)
    gold = plain('gold', 'D9B45C', 0.25, **{'Metallic': 1.0})
    for sx in (-0.065, 0.065):
        cuboid('clasp', 0.022, 0.004, 0.016, (sx, -D / 2 - 0.0015, h - 0.012), gold, bevel=0.0012)
    # крышка на петле у задней стенки
    hinge = bpy.data.objects.new('hinge', None); link(hinge); hinge.location = (0, D / 2, h)
    lid = [cuboid('ltop', W + 0.003, D + 0.003, t, (0, -D / 2, lh - t / 2), pm)]
    for sx, sy, lx, ly in ((W + 0.003, t, 0, -D - 0.0015 + t / 2), (W + 0.003, t, 0, 0.0015 - t / 2), (t, D, -W / 2 - 0.0015 + t / 2, -D / 2), (t, D, W / 2 + 0.0015 - t / 2, -D / 2)):
        lid.append(cuboid('lsk', sx, sy, lh, (lx, ly, lh / 2), pm))
    # ручка на переднем крае крышки (станет верхом, когда крышка открыта)
    cu = bpy.data.curves.new('handle', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0055; cu.bevel_resolution = 6; cu.resolution_u = 24
    sp = cu.splines.new('BEZIER'); pts = [(-0.05, -D - 0.001, lh * 0.5), (-0.04, -D - 0.032, lh * 0.5), (0.04, -D - 0.032, lh * 0.5), (0.05, -D - 0.001, lh * 0.5)]
    sp.bezier_points.add(len(pts) - 1)
    for p, c in zip(sp.bezier_points, pts): p.co = c; p.handle_left_type = p.handle_right_type = 'AUTO'
    hd = bpy.data.objects.new('handle', cu); link(hd); cu.materials.append(plain('hplast', '8E1B24', 0.3, **{'Coat Weight': 0.8}))
    lid.append(hd)
    for sx in (-0.05, 0.05):
        lid.append(cuboid('hb', 0.014, 0.006, 0.014, (sx, -D - 0.002, lh * 0.5), gold, bevel=0.001))
    for sx in (-0.065, 0.065):
        lid.append(cuboid('clasp2', 0.022, 0.004, 0.01, (sx, -D - 0.0025, 0.006), gold, bevel=0.001))
    for o in lid: o.parent = hinge
    hinge.rotation_euler = (R(-float(A.get('lid_open', 104))), 0, 0)
    top = h - 0.014
    shm = shred_mat(SHRED_RED)
    fill_shred_rect(W - 2 * t, D - 2 * t, top, shm, int(A.get('shred', 9000)), mound=0.012)
    items = [('HAR', -0.072, 0.030, 7, 24, 0), ('PCHOC', 0.068, 0.032, -6, 26, 0), ('PMINI', 0.100, -0.010, -12, 18, 1),
             ('FINI', -0.098, -0.030, 14, 14, 1), ('TW20', 0.040, -0.032, -9, 10, 1), ('KK', -0.010, -0.058, 4, 8, 2)]
    for key, x, y, yaw, tl, layer in items:
        ob, Wd, Hd, Dd = product(key, 0.95)
        place_flat(ob, x, y, top + 0.006 + layer * 0.007 + math.sin(R(tl)) * Hd * 0.3, yaw, tl)
    stand('TW42', 0.002, 0.034, top - 0.012, -10, 6, 0.95)
    stand('KJ', -0.030, -0.012, top - 0.004, 20, 50, 0.95)
    fill_shred_rect(W - 2 * t, D - 2 * t, top + 0.004, shm, 300, mound=0.004, bottom=top)
    ct = R(64)
    name_card(A.get('n1', 'Артёму'), 'С Новым годом!', loc=(0.072, -D / 2 - 0.004 - 0.03 * math.cos(ct), 0.03 * math.sin(ct) + 0.001), rot=(64, 0, -8))
    bauble(-0.19, -0.06, 0.024, 'D8B25A'); bauble(0.2, -0.09, 0.02, 'C7202F')
    lights(1.15, 0.06)
    camera((0.005, 0.03, 0.085), 36, -12, 1.05)

# =============================================================== Барашек: мягкий рюкзак
def ellipsoid(name, rx, ry, rz, loc, mat, seg=48, rings=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, radius=1, location=loc)
    ob = bpy.context.active_object; ob.name = name; ob.scale = (rx, ry, rz); bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.shade_smooth(); ob.data.materials.append(mat); return ob

def scene_sheep():
    world(); backdrop(A.get('bg', 'E7E9EE'))
    rx, ry, rz = 0.105, 0.09, 0.115
    zc = 0.8 * rz
    fleece_m, fb = principled('fleece', srgb('F6F0E6'), 0.85, **{'Sheen Weight': 1.0, 'Sheen Roughness': 0.4, 'Subsurface Weight': 0.15, 'Subsurface Radius': (0.004, 0.003, 0.003)})
    nt = fleece_m.node_tree; n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 300
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.4; nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], fb.inputs['Normal'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=72, ring_count=48, radius=1, location=(0, 0, zc))
    body = bpy.context.active_object; body.name = 'body'
    bm = bmesh.new(); bm.from_mesh(body.data)
    for v in bm.verts:
        v.co = Vector((v.co.x * rx, v.co.y * ry, max(v.co.z * rz, -zc + 0.004)))
    cut = [f for f in bm.faces if f.calc_center_median().z > rz * 0.8]
    bmesh.ops.delete(bm, geom=cut, context='FACES')
    bm.to_mesh(body.data); bm.free(); bpy.ops.object.shade_smooth(); body.data.materials.append(fleece_m)
    # где нет кудряшек: верх у молнии и место под мордочкой
    vg = body.vertex_groups.new(name='dens')
    idx = [v.index for v in body.data.vertices if not (v.co.z > rz * 0.72 or (v.co.y < -ry * 0.55 and abs(v.co.x) < rx * 0.45 and -0.02 < v.co.z < rz * 0.85))]
    vg.add(idx, 1.0, 'REPLACE')
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.0105, location=(0, 0, -3))
    curl = bpy.context.active_object; curl.data.materials.append(fleece_m); bpy.ops.object.shade_smooth()
    body.modifiers.new('ps', 'PARTICLE_SYSTEM')
    ps = body.particle_systems[0]; st = ps.settings
    st.type = 'EMITTER'; st.count = int(A.get('curls', 3600)); st.frame_start = 0; st.frame_end = 0; st.lifetime = 10000
    st.emit_from = 'FACE'; st.distribution = 'JIT'; st.use_emit_random = True; st.physics_type = 'NO'
    st.render_type = 'OBJECT'; st.instance_object = curl; st.particle_size = 1.0; st.size_random = 0.55
    st.use_rotations = True; st.rotation_factor_random = 1.0; st.phase_factor_random = 2.0
    ps.vertex_group_density = 'dens'
    body.show_instancer_for_render = True
    # мордочка
    face_m, ffb = principled('face', None, 0.8, **{'Sheen Weight': 0.6})
    nt = face_m.node_tree; im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(tex_path('sheep_face')); im.extension = 'EXTEND'
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); cb = nt.nodes.new('ShaderNodeCombineXYZ')
    nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['X'], cb.inputs['X']); nt.links.new(sp.outputs['Z'], cb.inputs['Y'])
    nt.links.new(cb.outputs[0], im.inputs['Vector']); nt.links.new(im.outputs['Color'], ffb.inputs['Base Color'])
    fz = zc + 0.035
    ellipsoid('face', 0.062, 0.036, 0.06, (0, -ry + 0.012, fz), face_m)
    for i in range(16):
        a = random.uniform(-1, 1); b = random.uniform(-1, 1)
        o = ellipsoid('lock', 0.013, 0.012, 0.012, (a * 0.038, -ry + 0.016 + abs(a) * 0.01, fz + 0.056 + b * 0.008), fleece_m, 16, 10)
    ear = plain('ear', 'E3CDB5', 0.8, **{'Sheen Weight': 0.6})
    for s in (-1, 1):
        o = ellipsoid('ear', 0.036, 0.011, 0.017, (s * 0.083, -ry + 0.03, fz + 0.03), ear)
        o.rotation_euler = (0, R(s * 28), R(-s * 22))
    legm = plain('leg', 'CDB79F', 0.8, **{'Sheen Weight': 0.6})
    for x, y in ((-0.055, -0.065), (0.055, -0.065), (-0.06, 0.05), (0.06, 0.05)):
        ellipsoid('leg', 0.024, 0.028, 0.02, (x, y, 0.016), legm, 24, 16)
    # шарф
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.13, major_segments=96, minor_segments=24, location=(0, 0, zc - 0.034))
    sc_ = bpy.context.active_object; sc_.scale = (rx * 0.97 + 0.01, ry * 0.97 + 0.01, 0.11); bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth()
    knit, kb = principled('knit', srgb('C8202F'), 0.8, **{'Sheen Weight': 0.5})
    nt = knit.node_tree; w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 60; w.bands_direction = 'Z'
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; nt.links.new(w.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], kb.inputs['Normal'])
    sc_.data.materials.append(knit)
    for i, (dx, rot) in enumerate(((0.045, 10), (0.062, -6))):
        tl = cuboid('tail', 0.026, 0.007, 0.075, (dx, -ry * 0.86 - 0.006, zc - 0.075), knit, bevel=0.003)
        tl.rotation_euler = (R(-12), R(rot), 0)
    # молния у горловины
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.06, major_segments=96, minor_segments=12, location=(0, 0, zc + rz * 0.8 + 0.002))
    zp = bpy.context.active_object; zp.scale = (rx * 0.6, ry * 0.6, 0.12); bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth()
    zp.data.materials.append(plain('zip', '3B3A3F', 0.35, **{'Metallic': 0.5}))
    # сладости торчат из рюкзака
    zt = zc + rz * 0.8
    stand('HAR', -0.026, 0.016, zt - 0.075, 10, 10)
    stand('PCHOC', 0.030, 0.020, zt - 0.06, -10, 8)
    stand('TW42', -0.020, -0.018, zt - 0.05, 8, 6)
    stand('PMINI', 0.036, -0.016, zt - 0.05, -14, 10)
    stand('KJ', 0.004, -0.032, zt - 0.02, 0, 18)
    bauble(-0.17, -0.05, 0.024, 'C7202F'); bauble(0.16, -0.08, 0.021, 'D8B25A'); bauble(0.2, 0.0, 0.017, 'C7202F')
    lights(1.1, 0.12)
    camera((0.0, 0.0, 0.15), 14, -16, 0.88)

# =============================================================== Мини: коробка-конфета с окошком
def candy(cx, cy, yaw, pat, name_txt, tie):
    root = bpy.data.objects.new('candy', None); link(root)
    L, Wy, Hz, t = 0.15, 0.085, 0.064, 0.0016
    pm = pat_mat('cp_' + pat, pat, 9.0, 0.45, 0.15)
    parts = [cuboid('cb', L, Wy, t, (0, 0, t / 2), pm, bevel=0),
             cuboid('cf', L, t, Hz, (0, -Wy / 2, Hz / 2), pm, bevel=0), cuboid('ck', L, t, Hz, (0, Wy / 2, Hz / 2), pm, bevel=0)]
    wx, wy = 0.092, 0.046
    parts += [cuboid('t1', L, (Wy - wy) / 2, t, (0, -(Wy + wy) / 4, Hz), pm, bevel=0), cuboid('t2', L, (Wy - wy) / 2, t, (0, (Wy + wy) / 4, Hz), pm, bevel=0),
              cuboid('t3', (L - wx) / 2, wy, t, (-(L + wx) / 4, 0, Hz), pm, bevel=0), cuboid('t4', (L - wx) / 2, wy, t, ((L + wx) / 4, 0, Hz), pm, bevel=0),
              cuboid('win', wx + 0.004, wy + 0.004, 0.0003, (0, 0, Hz - 0.0012), film(), bevel=0)]
    # концы-«фантики»: прямоугольник -> перетяжка -> гофрированный веер
    N = 32; zc = Hz / 2
    for sg in (-1, 1):
        bm = bmesh.new(); rings = []
        for kind, x in (('rect', L / 2), ('neck', L / 2 + 0.022), ('fan', L / 2 + 0.058)):
            ring = []
            for i in range(N):
                a = math.tau * i / N
                c, s = math.cos(a), math.sin(a)
                if kind == 'rect':
                    p = 10.0
                    y = math.copysign(abs(c) ** (2 / p), c) * Wy / 2; z = zc + math.copysign(abs(s) ** (2 / p), s) * Hz / 2
                elif kind == 'neck':
                    y = c * 0.012; z = zc + s * 0.011
                else:
                    k = 1.0 if i % 2 == 0 else 0.74
                    y = c * 0.05 * k; z = zc + s * (Hz / 2 - 0.0005) * k
                ring.append(bm.verts.new((sg * x, y, z)))
            rings.append(ring)
        for r0, r1 in zip(rings, rings[1:]):
            for i in range(N):
                j = (i + 1) % N
                bm.faces.new((r0[i], r0[j], r1[j], r1[i]))
        ob = mesh_obj('end', bm, pm)
        for p in ob.data.polygons: p.use_smooth = True
        md = ob.modifiers.new('sol', 'SOLIDIFY'); md.thickness = 0.0008
        parts.append(ob)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.0125, minor_radius=0.0038, major_segments=32, minor_segments=10, location=(sg * (L / 2 + 0.022), 0, zc))
        tr = bpy.context.active_object; tr.rotation_euler = (0, R(90), 0); bpy.ops.object.shade_smooth()
        tr.data.materials.append(satin('tie' + tie, tie)); parts.append(tr)
    # начинка
    shc = fill_shred_rect(L - 0.006, Wy - 0.006, 0.022, shred_mat(['F4EFE6', 'E8C27A', 'FFFFFF', 'F6E7C8', 'D9343F']), 1400, mound=0.006, margin=0.002)
    parts += list(shc.objects)
    inside = [('CHUPA', 0.0, 0.010, 0.026, 4, 6), ('PMINI', 0.036, 0.004, 0.036, -84, 8), ('FINI', -0.038, 0.004, 0.036, 86, 8), ('KK', -0.004, -0.014, 0.046, 3, 4), ('TW20', 0.006, 0.016, 0.042, -2, 4)]
    for key, x, y, z, yw, tl in inside:
        ob, W_, H_, D_ = product(key, 0.62 if key in ('KK', 'TW20') else 0.7)
        place_flat(ob, x, y, z, yw, tl); parts.append(ob)
    st = sticker_obj(name_txt, (0, -Wy / 2 - 0.0012, zc), (0, 0, 0), d=0.048); parts.append(st)
    for p in parts:
        if p.parent is None: p.parent = root
    root.location = (cx, cy, 0); root.rotation_euler = (0, 0, R(yaw))
    return root

def scene_candy():
    world(); backdrop(A.get('bg', 'F1E3D3'))
    candy(-0.135, 0.085, 14, 'pat_red', 'Маша', 'F2C14E')
    candy(0.14, 0.09, -12, 'pat_green', 'Соня', 'F2C14E')
    candy(0.0, -0.045, -3, 'pat_blue', 'Артём', 'FFFFFF')
    bauble(-0.25, -0.06, 0.022, 'D8B25A'); bauble(0.25, -0.05, 0.02, 'C7202F')
    lights(1.25, 0.03)
    camera((0.0, 0.02, 0.03), 34, -6, 1.25)

{'house': scene_house, 'suitcase': scene_suitcase, 'sheep': scene_sheep, 'candy': scene_candy}[BOX]()
sc.frame_set(1)
sc.render.image_settings.file_format = 'PNG'
sc.render.filepath = os.path.abspath(f'{OUT}/{NAME}.png')
bpy.ops.render.render(write_still=True)
print('DONE', sc.render.filepath)
