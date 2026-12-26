'use strict';
/* Mud Haul — грузовик «как в пробе 3D»: те же размеры и детали гаража, что у прежнего, но настоящие материалы —
   краска с лаком, хром, тёмное стекло, резина с протектором, диски с болтами — и грязь, которая налипает снизу (по высоте от земли),
   а на колёсах — пятнами. Единицы — точки игры (54 на метр); x — вперёд, y — вверх, z — к камере. */
(function (root) {
  const RIG = {};
  let ENV = null;

  RIG.env = function (T, renderer, sky) { // отражения: небо игры в кубической карте с мипами (без PMREM — идёт на всех телефонах)
    if (ENV) return ENV;
    const mat = new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new T.Color(sky[0]).convertSRGBToLinear() }, b: { value: new T.Color(sky[1]).convertSRGBToLinear() }, c: { value: new T.Color(sky[2]).convertSRGBToLinear() } },
      vertexShader: 'varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
      fragmentShader: `uniform vec3 a, b, c; varying vec3 vD; void main(){ float h = normalize(vD).y; vec3 s = mix(c, b, smoothstep(0.0, 0.3, h)); s = mix(s, a, smoothstep(0.3, 0.9, h));
        vec3 g = mix(vec3(0.16, 0.2, 0.09), vec3(0.08, 0.06, 0.04), smoothstep(-0.05, -0.6, -abs(h)) ); s = mix(s, g, 1.0 - smoothstep(-0.04, 0.0, h)); gl_FragColor = vec4(s * 1.15, 1.0); }` });
    const es = new T.Scene(); es.add(new T.Mesh(new T.SphereGeometry(50, 32, 16), mat));
    const rt = new T.WebGLCubeRenderTarget(128, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter }), cc = new T.CubeCamera(0.1, 200, rt); es.add(cc); cc.update(renderer, es);
    ENV = rt.texture; return ENV;
  };

  // грязь по высоте от земли (кузов) или пятнами (колёса); U — общие числа: сколько грязи, где земля, точек на метр
  function mudify(m, kind, U) {
    m.onBeforeCompile = (sh) => {
      sh.uniforms.uMud = U.uMud; sh.uniforms.uG = U.uG; sh.uniforms.uPX = U.uPX;
      sh.vertexShader = 'varying vec3 vOP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vOP = transformed;');
      sh.fragmentShader = `uniform float uMud, uG, uPX; varying vec3 vOP;
        float h3(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
        float n3(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
          return mix(mix(mix(h3(i), h3(i + vec3(1,0,0)), f.x), mix(h3(i + vec3(0,1,0)), h3(i + vec3(1,1,0)), f.x), f.y), mix(mix(h3(i + vec3(0,0,1)), h3(i + vec3(1,0,1)), f.x), mix(h3(i + vec3(0,1,1)), h3(i + vec3(1,1,1)), f.x), f.y), f.z); }
        float fb(vec3 p){ return (0.5 * n3(p) + 0.25 * n3(p * 2.03) + 0.125 * n3(p * 4.01) + 0.0625 * n3(p * 8.1)) / 0.9375; }
        ` + sh.fragmentShader
        .replace('#include <color_fragment>', `#include <color_fragment>
          vec3 pm = vOP / uPX; float mudF = 0.0, dryK = 0.0;
          ${kind === 'body' ? `
            float hh = (vOP.y - uG) / uPX, line = 0.12 + 1.0 * uMud, nb = fb(pm * vec3(2.4, 2.8, 2.4));
            float coat = smoothstep(0.0, 0.06, line - hh + (nb - 0.5) * 0.7);
            float spk = step(0.8, n3(pm * 13.0)) * step(0.5, n3(pm * 3.1 + 2.0)) * (1.0 - smoothstep(line - 0.1, line + 0.9, hh));
            mudF = max(coat, spk * 0.95) * step(0.03, uMud); dryK = smoothstep(0.42, 0.78, fb(pm * 3.7 + 7.0)) * smoothstep(line - 0.35, line + 0.1, hh + 0.15);
          ` : `
            float nw = fb(pm * 6.0); mudF = clamp(uMud * 1.4, 0.0, 1.0) * smoothstep(${kind === 'rim' ? '0.6, 0.76' : '0.4, 0.6'}, nw + 0.22 * uMud); dryK = smoothstep(0.45, 0.8, fb(pm * 3.0 + 5.0));
          `}
          vec3 mudCol = mix(vec3(0.05, 0.03, 0.016), vec3(0.22, 0.155, 0.1), dryK);
          diffuseColor.rgb = mix(diffuseColor.rgb, mudCol, mudF);`)
        .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor = mix(roughnessFactor, mix(0.3, 0.92, dryK), mudF);')
        .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n metalnessFactor = mix(metalnessFactor, 0.0, mudF);')
        .replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\n #ifdef CLEARCOAT\n material.clearcoat *= (1.0 - mudF);\n #endif');
    };
    m.customProgramCacheKey = () => 'mudrig-' + kind;
    return m;
  }

  function merge(T, geos) { // склейка без индексов: позиция и нормаль
    let n = 0; const gs = geos.map((g) => { const q = g.index ? g.toNonIndexed() : g; n += q.attributes.position.count; return q; });
    const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3); let o = 0;
    for (const g of gs) { pos.set(g.attributes.position.array, o); nor.set(g.attributes.normal.array, o); o += g.attributes.position.count * 3; g.dispose(); }
    const out = new T.BufferGeometry(); out.setAttribute('position', new T.BufferAttribute(pos, 3)); out.setAttribute('normal', new T.BufferAttribute(nor, 3)); return out;
  }
  function bucket(T) { // много деталей одного материала — один объект
    const bk = new Map();
    return {
      put(geo, mat, x, y, z, rx, ry, rz) { if (rx) geo.rotateX(rx); if (ry) geo.rotateY(ry); if (rz) geo.rotateZ(rz); geo.translate(x, y, z); let q = bk.get(mat); if (!q) bk.set(mat, (q = [])); q.push(geo); },
      flush(par) { const out = []; for (const [mat, geos] of bk) { const m = new T.Mesh(merge(T, geos), mat); m.castShadow = !mat.transparent && !mat.userData.noSh; m.receiveShadow = !mat.transparent; par.add(m); out.push(m); } bk.clear(); return out; },
    };
  }
  function rbox(T, w, h, d, r) { // коробка со скруглёнными рёбрами; мелочь — простой коробкой, скругление там всё равно не видно
    if (r < 1.1 || Math.min(w, h, d) < 3) return new T.BoxGeometry(w, h, d);
    r = Math.min(r, w / 2 - 0.01, h / 2 - 0.01, d / 2 - 0.01); const s = new T.Shape(), x = -w / 2 + r, y = -h / 2 + r, W = w - 2 * r, H = h - 2 * r;
    s.moveTo(x, y - r); s.lineTo(x + W, y - r); s.quadraticCurveTo(x + W + r, y - r, x + W + r, y); s.lineTo(x + W + r, y + H); s.quadraticCurveTo(x + W + r, y + H + r, x + W, y + H + r); s.lineTo(x, y + H + r); s.quadraticCurveTo(x - r, y + H + r, x - r, y + H); s.lineTo(x - r, y); s.quadraticCurveTo(x - r, y - r, x, y - r);
    const g = new T.ExtrudeGeometry(s, { depth: Math.max(0.01, d - 2 * r), bevelEnabled: true, bevelThickness: r, bevelSize: r * 0.98, bevelSegments: 1, curveSegments: 2 }); g.translate(0, 0, -(d - 2 * r) / 2); return g;
  }
  function prof(T, pts, depth, bev) { // боковой профиль, вытянутый поперёк
    const s = new T.Shape(); pts.forEach((p, i) => (i ? s.lineTo(p[0], p[1]) : s.moveTo(p[0], p[1])));
    const g = new T.ExtrudeGeometry(s, { depth: depth - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 2, curveSegments: 4 }); g.translate(0, 0, -(depth - 2 * bev) / 2); return g;
  }
  const cyl = (T, r, h, n, r2) => new T.CylinderGeometry(r, r2 == null ? r : r2, h, n || 16);
  const cylZ = (T, r, h, n) => { const g = cyl(T, r, h, n); g.rotateX(Math.PI / 2); return g; };
  const cylX = (T, r, h, n) => { const g = cyl(T, r, h, n); g.rotateZ(Math.PI / 2); return g; };

  // колесо: шина (профиль вращением) + протектор по виду шин, диск с болтами; обе стороны моста в одной группе
  const wheelCache = {};
  function wheelGeos(T, WR, tires) {
    const key = WR + ':' + tires; if (wheelCache[key]) return wheelCache[key];
    const W = 13, pts = [[WR * 0.66, -W], [WR * 0.86, -W - 0.6], [WR - 1.2, -W + 1.5], [WR, -W + 4], [WR, W - 4], [WR - 1.2, W - 1.5], [WR * 0.86, W + 0.6], [WR * 0.66, W]].map((p) => new T.Vector2(p[0], p[1]));
    const parts = [new T.LatheGeometry(pts, 28)];
    if (tires === 0) for (const y of [-6, 0, 6]) { const g = new T.TorusGeometry(WR + 0.1, 0.7, 4, 36); g.rotateX(Math.PI / 2); g.translate(0, y, 0); parts.push(g); } // дорожные: рёбра вдоль
    else {
      const N = tires === 1 ? 26 : 18, lh = tires === 1 ? 3.2 : 6.5, lw = tires === 1 ? 4.2 : 6, ll = tires === 1 ? 7 : 12;
      for (let i = 0; i < N; i++) for (const s of [-1, 1]) {
        const a = ((i + (s > 0 ? 0.5 : 0)) / N) * Math.PI * 2, g = new T.BoxGeometry(lw, lh, ll); g.rotateY(tires === 2 ? s * 0.5 : 0);
        const m = new T.Matrix4().makeRotationY(-a).multiply(new T.Matrix4().makeTranslation(WR + lh / 2 - 0.6, s * (tires === 2 ? 5.5 : 5.2), 0)).multiply(new T.Matrix4().makeRotationX(Math.PI / 2)).multiply(new T.Matrix4().makeRotationZ(Math.PI / 2));
        g.applyMatrix4(m); parts.push(g);
      }
    }
    const tire = merge(T, parts); tire.rotateX(Math.PI / 2);
    const rim = merge(T, [cylZ(T, WR * 0.64, 27.4, 24), cylZ(T, WR * 0.28, 29.5, 14)]);
    const bolts = merge(T, Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2, g = cylZ(T, 1.5, 29, 6); g.translate(Math.cos(a) * WR * 0.45, Math.sin(a) * WR * 0.45, 0); return g; }));
    return (wheelCache[key] = { tire, rim, bolts });
  }

  // материалы на одну сборку грузовика
  function mats(T, C, b, PAINTS, U) {
    const [pa, pb] = PAINTS[b.paint] || PAINTS[0];
    const phys = (col, o) => mudify(new T.MeshPhysicalMaterial(Object.assign({ color: C(col), metalness: 0.3, roughness: 0.36, clearcoat: 1, clearcoatRoughness: 0.06, envMapIntensity: 1.25 }, o)), 'body', U);
    const std = (col, o, kind) => mudify(new T.MeshStandardMaterial(Object.assign({ color: C(col), metalness: 0, roughness: 0.6 }, o)), kind || 'body', U);
    const glow = (col, em, k) => { const m = new T.MeshStandardMaterial({ color: C(col), emissive: C(em), emissiveIntensity: k, roughness: 0.35 }); m.userData.noSh = true; return m; };
    return {
      paint: phys(pa), dark: phys(pb, { metalness: 0.25, roughness: 0.42 }), steel: std('#3b4046', { metalness: 0.6, roughness: 0.5 }), black: std('#1b1d1f', { roughness: 0.72 }),
      chrome: std('#eef1f3', { metalness: 1, roughness: 0.16 }), rubber: std('#1c1c1c', { roughness: 0.9 }, 'wheel'), rim: std(b.ctis ? '#ffca28' : '#a7b0b6', { metalness: b.ctis ? 0.4 : 0.75, roughness: 0.32 }, 'rim'),
      glass: new T.MeshPhysicalMaterial({ color: C('#0d151a'), metalness: 0.1, roughness: 0.05, transparent: true, opacity: 0.92, clearcoat: 1, envMapIntensity: 1.6 }),
      glassS: new T.MeshPhysicalMaterial({ color: C('#2c3d47'), metalness: 0.1, roughness: 0.05, transparent: true, opacity: 0.34, clearcoat: 1, envMapIntensity: 1.6 }), // боковые и лобовое: тонированные, Барсика видно
      lens: new T.MeshPhysicalMaterial({ color: C('#ffffff'), roughness: 0.05, transparent: true, opacity: 0.3, clearcoat: 1 }),
      bulb: glow('#fff4d6', '#ffe7b0', 0.35), amber: glow('#ffa726', '#ff8f00', 0.5), red: glow('#c62828', '#ff1a0a', 0.4),
      inner: new T.MeshStandardMaterial({ color: C('#1e1a17'), roughness: 0.9 }),
      fur: new T.MeshStandardMaterial({ color: C('#e8892f'), roughness: 0.85 }), cap: new T.MeshStandardMaterial({ color: C('#ffb300'), roughness: 0.55 }), dkFur: new T.MeshStandardMaterial({ color: C('#3a2414'), roughness: 0.6 }),
      gold: new T.MeshStandardMaterial({ color: C('#c9a227'), metalness: 0.7, roughness: 0.3 }), rope: new T.MeshStandardMaterial({ color: C('#4a4a46'), roughness: 0.85 }),
      clog: new T.MeshPhysicalMaterial({ color: C('#3a2414'), roughness: 0.38, clearcoat: 0.5 }),
    };
  }

  // кузов с бортами, щитом и стойками — для грузовика и прицепа
  function bed(T, put, M, x0, x1, yF, stk, fh, front) {
    const bl = x1 - x0, bm = (x0 + x1) / 2;
    put(rbox(T, bl, 6, 94, 1.2), M.steel, bm, yF + 3, 0);
    for (let x = x0 + 8; x < x1 - 4; x += 16) put(rbox(T, 2, 2, 94, 0.5), M.steel, x, yF + 6.4, 0);
    for (const z of [-45.5, 45.5]) put(rbox(T, bl, 6, 3, 1), M.dark, bm, yF + 8.5, z);
    if (front) { put(rbox(T, 4, fh, 94, 1.2), M.dark, x1 - 2, yF + 6 + fh / 2, 0); for (let z = -36; z <= 36; z += 12) put(rbox(T, 1.6, fh - 6, 2, 0.5), M.steel, x1 - 4.6, yF + 6 + fh / 2, z); }
    const xs = [x0 + 2.5, x1 - 5]; if (bl > 120) xs.splice(1, 0, bm);
    for (const x of xs) for (const z of [-45, 45]) { const h = x === x1 - 5 ? fh : stk; put(rbox(T, 5, h, 5, 1), M.steel, x, yF + 6 + h / 2, z); }
    for (const q of [0.5, 1]) put(rbox(T, 3, 3.5, 92, 0.8), M.steel, x0 + 2.5, yF + 6 + stk * q - 2, 0);
  }

  // сборка: c — расчёт машины, b — детали, S — состояние (стойки по грузу), sc — сцена; возвращает то же, что прежний грузовик
  RIG.build = function (o) {
    const { T, C, c, b, S, sc, PAINTS, U, mk } = o, WR = c.WR, M = mats(T, C, b, PAINTS, U), BK = bucket(T), put = BK.put;
    U.uG.value = -(c.hW + WR + 2);
    const g = new T.Group(); sc.add(g);
    const yF = -(c.belly - 10), xf = c.xf, cabX1 = xf - 64, cabX0 = cabX1 - 60, cm = (cabX0 + cabX1) / 2, fa = c.ax[c.ax.length - 1];
    // рама, защита днища
    for (const z of [-24, 24]) put(rbox(T, c.len - 14, 10, 8, 1.5), M.steel, (c.xr + xf) / 2, yF - 5, z);
    for (let x = c.xr + 14; x < xf - 10; x += 34) put(rbox(T, 5, 7, 48, 1), M.steel, x, yF - 5, 0);
    if (b.skid) put(rbox(T, c.len - 76, 3.5, 74, 1.2), M.steel, (c.xr + xf) / 2 + 10, yF - 12, 0);
    // капот и кабина — профили со скруглёнными краями
    put(prof(T, [[cabX1 - 2, yF], [xf - 7, yF], [xf - 5, yF + 30], [xf - 10, yF + 37], [cabX1 - 2, yF + 40]], 84, 3), M.paint, 0, 0, 0);
    put(prof(T, [[cabX0, yF - 1], [cabX1 + 1, yF - 1], [cabX1 + 1, yF + 40], [cabX1 - 11, yF + 72], [cabX0 + 4, yF + 74], [cabX0, yF + 70]], 92, 3.5), M.paint, 0, 0, 0);
    put(rbox(T, 50, 2.5, 80, 1), M.black, cm - 4, yF + 78, 0);
    put(new T.BoxGeometry(cabX1 - cabX0 - 4, 34, 1), M.inner, cm, yF + 56, -38); put(new T.BoxGeometry(1, 34, 76), M.inner, cabX0 + 3, yF + 56, 0); put(rbox(T, 16, 22, 40, 3), M.inner, cabX0 + 12, yF + 50, 10); // тёмный салон и спинка сиденья — в окнах не просвечивает небо
    // стёкла: двери, лобовое, заднее
    for (const s of [-1, 1]) {
      const sh = new T.Shape([new T.Vector2(cabX0 + 7, yF + 41), new T.Vector2(cabX1 - 2, yF + 41), new T.Vector2(cabX1 - 12, yF + 68), new T.Vector2(cabX0 + 7, yF + 70)]), wg = new T.ShapeGeometry(sh);
      if (s < 0) { wg.rotateY(Math.PI); wg.translate(2 * cm, 0, 0); } put(wg, M.glassS, 0, 0, s * 46.15);
      put(new T.BoxGeometry(0.8, 40, 0.6), M.black, cabX0 + 5, yF + 19, s * 46.2); put(new T.BoxGeometry(0.8, 40, 0.6), M.black, cabX1 - 4, yF + 19, s * 46.2); // швы двери
      put(rbox(T, 9, 2, 2, 0.7), M.chrome, cm + 12, yF + 34, s * 46.6);
      put(rbox(T, 24, 2.4, 10, 0.8), M.chrome, cm, yF - 3, s * 47); for (const x of [cm - 10, cm + 10]) put(new T.BoxGeometry(1.6, 5, 8), M.steel, x, yF - 1.5, s * 46); // ступенька
      put(cyl(T, 0.9, 16, 6), M.chrome, cabX1 + 4, yF + 46, s * 52, 0, 0, s * 0.9); put(rbox(T, 3, 13, 8, 1), M.black, cabX1 + 5, yF + 49, s * 58); // зеркало
    }
    { const ax = cabX1 + 1 + 3.5, ay = yF + 40, bxp = cabX1 - 11 + 3.5, by = yF + 72, L = Math.hypot(ax - bxp, by - ay), wg = new T.PlaneGeometry(L * 0.86, 78); wg.rotateY(Math.PI / 2); wg.rotateZ(Math.atan2(by - ay, bxp - ax) - Math.PI / 2); put(wg, M.glassS, (ax + bxp) / 2 + 0.5, (ay + by) / 2 + 0.8, 0); }
    { const wg = new T.PlaneGeometry(44, 20); wg.rotateY(-Math.PI / 2); put(wg, M.glass, cabX0 - 3.6, yF + 56, 0); }
    // морда: решётка, фары, поворотники, бампер, лебёдка
    put(rbox(T, 3, 24, 40, 1), M.black, xf - 2.4, yF + 17, 0); for (let k = 0; k < 4; k++) put(rbox(T, 1.6, 1.8, 37, 0.6), M.chrome, xf - 0.7, yF + 8 + k * 6, 0);
    for (const s of [-1, 1]) { put(cylX(T, 6.6, 3, 18), M.chrome, xf - 2.4, yF + 25, s * 31); put(cylX(T, 5.2, 1.4, 18), M.bulb, xf - 1.1, yF + 25, s * 31); const l = new T.SphereGeometry(5.2, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2); l.rotateZ(-Math.PI / 2); put(l, M.lens, xf - 0.5, yF + 25, s * 31); put(rbox(T, 2, 3.5, 7, 0.8), M.amber, xf - 2.6, yF + 15, s * 37); }
    put(rbox(T, 12, 14, 102, 2.5), M.steel, xf - 1, yF + 3, 0); for (const s of [-1, 1]) put(rbox(T, 13, 9, 9, 2), M.steel, xf + 4, yF + 3, s * 40);
    if (b.winch) { put(cylZ(T, 8, 34, 16), M.rope, xf + 6, yF + 12, 0); for (const z of [-18, 18]) put(cylZ(T, 10, 2.5, 16), M.steel, xf + 6, yF + 12, z); const hk = new T.TorusGeometry(3, 0.9, 6, 12); hk.rotateY(Math.PI / 2); put(hk, M.gold, xf + 15, yF + 6, 0); }
    else for (const s of [-1, 1]) { const hk = new T.TorusGeometry(2.6, 0.9, 6, 12); hk.rotateY(Math.PI / 2); put(hk, M.gold, xf + 7, yF + 1, s * 22); }
    // крылья: передние аркой, задние — полкой
    for (const s of [-1, 1]) {
      const ar = new T.Shape(), r1 = WR + 15, r0 = WR + 11; ar.absarc(0, 0, r1, Math.PI * 0.2, Math.PI * 0.8, false); ar.absarc(0, 0, r0, Math.PI * 0.8, Math.PI * 0.2, true); ar.closePath();
      const fg = new T.ExtrudeGeometry(ar, { depth: 20, bevelEnabled: true, bevelThickness: 1.5, bevelSize: 1.2, bevelSegments: 2, curveSegments: 16 }); fg.translate(0, 0, -10); put(fg, M.dark, fa, -c.hW + 3, s * 50);
    }
    for (const s of [-1, 1]) { const x0 = c.ax[0] - WR - 6, x1 = c.ax[c.ax.length - 2 >= 0 && c.ax.length > 2 ? 1 : 0] + WR + 6; if (c.ax.length > 1) put(rbox(T, x1 - x0, 4, 24, 1.2), M.black, (x0 + x1) / 2, -(c.hW - WR - 11), s * 50); put(rbox(T, 2.2, 22, 22, 0.8), M.black, c.ax[0] - WR - 8, -(c.hW - 6), s * 50); }
    // кузов
    const stk = S.stakeH, fh = stk + 14, bx0 = c.xr + 6, bx1 = cabX0 - 8; bed(T, put, M, bx0, bx1, yF, stk, fh, true);
    // выхлоп, воздухозаборник, люстра, шноркель, бак
    const stack = (z) => { put(cyl(T, 3.4, 56, 14), M.chrome, cabX0 - 4, yF + 62, z); put(cyl(T, 4.6, 20, 14), M.black, cabX0 - 4, yF + 52, z); const tip = cyl(T, 3.4, 6, 14); tip.rotateZ(0.5); put(tip, M.chrome, cabX0 - 5.2, yF + 92, z); };
    stack(-40); if (b.eng >= 2) stack(40);
    o.stackL[0] = cabX0 - 5; o.stackL[1] = -(yF + 95);
    if (b.eng >= 4) { put(rbox(T, 28, 8, 32, 2.5), M.black, xf - 38, yF + 42, 0); for (let k = 0; k < 3; k++) put(rbox(T, 1.4, 4.5, 26, 0.5), M.chrome, xf - 26.5, yF + 42, -9 + k * 9); }
    const nl = b.eng >= 5 ? 5 : 3; put(rbox(T, 7, 5, nl * 13 + 6, 1.5), M.black, cabX1 - 10, yF + 81, 0);
    for (let k = 0; k < nl; k++) { const z = (k - (nl - 1) / 2) * 13; put(cylX(T, 3.2, 2.4, 14), M.chrome, cabX1 - 7, yF + 81, z); put(cylX(T, 2.6, 1, 14), M.bulb, cabX1 - 5.9, yF + 81, z); }
    for (const z of [-30, 0, 30]) put(rbox(T, 4, 2.5, 6, 0.8), M.amber, cabX0 + 10, yF + 76.5, z);
    if (b.snorkel) { const cur = new T.CatmullRomCurve3([new T.Vector3(cabX1 + 8, yF + 30, 47), new T.Vector3(cabX1 + 3, yF + 42, 48), new T.Vector3(cabX1 - 5, yF + 70, 48), new T.Vector3(cabX1 - 7, yF + 90, 48)]); put(new T.TubeGeometry(cur, 20, 3.3, 8), M.black, 0, 0, 0); put(cyl(T, 6, 7, 14, 4.2), M.black, cabX1 - 7, yF + 94, 48); }
    { const tl = b.tank ? 76 : 46, tx = (c.ax[0] + fa) / 2 - 10; put(cylX(T, 11, tl, 20), M.chrome, tx, yF - 16, 40); for (const d of [-tl / 2 + 7, tl / 2 - 7]) put(cylX(T, 11.6, 2.2, 20), M.black, tx + d, yF - 16, 40); }
    put(cyl(T, 0.8, 64, 5), M.black, cabX0 + 7, yF + 106, 36);
    // Барсик за рулём
    const hx = cm + 4, hy = yF + 52; put(new T.SphereGeometry(14, 18, 12), M.fur, hx, hy, 12); for (const z of [4, 20]) put(new T.ConeGeometry(5, 10, 6), M.fur, hx - 2, hy + 14, z); put(cyl(T, 10, 6, 16, 12), M.cap, hx, hy + 11, 12); put(rbox(T, 9, 2, 18, 0.9), M.cap, hx + 9, hy + 8.5, 12);
    for (const z of [7, 17]) put(new T.SphereGeometry(1.6, 8, 6), M.dkFur, hx + 13, hy + 3, z);
    const out = BK.flush(g);
    const flagM = mk(new T.PlaneGeometry(24, 13), new T.MeshStandardMaterial({ color: C('#ff6d00'), side: T.DoubleSide, roughness: 0.7 }), cabX0 - 5, yF + 130, 36, g, false); flagM.geometry.translate(-12, 0, 0); flagM.position.x = cabX0 + 7;
    // прицеп
    let trailerM = null, barM = null;
    if (c.tr) { const TR = c.tr, h2 = TR.bed / 2, tg = (trailerM = new T.Group()); sc.add(tg);
      for (const z of [-22, 22]) put(rbox(T, TR.bed + 8, 8, 7, 1.5), M.steel, 0, yF - 4, z);
      bed(T, put, M, -h2, h2, yF, stk, fh, true);
      if (TR.rod) put(rbox(T, TR.tx - TR.rod - h2 + 6, 6, 10, 2), M.steel, (h2 + TR.tx - TR.rod) / 2, -TR.ty, 0); else { put(rbox(T, TR.tx - h2 + 6, 6, 10, 2), M.steel, (h2 + TR.tx) / 2, -TR.ty, 0); put(cylZ(T, 5, 14, 12), M.chrome, TR.tx, -TR.ty, 0); }
      for (const z of [-34, 34]) { put(rbox(T, 3, 8, 12, 1), M.red, -h2 - 4, yF - 2, z); put(rbox(T, 2.2, 22, 22, 0.8), M.black, -h2 - 3, -(c.hW - 6), z * 1.45); }
      for (const lx of TR.ax) for (const z of [-50, 50]) put(rbox(T, 2 * WR + 12, 4, 24, 1.2), M.black, lx, -(c.hW - WR - 11), z);
      BK.flush(tg);
      if (TR.rod) barM = mk(rbox(T, TR.rod, 5, 8, 1.5), M.steel, 0, 0, 0, sc, false); }
    // колёса и мосты
    const W = wheelGeos(T, WR, b.tires);
    const wheelsM = S.allw.map(() => {
      const G = new T.Group(); sc.add(G);
      for (const z of [-50, 50]) for (const [geo, mat] of [[W.tire, M.rubber], [W.rim, M.rim], [W.bolts, M.chrome]]) { const m = new T.Mesh(geo, mat); m.position.z = z; m.castShadow = true; m.receiveShadow = true; G.add(m); }
      const ra = new T.TorusGeometry(WR + 4, 5.5, 8, 28), rb = ra.clone(); ra.translate(0, 0, 50); rb.translate(0, 0, -50);
      const rg = new T.Mesh(merge(T, [ra, rb]), M.clog); rg.visible = false; G.add(rg); G.userData.ring = rg; // забитый грязью протектор
      return G;
    });
    const axM = S.allw.map(() => { const G = new T.Group(); sc.add(G); mk(cylZ(T, 5, 96, 12), M.steel, 0, 0, 0, G, false); mk(new T.SphereGeometry(8, 14, 10), M.steel, 0, 0, 10, G, false); return { G, st: mk(new T.BoxGeometry(8, 1, 8), M.steel, 0, 0, 0, G, false) }; });
    return { truckM: g, trailerM, barM, wheelsM, axM, flagM, parts: out, M };
  };

  RIG.cargoMat = function (T, C, kind, part) { // груз: настоящие материалы вместо плоской заливки
    if (kind === 'barrel') return part === 0 ? new T.MeshPhysicalMaterial({ color: C('#0d47a1'), metalness: 0.3, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.08 }) : part === 1 ? new T.MeshStandardMaterial({ color: C('#90a4ae'), metalness: 0.85, roughness: 0.3 }) : new T.MeshStandardMaterial({ color: C('#fafafa'), roughness: 0.4 });
    if (kind === 'melon') return part === 0 ? new T.MeshPhysicalMaterial({ color: C('#3f9a3f'), roughness: 0.38, clearcoat: 0.7, clearcoatRoughness: 0.2 }) : new T.MeshPhysicalMaterial({ color: C('#1b5e20'), roughness: 0.4, clearcoat: 0.5 });
    return part === 0 ? new T.MeshStandardMaterial({ color: C('#6d4c33'), roughness: 0.95 }) : part === 1 ? new T.MeshStandardMaterial({ color: C('#e2c08d'), roughness: 0.8 }) : new T.MeshStandardMaterial({ color: C('#a1805a'), roughness: 0.85 });
  };

  root.MudRig = RIG;
})(typeof window !== 'undefined' ? window : globalThis);
