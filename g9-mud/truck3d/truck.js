'use strict';
/* Mud Haul — проба красивого 3D: свой лесовоз 6×6 на грязной таёжной дороге на закате.
   Всё рисуется кодом (three.js r128): краска с лаком, хром, стекло, шины с протектором, налипшая снизу грязь, ели, лужи, небо. */
{
  const T = THREE, $ = (i) => document.getElementById(i);
  const mob = matchMedia('(pointer: coarse)').matches;
  const renderer = new T.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(2, devicePixelRatio || 1));
  renderer.outputEncoding = T.sRGBEncoding; renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap;
  document.body.prepend(renderer.domElement);
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(34, 1, 0.1, 400);
  const C = (h) => new T.Color(h).convertSRGBToLinear();

  // ---------- небо: закат, солнце низко слева-спереди ----------
  const SUN = new T.Vector3(0.62, 0.24, 0.75).normalize();
  const skyMat = new T.ShaderMaterial({
    side: T.BackSide, depthWrite: false, fog: false,
    uniforms: { uSun: { value: SUN } },
    vertexShader: 'varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: `varying vec3 vD; uniform vec3 uSun;
      void main(){ vec3 d = normalize(vD); float h = d.y; float s = max(dot(d, uSun), 0.0);
        vec3 zen = vec3(0.10,0.22,0.48), mid = vec3(0.42,0.55,0.75), hor = vec3(1.05,0.72,0.42), gnd = vec3(0.10,0.085,0.06);
        vec3 c = mix(hor, mid, smoothstep(0.0, 0.25, h)); c = mix(c, zen, smoothstep(0.25, 0.85, h));
        c += vec3(1.1,0.55,0.2) * pow(s, 6.0) * 0.55 * (1.0 - smoothstep(0.0,0.6,h)) + vec3(1.0,0.75,0.45) * pow(s, 40.0) * 0.8;
        c += vec3(1.6,1.35,1.0) * smoothstep(0.9993, 0.9997, s) * 6.0;
        c = mix(c, gnd + hor * 0.08, 1.0 - smoothstep(-0.06, 0.0, h));
        gl_FragColor = vec4(c, 1.0);
        #include <tonemapping_fragment>
        #include <encodings_fragment>
      }`,
  });
  const sky = new T.Mesh(new T.SphereGeometry(300, 48, 24), skyMat); scene.add(sky);
  { // отражения в краске и хроме — из этого же неба
    const es = new T.Scene(); es.add(new T.Mesh(new T.SphereGeometry(50, 48, 24), skyMat));
    const crt = new T.WebGLCubeRenderTarget(256, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter }), cc = new T.CubeCamera(0.1, 200, crt); es.add(cc); cc.update(renderer, es);
    scene.environment = crt.texture; // кубическая карта неба с мипами: на всех телефонах, без PMREM
  }
  scene.fog = new T.Fog(C('#cdb497'), 35, 170);
  const sun = new T.DirectionalLight(C('#ffcf96'), 3.6); sun.position.copy(SUN).multiplyScalar(40); sun.castShadow = true;
  const sm = mob ? 1024 : 2048; sun.shadow.mapSize.set(sm, sm); const sc = sun.shadow.camera; sc.left = -9; sc.right = 9; sc.top = 9; sc.bottom = -9; sc.near = 5; sc.far = 90; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
  scene.add(sun, sun.target);
  scene.add(new T.HemisphereLight(C('#9db8de'), C('#5a4630'), 0.62));

  // ---------- кодовые текстуры ----------
  function cv(n, f) { const c = document.createElement('canvas'); c.width = c.height = n; f(c.getContext('2d'), n); return c; }
  function rng(s) { return () => ((s = (s * 16807) % 2147483647) / 2147483647); }
  function tex(c, rep, srgb) { const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; if (rep) t.repeat.set(rep, rep); if (srgb) t.encoding = T.sRGBEncoding; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); return t; }
  function noiseCanvas(n, seed, base, oct, f) { // плавный шум без швов, f(v, x, y) → [r,g,b]
    const r = rng(seed), L = []; for (let o = 0; o < oct; o++) { const p = base << o, g = new Float32Array(p * p); for (let i = 0; i < g.length; i++) g[i] = r(); L.push({ g, p, a: 0.5 ** o }); }
    const norm = L.reduce((s, l) => s + l.a, 0);
    return cv(n, (g2, N) => { const im = g2.createImageData(N, N), d = im.data;
      for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { let v = 0; for (const l of L) { const fx = x / N * l.p, fy = y / N * l.p, xi = Math.floor(fx), yi = Math.floor(fy), tx = fx - xi, ty = fy - yi, ux = tx * tx * (3 - 2 * tx), uy = ty * ty * (3 - 2 * ty), x0 = xi % l.p, y0 = yi % l.p, x1 = (x0 + 1) % l.p, y1 = (y0 + 1) % l.p, G = l.g, P = l.p;
          const a = G[y0 * P + x0], b = G[y0 * P + x1], c = G[y1 * P + x0], e = G[y1 * P + x1]; v += l.a * (a + (b - a) * ux + (c - a) * uy + (a - b - c + e) * ux * uy); }
        const q = f(v / norm, x, y), o = (y * N + x) * 4; d[o] = q[0]; d[o + 1] = q[1]; d[o + 2] = q[2]; d[o + 3] = 255; }
      g2.putImageData(im, 0, 0); });
  }
  const barkC = noiseCanvas(256, 5, 4, 4, (v, x, y) => { const s = 0.55 + 0.45 * Math.sin(y * 0.35 + v * 9) * 0.5 + v * 0.5; return [70 * s + 20, 50 * s + 14, 34 * s + 10]; });
  const ringC = cv(256, (g, N) => { g.fillStyle = '#c99b63'; g.fillRect(0, 0, N, N); const r = rng(9); for (let k = 2; k < 128; k += 4 + r() * 4) { g.strokeStyle = `rgba(120,78,40,${0.25 + r() * 0.3})`; g.lineWidth = 1 + r() * 1.5; g.beginPath(); g.ellipse(128 + r() * 3, 128 + r() * 3, k, k * (0.96 + r() * 0.06), 0, 0, 6.283); g.stroke(); } g.fillStyle = '#5a3c22'; g.beginPath(); g.arc(128, 128, 126, 0, 6.283); g.lineWidth = 10; g.strokeStyle = '#4b301b'; g.stroke(); });
  const mudC = noiseCanvas(512, 21, 4, 5, (v) => { const k = Math.min(1.1, 0.55 + 0.7 * v); return [Math.min(255, 232 * k), Math.min(255, 226 * k), Math.min(255, 216 * k)]; });
  const grassC = noiseCanvas(256, 33, 4, 4, (v) => { const k = 0.6 + 0.6 * v; return [115 * k, 150 * k, 62 * k]; });
  const needleC = noiseCanvas(128, 44, 8, 3, (v) => { const k = 0.55 + 0.75 * v; return [255 * k > 255 ? 255 : 255 * k, 255 * k > 255 ? 255 : 255 * k, 255 * k > 255 ? 255 : 255 * k]; });

  // ---------- грязь на машине: снизу густо, выше брызги; колёса — сплошь ----------
  const MUD = { uMud: { value: 1 }, uInv: { value: new T.Matrix4() } };
  function mudify(m, kind) { // kind: 'body' — по высоте от земли, 'wheel' — вся шина, 'none'
    m.onBeforeCompile = (sh) => {
      sh.uniforms.uMud = MUD.uMud; sh.uniforms.uInv = MUD.uInv;
      sh.vertexShader = 'uniform mat4 uInv; varying vec3 vLP; varying vec3 vOP;\n' + sh.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>
        vec4 wp4 = vec4(transformed, 1.0);
        #ifdef USE_INSTANCING
          wp4 = instanceMatrix * wp4;
        #endif
        vLP = (uInv * modelMatrix * wp4).xyz; vOP = transformed;`);
      sh.fragmentShader = `uniform float uMud; varying vec3 vLP; varying vec3 vOP;
        float h3(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
        float n3(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
          return mix(mix(mix(h3(i), h3(i + vec3(1,0,0)), f.x), mix(h3(i + vec3(0,1,0)), h3(i + vec3(1,1,0)), f.x), f.y),
                     mix(mix(h3(i + vec3(0,0,1)), h3(i + vec3(1,0,1)), f.x), mix(h3(i + vec3(0,1,1)), h3(i + vec3(1,1,1)), f.x), f.y), f.z); }
        float fb(vec3 p){ return (0.5 * n3(p) + 0.25 * n3(p * 2.03) + 0.125 * n3(p * 4.01) + 0.0625 * n3(p * 8.1)) / 0.9375; }
        ` + sh.fragmentShader
        .replace('#include <color_fragment>', `#include <color_fragment>
          float mudF = 0.0, dryK = 0.0;
          ${kind === 'wheel' || kind === 'rim' ? `
            float nw = fb(vOP * 6.0); mudF = uMud * smoothstep(${kind === 'rim' ? '0.66, 0.8' : '0.42, 0.62'}, nw + 0.2 * uMud); dryK = smoothstep(0.45, 0.8, fb(vOP * 3.0 + 5.0));
          ` : `
            float line = 0.25 + 1.45 * uMud, nb = fb(vLP * vec3(2.2, 2.6, 2.2));
            float coat = smoothstep(0.0, 0.07, line - vLP.y + (nb - 0.5) * 0.9);
            float spk = step(0.80, n3(vLP * 13.0)) * step(0.5, n3(vLP * 3.1 + 2.0)) * (1.0 - smoothstep(line - 0.1, line + 1.3, vLP.y)) * step(0.05, uMud);
            mudF = max(coat, spk * 0.95) * step(0.02, uMud); dryK = smoothstep(0.42, 0.78, fb(vLP * 3.7 + 7.0)) * smoothstep(line - 0.4, line + 0.1, vLP.y + 0.2);
          `}
          vec3 mudCol = mix(vec3(0.045, 0.028, 0.015), vec3(0.21, 0.15, 0.095), dryK);
          diffuseColor.rgb = mix(diffuseColor.rgb, mudCol, mudF);`)
        .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
          roughnessFactor = mix(roughnessFactor, mix(0.28, 0.92, dryK), mudF);`)
        .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
          metalnessFactor = mix(metalnessFactor, 0.0, mudF);`)
        .replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>
          #ifdef CLEARCOAT
            material.clearcoat *= (1.0 - mudF);
          #endif`);
    };
    m.customProgramCacheKey = () => 'mud-' + kind;
    return m;
  }
  const PAINTS = [['#b3170e', 'красный'], ['#e8892f', 'оранжевый'], ['#2f6b3a', 'хаки'], ['#1f4e8c', 'синий'], ['#e9c12e', 'жёлтый'], ['#e8e6e0', 'белый']];
  const paint = mudify(new T.MeshPhysicalMaterial({ color: C(PAINTS[0][0]), metalness: 0.3, roughness: 0.34, clearcoat: 1, clearcoatRoughness: 0.04, envMapIntensity: 1.3 }), 'body');
  const steel = mudify(new T.MeshStandardMaterial({ color: C('#2b2b2d'), metalness: 0.55, roughness: 0.55 }), 'body');
  const blackP = mudify(new T.MeshStandardMaterial({ color: C('#161616'), metalness: 0, roughness: 0.75 }), 'body');
  const chrome = mudify(new T.MeshStandardMaterial({ color: C('#f2f2f2'), metalness: 1, roughness: 0.12 }), 'body');
  const rimM = mudify(new T.MeshStandardMaterial({ color: C('#e0a823'), metalness: 0.35, roughness: 0.38 }), 'rim');
  const rubber = mudify(new T.MeshStandardMaterial({ color: C('#1b1b1b'), metalness: 0, roughness: 0.88 }), 'wheel');
  const glass = new T.MeshPhysicalMaterial({ color: C('#0b1216'), metalness: 0.1, roughness: 0.04, transparent: true, opacity: 0.93, clearcoat: 1, envMapIntensity: 1.6 }); // тёмное стекло с отражением неба
  const lens = new T.MeshPhysicalMaterial({ color: C('#ffffff'), metalness: 0, roughness: 0.05, transparent: true, opacity: 0.35, clearcoat: 1 });
  const bulb = new T.MeshStandardMaterial({ color: C('#fff4d6'), emissive: C('#ffe7b0'), emissiveIntensity: 0.15, roughness: 0.3 });
  const amber = new T.MeshStandardMaterial({ color: C('#ff9d1f'), emissive: C('#ff8a00'), emissiveIntensity: 0.4, roughness: 0.35 });
  const redL = new T.MeshStandardMaterial({ color: C('#b3120c'), emissive: C('#ff1a0a'), emissiveIntensity: 0.25, roughness: 0.35 });
  const bark = new T.MeshStandardMaterial({ map: tex(barkC, 0, true), roughness: 0.95 }), ends = new T.MeshStandardMaterial({ map: tex(ringC, 0, true), roughness: 0.85 });
  bark.map.repeat.set(2, 3);

  // ---------- помощники ----------
  const truck = new T.Group(); scene.add(truck);
  function add(geo, mat, x, y, z, par = truck, rx = 0, ry = 0, rz = 0) { const m = new T.Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.castShadow = true; m.receiveShadow = true; par.add(m); return m; }
  function rbox(w, h, d, r) { // коробка со скруглёнными рёбрами
    const s = new T.Shape(), x = -w / 2 + r, y = -h / 2 + r, W = w - 2 * r, H = h - 2 * r;
    s.moveTo(x, y - r); s.lineTo(x + W, y - r); s.quadraticCurveTo(x + W + r, y - r, x + W + r, y); s.lineTo(x + W + r, y + H); s.quadraticCurveTo(x + W + r, y + H + r, x + W, y + H + r); s.lineTo(x, y + H + r); s.quadraticCurveTo(x - r, y + H + r, x - r, y + H); s.lineTo(x - r, y); s.quadraticCurveTo(x - r, y - r, x, y - r);
    const g = new T.ExtrudeGeometry(s, { depth: d - 2 * r, bevelEnabled: true, bevelThickness: r, bevelSize: r * 0.98, bevelSegments: 3, curveSegments: 4 }); g.translate(0, 0, -(d - 2 * r) / 2); return g;
  }
  function prof(pts, depth, bev = 0.05) { // боковой профиль (x вперёд, y вверх), вытянутый по ширине
    const s = new T.Shape(); pts.forEach((p, i) => (i ? s.lineTo(p[0], p[1]) : s.moveTo(p[0], p[1])));
    const g = new T.ExtrudeGeometry(s, { depth: depth - 2 * bev, bevelEnabled: true, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 6 }); g.translate(0, 0, -(depth - 2 * bev) / 2); return g;
  }
  const cyl = (r, h, n = 24, r2) => new T.CylinderGeometry(r, r2 == null ? r : r2, h, n);
  const cylZ = (r, h, n = 24) => { const g = cyl(r, h, n); g.rotateX(Math.PI / 2); return g; };
  const cylX = (r, h, n = 24) => { const g = cyl(r, h, n); g.rotateZ(Math.PI / 2); return g; };
  function merge(geos) { // склейка геометрий (без индексов): позиция, нормаль, uv
    let n = 0; const gs = geos.map((g) => { const q = g.index ? g.toNonIndexed() : g; n += q.attributes.position.count; return q; });
    const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2); let o = 0, u = 0;
    for (const g of gs) { pos.set(g.attributes.position.array, o); nor.set(g.attributes.normal.array, o); if (g.attributes.uv) uv.set(g.attributes.uv.array, u); o += g.attributes.position.count * 3; u += g.attributes.position.count * 2; }
    const out = new T.BufferGeometry(); out.setAttribute('position', new T.BufferAttribute(pos, 3)); out.setAttribute('normal', new T.BufferAttribute(nor, 3)); out.setAttribute('uv', new T.BufferAttribute(uv, 2)); return out;
  }

  // ---------- размеры: x — вперёд, y — вверх, z — вбок; земля y = 0 ----------
  const R = 0.66, AX = [2.65, -1.35, -2.75], AY = R, FR = 1.08, CW = 2.32, BW = 2.46;

  // рама, мосты, рессоры, кардан
  for (const z of [-0.46, 0.46]) add(rbox(7.1, 0.28, 0.16, 0.03), steel, -0.1, FR, z);
  for (let x = -3.4; x < 3.6; x += 1.15) add(rbox(0.12, 0.16, 0.92, 0.02), steel, x, FR, 0);
  for (const x of AX) {
    add(cylZ(0.085, 2.0, 14), steel, x, AY, 0);
    add(new T.SphereGeometry(0.22, 18, 12), steel, x, AY, 0.12).scale.set(1, 1, 0.8);
    for (const z of [-0.46, 0.46]) for (let k = 0; k < 4; k++) add(rbox(1.05 - k * 0.18, 0.04, 0.1, 0.01), steel, x, AY + 0.14 + k * 0.045, z);
  }
  add(cylX(0.05, 3.9, 10), steel, 0.6, 0.78, 0.08);
  add(cylX(0.05, 1.35, 10), steel, -2.05, 0.72, 0.08);

  // капот, кабина, крылья
  add(prof([[1.95, FR + 0.14], [3.62, FR + 0.14], [3.66, 1.62], [3.52, 1.9], [2.02, 1.98], [1.95, 1.98]], 1.74, 0.07), paint, 0, 0, 0);
  add(prof([[0.3, FR + 0.14], [2.06, FR + 0.14], [2.06, 2.0], [1.78, 2.88], [1.65, 2.98], [0.42, 3.0], [0.3, 2.9]], CW, 0.09), paint, 0, 0, 0);
  add(rbox(1.1, 0.05, CW - 0.2, 0.02), blackP, 0.95, 3.1, 0);
  for (const s of [-1, 1]) {
    const fz = s * 1.06, arc = new T.Shape(); arc.absarc(0, 0, R + 0.16, Math.PI * 0.02, Math.PI * 0.98, false); arc.lineTo(-(R + 0.04), 0.02); arc.absarc(0, 0, R + 0.04, Math.PI * 0.98, Math.PI * 0.02, true); arc.closePath();
    const fg = new T.ExtrudeGeometry(arc, { depth: 0.5, bevelEnabled: true, bevelThickness: 0.03, bevelSize: 0.03, bevelSegments: 2, curveSegments: 24 }); fg.translate(0, 0, -0.25);
    add(fg, paint, AX[0], AY, fz);
    add(rbox(1.55, 0.1, 0.52, 0.03), paint, 2.62, 1.48 + 0.0, fz).rotation.z = 0;
    add(rbox(0.06, 0.09, 0.16, 0.02), amber, 3.42, 1.45, fz);
    // окно двери, ручка, швы
    const wg = new T.ShapeGeometry(new T.Shape([new T.Vector2(0.55, 2.02), new T.Vector2(1.9, 2.02), new T.Vector2(1.66, 2.78), new T.Vector2(0.55, 2.82)]));
    add(wg, glass, 0, 0, s * (CW / 2 + 0.004), undefined, 0, s > 0 ? 0 : Math.PI, 0).position.x = s > 0 ? 0 : 2.45;
    add(rbox(0.22, 0.04, 0.05, 0.015), chrome, 0.75, 1.82, s * (CW / 2 + 0.02));
    add(new T.BoxGeometry(0.015, 0.95, 0.01), blackP, 0.5, 1.6, s * (CW / 2 + 0.003)); add(new T.BoxGeometry(0.015, 0.95, 0.01), blackP, 1.95, 1.6, s * (CW / 2 + 0.003));
    // зеркала
    add(cyl(0.02, 0.5, 8), chrome, 2.02, 2.15, s * (CW / 2 + 0.25), undefined, 0, 0, s * 1.2);
    add(rbox(0.06, 0.34, 0.2, 0.02), blackP, 2.0, 2.3, s * (CW / 2 + 0.47));
    // ступеньки
    add(rbox(0.5, 0.05, 0.24, 0.015), chrome, 1.2, 0.98, s * 1.08); add(rbox(0.5, 0.05, 0.24, 0.015), chrome, 1.2, 0.68, s * 1.08); for (const x of [0.97, 1.43]) add(rbox(0.04, 0.42, 0.2, 0.01), steel, x, 0.92, s * 1.06);
  }
  // лобовое и заднее стекло
  { const g = new T.PlaneGeometry(CW - 0.24, 0.86); const m = add(g, glass, 2.015, 2.47, 0); m.rotation.set(0, Math.PI / 2, 0); m.rotateX(-0.31); m.castShadow = false; window.__ws = m; }
  add(new T.PlaneGeometry(1.5, 0.5), glass, 0.2, 2.55, 0, undefined, 0, -Math.PI / 2, 0).castShadow = false;

  // морда: решётка, фары, бампер, лебёдка
  add(rbox(0.06, 0.4, 0.86, 0.02), blackP, 3.72, 1.43, 0);
  for (let k = 0; k < 4; k++) add(rbox(0.035, 0.035, 0.8, 0.012), chrome, 3.76, 1.3 + k * 0.09, 0);
  for (const s of [-1, 1]) {
    add(cylX(0.145, 0.07, 28), chrome, 3.72, 1.45, s * 0.64); add(cylX(0.115, 0.03, 28), bulb, 3.75, 1.45, s * 0.64); add(new T.SphereGeometry(0.12, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), lens, 3.75, 1.45, s * 0.64, undefined, 0, 0, -Math.PI / 2).castShadow = false;
  }
  add(rbox(0.3, 0.3, BW + 0.05, 0.04), steel, 3.9, 0.98, 0);
  for (const s of [-1, 1]) add(rbox(0.32, 0.2, 0.2, 0.04), steel, 4.08, 0.98, s * 0.9);
  add(cylZ(0.13, 0.62, 20), steel, 4.08, 1.0, 0); add(cylZ(0.15, 0.08, 20), steel, 4.08, 1.0, 0.33); add(cylZ(0.15, 0.08, 20), steel, 4.08, 1.0, -0.33);
  add(cylZ(0.135, 0.55, 20), new T.MeshStandardMaterial({ color: C('#3a3a3a'), roughness: 0.8 }), 4.08, 1.0, 0);
  add(new T.TorusGeometry(0.07, 0.018, 8, 16), new T.MeshStandardMaterial({ color: C('#c9a227'), metalness: 0.6, roughness: 0.35 }), 4.24, 0.88, 0, undefined, 0, Math.PI / 2, 0);

  // крыша: люстра
  add(rbox(0.16, 0.12, 1.7, 0.03), blackP, 1.55, 3.22, 0);
  for (let k = 0; k < 4; k++) { const z = -0.6 + k * 0.4; add(cylX(0.065, 0.05, 20), chrome, 1.64, 3.22, z); add(cylX(0.055, 0.02, 20), bulb, 1.665, 3.22, z); }
  // шноркель по стойке, труба выхлопа за кабиной, бак
  { const cur = new T.CatmullRomCurve3([new T.Vector3(2.3, 1.55, 1.2), new T.Vector3(2.0, 1.95, 1.22), new T.Vector3(1.8, 2.7, 1.22), new T.Vector3(1.74, 3.18, 1.22)]); add(new T.TubeGeometry(cur, 40, 0.07, 14), blackP, 0, 0, 0); add(cyl(0.12, 0.16, 20, 0.09), blackP, 1.74, 3.28, 1.22); }
  add(cyl(0.07, 2.15, 18), chrome, 0.08, 2.3, -0.98); add(cyl(0.095, 0.9, 18), blackP, 0.08, 2.0, -0.98); add(cyl(0.07, 0.14, 18), chrome, 0.06, 3.42, -0.98).rotation.z = 0.5;
  add(cylX(0.3, 0.95, 28), chrome, -0.08, 0.86, 1.05); for (const x of [-0.42, 0.26]) add(cylX(0.315, 0.05, 28), blackP, x, 0.86, 1.05);

  // кузов-площадка, щит, стойки, брёвна, цепи
  add(rbox(3.42, 0.14, BW, 0.03), steel, -1.82, 1.3, 0);
  for (let k = 0; k < 6; k++) add(rbox(0.06, 0.1, BW, 0.01), steel, -3.4 + k * 0.62, 1.2, 0);
  add(rbox(0.1, 1.75, BW, 0.03), paint, -0.1, 2.2, 0);
  for (let k = 0; k < 6; k++) add(rbox(0.06, 1.6, 0.06, 0.01), steel, -0.17, 2.18, -1.0 + k * 0.4);
  for (const x of [-0.6, -1.8, -3.0]) for (const s of [-1, 1]) add(rbox(0.1, 1.25, 0.1, 0.02), steel, x, 1.98, s * 1.15);
  { const logs = []; const rows = [[-0.85, -0.42, 0, 0.42, 0.85], [-0.63, -0.21, 0.21, 0.63], [-0.42, 0, 0.42]]; const r0 = rng(77);
    rows.forEach((row, ri) => row.forEach((z) => { const r = 0.19 + r0() * 0.03, len = 3.15 + r0() * 0.25, g = new T.CylinderGeometry(r, r * 1.04, len, 18); g.rotateZ(Math.PI / 2); const m = new T.Mesh(g, [bark, ends, ends]); m.position.set(-1.88 + (r0() - 0.5) * 0.2, 1.37 + r + ri * 0.36, z); m.rotation.x = r0() * 6; m.castShadow = m.receiveShadow = true; truck.add(m); logs.push(m); }));
    for (const x of [-1.0, -2.7]) { const c = new T.TorusGeometry(1.05, 0.02, 6, 40, Math.PI); c.rotateY(Math.PI / 2); add(c, steel, x, 1.45, 0); }
  }
  // задние крылья и брызговики, фонари
  for (const s of [-1, 1]) {
    add(rbox(2.9, 0.07, 0.55, 0.02), blackP, -2.05, R + 0.86, s * 1.06);
    add(rbox(0.04, 0.55, 0.5, 0.01), blackP, -3.55, 0.6, s * 1.06);
    add(rbox(0.06, 0.12, 0.3, 0.02), redL, -3.6, 1.12, s * 0.95);
  }

  // ---------- колёса: шина с ёлочкой протектора, жёлтый диск с болтами ----------
  const wheelGeo = (() => {
    const pts = [], W = 0.27; // профиль шины (радиус, высота вдоль оси)
    [[0.42, -W], [0.55, -W - 0.015], [0.62, -W + 0.03], [R - 0.02, -W + 0.08], [R, -W + 0.13], [R, W - 0.13], [R - 0.02, W - 0.08], [0.62, W - 0.03], [0.55, W + 0.015], [0.42, W]].forEach((p) => pts.push(new T.Vector2(p[0], p[1])));
    const tire = new T.LatheGeometry(pts, 48), parts = [tire]; const N = 20;
    for (let i = 0; i < N; i++) for (const s of [-1, 1]) {
      const a = (i + (s > 0 ? 0.5 : 0)) / N * Math.PI * 2, g = new T.BoxGeometry(0.15, 0.075, 0.22); g.rotateY(s * 0.55); g.translate(0, 0, 0); // лапа «ёлочкой»
      g.translate(0, 0, 0); const m = new T.Matrix4().makeRotationY(-a).multiply(new T.Matrix4().makeTranslation(R + 0.02, s * 0.12, 0)).multiply(new T.Matrix4().makeRotationX(Math.PI / 2)).multiply(new T.Matrix4().makeRotationZ(Math.PI / 2));
      g.applyMatrix4(m); parts.push(g);
    }
    const t = merge(parts); t.rotateX(Math.PI / 2); return t;
  })();
  const rimGeo = (() => { const p = [cylZ(0.44, 0.5, 36), cylZ(0.2, 0.56, 24)]; const out = merge(p); return out; })();
  const boltGeo = (() => { const p = []; for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2, g = cylZ(0.028, 0.6, 8); g.translate(Math.cos(a) * 0.33, Math.sin(a) * 0.33, 0); p.push(g); } return merge(p); })();
  const wheels = [];
  for (const x of AX) for (const s of [-1, 1]) {
    const g = new T.Group(); g.position.set(x, AY, s * 1.06); truck.add(g);
    add(wheelGeo, rubber, 0, 0, 0, g); add(rimGeo, rimM, 0, 0, 0, g); add(boltGeo, chrome, 0, 0, 0, g);
    wheels.push(g);
  }

  // ---------- сцена: грязная лесная дорога, лужи, трава, ели ----------
  const groundTex = tex(mudC, 1, true), grassTex = tex(grassC, 18, true);
  const hz = (x, z) => 0.12 * Math.sin(x * 0.31 + Math.sin(z * 0.2) * 2) + 0.08 * Math.sin(z * 0.45 + x * 0.12) + 0.35 * Math.sin(x * 0.05 + z * 0.07) * Math.min(1, Math.max(0, Math.abs(z) - 8) / 10); // холмики, у дороги ровнее
  function terrain(SX, SZ, NX, NZ, y0) { // дорога вдоль x: колеи под колёсами, по краям трава
    const g = new T.PlaneGeometry(SX, SZ, NX, NZ); g.rotateX(-Math.PI / 2); const P = g.attributes.position, col = new Float32Array(P.count * 3), r0 = rng(3 + NX);
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i), road = Math.exp(-((z / 3.6) ** 4)), rut = Math.exp(-(((Math.abs(z) - 1.06) / 0.32) ** 2)) * road, y = hz(x, z) * (1 - road * 0.85) - rut * 0.11 + (r0() - 0.5) * 0.02 * road + y0;
      P.setY(i, y); const gr = 1 - road, k = 0.85 + r0() * 0.15, m = [0.11, 0.075, 0.045], gC = [0.17, 0.22, 0.075]; for (let c = 0; c < 3; c++) col[i * 3 + c] = (m[c] * road * (1 - rut * 0.5) + gC[c] * gr) * k * 2.2; }
    const uv = g.attributes.uv; for (let i = 0; i < P.count; i++) uv.setXY(i, P.getX(i) / 7, P.getZ(i) / 7); // текстура по миру: швов между кусками нет
    g.setAttribute('color', new T.BufferAttribute(col, 3)); g.computeVertexNormals();
    const m = new T.Mesh(g, new T.MeshStandardMaterial({ vertexColors: true, map: groundTex, roughness: 0.82, metalness: 0 })); m.receiveShadow = true; scene.add(m); return m;
  }
  {
    terrain(120, 18, 240, 72, 0); // дорога: шаг 0,25 м поперёк — видно колеи
    terrain(420, 420, 150, 150, -0.025); // луг до горизонта чуть ниже, под дорогой не виден
    // лужи в колеях — гладкие, отражают небо
    const pw = new T.MeshStandardMaterial({ color: C('#2a2016'), roughness: 0.04, metalness: 0, transparent: true, opacity: 0.9 });
    for (const [x, z, sx, sz] of [[-6.5, 1.06, 2.4, 0.45], [5.8, -1.06, 2.0, 0.42], [-10, -1.06, 1.6, 0.4], [9.5, 1.06, 2.6, 0.44], [-14, 0.2, 3.2, 1.3], [12, -0.3, 2.2, 0.9]]) { const c = new T.Mesh(new T.CircleGeometry(1, 28), pw); c.rotation.x = -Math.PI / 2; c.scale.set(sx, sz, 1); c.position.set(x, -0.075, z); c.receiveShadow = true; scene.add(c); }
  }
  { // трава пучками у обочины
    const blade = merge([0, 1, 2].map((k) => { const g = new T.ConeGeometry(0.035, 0.42, 3); g.translate(0, 0.21, 0); g.rotateZ((k - 1) * 0.35); g.rotateY(k * 2.1); return g; }));
    const n = mob ? 1100 : 1800, im = new T.InstancedMesh(blade, new T.MeshStandardMaterial({ map: grassTex, roughness: 0.9 }), n), d = new T.Object3D(), r0 = rng(12), cc = new T.Color();
    for (let i = 0; i < n; i++) { let z = (r0() - 0.5) * 50; if (Math.abs(z) < 3.4) z = Math.sign(z || 1) * (3.4 + r0() * 3); const x = (r0() - 0.5) * 60; d.position.set(x, hz(x, z) + 0.01, z); d.rotation.set(0, r0() * 6.3, 0); const s = 0.45 + r0() * 0.6; d.scale.set(s, s * (0.7 + r0() * 0.8), s); d.updateMatrix(); im.setMatrixAt(i, d.matrix); cc.setRGB(0.55 + r0() * 0.4, 0.7 + r0() * 0.4, 0.35 + r0() * 0.2); im.setColorAt(i, cc); }
    im.castShadow = false; im.receiveShadow = true; scene.add(im);
  }
  { // ели ярусами: низ яруса темнее, хвоя — шумом
    const parts = [], cols = [];
    const tg = cyl(0.12, 1.4, 7, 0.16); tg.translate(0, 0.7, 0); parts.push([tg, [0.24, 0.16, 0.1], [0.32, 0.22, 0.14]]);
    for (let k = 0; k < 5; k++) { const r = 1.25 - k * 0.22, h = 1.6 - k * 0.12, g = new T.ConeGeometry(r, h, 10, 1); g.translate(0, 1.2 + k * 0.85 + h / 2, 0); parts.push([g, [0.04, 0.09, 0.05], [0.12, 0.24, 0.12]]); }
    const geos = []; for (const [g, lo, hi] of parts) { const q = g.toNonIndexed(), P = q.attributes.position, c = new Float32Array(P.count * 3); q.computeBoundingBox(); const y0 = q.boundingBox.min.y, hy = q.boundingBox.max.y - y0;
      for (let i = 0; i < P.count; i++) { const t = (P.getY(i) - y0) / hy; for (let j = 0; j < 3; j++) c[i * 3 + j] = lo[j] + (hi[j] - lo[j]) * t; } q.setAttribute('color', new T.BufferAttribute(c, 3)); geos.push(q); cols.push(c); }
    const tm = merge(geos); let n = 0; const cAll = new Float32Array(tm.attributes.position.count * 3); for (const c of cols) { cAll.set(c, n); n += c.length; } tm.setAttribute('color', new T.BufferAttribute(cAll, 3));
    const nt = mob ? 110 : 170, im = new T.InstancedMesh(tm, new T.MeshStandardMaterial({ vertexColors: true, map: tex(needleC, 0, false), roughness: 0.92 }), nt), d = new T.Object3D(), r0 = rng(41);
    im.material.map.repeat.set(3, 3);
    for (let i = 0; i < nt; i++) { const a = r0() * Math.PI * 2, ang = r0() * Math.PI * 2, rr = 21 + r0() ** 1.3 * 50; let x = Math.cos(ang) * rr * 1.25, z = Math.sin(ang) * rr; if (Math.abs(z) < 5) z = Math.sign(z || 1) * (5 + r0() * 3); const s = 1.2 + r0() * 1.1; d.position.set(x, hz(x, z) - 0.1, z); d.rotation.set((r0() - 0.5) * 0.06, a, (r0() - 0.5) * 0.06); d.scale.set(s * (0.85 + r0() * 0.3), s, s * (0.85 + r0() * 0.3)); d.updateMatrix(); im.setMatrixAt(i, d.matrix); }
    im.castShadow = true; im.receiveShadow = true; scene.add(im);
  }

  // ---------- брызги и дым ----------
  const blobM = new T.MeshPhysicalMaterial({ color: C('#2a1b0f'), roughness: 0.3, metalness: 0, clearcoat: 0.6 }), blobs = [];
  { const g = new T.IcosahedronGeometry(1, 1); for (let i = 0; i < 140; i++) { const m = new T.Mesh(g, blobM); m.visible = false; m.castShadow = true; scene.add(m); blobs.push({ m, v: new T.Vector3(), life: 0 }); } }
  const smokeT = tex(cv(64, (g, N) => { const gr = g.createRadialGradient(32, 32, 2, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,0.9)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, N, N); }));
  const smoke = []; for (let i = 0; i < 26; i++) { const s = new T.Sprite(new T.SpriteMaterial({ map: smokeT, color: C('#6a6a6a'), transparent: true, opacity: 0, depthWrite: false })); scene.add(s); smoke.push({ s, life: 0, v: new T.Vector3() }); }
  let bi = 0, si = 0;
  const headL = []; for (const s of [-1, 1]) { const L = new T.SpotLight(C('#fff1cf'), 0, 26, 0.45, 0.5, 1.6); L.position.set(3.8, 1.45, s * 0.64); L.target.position.set(12, 0, s * 1.2); truck.add(L, L.target); headL.push(L); }

  // ---------- управление камерой: палец/мышь крутит, щипок/колесо — ближе ----------
  const O = { az: 0.62, el: 0.2, d: innerWidth < innerHeight ? 20 : 12.5, tx: 0.3, ty: 1.55, auto: true, idle: 0 }, DMAX = () => (innerWidth < innerHeight ? 26 : 18); const ptr = new Map(); let pinch = 0; // стоя телефон — камера дальше, чтобы грузовик влез
  renderer.domElement.addEventListener('pointerdown', (e) => { ptr.set(e.pointerId, [e.clientX, e.clientY]); O.auto = false; O.idle = 0; renderer.domElement.setPointerCapture(e.pointerId); });
  renderer.domElement.addEventListener('pointermove', (e) => { const p = ptr.get(e.pointerId); if (!p) return; if (ptr.size === 1) { O.az -= (e.clientX - p[0]) * 0.007; O.el = Math.min(1.25, Math.max(0.02, O.el + (e.clientY - p[1]) * 0.005)); } p[0] = e.clientX; p[1] = e.clientY;
    if (ptr.size === 2) { const [a, b] = [...ptr.values()], dd = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) O.d = Math.min(DMAX(), Math.max(5.5, O.d * pinch / dd)); pinch = dd; } });
  const up = (e) => { ptr.delete(e.pointerId); if (ptr.size < 2) pinch = 0; };
  renderer.domElement.addEventListener('pointerup', up); renderer.domElement.addEventListener('pointercancel', up);
  renderer.domElement.addEventListener('wheel', (e) => { e.preventDefault(); O.d = Math.min(DMAX(), Math.max(5.5, O.d * (1 + e.deltaY * 0.001))); O.auto = false; O.idle = 0; }, { passive: false });

  // ---------- кнопки ----------
  const mudLv = [[1, 'много'], [0.45, 'немного'], [0, 'чистый']]; let mi = 0, pi = 0, lights = false, gas = false;
  $('mud').onclick = () => { mi = (mi + 1) % 3; MUD.uMud.value = mudLv[mi][0]; $('mud').textContent = 'Грязь: ' + mudLv[mi][1]; $('mud').classList.toggle('on', mi < 2); };
  $('col').onclick = () => { pi = (pi + 1) % PAINTS.length; paint.color.copy(C(PAINTS[pi][0])); $('col').textContent = 'Цвет: ' + PAINTS[pi][1]; };
  $('lit').onclick = () => { lights = !lights; $('lit').classList.toggle('on', lights); bulb.emissiveIntensity = lights ? 3.2 : 0.15; amber.emissiveIntensity = lights ? 2 : 0.4; redL.emissiveIntensity = lights ? 2.2 : 0.25; for (const L of headL) L.intensity = lights ? 6 : 0; };
  const gasOn = (v) => (e) => { e.preventDefault(); gas = v; $('gas').classList.toggle('on', v); };
  $('gas').addEventListener('pointerdown', gasOn(true)); for (const ev of ['pointerup', 'pointerleave', 'pointercancel']) $('gas').addEventListener(ev, gasOn(false));
  addEventListener('keydown', (e) => { if (e.code === 'Space' || e.code === 'ArrowUp') { gas = true; $('gas').classList.add('on'); } });
  addEventListener('keyup', (e) => { if (e.code === 'Space' || e.code === 'ArrowUp') { gas = false; $('gas').classList.remove('on'); } });

  // ---------- кадр ----------
  function resize() { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); cam.aspect = w / h; cam.fov = w < h ? 52 : 34; cam.updateProjectionMatrix(); }
  addEventListener('resize', resize); resize();
  let last = performance.now(), spin = 0, rpm = 0, t = 0;
  const tmp = new T.Vector3();
  function frame(now) {
    const dt = Math.min(0.05, (now - last) / 1000); last = now; t += dt;
    if (!O.auto && ptr.size === 0) { O.idle += dt; if (O.idle > 7) O.auto = true; }
    if (O.auto) O.az += dt * 0.12;
    rpm += ((gas ? 1 : 0) - rpm) * Math.min(1, dt * (gas ? 2.5 : 1.2)); spin += rpm * dt * 9;
    for (const w of wheels) w.rotation.z = -spin;
    truck.position.y = -0.12 + Math.sin(t * 40) * 0.006 * (0.3 + rpm) + rpm * 0.02; truck.rotation.z = -rpm * 0.025 + Math.sin(t * 23) * 0.002 * rpm; truck.rotation.x = Math.sin(t * 31) * 0.003 * rpm;
    truck.updateMatrixWorld(); MUD.uInv.value.copy(truck.matrixWorld).invert();
    if (rpm > 0.25) for (const w of wheels) for (let k = 0; k < 2; k++) if (Math.random() < rpm * 0.6) { const b = blobs[bi = (bi + 1) % blobs.length]; w.getWorldPosition(tmp); b.m.position.set(tmp.x - 0.5 - Math.random() * 0.2, 0.15 + Math.random() * 0.2, tmp.z + (Math.random() - 0.5) * 0.45); b.v.set(-2.5 - Math.random() * 6 * rpm, 2.5 + Math.random() * 5 * rpm, (Math.random() - 0.5) * 3); b.life = 2.2 + Math.random(); b.down = false; const s = 0.035 + Math.random() * Math.random() * 0.11; b.m.scale.set(s, s * 0.8, s); b.m.visible = true; } // комья из-под колёс, упав, лежат лепёшкой
    for (const b of blobs) if (b.life > 0) { b.life -= dt; if (!b.down) { b.v.y -= 9.8 * dt; b.m.position.addScaledVector(b.v, dt); if (b.m.position.y < hz(b.m.position.x, b.m.position.z) * 0.2 - 0.04) { b.down = true; b.m.scale.y *= 0.3; b.m.scale.x *= 1.5; b.m.scale.z *= 1.5; } } if (b.life <= 0) b.m.visible = false; }
    if (Math.random() < 0.12 + rpm * 0.7) { const p = smoke[si = (si + 1) % smoke.length]; p.s.position.set(0.02, 3.55, -0.98); p.v.set(-0.4 - Math.random() * 0.5, 0.9 + rpm * 1.2, (Math.random() - 0.5) * 0.3); p.life = 2.2; p.s.material.opacity = 0.0; p.s.scale.setScalar(0.25); }
    for (const p of smoke) if (p.life > 0) { p.life -= dt; p.s.position.addScaledVector(p.v, dt); const k = p.life / 2.2; p.s.material.opacity = Math.min(0.32, (1 - k) * 2) * k * (0.5 + rpm); p.s.scale.setScalar(0.25 + (1 - k) * 1.6); }
    const ce = Math.cos(O.el); cam.position.set(O.tx + O.d * Math.sin(O.az) * ce, O.ty + O.d * Math.sin(O.el), O.d * Math.cos(O.az) * ce); cam.lookAt(O.tx, O.ty, 0);
    sun.target.position.set(0, 0, 0); sun.position.copy(SUN).multiplyScalar(40);
    renderer.render(scene, cam); requestAnimationFrame(frame);
  }
  window.__truck = { O, MUD, set gas(v) { gas = v; }, renderer, cam, scene, sky, sun };
  requestAnimationFrame((n) => { last = n; frame(n); const l = $('load'); l.style.opacity = 0; setTimeout(() => l.remove(), 700); });
}
