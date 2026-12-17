/* 3D-движок мультиков (three.js): игрушечные герои из простых форм, тот же сценарий и таймлайн, что у 2D.
   Подключение: MK3D.init(THREE) после загрузки three.module.min.js. Рисует кадр в 2D-контекст (для записи видео). */
'use strict';
(function (global) {
const MK3D = { ready: false, hq: false }; // hq — «как в кино»: мягкая шерсть, мягкий свет и тени, живые глаза (дольше считает)
let THREE, R, GL, scene, cam, sun, hemi, grad, OL, texCache = {};
const XW = 10; // ширина сцены в метрах (x 0..1 → −5..+5)
const X = x => (x - .5) * XW;
const KT_H = .62, KT_K = KT_H / .83;   // 25.11: кухонный стол «как в кино» под рост героев (было .83 — крышка на уровне шеи: на средних планах тонкой линией «через шею» героя перед столом, 38-я и 39-я)
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t;
const ease = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
function rng(seed) { let s = (seed >>> 0) || 0x9e3779b9; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
function col(c) { return new THREE.Color(c || '#888888'); }

MK3D.init = function (T) {
  THREE = T; tmpInit();
  GL = document.createElement('canvas'); GL.width = 1920; GL.height = 1080;
  try { R = new THREE.WebGLRenderer({ canvas: GL, antialias: true, preserveDrawingBuffer: true }); } catch (e) { console.log('WebGL нет', e); return false; }
  R.setPixelRatio(1); R.setSize(1920, 1080, false);
  // iPhone может отобрать видеокарту у свёрнутого приложения: пока её нет, кадры не рисуем (сборка ждёт)
  GL.addEventListener('webglcontextlost', () => { MK3D._lost = true; }, false);
  GL.addEventListener('webglcontextrestored', () => { MK3D._lost = false; R.shadowMap.needsUpdate = true; for (const k in rigCache) { scene.remove(rigCache[k].root); delete rigCache[k]; } if (global.BARSHeroes) BARSHeroes.lost(); }, false); // шерсть героев хранится только в видеокарте — после потери видеокарты героев строим заново
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.outputColorSpace = THREE.SRGBColorSpace;
  scene = new THREE.Scene();
  cam = new THREE.PerspectiveCamera(38, 16 / 9, .1, 200);
  hemi = new THREE.HemisphereLight(0xdff2ff, 0x6a9a50, 1.1); scene.add(hemi);
  sun = new THREE.DirectionalLight(0xfff1d6, 2.2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 7, bottom: -5, near: 1, far: 40 }); sun.shadow.radius = 4; sun.shadow.bias = -.0005;
  scene.add(sun); scene.add(sun.target);
  const d = new Uint8Array([90, 170, 255]); grad = new THREE.DataTexture(d, 3, 1, THREE.RedFormat); grad.minFilter = grad.magFilter = THREE.NearestFilter; grad.needsUpdate = true;
  OL = new THREE.MeshBasicMaterial({ color: 0x2b1d16, side: THREE.BackSide });
  if (MK3D.hq) { setupHQ(); hqReady = true; }
  MK3D.ready = true; MK3D.THREE = T; return true;
};
let rim = null;
function setupHQ() { // мягкий «киношный» свет без контуров
  OL.visible = false;
  R.toneMapping = THREE.NeutralToneMapping; R.toneMappingExposure = 1.0;
  R.shadowMap.type = THREE.VSMShadowMap; sun.shadow.radius = 9; sun.shadow.blurSamples = 16; sun.shadow.bias = -.0004; sun.shadow.mapSize.set(2048, 2048);
  const env = canvasTex(512, 256, (g) => { g.scale(2, 2); const gr = g.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, '#dfeaff'); gr.addColorStop(.48, '#ffffff'); gr.addColorStop(.52, '#d8d2c4'); gr.addColorStop(1, '#8a8478'); g.fillStyle = gr; g.fillRect(0, 0, 256, 128);
    const sp = g.createRadialGradient(70, 30, 2, 70, 30, 30); sp.addColorStop(0, 'rgba(255,255,255,1)'); sp.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = sp; g.fillRect(0, 0, 256, 128); });
  env.mapping = THREE.EquirectangularReflectionMapping; const pm = new THREE.PMREMGenerator(R); scene.environment = pm.fromEquirectangular(env).texture; scene.userData.env = scene.environment; scene.environmentIntensity = .45; pm.dispose();
  rim = new THREE.DirectionalLight(0xffffff, 1.4); rim.position.set(-3, 4, -6); scene.add(rim); scene.add(rim.target);
}
let hqReady = false;
MK3D.lost = function () { try { return !!MK3D._lost || !!(R && R.getContext().isContextLost()); } catch (e) { return true; } };
MK3D.setQuality = function (q) { const hq = q === 'hq'; if (hq === MK3D.hq) return; MK3D.hq = hq; if (!MK3D.ready) return;
  if (hq && !hqReady) { setupHQ(); hqReady = true; }
  OL.visible = !hq; R.toneMapping = hq ? THREE.NeutralToneMapping : THREE.NoToneMapping; R.shadowMap.type = hq ? THREE.VSMShadowMap : THREE.PCFSoftShadowMap; scene.environment = hq ? scene.userData.env || null : null; if (rim) rim.visible = hq;
  // всё построенное — заново, с другими материалами
  for (const k in rigCache) { scene.remove(rigCache[k].root); delete rigCache[k]; } for (const k in propCache) { scene.remove(propCache[k]); delete propCache[k]; } for (const k in locCache) { scene.remove(locCache[k]); delete locCache[k]; } for (const k in themeCache) { scene.remove(themeCache[k]); delete themeCache[k]; }
  for (const k in matCache) delete matCache[k]; curLoc = null; curTheme = null; R.shadowMap.needsUpdate = true; };
function soft(c, map) { // бархатная шерсть-«игрушка»
  const k = 'hq' + (c || '') + (map ? map.uuid : ''); if (!map && matCache[k]) return matCache[k];
  const base = col(c), sh = base.clone().lerp(new THREE.Color(1, 1, 1), .55);
  const m = new THREE.MeshPhysicalMaterial({ color: map ? 0xffffff : base, map: map || null, roughness: .62, metalness: 0, sheen: .55, sheenRoughness: .35, envMapIntensity: .8, sheenColor: map ? new THREE.Color(1, .95, .9) : sh, clearcoat: 0 });
  if (!map) matCache[k] = m; return m;
}
function matte(c, map) { const k = 'mt' + (c || '') + (map ? map.uuid : ''); if (!map && matCache[k]) return matCache[k]; const m = new THREE.MeshStandardMaterial({ color: map ? 0xffffff : col(c), map: map || null, roughness: .92, metalness: 0, envMapIntensity: .6 }); if (!map) matCache[k] = m; return m; }
function glossy(c, rough) { const k = 'gl' + c + (rough || 0); if (matCache[k]) return matCache[k]; return (matCache[k] = new THREE.MeshPhysicalMaterial({ color: col(c), roughness: rough != null ? rough : .12, clearcoat: 1, clearcoatRoughness: .05 })); }
let blobTex = null;
function contactShadow(parent, r) { if (!blobTex) blobTex = canvasTex(128, 128, (g) => { const gr = g.createRadialGradient(64, 64, 4, 64, 64, 62); gr.addColorStop(0, 'rgba(20,16,12,.55)'); gr.addColorStop(.6, 'rgba(20,16,12,.18)'); gr.addColorStop(1, 'rgba(20,16,12,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(r * 2, r * 2), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.y = .012; m.renderOrder = 1; m.userData.blob = true; parent.add(m); return m;
};

// ---------- материалы и формы ----------
const matCache = {};
let inRig = false;
function toon(c, map) { if (MK3D.hq) return inRig ? soft(c, map) : matte(c, map); const k = (c || '') + (map ? map.uuid : ''); if (!map && matCache[k]) return matCache[k]; const m = new THREE.MeshToonMaterial({ color: map ? 0xffffff : col(c), gradientMap: grad, map: map || null }); if (!map) matCache[k] = m; return m; }
function basic(c) { const k = 'b' + c; if (matCache[k]) return matCache[k]; return (matCache[k] = new THREE.MeshBasicMaterial({ color: col(c) })); }
function mesh(geo, mat, outline, parent) { const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; if (outline) { const o = new THREE.Mesh(geo, OL); o.scale.setScalar(1 + outline); o.castShadow = false; m.add(o); } if (parent) parent.add(m); return m; }
const G = {
  sph: (r, w, h, ...rest) => new THREE.SphereGeometry(r, w || 32, h || 24, ...rest),
  cap: (r, l, cs, rs) => new THREE.CapsuleGeometry(r, l, cs || 8, rs || 16),
  cone: (r, h, s) => new THREE.ConeGeometry(r, h, s || 24),
  cyl: (a, b, h, s, open) => new THREE.CylinderGeometry(a, b, h, s || 24, 1, !!open),
  box: (x, y, z) => new THREE.BoxGeometry(x, y, z),
  tor: (r, t, a, b, c) => b === undefined ? new THREE.TorusGeometry(r, t, 12, 32, a || Math.PI * 2) : new THREE.TorusGeometry(r, t, a, b, c || Math.PI * 2),
};
function canvasTex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function stripeTex(base, stripe, n, y0, y1) { return canvasTex(256, 128, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 128); g.fillStyle = stripe; for (let i = 0; i < n; i++) { const x = i * 256 / n + 10, m = (y0 + y1) / 2; g.beginPath(); g.moveTo(x + 4, y0); g.quadraticCurveTo(x + 12, m, x + 5, y1); g.lineTo(x + 9, y1); g.quadraticCurveTo(x + 20, m, x + 12, y0); g.fill(); } }); }
function spotTex(base, spot, seed) { return canvasTex(256, 128, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 128); g.fillStyle = spot; const r = rng(seed); for (let i = 0; i < 14; i++) { g.beginPath(); g.ellipse(r() * 256, 20 + r() * 88, 8 + r() * 10, 6 + r() * 8, 0, 0, 7); g.fill(); } }); }

// ---------- персонаж ----------
const rigCache = {};
MK3D.rigs = () => rigCache; // для проверок
MK3D.renderer = () => R; // БАРС: запекание света героев на той же видеокарте
// Опорные точки тела: у каждой детали — крайние точки по 98 направлениям. По ним в любой позе (сидит, лежит, упал,
// кувыркается) находим самую нижнюю точку героя и ставим его на землю — сквозь пол и песок больше не проваливается.
const SUP_DIRS = (() => { const a = [], n = 98; for (let i = 0; i < n; i++) { const y = 1 - (i + .5) / n * 2, r = Math.sqrt(1 - y * y), th = i * 2.399963; a.push([Math.cos(th) * r, y, Math.sin(th) * r]); } return a; })();
function groundPts(rig, body) {
  const list = [], skip = new Set(); if (rig.blob) skip.add(rig.blob); if (body) for (const a of rig.arms || []) a.traverse(c => skip.add(c));   // лежит: опора — тело, а не лапы
  rig.root.traverse(o => { if (o.userData.strands || o.userData.groove || o.userData.carve || o.userData.noGround) o.traverse(c => skip.add(c)); });
  if (rig.tail) rig.tail.traverse(c => skip.add(c)); // хвост может лечь на пол — героя из-за него не поднимаем
  if (rig.h6 || rig.bars) for (const e of (rig.ears || []).concat(rig.hats || [])) if (e) e.traverse(c => skip.add(c)); // у героев образца видна своя модель; уши и кепка старой «глины» (Рон: длинные уши-листики) не должны поднимать лежащего героя над полом
  rig.root.traverse(o => {
    if (!o.isMesh || o.isInstancedMesh || skip.has(o) || o.material === OL || !o.geometry || !o.geometry.attributes.position) return;
    for (let v = o; v; v = v.parent) if (!v.visible) return;
    const pa = o.geometry.attributes.position, n = pa.count, st = Math.max(1, Math.floor(n / 6000)), idx = new Set();
    for (const d of SUP_DIRS) { let best = 0, bv = -Infinity; for (let i = 0; i < n; i += st) { const q = pa.getX(i) * d[0] + pa.getY(i) * d[1] + pa.getZ(i) * d[2]; if (q > bv) { bv = q; best = i; } } idx.add(best); }
    const pts = new Float32Array(idx.size * 3); let k = 0; for (const i of idx) { pts[k++] = pa.getX(i); pts[k++] = pa.getY(i); pts[k++] = pa.getZ(i); }
    list.push({ o, pts }); });
  return list;
}
/** Самая нижняя точка героя относительно его «земли» (в размерах героя). */
function lowPoint(rig, body) {
  const gp = body ? rig._gpB || (rig._gpB = groundPts(rig, true)) : rig._gp || (rig._gp = groundPts(rig)); let mn = Infinity;
  rig.root.updateMatrixWorld(true);
  for (const g of gp) { if (!g.o.visible) continue; const e = g.o.matrixWorld.elements, p = g.pts;
    for (let i = 0; i < p.length; i += 3) { const y = e[1] * p[i] + e[5] * p[i + 1] + e[9] * p[i + 2] + e[13]; if (y < mn) mn = y; } }
  return mn === Infinity ? 0 : (mn - rig.root.position.y) / (rig.scale || 1);
}
/** w = 0 — стоит/идёт: только не даём уйти под землю; w = 1 — сидит/лежит: ровно касается земли. */
function groundFix(rig, w, body) {
  rig.yaw.position.y = 0; const rel = lowPoint(rig, body);
  const lift = Math.max(0, -.015 - rel), touch = -.006 - rel;
  rig.yaw.position.y = lerp(lift, touch, clamp(w, 0, 1)); rig._low = rel;
}
/** Половина ширины героя сбоку (голова с ушами и кепкой, тело; без лап, усов и шерсти) — чтобы при объятиях стоять вплотную, но не друг в друге. */
function sideHalfW(rig) {
  rig.root.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(rig.root.matrixWorld).invert(), M = new THREE.Matrix4(), v = new THREE.Vector3(); let w = 0;
  for (const g of [rig.head, rig.body]) if (g) g.traverse(o => { if (!o.isMesh || !o.visible || o.userData.strands || o.userData.whisker || (o.parent && o.parent.userData.whisker) || o.material === OL) return;
    const geo = o.geometry; if (!geo || !geo.attributes.position || !geo.attributes.position.array) return; if (!geo.boundingBox) geo.computeBoundingBox(); const bb = geo.boundingBox; M.multiplyMatrices(inv, o.matrixWorld);
    for (const x of [bb.min.x, bb.max.x]) for (const y of [bb.min.y, bb.max.y]) for (const z of [bb.min.z, bb.max.z]) { v.set(x, y, z).applyMatrix4(M); w = Math.max(w, Math.abs(v.x)); } });
  return w * (rig.scale || 1) + (MK3D.hq ? .025 : .008); // + шерсть
}
function buildRig(spec) { inRig = true; try { const r = buildRig0(spec); try { sculptRig(r); } catch (e) { console.log('скульптор:', e && e.message); } try { r.halfW = sideHalfW(r); } catch (e) { r.halfW = (r.headR || .35) * 1.1; } if (MK3D.hq) { const nb = global.MKBarsik && MKBarsik.ready && MKBarsik.isBarsik(spec) && !(global.BARSHeroes && BARSHeroes.useBarsik && BARSHeroes.ready.barsik); const nh = !nb && global.BARSHeroes && BARSHeroes.isHero(spec) && BARSHeroes.attach(THREE, r); /* БАРС: Пик и Рон образца 6.2 */ if (!nh && (!nb || !MKBarsik.attach(THREE, r))) addFur(r); r.root.traverse(o => { if (o.isMesh) o.receiveShadow = false; }); /* Барсик «неоновая основа» — свой мех со своим светом */ /* «как в кино»: тени от листвы и от самого себя на героя не ложатся — шерсть их тоже не видит, иначе голая кожа на мордочке темнеет пятнами */ } return r; } finally { inRig = false; } }
// ---------- «Скульптор»: голова, тело, лапы и хвост — одна плавная поверхность вместо набора шаров ----------
// Берём те же формы, из которых собран герой (поэтому он остаётся узнаваемым), и сливаем их в «глину»:
// щёки перетекают в мордочку, пузико в тело, лапка в ладошку; цвет на стыках мягкий; полоски — по форме;
// мягкие тени в складках считаются один раз и запекаются в цвет. Всё — один раз на героя, потом из кэша.
let sculptM = null; const SKIN_AMB = { value: null }; // «пол» рассеянного света для кожи — не темнее шерсти рядом (иначе в лесу и ночью мордочки становились тёмными масками)
// рисунок (полоски, пятна) — прямо в шейдере по форме: чёткий край при любом приближении
const PAT_GLSL = `uniform float uMode; uniform float uN; uniform vec3 uRatio; varying vec4 vPat; varying vec3 vColB; varying float vMix;
float patW(vec4 P){
  if (P.w < .5 || uMode < .5) return 0.;
  if (uMode > 2.5 && uMode < 3.5) { float t = P.x * uN + .15, f = fract(t), aa = min(fwidth(t) * .8, .05); return smoothstep(.05 - aa, .1 + aa, f) * (1. - smoothstep(.36 - aa, .42 + aa, f)); }
  vec3 q = P.xyz; float lon = atan(q.x, q.z), lat = q.y, wob = sin(lat * 5.3 + uN) * .045 + sin(lat * 11.7) * .015;
  if (uMode < 1.5) { float t = lon / 6.28318 * uN + wob * 1.6, f = fract(t), aa = min(fwidth(t) * .7, .05); return (1. - smoothstep(.6, .85, abs(lat))) * smoothstep(0., .04 + aa, f) * (1. - smoothstep(.28 - aa, .35 + aa, f)); }
  if (uMode < 2.5) { float t = lon / 6.28318 * uN + .5 + wob, f = fract(t), aa = min(fwidth(t) * .7, .05); return smoothstep(.12, .34, lat) * smoothstep(0., .04 + aa, f) * (1. - smoothstep(.26 - aa, .33 + aa, f)); }
  float h = sin(q.x * 9.1 + q.y * 3.7) * sin(q.y * 8.3 - q.z * 5.1) * sin(q.z * 7.7 + q.x * 2.9); return smoothstep(.18, .3, h); }
`;
const SSS_FRAG = `#include <lights_fragment_end>
  reflectedLight.indirectDiffuse = max(reflectedLight.indirectDiffuse, diffuseColor.rgb * uAmbF);
  #if NUM_DIR_LIGHTS > 0
  { vec3 nS = normal; float thk = exp(-clamp(vThick, 0.0, 1.0) * 26.0);
    for (int i = 0; i < NUM_DIR_LIGHTS; i++) { vec3 Ld = directionalLights[i].direction, Lc = directionalLights[i].color; float nl = dot(nS, Ld);
      float wrap = max(0., (nl + .45) / 1.45) - max(0., nl); // свет «затекает» за границу тени — мягкая тёплая кромка
      float tr = pow(max(0., dot(geometryViewDir, -normalize(Ld + nS * .3))), 3.0) * thk; // свет насквозь (уши на просвет)
      reflectedLight.directDiffuse += Lc * diffuseColor.rgb * uSss * (wrap * .32 + tr * 1.6); } }
  #endif`;
const SCULPT_FRAG = `#include <color_fragment>
  { float aw = max(fwidth(vMix) * .75, 1e-6), tm = smoothstep(-aw, aw, vMix); // граница цвета — на каждом пикселе
    diffuseColor.rgb = mix(diffuseColor.rgb, vColB, tm);
    float pw = vPat.w > 1.5 ? 1. - tm : 1.; diffuseColor.rgb *= mix(vec3(1.0), uRatio, patW(vPat) * pw); }`;
function sculptMat(pat, cloth, cool) { if (!SKIN_AMB.value) SKIN_AMB.value = new THREE.Color(0, 0, 0); const k = (MK3D.hq ? 'hq' : 'std') + (pat ? ':' + pat.mode + ':' + pat.n + ':' + pat.ratio.join(',') : '') + (cloth ? ':cloth' : '') + (cool ? ':cool' : ''); sculptM = sculptM || {}; if (sculptM[k]) return sculptM[k]; // cloth: ткань (кепка) — без тёплого «просвета кожи»
  const m = MK3D.hq ? new THREE.MeshPhysicalMaterial({ color: 0xffffff, vertexColors: true, roughness: .62, metalness: 0, sheen: .55, sheenRoughness: .35, sheenColor: new THREE.Color(1, .95, .9), envMapIntensity: .8 })
    : new THREE.MeshToonMaterial({ color: 0xffffff, vertexColors: true, gradientMap: grad });
  const u = { uSss: { value: cloth ? new THREE.Vector3(.22, .22, .24) : cool ? new THREE.Vector3(.5, .34, .3) : new THREE.Vector3(1, .42, .3) }, uAmbF: SKIN_AMB, uMode: { value: pat ? pat.mode : 0 }, uN: { value: pat ? pat.n : 0 }, uRatio: { value: new THREE.Vector3(...(pat ? pat.ratio : [1, 1, 1])) } }; m.userData.pat = pat || null;
  m.onBeforeCompile = (sh) => { Object.assign(sh.uniforms, u);
    sh.vertexShader = 'attribute vec4 aPat; attribute vec3 aColB; attribute float aMix; attribute float aThick; varying vec4 vPat; varying vec3 vColB; varying float vMix; varying float vThick;\n' + sh.vertexShader.replace('#include <color_vertex>', '#include <color_vertex>\n  vPat = aPat; vColB = aColB; vMix = aMix; vThick = aThick;');
    sh.fragmentShader = 'varying float vThick; uniform vec3 uSss; uniform vec3 uAmbF;\n' + PAT_GLSL + sh.fragmentShader.replace('#include <color_fragment>', SCULPT_FRAG).replace('#include <lights_fragment_end>', MK3D.hq ? SSS_FRAG : '#include <lights_fragment_end>'); };
  m.customProgramCacheKey = () => 'sculpt' + (MK3D.hq ? 'hq' : '');
  return (sculptM[k] = m); }
// ---------- мебель из «глины»: мягкие скруглённые формы, складки между подушками, тени в стыках ----------
const I3 = [1, 0, 0, 0, 1, 0, 0, 0, 1];
function rotY3(a) { const c = Math.cos(a), s = Math.sin(a); return [c, 0, -s, 0, 1, 0, s, 0, c]; }
function rotX3(a) { const c = Math.cos(a), s = Math.sin(a); return [1, 0, 0, 0, c, s, 0, -s, c]; }
const lin3 = c => { const q = new THREE.Color(c); return [q.r, q.g, q.b]; };
function rb(x, y, z, bx, by, bz, rr, col, k, inv) { return { type: 'rbox', t: [x, y, z], inv: inv || I3, b: [bx, by, bz], rr, col: lin3(col), op: 'add', k: k || 0, bc: [x, y, z], br: Math.hypot(bx, by, bz), minR: Math.min(bx, by, bz) }; }
function cy(x, y, z, r1, r2, h, rr, col, k) { return { type: 'cyl', t: [x, y, z], inv: I3, s: [1, 1, 1], r1, r2, h, rr, col: lin3(col), op: 'add', k: k || 0, bc: [x, y, z], br: Math.max(r1, r2, h / 2) + rr, minR: Math.min(r1, r2, h / 2) }; }
const DOG_NOSE = new Set(['dog', 'bear', 'wolf', 'fox']);
function noseMesh(kind, color, r) { const SC = global.MKSculpt; if (!SC) return null; const dog = DOG_NOSE.has(kind), mouse = kind === 'mouse';
  const k = r / (dog ? .13 : mouse ? .075 : .085), rz = a => { const c = Math.cos(a), s = Math.sin(a); return [c, s, 0, -s, c, 0, 0, 0, 1]; };
  const E = (x, y, z, rx, ry, rzz, op, kk, rot) => ({ type: 'ell', t: [x * k, y * k, z * k], inv: rot ? rz(rot) : I3, r: [rx * k, ry * k, rzz * k], col: [1, 1, 1], op: op || 'add', k: (kk || 0) * k, bc: [x * k, y * k, z * k], br: Math.max(rx, ry, rzz) * k, minR: Math.min(rx, ry, rzz) * k });
  const pr = dog ? [E(0, 0, 0, .16, .1, .11), E(0, -.04, .015, .1, .07, .09, 'add', .05), E(0, .05, -.02, .13, .05, .1, 'add', .04),
      E(-.07, -.022, .085, .04, .022, .06, 'sub', .015, .45), E(.07, -.022, .085, .04, .022, .06, 'sub', .015, -.45), E(0, -.085, .09, .011, .05, .05, 'sub', .01)]
    : mouse ? [E(0, 0, 0, .075, .058, .065), E(-.03, -.012, .05, .014, .01, .025, 'sub', .008, .4), E(.03, -.012, .05, .014, .01, .025, 'sub', .008, -.4)]
    : [E(0, .018, 0, .1, .052, .068), E(0, -.026, .012, .045, .05, .055, 'add', .035), E(-.042, -.006, .055, .02, .012, .03, 'sub', .012, .4), E(.042, -.006, .055, .02, .012, .03, 'sub', .012, -.4)];
  const m = SC.mesh(pr, { res: 40 }); if (!m.idx.length) return null;
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(m.pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(m.nor, 3)); geo.setIndex(new THREE.BufferAttribute(m.idx, 1));
  let mat; if (!MK3D.hq) mat = toon(color); else { mat = new THREE.MeshPhysicalMaterial({ color: col(color), roughness: dog ? .36 : .5, clearcoat: dog ? .9 : .45, clearcoatRoughness: dog ? .2 : .35, sheen: .25, sheenColor: new THREE.Color(1, 1, 1) });
    if (dog) { const U = { uNS: { value: 1 / (r * .055) } }; mat.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = 'varying vec3 vNP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vNP = position;');
      sh.fragmentShader = 'varying vec3 vNP; uniform float uNS;\n' + sh.fragmentShader.replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n { vec3 q = vNP * uNS; vec3 b = vec3(sin(q.x * 1.3 + sin(q.y * 2.1)) * sin(q.z * 1.7 + q.y), sin(q.y * 1.5 + sin(q.z * 1.9)) * sin(q.x * 1.1 - q.z), 0.); normal = normalize(normal + b * .2); }'); };
      mat.customProgramCacheKey = () => 'nose-dog'; } }
  const ms = new THREE.Mesh(geo, mat); ms.castShadow = true; ms.userData.noPush = true; ms.userData.nose = { r, depth: (dog ? .11 : mouse ? .065 : .068) * k }; return ms; }
// усы: тонкие, сужаются к кончику, чуть провисают — растут из точек на подушечках
function whiskerGeo(L, r0, droop) { const N = 12, M = 5, pos = [], idx = [];
  for (let i = 0; i <= N; i++) { const t = i / N, cx = L * t, cy = -droop * L * t * t, rr = r0 * (1 - .9 * t); for (let j = 0; j < M; j++) { const a = j / M * Math.PI * 2; pos.push(cx, cy + Math.cos(a) * rr, Math.sin(a) * rr); } }
  for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) { const a = i * M + j, b = i * M + (j + 1) % M; idx.push(a, a + M, b, b, a + M, b + M); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; }
function whiskerMat(c) { const k = 'wh' + c + (MK3D.hq ? 'h' : ''); if (matCache[k]) return matCache[k]; return (matCache[k] = MK3D.hq ? new THREE.MeshStandardMaterial({ color: col(c), roughness: .35 }) : new THREE.MeshToonMaterial({ color: col(c), gradientMap: grad })); }
// кепка по форме головы: оболочка вокруг «глины» головы + козырёк + пуговка; при смехе подпрыгивает
function sculptCap(rig, part, SC, poseInv) { const hat = rig.hats && rig.hats[0]; if (!hat) return; const hr = rig.P.head, hp = part.prims;
  const CM = new THREE.Matrix4().multiplyMatrices(poseInv, hat.matrixWorld), a = new THREE.Vector3(0, 1, 0).transformDirection(CM), P0 = new THREE.Vector3(0, hat.userData.hatCut + hr * .015, 0).applyMatrix4(CM);
  const g = hr * (MK3D.hq ? .025 : .008), t = hr * .075, H = (x, y, z) => SC.field(hp, x, y, z), V = new THREE.Vector3(), D = new THREE.Vector3();
  const fwd = new THREE.Vector3(0, 0, 1).transformDirection(new THREE.Matrix4().multiplyMatrices(poseInv, rig.head.matrixWorld)); const f = fwd.clone().addScaledVector(a, -fwd.dot(a)).normalize();
  const side = new THREE.Vector3().crossVectors(a, f).normalize();
  const smax = (x, y, k) => { const h = Math.max(0, Math.min(1, .5 - .5 * (y - x) / k)); return x * h + y * (1 - h) + k * h * (1 - h); }, smin = (x, y, k) => { const h = Math.max(0, Math.min(1, .5 + .5 * (y - x) / k)); return x * h + y * (1 - h) - k * h * (1 - h); };
  const sdEl = (p, c, r, X, Y, Z) => { D.copy(p).sub(c); const lx = D.dot(X) / r[0], ly = D.dot(Y) / r[1], lz = D.dot(Z) / r[2]; const k0 = Math.hypot(lx, ly, lz), k1 = Math.hypot(lx / r[0], ly / r[1], lz / r[2]); return k0 * (k0 - 1) / Math.max(k1, 1e-6); };
  // тулья — купол над головой (каркасная бейсболка с высоким передом), а не шапочка по голове; голова, раздутая на толщину ткани, — чтобы нигде не проткнулась
  const DC = P0.clone().addScaledVector(a, -hr * .06).addScaledVector(f, hr * .04), dr = [hr * 1.03, hr * .86, hr * 1.0];
  const solid = (q) => smin(H(q.x, q.y, q.z) - g - t, sdEl(q, DC, dr, side, a, f), hr * .12);
  // передний край кепки: от оси вперёд до поверхности купола
  const E = P0.clone().addScaledVector(a, hr * .02); for (let i = 0; i < 90; i++) { if (solid(E) > 0) break; E.addScaledVector(f, hr * .02); }
  const vf = f.clone().applyAxisAngle(side, .38).normalize(), vu = new THREE.Vector3().crossVectors(vf, side).normalize(); // козырёк чуть вниз
  const VC = E.clone().addScaledVector(vf, hr * .3).addScaledVector(vu, hr * .015 - t * .25), vr = [hr * .72, hr * .07, hr * .52]; // большой козырёк — кепку видно и спереди
  const top = P0.clone(); for (let i = 0; i < 90; i++) { if (solid(top) > 0) break; top.addScaledVector(a, hr * .02); }
  const sdE = (p) => { V.copy(p).sub(VC); const lx = V.dot(side) / vr[0], lz = V.dot(vf) / vr[2], ly = (V.dot(vu) + hr * .13 * lx * lx + hr * .04 * Math.max(0, lz) ** 2) / vr[1]; const k0 = Math.hypot(lx, ly, lz), k1 = Math.hypot(lx / vr[0], ly / vr[1], lz / vr[2]); return k0 * (k0 - 1) / Math.max(k1, 1e-6); };
  const Q = new THREE.Vector3(), fn = (x, y, z) => { Q.set(x, y, z); const plane = -Q.clone().sub(P0).dot(a);
    const crown = smax(solid(Q), plane, hr * .025), vis = Math.max(sdE(Q), -Q.clone().sub(E).dot(vf) - hr * .05), btn = Q.distanceTo(top) - hr * .06; return smin(smin(crown, vis, hr * .03), btn, hr * .02); };
  const cl = new THREE.Color(hat.material.color || '#ffffff'), c3 = [cl.r, cl.g, cl.b], cen = P0.clone().addScaledVector(a, hr * .45);
  const pr = [{ type: 'fn', f: fn, col: c3, op: 'add', k: 0, bc: [cen.x, cen.y, cen.z], br: hr * 1.6, minR: t }];
  const m = SC.mesh(pr, { cell: hr * .018 }); if (MK3D.debug) console.log('кепка: вершин ' + m.pos.length / 3 + ', край ' + E.toArray().map(v => (v / hr).toFixed(2)) + ', верх ' + top.toArray().map(v => (v / hr).toFixed(2)) + ', ось ' + a.toArray().map(v => v.toFixed(2))); if (!m.idx.length) return;
  const ao = SC.occlusion([pr, hp], m.pos, m.nor, hr * .6, 2); SC.bake(m.col, ao, .5); SC.bake(m.colB, ao, .5);
  { const W = new THREE.Vector3(), Nn = new THREE.Vector3(); // швы шести клиньев от пуговки и тень под козырьком — по цветам вершин
    for (let i = 0; i < m.pos.length / 3; i++) { W.set(m.pos[i * 3], m.pos[i * 3 + 1], m.pos[i * 3 + 2]); Nn.set(m.nor[i * 3], m.nor[i * 3 + 1], m.nor[i * 3 + 2]); let k = 1;
      if (sdE(W) < hr * .012) { if (Nn.dot(vu) < -.25) k = .8; } // низ козырька — в тени
      else { const v = W.clone().sub(top), ht = W.clone().sub(P0).dot(a) / hr; v.addScaledVector(a, -v.dot(a)); const rr = v.length();
        if (ht > .1 && rr > hr * .07) { const ph = Math.atan2(v.dot(side), v.dot(f)), seg = Math.PI / 3, d = Math.abs(((ph + seg / 2) % seg + seg) % seg - seg / 2) * rr; if (d < hr * .022) k = .8 + .2 * d / (hr * .022); } }
      if (k < 1) for (const A of [m.col, m.colB]) { A[i * 3] *= k; A[i * 3 + 1] *= k; A[i * 3 + 2] *= k; } } }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(m.pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(m.nor, 3)); geo.setAttribute('color', new THREE.BufferAttribute(m.col, 3));
  geo.setAttribute('aColB', new THREE.BufferAttribute(m.colB, 3)); geo.setAttribute('aMix', new THREE.BufferAttribute(m.mixS, 1)); geo.setAttribute('aPat', new THREE.BufferAttribute(m.pat, 4)); geo.setAttribute('aThick', new THREE.BufferAttribute(new Float32Array(m.mixS.length).fill(1), 1)); geo.setIndex(new THREE.BufferAttribute(m.idx, 1)); geo.applyMatrix4(part.toPart);
  const cm = new THREE.Mesh(geo, sculptMat(null, true)); cm.castShadow = true; cm.receiveShadow = true; cm.userData.shell = true; part.grp.add(cm); rig.capM = cm; rig.capAxis = a.clone().transformDirection(part.toPart);
  if (!MK3D.hq) { const og = geo.clone(), pa = og.attributes.position, na = og.attributes.normal; for (let i = 0; i < pa.count; i++) pa.setXYZ(i, pa.getX(i) + na.getX(i) * .0045, pa.getY(i) + na.getY(i) * .0045, pa.getZ(i) + na.getZ(i) * .0045); for (const q of ['color', 'aPat', 'aColB', 'aMix', 'aThick']) og.deleteAttribute(q); const ol = new THREE.Mesh(og, OL); ol.castShadow = false; cm.add(ol); }
  try { // нашивка-лапка спереди на кепке
    const cf = (x, y, z) => solid(new THREE.Vector3(x, y, z)); /* только тулья: нашивка лежит по куполу, а не по козырьку */ const S = P0.clone().addScaledVector(a, hr * .19); for (let i = 0; i < 600 && cf(S.x, S.y, S.z) < 0; i++) S.addScaledVector(f, hr * .003);
    const e = hr * .01, N = new THREE.Vector3(cf(S.x + e, S.y, S.z) - cf(S.x - e, S.y, S.z), cf(S.x, S.y + e, S.z) - cf(S.x, S.y - e, S.z), cf(S.x, S.y, S.z + e) - cf(S.x, S.y, S.z - e)).normalize();
    if (N.dot(f) > .2) { const Y = a.clone().addScaledVector(N, -a.dot(N)).normalize(), X = new THREE.Vector3().crossVectors(Y, N).normalize();
      const pc = cl.getHSL({}).l > .6 ? '#2f6fdc' : '#ffffff', tx = pawTex(pc), sz = hr * .38;
      const mt = MK3D.hq ? new THREE.MeshStandardMaterial({ map: tx, transparent: true, alphaTest: .35, roughness: .75, polygonOffset: true, polygonOffsetFactor: -2 }) : new THREE.MeshToonMaterial({ map: tx, transparent: true, alphaTest: .35, gradientMap: grad, polygonOffset: true, polygonOffsetFactor: -2 });
      const pm = new THREE.Mesh(new THREE.PlaneGeometry(sz, sz), mt); pm.userData.shell = true; pm.userData.noFur = true; pm.castShadow = false;
      pm.applyMatrix4(new THREE.Matrix4().makeBasis(X, Y, N).setPosition(S.clone().addScaledVector(N, hr * .012))); pm.applyMatrix4(part.toPart); part.grp.add(pm); rig.capBadge = pm; } } catch (er) { console.log('нашивка', er.message); }
  rig.head.traverse(o => { if (o.userData.capOld) o.visible = false; }); }
function pawTex(c) { return ctex('paw' + c, 128, 128, (g2) => { g2.clearRect(0, 0, 128, 128); g2.fillStyle = c; g2.strokeStyle = 'rgba(0,0,0,.25)'; g2.lineWidth = 3;
  const el = (x, y, rx, ry, r) => { g2.beginPath(); g2.ellipse(x, y, rx, ry, r || 0, 0, 7); g2.fill(); g2.stroke(); };
  el(64, 82, 27, 22); el(34, 50, 11, 14, -.35); el(53, 34, 11, 14, -.1); el(75, 34, 11, 14, .1); el(94, 50, 11, 14, .35); }); }
function sculptStatic(prims, res, aoS) { const SC = global.MKSculpt; prims.forEach((p, i) => { if (i === 0) p.k = 0; }); const m = SC.mesh(prims, { res }); if (!m.idx.length) return null;
  const ao = SC.occlusion([prims], m.pos, m.nor, aoS, 2.2); SC.bake(m.col, ao, .45); SC.bake(m.colB, ao, .45);
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(m.pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(m.nor, 3)); geo.setAttribute('color', new THREE.BufferAttribute(m.col, 3));
  geo.setAttribute('aColB', new THREE.BufferAttribute(m.colB, 3)); geo.setAttribute('aMix', new THREE.BufferAttribute(m.mixS, 1)); geo.setAttribute('aPat', new THREE.BufferAttribute(m.pat, 4)); geo.setAttribute('aThick', new THREE.BufferAttribute(new Float32Array(m.mixS.length).fill(1), 1)); geo.setIndex(new THREE.BufferAttribute(m.idx, 1));
  const ms = new THREE.Mesh(geo, sculptMat(null)); ms.castShadow = true; ms.receiveShadow = true; ms.userData.keep = true; return ms; }
function furnitureHQ(g, kit) {
  if (!global.MKSculpt) return; const tagged = {}; g.traverse(o => { if (o.userData.tag) tagged[o.userData.tag] = o; });
  const hide = o => o && o.traverse(q => { if (q.isMesh) q.visible = false; });
  if (tagged.sofa) { const S = tagged.sofa, f = '#5f9e8f', cu = '#6fae9f'; hide(S);
    const pr = [rb(0, .26, 0, 1.5, .2, .5, .09, f), rb(-1.36, .47, 0, .16, .33, .52, .13, f, .05), rb(1.36, .47, 0, .16, .33, .52, .13, f, .05), rb(0, .76, -.38, 1.24, .34, .13, .12, f, .05),
      rb(-.6, .52, .07, .6, .11, .42, .1, cu, .012), rb(.6, .52, .07, .6, .11, .42, .1, cu, .012), rb(-.6, .82, -.2, .57, .25, .11, .13, cu, .012, rotX3(-.15)), rb(.6, .82, -.2, .57, .25, .11, .13, cu, .012, rotX3(-.15))];
    const m = sculptStatic(pr, 72, .5); if (m) { m.position.copy(S.position); g.add(m); }
    for (const [x, z] of [[-1.35, .4], [1.35, .4], [-1.35, -.42], [1.35, -.42]]) { const l = new THREE.Mesh(G.cyl(.04, .03, .1, 12), stdM('#4a3020', null, .5)); l.position.set(S.position.x + x, .05, S.position.z + z); g.add(l); } }
  if (tagged.table) { const T = tagged.table, w = '#a8703f'; hide(T);
    const m = sculptStatic([cy(0, .785 * KT_K, 0, .9, .9, .07, .028, w), cy(0, .42 * KT_K, 0, .075, .055, .7 * KT_K, .02, w, .05), cy(0, .03, 0, .34, .3, .06, .025, w, .06)], 64, .5); if (m) { m.position.copy(T.position); g.add(m); } }
  if (tagged.counter) { const C = tagged.counter, f = '#7fc4a4', top = '#e6d8bd'; hide(C);
    const pr = [rb(0, .47, 0, 2.5, .47, .45, .03, f)]; for (let i = 0; i < 5; i++) pr.push(Object.assign(rb(-2 + i, .5, .45, .44, .4, .025, .02, f), { op: 'sub', k: .012 })); // дверцы — канавки между ними
    pr.push(rb(0, .99, .02, 2.56, .04, .5, .03, top, .01)); pr.push(rb(0, 2.6, -.2, 2.5, .4, .25, .03, f, 0)); for (let i = 0; i < 5; i++) pr.push(Object.assign(rb(-2 + i, 2.6, .05, .44, .34, .02, .02, f), { op: 'sub', k: .01 }));
    const m = sculptStatic(pr, 110, .6); if (m) { m.position.copy(C.position); g.add(m); } }
}
// ---------- рот: живой рисунок прямо на коже мордочки (повторяет её изгибы). Форма — от звуков речи и настроения ----------
const MOUTH_GLSL = `uniform float uOpen, uWide, uSmile, uRound, uKind, uClose, uDots; uniform vec2 uPad; varying vec2 vM;
float mSeg(vec2 p, vec2 a, vec2 b) { vec2 pa = p - a, ba = b - a; float h = clamp(dot(pa, ba) / dot(ba, ba), 0., 1.); return length(pa - ba * h); }
vec4 mouthCol(vec2 p) {
  float aa = max(fwidth(p.x), fwidth(p.y)) * 1.1 + 1e-4, lw = max(.085, aa * 1.6);
  float o = clamp(uOpen, 0., 1.) * (1. - .9 * uClose), s = uSmile, rn = uRound, w = uWide, dog = step(.5, uKind), ok = smoothstep(.03, .14, o);
  // закрытый: «:3» у котика и мышки, мягкая «улыбка-якорь» у пса
  float Lc = mix(.95, 1.25, dog) * (1. + .25 * w - .3 * rn), tx = clamp(abs(p.x) / Lc, 0., 1.), lift = s * mix(.4, .55, dog);
  float droop = mix(.34, .26, dog) * (1. - .5 * max(s, 0.)), yl = -droop * sin(3.14159 * tx) + lift * tx * tx;
  float sl = droop * 3.14159 / Lc * cos(3.14159 * tx) - 2. * lift * tx / Lc, dC = abs(p.y - yl) / sqrt(1. + sl * sl);
  if (abs(p.x) > Lc) dC = length(vec2(abs(p.x) - Lc, p.y - lift));
  // открытый: «D» в улыбке, кружок на «о/у», щель на «и»
  float Lo = mix(.95, 1.25, dog) * (.72 + .55 * w) * (1. - .42 * rn) + .25 * o, xo = p.x / Lo, q = clamp(1. - xo * xo, 0., 1.), yc = s * .42 * xo * xo;
  float top = yc + o * (.22 + .25 * rn) * pow(q, .5), bot = yc - o * (1.75 + .5 * rn) * pow(q, .55 + .35 * rn);
  float dO = max((abs(xo) - 1.) * Lo, max(p.y - top, bot - p.y)), inside = (1. - smoothstep(-aa, aa, dO)) * ok;
  float yb0 = -o * (1.75 + .5 * rn); vec2 tq = (p - vec2(0., yb0 + o * .55)) / vec2(Lo * .62, max(.05, o * .7));
  float tongue = 1. - smoothstep(.92, 1.08, length(tq)), teeth = step(.3, o) * (1. - smoothstep(.48, .58, abs(xo))) * smoothstep(top - .2 * o - aa, top - .2 * o + aa, p.y);
  float depth = clamp((p.y - bot) / max(.05, top - bot), 0., 1.);
  vec3 inC = mix(vec3(.32, .05, .07), vec3(.09, .012, .025), depth); inC = mix(inC, vec3(.86, .36, .43), tongue * .95); inC = mix(inC, vec3(1., .97, .92), teeth);
  float lineA = max((1. - smoothstep(lw * .55 - aa, lw * .55 + aa, abs(dO))) * ok, (1. - smoothstep(lw * .5 - aa, lw * .5 + aa, dC)) * (1. - ok));
  lineA = max(lineA, 1. - smoothstep(lw * .45 - aa, lw * .45 + aa, mSeg(p, vec2(0., 1.02), vec2(0., mix(0., top, ok))))); // желобок от носика
  float dots = 0.; if (uDots > .5) { vec2 q = vec2(abs(p.x), p.y) - uPad; for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) { vec2 c = vec2(float(i) - 1., float(j) - 1.) * vec2(.27, .24) + vec2(float(j) * .06, 0.); dots = max(dots, 1. - smoothstep(max(.045, aa) - aa, max(.045, aa) + aa, length(q - c))); } }
  vec3 lc = vec3(.2, .09, .06); return vec4(mix(mix(inC, lc, lineA), lc * 1.3, dots * (1. - inside) * .75), max(max(inside, lineA), dots * .75)); }`;
function mouthMat(kind, pad) { const U = { uOpen: { value: 0 }, uWide: { value: .5 }, uSmile: { value: .3 }, uRound: { value: 0 }, uKind: { value: kind || 0 }, uClose: { value: 0 }, uDots: { value: pad ? 1 : 0 }, uPad: { value: new THREE.Vector2(...(pad || [0, 0])) } };
  const o = { color: 0xffffff, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 };
  const m = MK3D.hq ? new THREE.MeshStandardMaterial(Object.assign(o, { roughness: .45 })) : new THREE.MeshToonMaterial(Object.assign(o, { gradientMap: grad }));
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = 'attribute vec2 aM; varying vec2 vM;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vM = aM;');
    sh.fragmentShader = MOUTH_GLSL + '\n' + sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n { vec4 mc = mouthCol(vM); diffuseColor = vec4(mc.rgb, mc.a * opacity); if (diffuseColor.a < .004) discard; }'); };
  m.customProgramCacheKey = () => 'mouth' + (MK3D.hq ? 'hq' : ''); m.userData.U = U; return m; }
function skinPatch(rig, part, SC, poseInv, at, HH, ext, mat, NU, NV) { // сетка, лежащая точно на коже (проекция на поле расстояний головы)
  const hr = rig.P.head, pr = part.prims, f = (x, y, z) => SC.field(pr, x, y, z), e = hr * .004, [X0, X1, Y0, Y1] = ext;
  const grd = p => new THREE.Vector3(f(p.x + e, p.y, p.z) - f(p.x - e, p.y, p.z), f(p.x, p.y + e, p.z) - f(p.x, p.y - e, p.z), f(p.x, p.y, p.z + e) - f(p.x, p.y, p.z - e)).normalize();
  const proj = p => { for (let i = 0; i < 8; i++) { const d = f(p.x, p.y, p.z); if (Math.abs(d) < hr * 2e-4) break; p.addScaledVector(grd(p), -d); } return p; };
  const HM = new THREE.Matrix4().multiplyMatrices(poseInv, rig.head.matrixWorld), c = new THREE.Vector3(at[0] * hr, at[1] * hr, at[2] * hr).applyMatrix4(HM); proj(c);
  const n = grd(c), up0 = new THREE.Vector3(0, 1, 0).transformDirection(HM), rt = new THREE.Vector3().crossVectors(up0, n).normalize(), up = new THREE.Vector3().crossVectors(n, rt).normalize();
  const pos = new Float32Array(NU * NV * 3), nor = new Float32Array(NU * NV * 3), am = new Float32Array(NU * NV * 2), idx = [];
  for (let j = 0; j < NV; j++) for (let i = 0; i < NU; i++) { const x = X0 + (X1 - X0) * i / (NU - 1), y = Y0 + (Y1 - Y0) * j / (NV - 1), k = j * NU + i;
    const p = c.clone().addScaledVector(rt, x * HH).addScaledVector(up, y * HH); proj(p); const nn = grd(p); p.addScaledVector(nn, hr * .006);
    pos.set([p.x, p.y, p.z], k * 3); nor.set([nn.x, nn.y, nn.z], k * 3); am.set([x, y], k * 2); if (i < NU - 1 && j < NV - 1) idx.push(k, k + 1, k + NU, k + 1, k + NU + 1, k + NU); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); geo.setAttribute('aM', new THREE.BufferAttribute(am, 2)); geo.setIndex(idx); geo.applyMatrix4(part.toPart);
  const m = new THREE.Mesh(geo, mat); m.renderOrder = 2; m.userData.shell = true; m.userData.patchC = c.clone().applyMatrix4(part.toPart); part.grp.add(m); return m; }
function mouthPatch(rig, part, SC, poseInv) { const HN = Math.max(.09, rig.noseY - rig.mouthAt[0]), HH = HN * rig.P.head, pd = rig.padAt;
  rig.mouthPatch = skinPatch(rig, part, SC, poseInv, [0, rig.mouthAt[0], rig.mouthAt[1]], HH, [-2.1, 2.1, -2.8, 1.18], mouthMat(rig.mouthKind, pd ? [Math.min(1.75, pd[0] / HN), (pd[1] - rig.mouthAt[0]) / HN] : null), 26, 24);
  rig.mouthPatch.userData.keep = [new THREE.Vector3(0, -.7 * HH, 0), HH * 1.9];
  for (const q of [rig.smile, rig.frown, rig.open]) if (q) q.visible = false; }
// брови — мазок шерсти на коже над глазом: поднимаются (удивление), сводятся к носу (сердится), домиком (грусть)
const BROW_GLSL = `uniform float uLift, uTilt, uSide; uniform vec3 uBrowC; varying vec2 vM;
vec4 browCol(vec2 p) { float aa = max(fwidth(p.x), fwidth(p.y)) + 1e-4, x = p.x * uSide, y = p.y - uLift;
  float yc = .26 * (1. - x * x) + uTilt * x, t = clamp((x + 1.) * .5, 0., 1.), th = max(mix(.2, .075, t), aa * .8);
  float a = (1. - smoothstep(-aa, aa, abs(y - yc) - th)) * (1. - smoothstep(1. - aa * 2., 1. + aa, abs(x))); return vec4(uBrowC, a * .95); }`;
function browMat(col, side) { const U = { uLift: { value: 0 }, uTilt: { value: 0 }, uSide: { value: side }, uBrowC: { value: new THREE.Color(col) } };
  const o = { color: 0xffffff, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 };
  const m = MK3D.hq ? new THREE.MeshStandardMaterial(Object.assign(o, { roughness: .9 })) : new THREE.MeshToonMaterial(Object.assign(o, { gradientMap: grad }));
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = 'attribute vec2 aM; varying vec2 vM;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vM = aM;');
    sh.fragmentShader = BROW_GLSL + '\n' + sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n { vec4 bc = browCol(vM); diffuseColor = vec4(bc.rgb, bc.a * opacity); if (diffuseColor.a < .004) discard; }'); };
  m.customProgramCacheKey = () => 'brow' + (MK3D.hq ? 'hq' : ''); m.userData.U = U; return m; }
// румянец — мягкое пятно прямо на щеке (не торчит из-за мордочки сбоку)
function blushMat() { const U = { uAmt: { value: .4 } }; const m = new THREE.MeshBasicMaterial({ color: 0xff8fa0, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 });
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = 'attribute vec2 aM; varying vec2 vM;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vM = aM;');
    sh.fragmentShader = 'uniform float uAmt; varying vec2 vM;\n' + sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n diffuseColor.a *= (1. - smoothstep(.15, 1., length(vM * vec2(1., 1.5)))) * uAmt; if (diffuseColor.a < .004) discard;'); };
  m.customProgramCacheKey = () => 'blush'; m.userData.U = U; return m; }
function browPatches(rig, part, SC, poseInv) {
  const hr0 = rig.P.head; rig.blushP = []; for (const ch of rig.cheeks || []) { const p = ch.position; const m = skinPatch(rig, part, SC, poseInv, [p.x / hr0, p.y / hr0, p.z / hr0 + .25], hr0 * .15, [-1.2, 1.2, -.9, .9], blushMat(), 10, 8); m.renderOrder = 1; rig.blushP.push(m); ch.visible = false; } const hr = rig.P.head, bc = new THREE.Color(rig.n.c.body).multiplyScalar(.48).getStyle();
  for (const e of rig.eyes) { const ex = e.g.position.x / hr, ey = e.g.position.y / hr, er = e.eR / hr, HB = e.eR * .82;
    e.browP = skinPatch(rig, part, SC, poseInv, [ex * .97, ey + er * 1.42, 1.05], HB, [-1.4, 1.4, -.8, 1.5], browMat(bc, e.s > 0 ? 1 : -1), 18, 12); e.brow.visible = false; e.browP.userData.keep = [new THREE.Vector3(0, HB * .2, 0), HB * 1.05]; } }
function sculptRig(rig) {
  const SC = global.MKSculpt; if (!SC || rig.human || rig.kind === 'robot' || (MK3D.hq && FEATHER_KINDS.has(rig.kind))) return;
  const n = rig.n, P = rig.P, hr = P.head, c = n.c, O = rig.spec.outfit || {};
  rig.root.updateMatrixWorld(true);
  const poseInv = new THREE.Matrix4().copy(rig.pose.matrixWorld).invert();
  const M = new THREE.Matrix4(), tp = new THREE.Vector3(), tq = new THREE.Quaternion(), ts = new THREE.Vector3(), RM = new THREE.Matrix4();
  const lin = x => { const q = x && x.isColor ? x : new THREE.Color(x || '#888888'); return [q.r, q.g, q.b]; };
  const noseHex = new THREE.Color(c.nose || '#000000').getHex(), stripeHex = new THREE.Color(c.stripe || '#000000').getHex();
  const stripes = n.pattern.includes('stripes'), spots = n.pattern.includes('spots');
  const frame = (mw) => { M.multiplyMatrices(poseInv, mw); M.decompose(tp, tq, ts); RM.makeRotationFromQuaternion(tq); const e = RM.elements; return { t: [tp.x, tp.y, tp.z], inv: [e[0], e[1], e[2], e[4], e[5], e[6], e[8], e[9], e[10]], s: [ts.x, ts.y, ts.z] }; };
  function primsOf(m, region) {
    const g = m.geometry, pa = g.parameters || {}, mat = m.material;
    if (m.userData.groove && g.type === 'SphereGeometry') { const f = frame(m.matrixWorld), r = [pa.radius * f.s[0], pa.radius * f.s[1], pa.radius * f.s[2]], rm = Math.min(...r); return [{ type: 'ell', t: f.t, inv: f.inv, r, col: [1, 1, 1], op: 'sub', k: rm * .7, bc: f.t, br: Math.max(...r), minR: rm }]; } // пальчики: бороздки между ними
    if (!mat || Array.isArray(mat) || mat.isMeshBasicMaterial || mat.transparent || mat.side === THREE.DoubleSide || m.userData.noFur || m.userData.shell || m.visible === false) return null;
    const f = frame(m.matrixWorld), sMax = Math.max(f.s[0], f.s[1], f.s[2]), mapped = !!mat.map, col0 = mapped ? lin(c.body) : lin(mat.color);
    const pat = mapped ? (stripes ? { mode: region === 'head' ? 'head' : region === 'tail' ? 'tail' : 'body', col: lin(c.stripe), n: region === 'head' ? 10 : 7, u0: 0, u1: 1 } : spots ? { mode: 'spots', col: lin(c.stripe) } : null) : null;
    const base = () => ({ t: f.t, inv: f.inv, col: col0, pat, op: 'add', bc: f.t });
    switch (g.type) {
      case 'SphereGeometry': { if ((pa.phiLength != null && pa.phiLength < 6.28) || (pa.thetaLength != null && pa.thetaLength < 3.14)) return null;
        const r = [pa.radius * f.s[0], pa.radius * f.s[1], pa.radius * f.s[2]], rMin = Math.min(...r);
        if (!mapped && mat.color.getHex() === noseHex && pa.radius * sMax < hr * .2) return null; // носик — отдельный, блестящий
        const pr = Object.assign(base(), { type: 'ell', r, br: pa.radius * sMax, minR: rMin });
        if (region === 'head' && !mapped && mat.color.getHex() === stripeHex && r[2] < r[0] * .6) { pr.op = 'paint'; pr.k = rMin * 1.6; } // маска/пятно — только цвет
        if (m.userData.paint) { pr.op = 'paint'; pr.k = rMin * .4; } // проточина и пятна — только цвет, форма головы не меняется
        return [pr]; }
      case 'CapsuleGeometry': return [Object.assign(base(), { type: 'cap', r1: pa.radius, h: pa.length, s: f.s, br: (pa.length / 2 + pa.radius) * sMax, minR: pa.radius * Math.min(...f.s) })];
      case 'ConeGeometry': if ((pa.radialSegments || 0) < 8) return null;
        if (m.userData.carve) { const c0 = Object.assign(base(), { type: 'cone', r1: pa.radius * .9, r2: pa.radius * .12, h: pa.height, s: f.s, br: Math.max(pa.height / 2, pa.radius) * sMax, minR: pa.radius * .4 }); // ушко: выемка внутри, розовая
          return [Object.assign({}, c0, { op: 'sub', k: pa.radius * .25 }), Object.assign({}, c0, { op: 'paint', k: pa.radius * .35, r1: pa.radius * 1.02 })]; }
        return [Object.assign(base(), { type: 'cone', r1: pa.radius * .96, r2: pa.radius * .14, h: pa.height, s: f.s, br: Math.max(pa.height / 2, pa.radius) * sMax, minR: pa.radius * .5 })];
      case 'CylinderGeometry': if (pa.openEnded || Math.min(pa.radiusTop, pa.radiusBottom) < .02) return null;
        return [Object.assign(base(), { type: 'cyl', r1: pa.radiusBottom, r2: pa.radiusTop, h: pa.height, rr: Math.min(pa.radiusTop, pa.radiusBottom, pa.height / 2) * .4, s: f.s, br: Math.max(pa.height / 2, pa.radiusTop, pa.radiusBottom) * sMax, minR: Math.min(pa.radiusTop, pa.radiusBottom, pa.height / 2) })];
      case 'TubeGeometry': { // хвост, хобот: цепочка плавно сужающихся конусов
        const curve = pa.path, R0 = pa.radius, N = 8, pts = []; if (!curve) return null; for (let i = 0; i <= N; i++) pts.push(curve.getPoint(i / N).applyMatrix4(M));
        const out = [], up = new THREE.Vector3(0, 1, 0), q = new THREE.Quaternion(), rm = new THREE.Matrix4(), rad = u => R0 * (1.12 - .32 * u);
        for (let i = 0; i < N; i++) { const a = pts[i], b = pts[i + 1], dir = b.clone().sub(a), h = dir.length(); if (h < 1e-4) continue; dir.normalize(); q.setFromUnitVectors(up, dir); rm.makeRotationFromQuaternion(q); const e = rm.elements, mid = a.clone().add(b).multiplyScalar(.5);
          out.push({ type: 'cone', t: [mid.x, mid.y, mid.z], inv: [e[0], e[1], e[2], e[4], e[5], e[6], e[8], e[9], e[10]], s: [1, 1, 1], r1: rad(i / N), r2: rad((i + 1) / N), h, col: col0, pat: pat ? Object.assign({}, pat, { u0: i / N, u1: (i + 1) / N, n: 6 }) : null, op: 'add', bc: [mid.x, mid.y, mid.z], br: h / 2 + R0 * 1.2, minR: R0, kk: R0 * .5 }); }
        return out; }
    }
    return null;
  }
  const parts = [], dressed = !!(O.shirt || O.pants || O.overalls || O.dress || O.pajamas || O.suit);
  const take = (grp, region, k) => { if (!grp) return; const prims = [], fused = [];
    for (const m of grp.children.slice()) { if (!m.isMesh) continue; const ps = primsOf(m, region); if (!ps) continue; for (const p of ps) { if (p.op === 'add') p.k = prims.some(q => q.op === 'add') ? Math.min(p.kk != null ? p.kk : k, (p.minR || k) * .9) : 0; prims.push(p); } fused.push(m); }
    if (prims.some(q => q.op === 'add')) parts.push({ grp, region, prims, fused }); };
  take(rig.head, 'head', hr * .09); take(rig.body, 'body', Math.min(P.bx || .3, P.bz || .3) * (dressed ? .05 : .1));
  rig.legs.forEach(g => take(g, 'leg', P.legR * .55)); rig.arms.forEach(g => take(g, 'arm', P.armR * .55)); take(rig.tail, 'tail', .03); (rig.ears || []).forEach(e => take(e, 'ear', hr * .04));
  const head = parts.find(p => p.region === 'head');
  if (!parts.length) return;
  if (MK3D.debug) console.log('скульптор ' + rig.spec.name + ': ' + parts.map(p => p.region + '[' + p.prims.map(q => q.type + (q.pat ? '/' + q.pat.mode : '') + (q.op !== 'add' ? '/' + q.op : '')).join(',') + ']').join(' '));
  const groups = parts.map(p => p.prims.filter(q => q.op !== 'paint'));
  // правило для всех героев: лапы не оставляют запечённой тени на туловище и голове, а туловище — на лапах (лапа двигается: поднял — бок под ней не тёмный)
  const occFor = p => p.region === 'arm' ? [groups[parts.indexOf(p)]] : parts.map((q, i) => q.region === 'arm' ? null : groups[i]).filter(Boolean);
  for (const p of parts) {
    const res = p.region === 'head' ? 46 : p.region === 'body' ? 40 : p.region === 'tail' ? 34 : p.region === 'ear' ? 28 : 24;
    const m = SC.mesh(p.prims, { res }); if (!m.idx.length) continue;
    { const ao = SC.occlusion(occFor(p), m.pos, m.nor, hr * .9), fl = MK3D.hq ? .46 : .62; SC.bake(m.col, ao, fl); SC.bake(m.colB, ao, fl); }
    const thick = SC.thickness(p.prims, m.pos, m.nor, hr * .8, m.cell * .5); // до перевода в координаты части
    const toPart = new THREE.Matrix4().multiplyMatrices(poseInv, p.grp.matrixWorld).invert();
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(m.pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(m.nor, 3)); geo.setAttribute('color', new THREE.BufferAttribute(m.col, 3)); geo.setIndex(new THREE.BufferAttribute(m.idx, 1)); geo.applyMatrix4(toPart);
    geo.setAttribute('aThick', new THREE.BufferAttribute(thick, 1)); geo.setAttribute('aColB', new THREE.BufferAttribute(m.colB, 3)); geo.setAttribute('aMix', new THREE.BufferAttribute(m.mixS, 1)); geo.setAttribute('aPat', new THREE.BufferAttribute(m.pat, 4));
    const pp = p.prims.find(q => q.pat); let patInfo = null; if (pp) { const b = pp.col, st = pp.pat.col; patInfo = { mode: SC.MODES[pp.pat.mode] || 0, n: pp.pat.n || 7, ratio: [0, 1, 2].map(i => +(Math.min(1.2, st[i] / Math.max(.02, b[i]))).toFixed(3)) }; }
    for (const f of p.fused) p.grp.remove(f);
    const sm = new THREE.Mesh(geo, sculptMat(patInfo, false, rig.kind === 'dog')); sm.castShadow = true; sm.receiveShadow = true; sm.userData.sculpt = true; p.grp.add(sm); p.mesh = sm; p.toPart = toPart;
    if (!MK3D.hq) { const og = geo.clone(), pa = og.attributes.position, na = og.attributes.normal, w = p.region === 'head' || p.region === 'body' ? .011 : .008; for (let i = 0; i < pa.count; i++) pa.setXYZ(i, pa.getX(i) + na.getX(i) * w, pa.getY(i) + na.getY(i) * w, pa.getZ(i) + na.getZ(i) * w); for (const a of ['color', 'aPat', 'aColB', 'aMix', 'aThick']) if (og.attributes[a]) og.deleteAttribute(a);
      const ol = new THREE.Mesh(og, OL); ol.castShadow = false; sm.add(ol); }
  }
  // носик, рот, усы, румянец — на поверхность новой мордочки (чтобы не утонули в щёчках)
  if (head && head.mesh) { const hc = new THREE.Vector3().setFromMatrixPosition(M.multiplyMatrices(poseInv, rig.head.matrixWorld));
    for (const ch of rig.head.children.slice()) { if (ch === head.mesh || (rig.ears || []).includes(ch) || rig.eyes.some(e => e.g === ch)) continue;
      let acc = false; ch.traverse(o => { if (o.userData.noFur) acc = true; }); if (acc || ch.userData.noPush || ch.userData.whisker) continue; // шапки, бантики, нос, усы — отдельно
      if (ch !== rig.mouth) { if (!ch.isMesh) continue; ch.geometry.computeBoundingSphere(); if (ch.geometry.boundingSphere.radius * Math.max(ch.scale.x, ch.scale.y, ch.scale.z) > hr * .3) continue; }
      const w = new THREE.Vector3(); ch.getWorldPosition(w); w.applyMatrix4(poseInv); const dir = w.clone().sub(hc); if (dir.lengthSq() < 1e-8) continue; dir.normalize();
      const margin = ch === rig.mouth ? hr * .025 : hr * .012; let moved = false;
      for (let it = 0; it < 8; it++) { const d = SC.field(head.prims, w.x, w.y, w.z); if (d >= margin) break; w.addScaledVector(dir, margin - d + hr * .005); moved = true; }
      if (moved) ch.position.copy(w.applyMatrix4(head.toPart)); }
    { const HM = new THREE.Matrix4().multiplyMatrices(poseInv, rig.head.matrixWorld), P = new THREE.Vector3(); // где кожа по оси «вперёд» (для носа и корней усов)
      const surfZ = (x, y) => { let lo = 0, hi = hr * 2.4; const F = z => { P.set(x, y, z).applyMatrix4(HM); return SC.field(head.prims, P.x, P.y, P.z); }; if (F(hi) < 0) return hi; for (let i = 0; i < 26; i++) { const mid = (lo + hi) / 2; if (F(mid) < 0) lo = mid; else hi = mid; } return (lo + hi) / 2; };
      if (rig.noseM) { const nd = rig.noseM.userData.nose; rig.noseM.position.z = surfZ(0, rig.noseM.position.y) + nd.depth * .3; }
      rig.head.children.forEach(w => { if (w.userData.whisker) w.position.z = surfZ(w.position.x, w.position.y) - hr * .01; }); }
    if (rig.mouthAt) try { mouthPatch(rig, head, SC, poseInv); } catch (e) { console.log('рот', e.message); }
    if (rig.hats) try { sculptCap(rig, head, SC, poseInv); } catch (e) { console.log('кепка', e.message); }
    if (rig.mouthAt) try { browPatches(rig, head, SC, poseInv); } catch (e) { console.log('брови', e.message); }
  }
  rig.sculpted = true;
}
// ---------- шерсть (слои-«оболочки»: на каждом слое остаются только кончики шерстинок) ----------
const FEATHER_KINDS = new Set(['owl', 'bird', 'duck', 'chick']);
const FUR_KINDS = new Set(['cat', 'dog', 'bear', 'rabbit', 'mouse', 'fox', 'hedgehog', 'owl', 'bird', 'duck', 'chick', 'lion', 'squirrel', 'wolf', 'cow', 'pig', 'sheep']);
let furNoise = null;
function furTex() { // отдельные волоски: круглые сечения с яркой серединой → чем выше слой, тем тоньше волосок
  if (furNoise) return furNoise; const r = rng(77), S = 512;
  furNoise = canvasTex(S, S, (g) => { g.fillStyle = '#000'; g.fillRect(0, 0, S, S); g.globalCompositeOperation = 'lighten';
    for (let i = 0; i < 16000; i++) { const x = r() * S, y = r() * S, rad = 1.3 + r() * 1.1, top = .5 + r() * .5;
      for (const [dx, dy] of [[0, 0], [S, 0], [-S, 0], [0, S], [0, -S]]) { const cx = x + dx, cy = y + dy; if (cx < -8 || cx > S + 8 || cy < -8 || cy > S + 8) continue;
        const gr = g.createRadialGradient(cx, cy, 0, cx, cy, rad); const v = Math.round(255 * top); gr.addColorStop(0, `rgb(${v},${v},${v})`); gr.addColorStop(1, 'rgb(0,0,0)'); g.fillStyle = gr; g.beginPath(); g.arc(cx, cy, rad, 0, 7); g.fill(); } } });
  furNoise.colorSpace = THREE.NoColorSpace; furNoise.wrapS = furNoise.wrapT = THREE.RepeatWrapping; furNoise.magFilter = THREE.LinearFilter; furNoise.minFilter = THREE.LinearFilter; furNoise.generateMipmaps = false; return furNoise; }
const furMatCache = {};
function furMat(src, k, N, dens) { const key = src.uuid + ':' + k + ':' + dens; if (furMatCache[key]) return furMatCache[key];
  const f = k / N, nz = furTex().clone(); nz.needsUpdate = true; nz.repeat.set(dens * 2, dens);
  const m = new THREE.MeshPhysicalMaterial({ color: src.color.clone().multiplyScalar(.55 + .6 * Math.pow(f, .8)), map: src.map || null, roughness: .8, sheen: .8 * f, sheenRoughness: .35, sheenColor: src.sheenColor, alphaMap: nz, alphaTest: .02 + f * .92, envMapIntensity: .75 });
  return (furMatCache[key] = m); }
function addFur(rig) {
  const n = rig.n; if (rig.human) { addHairStrands(rig); return; } if (!FUR_KINDS.has(rig.kind)) return;
  const fc = new Set([n.c.body, n.c.belly, n.c.stripe, n.c.mane].filter(Boolean).map(c => new THREE.Color(c).getHexString()));
  const eyeG = new Set(rig.eyes.map(e => e.g)); const list = [];
  rig.pose.traverse(o => { if (!o.isMesh || o.userData.shell || o.userData.noFur || !o.material || !o.material.isMeshPhysicalMaterial || o.material.clearcoat > 0) return; let p = o.parent; while (p) { if (eyeG.has(p)) return; p = p.parent; }
    const isFur = o.userData.sculpt || (o.material.map ? true : fc.has(o.material.color.getHexString())); if (isFur) list.push(o); });
  if (rig.head && (!FEATHER_KINDS.has(rig.kind) || rig.kind === 'chick')) { const furSet = new Set(list); for (const ch of rig.head.children) { if (eyeG.has(ch) || furSet.has(ch) || !ch.position) continue; let anyFur = false; ch.traverse(o => { if (furSet.has(o)) anyFur = true; }); if (anyFur) continue; const v = ch.position.clone(); if (v.lengthSq() > 1e-6) ch.position.add(v.normalize().multiplyScalar(.042)); } }
  const L = .026; for (const e of rig.eyes) { e.g.position.z += L * .55; }
  rig.R0 = rig.root; rig.root.updateMatrixWorld(true);
  // запретные зоны (глаза, нос, рот, щёки) — волоски там не растут, чтобы не закрывать мордочку
  const keep = []; const furSet = new Set(list);
  for (const e of rig.eyes) { const w = new THREE.Vector3(); e.g.getWorldPosition(w); keep.push([w, e.eR * 1.45]); }
  if (rig.head) rig.head.traverse(o => { if (!o.isMesh || furSet.has(o) || o.userData.shell) return; let p = o.parent; while (p) { if (eyeG.has(p)) return; p = p.parent; } o.geometry.computeBoundingSphere(); const r = o.geometry.boundingSphere.radius * Math.max(o.scale.x, o.scale.y, o.scale.z); if (r > .12) return; const w = new THREE.Vector3(); o.getWorldPosition(w); const hc = new THREE.Vector3(); rig.head.getWorldPosition(hc); if (w.z < hc.z) return; keep.push([w, r + .02]); });
  rig.root.traverse(o => { if (o.userData.keep && o.userData.patchC) { const w = o.userData.patchC.clone().add(o.userData.keep[0]).applyMatrix4(o.matrixWorld); keep.push([w, o.userData.keep[1] * (rig.scale || 1)]); } });
  rig.root.traverse(o => { if (!o.isMesh || !o.userData.noFur || (o.parent && o.parent.userData.keepPts)) return; if (o.userData.keepPts) { const ws = new THREE.Vector3(); o.getWorldScale(ws); for (const [q, r] of o.userData.keepPts) keep.push([q.clone().applyMatrix4(o.matrixWorld), r * Math.max(ws.x, ws.y, ws.z)]); return; } o.geometry.computeBoundingSphere(); const ws = new THREE.Vector3(); o.getWorldScale(ws); const w = o.geometry.boundingSphere.center.clone().applyMatrix4(o.matrixWorld); keep.push([w, o.geometry.boundingSphere.radius * Math.max(ws.x, ws.y, ws.z) * .9]); });
  const O = rig.spec.outfit || {}; const clothed = !!(O.shirt || O.overalls || O.dress || O.pajamas || O.suit);
  const under = (o, g) => { let p = o.parent; while (p) { if (p === g) return true; p = p.parent; } return false; };
  if (FEATHER_KINDS.has(rig.kind)) { addBirdFeathers(rig, list, keep, under); rig.fur = []; rig.root.traverse(o => { if (o.userData.strands) rig.fur.push(o); }); return; }
  for (const o of list) { if (clothed && (under(o, rig.body) || rig.legs.some(g => under(o, g)) || (O.shirt || O.suit || O.pajamas || O.dress) && rig.arms.some(g => under(o, g)))) continue; { let fk = 1, pp = o; while (pp) { if (pp.userData.furK != null) { fk = Math.min(fk, pp.userData.furK); } pp = pp.parent; } const reg = under(o, rig.tail) ? 'tail' : rig.legs.some(g => under(o, g)) ? 'leg' : rig.arms.some(g => under(o, g)) ? 'arm' : under(o, rig.body) ? 'body' : 'head'; addStrands(rig, o, L, keep, fk, reg); } }
  rig.fur = []; rig.root.traverse(o => { if (o.userData.strands) rig.fur.push(o); });
}
const FREE_ARR = function () { this.array = null; };
// ---------- волоски-нити: каждый волосок — отдельная линия; блик вдоль волоска (Kajiya-Kay), качание от движения ----------
const FUR_VS = `
attribute vec3 aRoot; attribute vec3 aNorm; attribute vec2 aUv; attribute vec4 aRnd; attribute float aT; attribute vec3 aTilt; attribute vec3 aCol; attribute vec4 aGroom; varying vec3 vCol; varying vec3 vN; varying float vGuard;
uniform float uLen; uniform vec3 uLag; uniform float uGrav; uniform float uTime; uniform float uNk; uniform float uCk;
varying vec3 vT; varying vec3 vW; varying float vt; varying vec2 vUv; varying float vVar;
void main(){
  vec3 nW = normalize(mat3(modelMatrix) * aNorm);
  float sc = length(mat3(modelMatrix) * vec3(0.0,1.0,0.0)) / max(length(aNorm),1e-4);
  vec3 tan1 = normalize(cross(nW, abs(nW.y) < .95 ? vec3(0.,1.,0.) : vec3(1.,0.,0.))); vec3 tan2 = cross(nW, tan1);
  vec3 down = vec3(0.,-1.,0.) - nW * dot(vec3(0.,-1.,0.), nW); float dl = length(down); vec3 comb = dl > .05 ? down / dl : vec3(0.);
  vec3 tiltW = mat3(modelMatrix) * aTilt;
  // направление роста: своё у каждого волоска (от носа назад, от шеи к хвосту, по лапам вниз); если не задано — вниз, как раньше
  vec3 gW = mat3(modelMatrix) * aGroom.xyz; gW -= nW * dot(gW, nW); float gL = length(gW);
  vec3 flow = gL > .02 ? gW / gL : comb; float lie = gL > .02 ? aGroom.w : 1.0;
  vec3 dir = normalize(nW * uNk + flow * uCk * lie + tiltW);
  float len = uLen * aRnd.x * sc;
  float t = aT;
  vec3 root = (modelMatrix * vec4(aRoot, 1.0)).xyz;
  float sway = sin(uTime * 2.3 + aRnd.w * 40.0) * .06;
  vec3 bend = (vec3(0.0, -uGrav, 0.0) + uLag + tan1 * sway) * len;
  vec3 wave = tan2 * sin(t * 6.0 + aRnd.w * 20.0) * len * .08 * t;
  vec3 p = root + dir * len * t + bend * t * t + wave;
  vec3 tg = normalize(dir * len + bend * 2.0 * t);
  vT = tg; vW = p; vt = t; vUv = aUv; vVar = aRnd.w; vCol = aCol; vN = nW; vGuard = aRnd.y;
  gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.0);
}`;
const FUR_FS = `
uniform vec3 uColor; uniform sampler2D uMap; uniform float uHasMap; uniform float uHasCol; varying vec3 vCol; uniform vec3 uSunDir; uniform vec3 uSunCol; uniform vec3 uSky; uniform vec3 uGround; uniform vec3 uRimDir; uniform vec3 uRimCol;
varying vec3 vT; varying vec3 vW; varying float vt; varying vec2 vUv; varying float vVar; varying vec3 vN; varying float vGuard;
void main(){
  vec3 base = uHasCol > .5 ? vCol : uHasMap > .5 ? texture2D(uMap, vUv).rgb : uColor;
  base *= .9 + vVar * .2; base = mix(base * .86, base * (1.06 + vGuard * .14), smoothstep(0., 1., vt)); // у ости кончик светлее
  vec3 T = normalize(vT); vec3 V = normalize(cameraPosition - vW); vec3 L = normalize(uSunDir), Lr = normalize(uRimDir);
  // волосок по модели Маршнера: R — белый блик (к корню), TRT — цветной блик (к кончику), TT — свет насквозь (контровой)
  float sTL = clamp(dot(T, L), -1., 1.), sTV = clamp(dot(T, V), -1., 1.), sTR = clamp(dot(T, Lr), -1., 1.);
  float diff = sqrt(max(0., 1. - sTL * sTL));
  float thH = .5 * (asin(sTL) + asin(sTV)), thR = .5 * (asin(sTR) + asin(sTV));
  float Rl = exp(-pow((thH + .07) / .1, 2.)), TRT = exp(-pow((thH - .14) / .2, 2.));
  vec3 Vp = V - T * sTV; float vl = length(Vp); Vp = vl > 1e-4 ? Vp / vl : vec3(0.);
  vec3 Lp = L - T * sTL; float ll = length(Lp); Lp = ll > 1e-4 ? Lp / ll : vec3(0.);
  vec3 Rp = Lr - T * sTR; float rl = length(Rp); Rp = rl > 1e-4 ? Rp / rl : vec3(0.);
  float TT = smoothstep(-.3, -.95, dot(Lp, Vp)) * exp(-pow(thH / .25, 2.)), TTr = smoothstep(-.2, -.95, dot(Rp, Vp)) * exp(-pow(thR / .3, 2.));
  // тень от самого тела: шерсть на стороне, отвёрнутой от солнца, темнее; у корней — глубже в шубке, темнее
  vec3 Nn = normalize(vN); float lit = mix(.42, 1., smoothstep(-.3, .45, dot(Nn, L))); float sil = smoothstep(.4, .95, 1. - abs(dot(Nn, V)));
  float ao = mix(.7, 1.0, smoothstep(0., .85, vt));
  vec3 amb = mix(uGround, uSky, .5 + .5 * mix(Nn.y, T.y, .3)) * .45; amb = mix(vec3(dot(amb, vec3(.333))), amb, .25);
  vec3 c = base * (amb + uSunCol * diff * .85 * lit) * ao
         + uSunCol * (Rl * .2 + TRT * base * .45) * ao * lit
         + uSunCol * base * TT * .9 * vt * max(lit - .3, sil) + uRimCol * base * TTr * .55 * vt * sil;
  c = max(mix(vec3(dot(c, vec3(.299, .587, .114))), c, 1.15), 0.);
  gl_FragColor = vec4(c, mix(.7, .36, vt)); // со сглаживанием ×4 волосок «тоньше пикселя»: прозрачность → доля покрытия
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
const furMats = [];
function strandMat(src) {
  const m = new THREE.ShaderMaterial({ vertexShader: FUR_VS, fragmentShader: FUR_FS, toneMapped: true, alphaToCoverage: !MK3D._noA2C,
    uniforms: { uNk: { value: .75 }, uCk: { value: .45 }, uLen: { value: .05 }, uLag: { value: new THREE.Vector3() }, uGrav: { value: .2 }, uTime: { value: 0 }, uColor: { value: src.color.clone() }, uMap: { value: src.map || null }, uHasMap: { value: src.map ? 1 : 0 }, uHasCol: { value: 0 },
      uSunDir: { value: new THREE.Vector3(0, 1, 0) }, uSunCol: { value: new THREE.Color(1, 1, 1) }, uSky: { value: new THREE.Color(1, 1, 1) }, uGround: { value: new THREE.Color(.5, .5, .5) }, uRimDir: { value: new THREE.Vector3(0, 0, -1) }, uRimCol: { value: new THREE.Color(1, 1, 1) } } });
  furMats.push(m); return m;
}
function furFrame(rig, T) { // свет и качание шерсти на кадр
  if (SKIN_AMB.value) { const k = (hemi.intensity * 1.6 + .35) * .45 * .85, a = SKIN_AMB.value; a.copy(hemi.color).add(hemi.groundColor).multiplyScalar(.5 * k); const g = (a.r + a.g + a.b) / 3; a.setRGB(g + (a.r - g) * .25, g + (a.g - g) * .25, g + (a.b - g) * .25); } // кожа освещена не хуже шерсти
  if (!rig.fur || !rig.fur.length) return; const hp = new THREE.Vector3(); rig.head.getWorldPosition(hp);
  const st = rig._fs || (rig._fs = { t: T, p: hp.clone(), lag: new THREE.Vector3(), vel: new THREE.Vector3() }); const dt = T - st.t;
  if (dt > 0 && dt < .25) { const v = hp.clone().sub(st.p).divideScalar(dt); const target = v.multiplyScalar(-.18); target.clampLength(0, .9);
    const k = 1 - Math.exp(-dt * 9); st.vel.add(target.sub(st.lag).multiplyScalar(k * 1.6)); st.vel.multiplyScalar(Math.exp(-dt * 6)); st.lag.addScaledVector(st.vel, Math.min(1, dt * 8)); }
  else if (Math.abs(dt) >= .25) { st.lag.set(0, 0, 0); st.vel.set(0, 0, 0); }
  st.t = T; st.p.copy(hp);
  const sd = sun.position.clone().sub(sun.target.position).normalize(), rd = rim ? rim.position.clone().sub(rim.target.position).normalize() : new THREE.Vector3(0, 0, -1);
  for (const ls of rig.fur) { if (!ls.material.uniforms) continue; const u = ls.material.uniforms; u.uTime.value = T; u.uLag.value.copy(st.lag); u.uSunDir.value.copy(sd); u.uSunCol.value.copy(sun.color).multiplyScalar(sun.intensity * .3);
    u.uSky.value.copy(hemi.color).multiplyScalar(hemi.intensity * 1.6 + .35); u.uGround.value.copy(hemi.groundColor).multiplyScalar(hemi.intensity * 1.6 + .35); u.uRimDir.value.copy(rd); if (rim) u.uRimCol.value.copy(rim.color).multiplyScalar(rim.intensity); }
}
// ---------- перья (птицы): гладкое тело с рисунком перьев + настоящие перья на крыльях, хвосте и хохолке ----------
const featherCache = {};
function scaleTile(kind) { // одна ячейка «черепицы» перьев: верхние перья лежат поверх нижних, видна мягкая скруглённая кромка
  const key = 'st' + kind; if (featherCache[key]) return featherCache[key];
  const S = 128, W = 128, H = 64, Rr = 74, cv = document.createElement('canvas'); cv.width = cv.height = S; const g = cv.getContext('2d'), im = g.createImageData(S, S);
  for (let py = 0; py < S; py++) for (let px = 0; px < S; px++) {
    let best = null; const r0 = Math.floor(py / H);
    for (let r = r0 - 2; r <= r0 + 1; r++) { const off = (r & 1) ? W / 2 : 0; for (let j = -1; j <= 1; j++) { const cx = j * W + off + W / 2, cy = r * H; const dx = px - cx, dy = py - cy;
        let inside = false, edge = 0; if (Math.abs(dx) <= Rr) { if (dy <= 0) { inside = dy > -H * 2.2; edge = Rr - Math.abs(dx); } else { const d = Math.hypot(dx, dy); inside = d <= Rr; edge = Rr - d; } }
        if (inside && (!best || cy < best.cy)) best = { cy, edge, dx, dy }; } }
    let v = 1, h = 1; if (best) { const e = Math.max(0, best.edge), q = Math.min(1, e / 18); v = .9 + .1 * q * q * (3 - 2 * q); h = Math.min(1, e / 30); }
    const val = kind === 'bump' ? Math.round(h * 255) : Math.round(v * 255); const i = (py * S + px) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = val; im.data[i + 3] = 255; }
  g.putImageData(im, 0, 0); return (featherCache[key] = cv);
}
function featherSkin(src, rep, chevron) { // карта цвета и рельефа для тела/головы: полоски героя сохраняются, поверх — рисунок перьев
  const key = 'sk' + (src.map ? src.map.uuid : '') + rep.join('x') + (chevron || '');
  if (featherCache[key]) return featherCache[key];
  const Wc = 1024, Hc = 512, tw = Wc / rep[0], th = Hc / rep[1];
  const mk = (bump) => { const cv = document.createElement('canvas'); cv.width = Wc; cv.height = Hc; const g = cv.getContext('2d');
    if (!bump && src.map && src.map.image) g.drawImage(src.map.image, 0, 0, Wc, Hc); else { g.fillStyle = '#fff'; g.fillRect(0, 0, Wc, Hc); }
    if (!bump && chevron) { g.strokeStyle = chevron; g.globalAlpha = .55; g.lineWidth = 5; g.lineCap = 'round'; const r = rng(31);
      for (let y = Hc * .22; y < Hc * .9; y += 34) for (let x = 0; x < Wc; x += 46) { const xx = x + ((y / 34) % 2) * 23 + (r() - .5) * 6, yy = y + (r() - .5) * 5, w2 = 9 + r() * 4; g.beginPath(); g.moveTo(xx - w2, yy - 5); g.lineTo(xx, yy + 4); g.lineTo(xx + w2, yy - 5); g.stroke(); }
      g.globalAlpha = 1; }
    g.globalCompositeOperation = bump ? 'source-over' : 'multiply'; const tile = scaleTile(bump ? 'bump' : 'col');
    for (let j = 0; j < rep[1]; j++) for (let i = 0; i < rep[0]; i++) g.drawImage(tile, i * tw, j * th, tw + .5, th + .5);
    const t = new THREE.CanvasTexture(cv); t.colorSpace = bump ? THREE.NoColorSpace : THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 4; return t; };
  return (featherCache[key] = { map: mk(false), bump: mk(true) });
}
function featherDetail() { if (featherCache.det) return featherCache.det; const t = canvasTex(64, 256, (g) => { g.fillStyle = '#fff'; g.fillRect(0, 0, 64, 256);
    const gr = g.createLinearGradient(0, 0, 64, 0); gr.addColorStop(0, 'rgba(0,0,0,.10)'); gr.addColorStop(.25, 'rgba(0,0,0,0)'); gr.addColorStop(.75, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.10)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 256);
    g.strokeStyle = 'rgba(0,0,0,.05)'; g.lineWidth = 1; for (let y = 30; y < 260; y += 5) { g.beginPath(); g.moveTo(32, y); g.lineTo(4, y - 20); g.moveTo(32, y); g.lineTo(60, y - 20); g.stroke(); }
    g.strokeStyle = 'rgba(40,25,10,.28)'; g.lineWidth = 2.2; g.beginPath(); g.moveTo(32, 256); g.lineTo(32, 14); g.stroke(); }); return (featherCache.det = t); }
function featherGeo(len, wid, cup) { const key = 'fg' + len.toFixed(3) + wid.toFixed(3) + cup; if (featherCache[key]) return featherCache[key];
  const sh = new THREE.Shape(); sh.moveTo(-wid * .16, 0); sh.bezierCurveTo(-wid * .52, len * .22, -wid * .54, len * .68, -wid * .3, len * .92); sh.quadraticCurveTo(0, len * 1.05, wid * .3, len * .92); sh.bezierCurveTo(wid * .54, len * .68, wid * .52, len * .22, wid * .16, 0); sh.lineTo(-wid * .16, 0);
  const geo = new THREE.ShapeGeometry(sh, 18); const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), u = x / wid, v = y / len; p.setZ(i, cup * wid * u * u * .9 + len * .1 * v * v); uv.setXY(i, u + .5, v); }
  geo.computeVertexNormals(); return (featherCache[key] = geo); }
function featherMat(color) { const key = 'fm' + color; if (featherCache[key]) return featherCache[key]; const base = col(color);
  return (featherCache[key] = new THREE.MeshPhysicalMaterial({ color: base, map: featherDetail(), side: THREE.DoubleSide, roughness: .5, sheen: .55, sheenRoughness: .35, sheenColor: base.clone().lerp(new THREE.Color(1, 1, 1), .6), envMapIntensity: .8 })); }
function feather(par, len, wid, color, cup) { const m = new THREE.Mesh(featherGeo(len, wid, cup == null ? 1 : cup), featherMat(color)); m.castShadow = true; m.receiveShadow = true; m.userData.feather = true; par.add(m); return m; }
const shade = (c, k) => '#' + new THREE.Color(c).multiplyScalar(k).getHexString();
function buildWing(rig, g) { // крыло из перьев: маховые (длинные, веером назад) + кроющие (короткие, в два ряда сверху)
  const k = rig.kind, c = rig.n.c, s = g.userData.side || 1, P = rig.P, chick = k === 'chick';
  g.children.forEach(ch => { if (ch.isMesh) ch.visible = false; });
  const W = new THREE.Group(); W.position.set(s * .015, -.01, -.01); W.rotation.y = s * Math.PI / 4; W.scale.x = s; g.add(W);
  const L = (P.armL + P.armR) * (chick ? 1.25 : 1.75), wd = L * .3;
  const prim = k === 'owl' ? shade(c.body, .78) : k === 'duck' ? shade(c.body, .92) : chick ? c.body : c.stripe;
  const np = chick ? 3 : 5;
  for (let i = 0; i < np; i++) { const f = feather(W, L * (1 - Math.abs(i - 1.5) * .06), wd, i % 2 ? shade(prim, .96) : prim, 1); f.position.set(.008 + i * L * .055, -L * .2 - i * L * .02, -.004 * i); f.rotation.z = Math.PI + .08 + i * .17; }
  const cov = c.body;
  for (let i = 0; i < 4; i++) { const f = feather(W, L * .52, wd * .95, i % 2 ? shade(cov, .97) : cov, 1.2); f.position.set(.004 + i * L * .05, -L * .06, .006 + .002 * i); f.rotation.z = Math.PI + .12 + i * .16; }
  for (let i = 0; i < 3; i++) { const f = feather(W, L * .32, wd * .85, cov, 1.3); f.position.set(.008 + i * L * .05, L * .02, .014); f.rotation.z = Math.PI + .18 + i * .18; }
  const cap = mesh(G.sph(1, 20, 14), soft(c.body), 0, W); cap.scale.set(wd * .7, wd * .75, wd * .3); cap.position.set(L * .05, -L * .02, .01);
}
function buildTailFan(rig) { const k = rig.kind, c = rig.n.c, t = rig.tail; if (!t) return; t.children.forEach(ch => { if (ch.isMesh) ch.visible = false; });
  const n = k === 'bird' ? 5 : k === 'owl' ? 5 : 3, len = k === 'bird' ? .26 : k === 'owl' ? .2 : k === 'duck' ? .14 : .1, up = k === 'duck' ? -.5 : k === 'chick' ? -.2 : .25, colr = k === 'bird' ? c.stripe : k === 'owl' ? shade(c.body, .85) : c.body;
  for (let i = 0; i < n; i++) { const sp = (i - (n - 1) / 2) / Math.max(1, n - 1); const gq = new THREE.Group(); gq.rotation.order = 'YXZ'; gq.rotation.y = sp * .9; gq.rotation.x = -Math.PI / 2 + up; gq.position.set(sp * .03, .03, -.02); t.add(gq);
    const f = feather(gq, len * (1 - Math.abs(sp) * .2), len * .38, i % 2 ? shade(colr, .94) : colr, .8); f.rotation.y = Math.PI; } }
function buildTufts(rig) { const k = rig.kind, c = rig.n.c, hr = rig.P.head;
  if (k === 'owl') { rig.head.children.forEach(e => { if (e.isGroup && e.userData.furK != null) { e.children.forEach(ch => { if (ch.isMesh) ch.visible = false; }); for (let i = 0; i < 3; i++) { const f = feather(e, hr * (.42 - i * .07), hr * .16, i ? c.body : shade(c.body, .8), 1.2); f.rotation.z = (i - 1) * .28; f.position.set((i - 1) * hr * .04, 0, -.004 * i); } } }); return; }
  for (let i = 0; i < 3; i++) { const gq = new THREE.Group(); gq.position.set(0, hr * .92, hr * .1 - i * hr * .12); gq.rotation.x = -.35 - i * .25; rig.head.add(gq); feather(gq, hr * (k === 'chick' ? .28 : .38) * (1 - i * .15), hr * .14, k === 'bird' ? c.stripe : c.body, 1.4); } }
function addBirdFeathers(rig, list, keep, under) {
  const k = rig.kind, c = rig.n.c, regOf = o => rig.tail && under(o, rig.tail) ? 'tail' : rig.legs.some(g => under(o, g)) ? 'leg' : rig.arms.some(g => under(o, g)) ? 'arm' : under(o, rig.head) ? 'head' : 'body';
  const bellyHex = new THREE.Color(c.belly).getHexString();
  for (const o of list) { const reg = regOf(o); if (reg !== 'body' && reg !== 'head') continue;
    const belly = !o.material.map && o.material.color.getHexString() === bellyHex && reg === 'body';
    if (k !== 'chick') { const dk = k === 'duck' ? 1.25 : 1; const sk = featherSkin(o.material, (reg === 'head' ? [30, 15] : belly ? [26, 13] : [24, 12]).map(x => Math.round(x * dk)), belly && k === 'owl' ? shade(c.stripe, 1) : null);
      const m = o.material.clone(); m.map = sk.map; m.bumpMap = sk.bump; m.bumpScale = k === 'duck' ? .6 : reg === 'head' ? .7 : 1.1; m.sheen = .45; m.roughness = .55; o.material = m; }
    if (k === 'chick' || (k === 'owl' && belly)) addStrands(rig, o, k === 'chick' ? .015 : .011, keep, 1, reg); // пух у цыплёнка и на грудке совы
  }
  rig.arms.forEach(g => buildWing(rig, g)); buildTailFan(rig); buildTufts(rig);
}
function addHairStrands(rig) {
  const keep = []; for (const e of rig.eyes) { const w = new THREE.Vector3(); e.g.getWorldPosition(w); keep.push([w, e.eR * 1.6]); }
  rig.root.updateMatrixWorld(true); const st = (rig.n.hair || {}).style || 'short', male = rig.n.spec.gender !== 'f';
  rig.head.traverse(o => { if (!o.isMesh || !o.userData.hair) return; o.geometry.computeBoundingSphere(); const long = st === 'long' || st === 'bob' || st === 'ponytail' || st === 'pigtails';
    addStrands(rig, o, st === 'curly' ? .02 : long ? .045 : male ? .022 : .03, keep, 1, 'hair'); });
  rig.fur = []; rig.root.traverse(o => { if (o.userData.strands) rig.fur.push(o); });
}
function addStrands(rig, o, L, keep, furK, reg) { if (reg === 'tail' && (rig.kind === 'mouse' || rig.kind === 'pig')) return; /* хвостик у мышки и поросёнка голый */ furK = (furK || 1) * ({ tail: 1.45, leg: .7, arm: .8, body: 1.05, head: 1, hair: 1 })[reg || 'body'];
  const headW = new THREE.Vector3(); rig.head.getWorldPosition(headW); const hr = rig.P.head; let inHead = false; { let pp = o; while (pp) { if (pp === rig.head) inHead = true; pp = pp.parent; } }
  const fwd = new THREE.Vector3(0, 0, 1).applyQuaternion(rig.head.getWorldQuaternion(new THREE.Quaternion())).normalize();
  // откуда «растёт» шерсть: голова — от носа назад, тело — от шеи к хвосту и вниз, лапы — от плеча/бедра к пальчикам, хвост — к кончику
  const groomed = reg !== 'hair' && !FEATHER_KINDS.has(rig.kind); let src = null, dnK = .3;
  if (groomed) { const isIn = gg => { let pp = o; while (pp) { if (pp === gg) return true; pp = pp.parent; } return false; }; const hsW = rig.head.getWorldScale(new THREE.Vector3()).y;
    if (reg === 'head') src = rig.noseM ? rig.noseM.getWorldPosition(new THREE.Vector3()) : rig.head.localToWorld(new THREE.Vector3(0, -.15 * hr, 1.15 * hr));
    else if (reg === 'body') { src = headW.clone(); src.y -= hr * hsW * .8; dnK = .35; }
    else if (reg === 'tail' && rig.tail) { src = rig.tail.getWorldPosition(new THREE.Vector3()); dnK = .05; }
    else { const lg = (reg === 'leg' ? rig.legs : rig.arms).find(isIn); if (lg) { src = lg.getWorldPosition(new THREE.Vector3()); dnK = .15; } } }
  const mz = groomed && inHead ? (rig.muzzle || (rig.noseM ? { c: [0, rig.noseM.position.y / hr - .12, rig.noseM.position.z / hr - .24], r: [.33, .26, .38] } : null)) : null;
  const Minv = new THREE.Matrix3().setFromMatrix4(o.matrixWorld).invert(), Gd = new THREE.Vector3(), Nw = new THREE.Vector3(), DN = new THREE.Vector3(0, -1, 0);
  const g = o.geometry, pos = g.attributes.position, nor = g.attributes.normal, uv = g.attributes.uv, vc = g.attributes.color; if (!pos || !nor) return;
  const idx = g.index ? g.index.array : null, triN = idx ? idx.length / 3 : pos.count / 3;
  const sx = o.scale.x, sy = o.scale.y, sz = o.scale.z; const wsc = new THREE.Vector3(); o.getWorldScale(wsc); const ws = (wsc.x + wsc.y + wsc.z) / 3;
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), areas = new Float32Array(triN); let tot = 0;
  for (let i = 0; i < triN; i++) { const i0 = idx ? idx[i * 3] : i * 3, i1 = idx ? idx[i * 3 + 1] : i * 3 + 1, i2 = idx ? idx[i * 3 + 2] : i * 3 + 2;
    a.fromBufferAttribute(pos, i0).multiply(wsc); b.fromBufferAttribute(pos, i1).multiply(wsc); c.fromBufferAttribute(pos, i2).multiply(wsc); const ar = b.sub(a).cross(c.sub(a)).length() / 2; tot += ar; areas[i] = tot; }
  const DENS = rig.kind === 'chick' ? 95000 : 64000; let count = Math.min(100000, Math.round(tot * DENS)); if (count < 50) return;
  const SEG = 4, r = rng(global.MK.hash32(rig.spec.name + o.uuid.slice(0, 4)) || 7);
  const aGroom = new Float32Array(count * SEG * 2 * 4), aTilt = new Float32Array(count * SEG * 2 * 3), aCol = new Float32Array(count * SEG * 2 * 3); const aRoot = new Float32Array(count * SEG * 2 * 3), aNorm = new Float32Array(count * SEG * 2 * 3), aUv = new Float32Array(count * SEG * 2 * 2), aRnd = new Float32Array(count * SEG * 2 * 4), aT = new Float32Array(count * SEG * 2);
  const pa = new THREE.Vector3(), pb = new THREE.Vector3(), pc = new THREE.Vector3(), na = new THREE.Vector3(), nb = new THREE.Vector3(), nc = new THREE.Vector3(), P = new THREE.Vector3(), N = new THREE.Vector3(), Wp = new THREE.Vector3();
  let v = 0, made = 0;
  for (let s = 0; s < count; s++) {
    const x = r() * tot; let lo = 0, hi = triN - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (areas[m] < x) lo = m + 1; else hi = m; }
    const i0 = idx ? idx[lo * 3] : lo * 3, i1 = idx ? idx[lo * 3 + 1] : lo * 3 + 1, i2 = idx ? idx[lo * 3 + 2] : lo * 3 + 2;
    let u1 = r(), u2 = r(); if (u1 + u2 > 1) { u1 = 1 - u1; u2 = 1 - u2; } const w0 = 1 - u1 - u2;
    pa.fromBufferAttribute(pos, i0); pb.fromBufferAttribute(pos, i1); pc.fromBufferAttribute(pos, i2); P.set(0, 0, 0).addScaledVector(pa, w0).addScaledVector(pb, u1).addScaledVector(pc, u2);
    na.fromBufferAttribute(nor, i0); nb.fromBufferAttribute(nor, i1); nc.fromBufferAttribute(nor, i2); N.set(0, 0, 0).addScaledVector(na, w0).addScaledVector(nb, u1).addScaledVector(nc, u2).normalize();
    Wp.copy(P).applyMatrix4(o.matrixWorld); let skip = false, near = 9; for (const [kp, kr] of keep) { const d = Wp.distanceTo(kp) / kr; if (d < 1) { skip = true; break; } near = Math.min(near, d); } if (skip) continue;
    if (rig.hats) { let hid = false; for (const h of rig.hats) { const lp = h.worldToLocal(Wp.clone()); if (lp.y > h.userData.hatCut) { hid = true; break; } } if (hid) continue; } // под шапкой шерсть не растёт
    let cr = 0, cg = 0, cb = 0; if (vc) { cr = vc.getX(i0) * w0 + vc.getX(i1) * u1 + vc.getX(i2) * u2; cg = vc.getY(i0) * w0 + vc.getY(i1) * u1 + vc.getY(i2) * u2; cb = vc.getZ(i0) * w0 + vc.getZ(i1) * u1 + vc.getZ(i2) * u2;
      const cB = g.attributes.aColB, mx = g.attributes.aMix; let tm = 0; if (cB && mx) { const sv = mx.getX(i0) * w0 + mx.getX(i1) * u1 + mx.getX(i2) * u2; tm = sv > 0 ? 1 : 0; if (tm) { cr = cB.getX(i0) * w0 + cB.getX(i1) * u1 + cB.getX(i2) * u2; cg = cB.getY(i0) * w0 + cB.getY(i1) * u1 + cB.getY(i2) * u2; cb = cB.getZ(i0) * w0 + cB.getZ(i1) * u1 + cB.getZ(i2) * u2; } }
      const pa = g.attributes.aPat, pt = o.material.userData.pat; if (pa && pt && global.MKSculpt) { const qx = pa.getX(i0) * w0 + pa.getX(i1) * u1 + pa.getX(i2) * u2, qy = pa.getY(i0) * w0 + pa.getY(i1) * u1 + pa.getY(i2) * u2, qz = pa.getZ(i0) * w0 + pa.getZ(i1) * u1 + pa.getZ(i2) * u2, qw = Math.max(pa.getW(i0), pa.getW(i1), pa.getW(i2));
        const w = qw > .5 ? global.MKSculpt.patW(pt.mode, pt.n, qx, qy, qz) * (qw > 1.5 ? 1 - tm : 1) : 0; cr *= 1 + (pt.ratio[0] - 1) * w; cg *= 1 + (pt.ratio[1] - 1) * w; cb *= 1 + (pt.ratio[2] - 1) * w; } }
    let U = 0, Vv = 0; if (uv) { U = uv.getX(i0) * w0 + uv.getX(i1) * u1 + uv.getX(i2) * u2; Vv = uv.getY(i0) * w0 + uv.getY(i1) * u1 + uv.getY(i2) * u2; }
    let faceK = 1; if (inHead && reg !== 'hair') { const d = Wp.clone().sub(headW); const f = d.dot(fwd) / Math.max(1e-3, d.length()); // f=1 — самый перед мордочки
      faceK = f > .15 ? .3 + .7 * (1 - Math.min(1, (f - .15) / .55)) : 1; faceK = Math.max(.28, faceK); if (d.y < -hr * .15 && f > .3) faceK = Math.min(faceK, .32); }
    if (faceK < .4 && r() < .2) continue; // на мордочке шерсть ещё и реже
    // сама мордочка (нос, подушечки с усами, рот, подбородок) — гладкая, без волосков: иначе они выглядят как седая щетина
    const lp = groomed && inHead ? rig.head.worldToLocal(Wp.clone()).divideScalar(hr) : null;
    let lie = 1; if (mz) { const q = Math.hypot((lp.x - mz.c[0]) / mz.r[0], (lp.y - mz.c[1]) / mz.r[1], (lp.z - mz.c[2]) / mz.r[2]);
      if (q < 1) continue; if (q < 1.5) { const e = (q - 1) / .5; faceK = Math.min(faceK, .25 + .5 * e); lie = 2.6 - 1.2 * e; } }
    if (groomed && faceK < 1) lie = Math.max(lie, 1 + (1 - faceK) * 1.6); // на лице шерстка короткая и прижатая
    let ruff = 1; if (lp && rig.kind === 'cat') { const sd = Math.abs(lp.x); // кот: пушистые «бакенбарды» по бокам щёк и кисточки на кончиках ушей
      if (sd > .5 && lp.y < .15 && lp.y > -.62 && lp.z < .8) { ruff = 1 + Math.min(.85, (sd - .5) * 2.6) * Math.min(1, (lp.y + .62) * 3); lie = Math.min(lie, .75); }
      if (lp.y > 1.12) { ruff = 1 + Math.min(2.2, (lp.y - 1.12) * 9); lie = .6; } }
    let regK = 1; if (reg === 'body') { const d = Wp.clone().sub(headW); const f = d.dot(fwd); if (f > .05) regK *= 1 + Math.min(.35, f * 1.8); if (N.y > .5) regK *= 1.25; /* грудка и воротник — пышнее */ }
    if (reg === 'tail') { const tipK = .8 + Math.max(0, -P.z) * 2; regK *= Math.min(1.5, tipK); }
    const guard = groomed && faceK > .95 && r() < .12 ? 1 : 0; // ость: редкие волоски чуть длиннее и со светлым кончиком, под ними — густой подшёрсток
    const lenK = (.9 + r() * .15) * (near < 1.8 ? .45 + .55 * (near - 1) / .8 : 1) * faceK * furK * regK * ruff * (guard ? 1.32 : 1), ty = (r() - .5), tz = (r() - .5), vr = r();
    let gx = 0, gy = 0, gz = 0; if (src) { Gd.copy(Wp).sub(src); const gl0 = Gd.length(); if (gl0 > 1e-6) Gd.divideScalar(gl0); Gd.addScaledVector(DN, dnK); Nw.copy(N).transformDirection(o.matrixWorld); Gd.addScaledVector(Nw, -Gd.dot(Nw));
      if (Gd.lengthSq() > 1e-6) { Gd.applyMatrix3(Minv).normalize(); gx = Gd.x; gy = Gd.y; gz = Gd.z; } }
    if (guard) lie *= .8;
    // пряди: волоски в одной ячейке тянутся к общему центру
    const CELL = .035 / ws, cx = Math.floor(P.x / CELL), cy = Math.floor(P.y / CELL), cz = Math.floor(P.z / CELL);
    const h = global.MK.hash32(cx + ',' + cy + ',' + cz + o.uuid.slice(0, 2)) / 4294967296, h2 = global.MK.hash32(cz + ';' + cy + ';' + cx) / 4294967296;
    const ctr = new THREE.Vector3((cx + .5) * CELL, (cy + .5) * CELL, (cz + .5) * CELL); const pull = ctr.sub(P); pull.addScaledVector(N, -pull.dot(N)); if (pull.lengthSq() > 1e-9) pull.normalize();
    const tan1 = new THREE.Vector3().crossVectors(N, Math.abs(N.y) < .95 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0)).normalize(), tan2 = new THREE.Vector3().crossVectors(N, tan1);
    const tilt = pull.multiplyScalar(.07 * (.5 + h)).addScaledVector(tan1, (h - .5) * .14 + ty * .08).addScaledVector(tan2, (h2 - .5) * .14 + tz * .08);
    P.addScaledVector(N, .002 / ws);
    for (let k = 0; k < SEG; k++) for (const tt of [k / SEG, (k + 1) / SEG]) {
      aRoot.set([P.x, P.y, P.z], v * 3); aNorm.set([N.x, N.y, N.z], v * 3); aCol[v * 3] = cr; aCol[v * 3 + 1] = cg; aCol[v * 3 + 2] = cb; aTilt.set([tilt.x, tilt.y, tilt.z], v * 3); aUv.set([U, Vv], v * 2); aRnd.set([lenK, guard, tz, vr], v * 4); aGroom.set([gx, gy, gz, lie], v * 4); aT[v] = tt; v++; }
    made++;
  }
  if (!made) return;
  const geo = new THREE.BufferGeometry(); const n = v;
  geo.setAttribute('position', new THREE.BufferAttribute(aRoot.slice(0, n * 3), 3)); geo.setAttribute('aRoot', new THREE.BufferAttribute(aRoot.slice(0, n * 3), 3)); geo.setAttribute('aNorm', new THREE.BufferAttribute(aNorm.slice(0, n * 3), 3));
  geo.setAttribute('aUv', new THREE.BufferAttribute(aUv.slice(0, n * 2), 2)); geo.setAttribute('aRnd', new THREE.BufferAttribute(aRnd.slice(0, n * 4), 4)); geo.setAttribute('aT', new THREE.BufferAttribute(aT.slice(0, n), 1)); geo.setAttribute('aTilt', new THREE.BufferAttribute(aTilt.slice(0, n * 3), 3)); geo.setAttribute('aCol', new THREE.BufferAttribute(aCol.slice(0, n * 3), 3)); geo.setAttribute('aGroom', new THREE.BufferAttribute(aGroom.slice(0, n * 4), 4));
  geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 10);
  for (const k in geo.attributes) geo.attributes[k].onUpload(FREE_ARR); // копия шерсти в памяти страницы после отправки в видеокарту не нужна: у героя ~1.5 млн точек ≈ 150 МБ
  const m = strandMat(o.material); m.uniforms.uHasCol.value = vc ? 1 : 0; m.uniforms.uLen.value = L / ws; if (reg === 'hair') { m.uniforms.uNk.value = .22; m.uniforms.uCk.value = 1.0; m.uniforms.uGrav.value = .5; } else if (groomed) { m.uniforms.uNk.value = .5; m.uniforms.uCk.value = .8; m.uniforms.uGrav.value = .1; } /* шёрстка лежит по телу, а не торчит */ const ls = new THREE.LineSegments(geo, m); ls.frustumCulled = false; ls.userData.strands = true; ls.castShadow = false; o.add(ls);
  // базовая поверхность чуть темнее — это «подшёрсток» у корней
  { const src0 = o.material; o.material = src0.clone(); if (src0.onBeforeCompile) { o.material.onBeforeCompile = src0.onBeforeCompile; o.material.customProgramCacheKey = src0.customProgramCacheKey; } } o.material.color.multiplyScalar(rig.kind === 'chick' || reg === 'hair' ? 1 : .9); o.material.sheen = 0; if (rig.kind === 'chick') m.uniforms.uColor.value.multiplyScalar(.93);
}
// телосложение: худенький / обычный / пухленький / высокий / крепкий / кругленький
const BUILD_K = { // ширина, глубина, высота тела, длина и толщина ног и рук, голова
  slim:   { bx: .7, bz: .74, by: 1.1, legL: 1.6, legR: .78, armL: 1.3, armR: .78, head: .96 },
  normal: { bx: .86, bz: .88, by: 1.04, legL: 1.25, legR: .92, armL: 1.12, armR: .92, head: 1 },
  chubby: { bx: 1.06, bz: 1.08, by: .98, legL: .95, legR: 1.08, armL: .98, armR: 1.06, head: 1 },
  tall:   { bx: .74, bz: .78, by: 1.22, legL: 1.95, legR: .84, armL: 1.5, armR: .84, head: .92 },
  stocky: { bx: .98, bz: .94, by: 1.06, legL: 1.1, legR: 1.18, armL: 1.15, armR: 1.22, head: .95 },
  round:  { bx: 1, bz: 1, by: 1, legL: 1, legR: 1, armL: 1, armR: 1, head: 1 } };
function applyBuild(P, b, human, kind) {
  if (human) { const h = { slim: [.8, .85], chubby: [1.28, 1.12], stocky: [1.12, 1.15], tall: [.88, .9] }[b]; if (h) { P.torsoR *= h[0]; P.armR *= h[1]; P.legR *= h[1]; P.legX *= Math.max(.85, h[0] * .95); P.shX *= Math.max(.9, h[0] * .92); } return; }
  const K = BUILD_K[b] || BUILD_K.normal, o = Object.assign({}, P);
  P.bx = o.bx * K.bx; P.bz = o.bz * K.bz; P.by = o.by * K.by; P.legL = o.legL * K.legL; P.legR = o.legR * K.legR; P.armL = o.armL * K.armL; P.armR = o.armR * K.armR; P.head = o.head * K.head;
  const dLeg = (P.legL - o.legL) + (P.legR - o.legR) * 1.45;
  P.hip = o.hip + dLeg; P.bodyY = o.bodyY + dLeg + (P.by - o.by); P.shY = P.bodyY + (o.shY - o.bodyY) * (P.by / o.by);
  P.headY = P.bodyY + (o.headY - o.bodyY) + (P.by - o.by) * .9 + (P.head - o.head);
  P.shX = o.shX * K.bx + (P.armR - o.armR); P.legX = Math.max(P.legR * 1.15, o.legX * K.bx);
}
function buildRig0(spec) {
  const n = global.MK.normChar(spec), c = n.c, k = n.kind, human = n.human, adult = n.adult, O = spec.outfit || {};
  const R0 = new THREE.Group(); // корень: позиция
  const yaw = new THREE.Group(); R0.add(yaw);
  const rollG = new THREE.Group(); yaw.add(rollG);
  const pose = new THREE.Group(); rollG.add(pose);
  const rig = { root: R0, yaw, rollG, pose, kind: k, human, eyes: [], lids: [], brows: [], arms: [], legs: [], spec, n };
  const P = human ? (adult ? { hip: .8, legL: .62, bodyY: 1.08, head: .175, headY: 1.6, shY: 1.34, shX: .215, armL: .5, legX: .09, legR: .068, armR: .052, torsoR: .18, torsoL: .5 }
                           : { hip: .42, legL: .3, bodyY: .62, head: .235, headY: 1.0, shY: .8, shX: .165, armL: .27, legX: .072, legR: .057, armR: .044, torsoR: .145, torsoL: .3 })
                   : (adult ? { hip: .26, legL: .17, bodyY: .54, head: .31, headY: 1.08, shY: .74, shX: .3, armL: .2, legX: .14, legR: .085, armR: .068, bx: .34, by: .42, bz: .3 }
                            : { hip: .24, legL: .13, bodyY: .45, head: .34, headY: .98, shY: .64, shX: .27, armL: .16, legX: .13, legR: .075, armR: .06, bx: .32, by: .36, bz: .29 });
  applyBuild(P, (spec.build || (global.MKMaker ? global.MKMaker.defaultBuild(spec) : 'normal')), human, k); rig.build = spec.build;
  rig.P = P; const bodyC = human ? c.skin : c.body, pawC = human ? c.skin : (n.pattern.includes('socks') ? c.belly : c.body);
  const furMap = !human && n.pattern.includes('stripes') ? stripeTex(c.body, c.stripe, 7, 30, 92) : !human && n.pattern.includes('spots') ? spotTex(c.body, c.stripe, n.seed) : null;
  const headMap = !human && n.pattern.includes('stripes') ? stripeTex(c.body, c.stripe, 10, 4, 46) : null;
  const legC = O.overalls || O.pants || (human ? c.pants : null);
  // ноги
  if (human) buildHumanLegs(rig, pose, P, n, O, c);
  else for (const s of [-1, 1]) {
    const g = new THREE.Group(); g.position.set(s * P.legX, P.hip, 0); pose.add(g);
    const leg = mesh(G.cap(P.legR, P.legL), toon(legC || (human ? c.pants : c.body)), .06, g); leg.position.y = -P.legL / 2 - P.legR * .3;
    const foot = mesh(G.sph(P.legR * 1.35, 20, 14), toon(human ? (O.shoes || c.shoes) : (O.shoes || pawC)), .06, g); foot.position.set(0, -P.legL - P.legR * .6, P.legR * .5); foot.scale.set(1, .75, 1.3);
    if (!human && !O.shoes && global.MKSculpt && FUR_KINDS.has(k) && !FEATHER_KINDS.has(k)) { const R = P.legR * 1.35; for (const sx of [-1, 1]) { const gr = new THREE.Mesh(G.sph(1, 8, 6), toon(pawC)); gr.visible = false; gr.userData.groove = true; gr.position.set(sx * R * .3, foot.position.y + R * .12, foot.position.z + R * 1.2); gr.scale.set(R * .05, R * .32, R * .26); g.add(gr); } }
    rig.legs.push(g);
  }
  // тело
  const body = new THREE.Group(); body.position.y = P.bodyY; pose.add(body); rig.body = body;
  if (human) buildHumanTorso(rig, body, P, n, O, c);
  else {
    const b = mesh(G.sph(1, 40, 30), furMap ? toon(null, furMap) : toon(c.body), .04, body); b.scale.set(P.bx, P.by, P.bz);
    if (!n.pattern.includes('nobelly')) { const be = mesh(G.sph(1, 28, 20), toon(c.belly), 0, body); be.scale.set(P.bx * .62, P.by * .7, P.bz * .45); be.position.set(0, -.03, P.bz * .62); }
    const shell = (th0, th1, color, sc) => { const g = new THREE.SphereGeometry(1, 36, 20, 0, Math.PI * 2, th0, th1 - th0); const m = mesh(g, toon(color), .02, body); m.scale.set(P.bx * sc, P.by * sc, P.bz * sc); m.material = toon(color); return m; };
    if (O.shirt) shell(0, Math.PI * .62, O.shirt, 1.035);
    if (O.pants || O.overalls) shell(Math.PI * .5, Math.PI, O.overalls || O.pants, 1.04);
    if (O.skirt) { const sk = mesh(new THREE.CylinderGeometry(P.bx * .95, P.bx * 1.45, P.by * .7, 28, 1, true), toon(O.skirt), .03, body); sk.position.y = -P.by * .45; sk.material = sk.material.clone(); sk.material.side = THREE.DoubleSide; }
  }
  // одежда-детали (общие)
  const top = human ? P.torsoL * .5 + P.torsoR * .4 : P.by * .7, frontZ = human ? P.torsoR * .98 : P.bz * .98, wB = human ? P.torsoR : P.bx;
  if (O.overalls) { const bib = mesh(G.box(wB * .9, (human ? P.torsoL : P.by) * .55, .03), toon(O.overalls), .05, body); bib.position.set(0, -.02, frontZ + .005);
    for (const s of [-1, 1]) { const st = mesh(G.box(.035, top * 1.1, .03), toon(O.overalls), 0, body); st.position.set(s * wB * .4, top * .55, frontZ * .82); st.rotation.x = -.35; const bt = new THREE.Mesh(G.sph(.022, 10, 8), toon('#ffd23f')); bt.position.set(s * wB * .35, .1, frontZ + .025); body.add(bt); }
    const pk = mesh(G.box(wB * .35, .06, .02), toon(new THREE.Color(O.overalls).multiplyScalar(.8).getStyle()), 0, body); pk.position.set(0, .0, frontZ + .025); }
  if (O.apron) { const a = mesh(G.box(wB * 1.1, (human ? P.torsoL : P.by) * 1.1, .02), toon(O.apron), .04, body); a.position.set(0, -.08, frontZ + .01); a.rotation.x = .12; }
  if (O.vest) for (const s of [-1, 1]) { const v = mesh(G.box(wB * .55, (human ? P.torsoL : P.by) * .9, .03), toon(O.vest), .04, body); v.position.set(s * wB * .48, .02, frontZ * .9); v.rotation.y = s * .45; }
  if (O.tie) { const t = mesh(G.box(.05, .2, .02), toon(O.tie), .06, body); t.position.set(0, top * .45, frontZ + .02); }
  if (O.bowtie) for (const s of [-1, 1]) { const b = mesh(G.cone(.04, .08, 12), toon(O.bowtie), .06, body); b.rotation.z = s * Math.PI / 2; b.position.set(s * .045, top * .85, frontZ * .85); }
  if (O.cape) { const cp = mesh(G.cyl(wB * .9, wB * 1.7, (human ? P.torsoL + .5 : .75), 24, true), toon(O.cape), 0, body); cp.material.side = THREE.DoubleSide; cp.geometry = new THREE.CylinderGeometry(wB * .9, wB * 1.7, human ? P.torsoL + .5 : .75, 24, 1, true, Math.PI * .6, Math.PI * .8); cp.position.set(0, -.08, -.03); rig.cape = cp; }
  if (O.backpack) { const bp = mesh(G.box(wB * 1.0, .32, .16), toon(O.backpack), .05, body); bp.position.set(0, .05, -(human ? P.torsoR : P.bz) - .06); }
  if (O.pajamas) for (let i = 0; i < 8; i++) { const d = new THREE.Mesh(G.sph(.018, 8, 6), toon('#ffffff')); const a = i * .8; d.position.set(Math.sin(a) * wB, (i % 4) * .08 - .12, Math.cos(a) * wB * .98); body.add(d); }
  // руки
  if (human) buildHumanArms(rig, pose, P, n, O, c);
  else for (const s of [-1, 1]) {
    const g = new THREE.Group(); g.position.set(s * P.shX, P.shY, 0); pose.add(g);
    const sleeveC = human ? (O.shirt || c.shirt) : (O.shirt || c.body);
    const furry = FUR_KINDS.has(k) && !FEATHER_KINDS.has(k);   // у зверей лапа сужается от плеча к запястью — не «сосиска»
    const arm = furry ? mesh(G.cyl(P.armR * 1.14, P.armR * .8, P.armL * 1.04, 20), toon(sleeveC), .06, g) : mesh(G.cap(P.armR, P.armL), toon(sleeveC), .06, g); arm.position.y = -P.armL / 2 - P.armR * .3;
    if (furry) mesh(G.sph(P.armR * 1.16, 18, 12), toon(sleeveC), .06, g).position.y = -P.armR * .25;
    const hand = mesh(G.sph(P.armR * 1.25, 18, 12), toon(pawC), .06, g); hand.position.y = -P.armL - P.armR * .8;
    if (!human && global.MKSculpt && FUR_KINDS.has(k) && !FEATHER_KINDS.has(k)) { const r = P.armR * 1.25; for (const sx of [-1, 1]) { const gr = new THREE.Mesh(G.sph(1, 8, 6), toon(pawC)); gr.visible = false; gr.userData.groove = true; gr.position.set(sx * r * .3, hand.position.y - r * .78, r * .5); gr.scale.set(r * .05, r * .3, r * .32); g.add(gr); } }
    const anchor = new THREE.Object3D(); anchor.position.set(0, -P.armL - P.armR * 1.6, .06); g.add(anchor);
    g.userData.side = s; rig.arms.push(g); if (s > 0) rig.hand = anchor; else rig.handL = anchor;
  }
  // голова
  const head = new THREE.Group(); head.position.y = P.headY; pose.add(head); rig.head = head;
  const hr = P.head;
  if (human) buildHumanHead(rig, head, hr, n, c);
  else {
    const sk = mesh(G.sph(hr, 40, 30), headMap ? toon(null, headMap) : toon(c.body), .035, head); sk.scale.set(1.08, .94, 1); if (k === 'dog') sk.scale.set(1.02, .93, 1.06);
    if (k === 'cat') { sk.scale.set(1.04, .9, .97); /* кошачья голова: широкие скулы и щёки внизу, лоб площе — силуэт «скруглённый треугольник», а не шар */
      for (const s of [-1, 1]) { const ck = mesh(G.sph(1, 28, 20), toon(c.body), .035, head); ck.scale.set(hr * .5, hr * .42, hr * .5); ck.position.set(s * hr * .6, -hr * .24, hr * .26); }
      const fh = mesh(G.sph(1, 28, 20), headMap ? toon(null, headMap) : toon(c.body), .035, head); /* лоб — с полосками */ fh.scale.set(hr * .78, hr * .5, hr * .6); fh.position.set(0, hr * .3, hr * .32); }
    buildAnimalFace(head, hr, n, rig);
  }
  // глаза
  const frog = k === 'frog', owlE = k === 'owl';
  const eyeY = human ? hr * .08 : frog ? hr * .75 : hr * .18, eyeX = human ? hr * .36 : frog ? hr * .45 : k === 'dog' ? hr * .4 : hr * .38, eyeZ = hr * (human ? .88 : frog ? .45 : .8), eR = hr * (human ? .2 : frog ? .3 : owlE ? .3 : k === 'dog' ? .27 : .25); // у щенка глаза чуть крупнее и шире
  for (const s of [-1, 1]) {
    const g = new THREE.Group(); g.position.set(s * eyeX, eyeY, eyeZ); head.add(g);
    const catE = k === 'cat', iK = catE ? 1.12 : 1; // у кота радужка крупнее, но белок белый и виден
    const w = mesh(frontUV(G.sph(eR, 32, 24)), toon(null, scleraT()), .08, g); w.scale.set(1, 1.2, .6);
    const ir = new THREE.Mesh(frontUV(G.sph(eR * .68 * iK, 32, 24)), toon(null, irisT(c.eyes))); ir.position.z = eR * (catE ? .36 : .42); ir.scale.set(1, 1.15, .5); g.add(ir);
    const pu = new THREE.Mesh(G.sph(eR * (catE ? .4 : .38), 16, 12), basic('#16100c')); pu.position.z = eR * (catE ? .62 : .65); pu.scale.set(1, 1.15, .5); g.add(pu);
    const hl = new THREE.Mesh(G.sph(eR * .16, 10, 8), basic('#ffffff')); hl.position.set(-eR * .2, eR * .3, eR * .82); g.add(hl);
    if (MK3D.hq) { w.material = eyeGloss(scleraT(), .25); ir.material = eyeGloss(irisT(c.eyes), .2); pu.material = basic('#120c08'); const h2 = new THREE.Mesh(G.sph(eR * .07, 8, 6), basic('#ffffff')); h2.position.set(eR * .18, -eR * .12, eR * .84); g.add(h2);
      const cor = new THREE.Mesh(G.sph(eR * .72 * iK, 20, 14), new THREE.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: .12, roughness: .12, clearcoat: 1, clearcoatRoughness: .1, transmission: 0 })); cor.position.z = eR * (catE ? .4 : .46); cor.scale.set(1, 1.15, .55); g.add(cor); }
    const heart = makeHeart(eR * .7); heart.position.z = eR * .5; heart.visible = false; g.add(heart);
    const lid = new THREE.Mesh(new THREE.SphereGeometry(eR * 1.08, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), toon(bodyC)); lid.scale.set(1, 1.2, .62); g.add(lid);
    if (catE || k === 'dog') { lid.scale.set(1.04, 1.2, 1.0); /* веко накрывает и выпуклую радужку; у пса — те же «живые» глаза, что у кота */ lid.material = new THREE.MeshStandardMaterial({ color: new THREE.Color(bodyC).multiplyScalar(.9), roughness: .9 });
      if (MK3D.hq) w.material = new THREE.MeshPhysicalMaterial({ color: 0xffffff, emissive: 0x3a3836, roughness: .25, clearcoat: 1, clearcoatRoughness: .07 }); /* белок белый, не серый */ const lnC = new THREE.Color(c.stripe || c.body).multiplyScalar(.35).getStyle(); // тёмная «подводка» по краю века и снизу глаза
      const ln = new THREE.Mesh(new THREE.TorusGeometry(eR * 1.08, eR * .055, 8, 40, Math.PI), basic(lnC)); ln.rotation.x = Math.PI / 2; lid.add(ln);
      const lo = new THREE.Mesh(new THREE.TorusGeometry(eR * .99, eR * .045, 8, 40, Math.PI * .8), basic(lnC)); lo.rotation.z = Math.PI * 1.1; lo.scale.set(1.02, 1.22, 1); lo.position.z = -eR * .02; g.add(lo); g.userData.liner = lo; }
    const brow = new THREE.Mesh(G.cap(eR * .13, eR * .9), basic(human ? new THREE.Color(n.hair.color || c.hair).multiplyScalar(.7).getStyle() : new THREE.Color(c.body).multiplyScalar(.55).getStyle()));
    brow.rotation.z = Math.PI / 2; brow.position.set(0, eR * 1.55, eR * .2); g.add(brow);
    if (human && (spec.gender === 'f' || /(pigtails|long|ponytail|bun|bob)/.test((n.hair || {}).style || ''))) for (let q = 0; q < 3; q++) { const ls = new THREE.Mesh(G.cap(eR * .05, eR * .3, 2, 6), basic('#2a1a14')); ls.position.set((q - 1) * eR * .45 + s * eR * .15, eR * 1.12 - Math.abs(q - 1) * eR * .08, eR * .35); ls.rotation.z = (q - 1) * -.5 + s * .5; lid.add(ls); }
    rig.eyes.push({ g, ir, pu, heart, lid, brow, s, eR });
  }
  // щёки
  for (const s of [-1, 1]) { const ch = new THREE.Mesh(G.sph(hr * .13, 14, 10), new THREE.MeshBasicMaterial({ color: 0xff8fa0, transparent: true, opacity: .45 })); ch.position.set(s * hr * .62, -hr * .18, hr * .75); ch.scale.set(1, .6, .3); head.add(ch); rig.cheeks = (rig.cheeks || []).concat(ch); }
  // рот
  const mY = !human && rig.mouthAt ? hr * rig.mouthAt[0] : -hr * .42, mZ = !human && rig.mouthAt ? hr * rig.mouthAt[1] : hr * .9;
  const mouth = new THREE.Group(); mouth.position.set(0, mY, mZ); head.add(mouth); rig.mouth = mouth;
  rig.smile = new THREE.Mesh(G.tor(hr * .16, hr * .025, Math.PI), basic('#3a1d14')); rig.smile.rotation.z = Math.PI; mouth.add(rig.smile);
  rig.frown = new THREE.Mesh(G.tor(hr * .12, hr * .025, Math.PI), basic('#3a1d14')); rig.frown.position.y = -hr * .1; mouth.add(rig.frown);
  rig.open = new THREE.Group(); mouth.add(rig.open);
  const om = new THREE.Mesh(G.sph(hr * .17, 20, 14), basic('#6b1f24')); om.scale.set(1, 1, .35); rig.open.add(om);
  const tg = new THREE.Mesh(G.sph(hr * .1, 14, 10), basic('#f0788a')); tg.position.set(0, -hr * .07, hr * .03); tg.scale.set(1, .6, .4); rig.open.add(tg);
  // аксессуары
  { const before = new Set(); R0.traverse(o => before.add(o)); const accs = n.acc.map(a0 => typeof a0 === 'string' ? { type: a0 } : a0); if (k === 'dog' && !accs.some(a => a.type === 'scarf' || a.type === 'collar')) accs.push({ type: 'collar', color: '#d93a3a' }); // пёс — с ошейником и жетоном
    for (const a of accs) buildAcc(a, head, body, hr, rig, human); R0.traverse(o => { if (!before.has(o)) o.userData.noFur = true; }); }
  // особенности видов
  if (k === 'hedgehog') { const sm = toon(c.stripe); const add = (par, R, y, cnt, rows, zMax) => { for (let r = 0; r < rows; r++) for (let i = 0; i < cnt; i++) { const a = (i / cnt - .5) * Math.PI * 1.5, el = r / rows * 1.1 + .1; const sp = new THREE.Mesh(G.cone(R * .1, R * .45, 6), sm); const dir = new THREE.Vector3(Math.sin(a) * Math.cos(el), Math.sin(el) * .9 + .1, -Math.abs(Math.cos(a)) * Math.cos(el) - .2).normalize(); sp.position.copy(dir.clone().multiplyScalar(R * .95)).add(new THREE.Vector3(0, y, 0)); sp.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir); sp.castShadow = true; par.add(sp); } };
    add(body, P.bx * 1.05, 0, 9, 4); add(head, hr * 1.02, hr * .1, 9, 3); }
  if (k === 'lion') { const mm = toon(c.stripe); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; const b = mesh(G.sph(hr * .32, 14, 10), mm, .03, head); b.position.set(Math.cos(a) * hr * 1.0, Math.sin(a) * hr * .95, -hr * .2); } }
  if (k === 'owl' || k === 'bird' || k === 'duck' || k === 'chick' || k === 'dragon') { rig.arms.forEach(g => { g.children.forEach(ch => { if (ch.isMesh) ch.scale.set(1.5, 1.15, .45); }); }); }
  if (k === 'duck' || k === 'chick' || k === 'owl' || k === 'bird') rig.legs.forEach(g => g.children.forEach((ch, i) => { if (i === 1) ch.material = toon(c.nose); }));
  if (k === 'dragon') { for (let i = 0; i < 5; i++) { const sp = mesh(G.cone(.06, .16, 4), toon(c.stripe), .06, body); sp.position.set(0, P.by * (.75 - i * .32), -P.bz * (.75 + Math.sin(i / 4 * Math.PI) * .2)); sp.rotation.x = -.6 - i * .2; }
    for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(s * P.bx * .55, P.by * .4, -P.bz * .7); w.rotation.set(-.3, s * .6, s * .5); body.add(w); const m = mesh(G.sph(.3, 16, 10), toon(c.stripe), .03, w); m.scale.set(1.3, 1, .12); m.position.x = s * .25; rig.wings = (rig.wings || []).concat(w); } }
  if (k === 'robot') { body.children.forEach(ch => { if (ch.isMesh && ch.geometry.type === 'SphereGeometry') { ch.geometry = new THREE.BoxGeometry(2, 2, 2); ch.children.forEach(o => o.geometry = ch.geometry); } }); const pn = mesh(G.box(P.bx * .9, P.by * .6, .04), toon('#2a3442'), 0, body); pn.position.set(0, .02, P.bz + .02); for (let i = 0; i < 3; i++) { const l = new THREE.Mesh(G.sph(.025, 8, 6), basic(['#ff4d6d', '#ffd23f', '#4cc38a'][i])); l.position.set(-.08 + i * .08, .05, P.bz + .05); body.add(l); rig.leds = (rig.leds || []).concat(l); } }
  // хвост
  buildTail(pose, n, rig, P);
  // шкала
  const sc = n.size * (adult && human ? 1 : 1); R0.scale.setScalar(sc); rig.scale = sc; R0.updateMatrixWorld(true); rig.headH = new THREE.Vector3().setFromMatrixPosition(head.matrixWorld).y - R0.position.y; rig.headR = hr * sc;
  if (MK3D.hq) rig.blob = contactShadow(R0, human ? .45 : .6);
  return rig;
}
// ---------- живые глаза: радужка с волокнами, тёмный ободок, светлое кольцо у зрачка, тень от века; белок с мягкой тенью по краю ----------
function frontUV(geo) { const p = geo.attributes.position, uv = geo.attributes.uv; geo.computeBoundingSphere(); const r = geo.boundingSphere.radius; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / (2 * r) + .5, p.getY(i) / (2 * r) + .5); uv.needsUpdate = true; return geo; }
function irisT(c) { return ctex('iris' + c, 256, 256, (g) => { const C = new THREE.Color(c), hsl = {}; C.getHSL(hsl); const at = (l, s) => '#' + new THREE.Color().setHSL(hsl.h, Math.min(1, hsl.s * (s || 1)), Math.max(0, Math.min(1, l))).getHexString();
  const cx = 128, cy = 128, R = 92; g.fillStyle = at(hsl.l * .35); g.fillRect(0, 0, 256, 256);
  const gr = g.createRadialGradient(cx, cy, 6, cx, cy, R); gr.addColorStop(0, at(hsl.l * 1.25 + .12, .9)); gr.addColorStop(.38, at(hsl.l * 1.12 + .05)); gr.addColorStop(.7, at(hsl.l * .95, 1.1)); gr.addColorStop(.92, at(hsl.l * .6, 1.15)); gr.addColorStop(1, at(hsl.l * .28)); g.fillStyle = gr; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
  const r = rng(global.MK.hash32(c)); g.lineCap = 'round';
  for (let i = 0; i < 220; i++) { const a = i / 220 * Math.PI * 2 + (r() - .5) * .03, r0 = R * (.22 + r() * .12), r1 = R * (.62 + r() * .33), bend = (r() - .5) * .25; g.strokeStyle = r() < .5 ? 'rgba(255,255,255,' + (.06 + r() * .1) + ')' : 'rgba(0,0,0,' + (.06 + r() * .12) + ')'; g.lineWidth = .8 + r() * 1.6;
    g.beginPath(); g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.quadraticCurveTo(cx + Math.cos(a + bend) * (r0 + r1) / 2, cy + Math.sin(a + bend) * (r0 + r1) / 2, cx + Math.cos(a) * r1, cy + Math.sin(a) * r1); g.stroke(); }
  for (let i = 0; i < 26; i++) { const a = r() * Math.PI * 2, rr = R * (.45 + r() * .38); g.fillStyle = 'rgba(0,0,0,' + (.08 + r() * .1) + ')'; g.beginPath(); g.ellipse(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr, 2 + r() * 4, 1 + r() * 2, a, 0, 7); g.fill(); }
  const ring = g.createRadialGradient(cx, cy, R * .3, cx, cy, R * .48); ring.addColorStop(0, at(hsl.l * 1.3 + .15, .8) + 'cc'); ring.addColorStop(1, at(hsl.l * 1.3 + .15, .8) + '00'); g.fillStyle = ring; g.beginPath(); g.arc(cx, cy, R * .48, 0, 7); g.fill(); // светлое кольцо у зрачка
  g.lineWidth = 7; g.strokeStyle = at(hsl.l * .22) + 'dd'; g.beginPath(); g.arc(cx, cy, R - 3, 0, 7); g.stroke(); // тёмный ободок
  const sh = g.createLinearGradient(0, 0, 0, 190); sh.addColorStop(0, 'rgba(0,0,0,.45)'); sh.addColorStop(.45, 'rgba(0,0,0,.12)'); sh.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = sh; g.fillRect(0, 0, 256, 256); // тень от века сверху
}); }
function scleraT() { return ctex('sclera', 128, 128, (g) => { const gr = g.createRadialGradient(64, 64, 10, 64, 64, 64); gr.addColorStop(0, '#ffffff'); gr.addColorStop(.6, '#fbfaf8'); gr.addColorStop(.85, '#e9e6ec'); gr.addColorStop(1, '#cfcbd6'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const sh = g.createLinearGradient(0, 0, 0, 80); sh.addColorStop(0, 'rgba(90,80,100,.2)'); sh.addColorStop(1, 'rgba(90,80,100,0)'); g.fillStyle = sh; g.fillRect(0, 0, 128, 128); }); }
function eyeGloss(map, rough) { const k = 'eg' + map.uuid + rough; if (matCache[k]) return matCache[k]; return (matCache[k] = new THREE.MeshPhysicalMaterial({ color: 0xffffff, map, roughness: rough, clearcoat: 1, clearcoatRoughness: .07 })); }
function makeHeart(r) { const sh = new THREE.Shape(); sh.moveTo(0, -r * .9); sh.bezierCurveTo(-r * 1.4, -r * .1, -r * .6, r * 1.1, 0, r * .4); sh.bezierCurveTo(r * .6, r * 1.1, r * 1.4, -r * .1, 0, -r * .9); const g = new THREE.ExtrudeGeometry(sh, { depth: r * .2, bevelEnabled: false }); return new THREE.Mesh(g, basic('#e8344e')); }

// ---------- люди ----------
function cottonT(c) { return ctex('cot' + c, 128, 128, (g) => { g.fillStyle = c; g.fillRect(0, 0, 128, 128); const r = rng(31); for (let i = 0; i < 1600; i++) { g.fillStyle = r() < .5 ? 'rgba(0,0,0,.05)' : 'rgba(255,255,255,.06)'; g.fillRect(r() * 128, r() * 128, 1 + r() * 2, 1); } }, [4, 4]); }
function plaidT(c) { return ctex('plaid' + c, 256, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); const d = shadeC(c, .55), l = lightC(c, .5); g.globalAlpha = .55; g.fillStyle = d; for (let i = 0; i < 256; i += 64) { g.fillRect(i, 0, 22, 256); g.fillRect(0, i, 256, 22); } g.globalAlpha = .5; g.fillStyle = l; for (let i = 40; i < 256; i += 64) { g.fillRect(i, 0, 5, 256); g.fillRect(0, i, 256, 5); } g.globalAlpha = 1; }, [3, 2]); }
function dotsCloth(c) { return ctex('dc' + c, 128, 128, (g) => { g.fillStyle = c; g.fillRect(0, 0, 128, 128); g.fillStyle = '#ffffff'; for (let y = 8; y < 128; y += 32) for (let x = 8 + (y / 32 % 2) * 16; x < 128; x += 32) { g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); } }, [4, 3]); }
function clothM(c, O, top) { if (top && O.plaid) return toon(null, plaidT(c)); if (top && O.dots) return toon(null, dotsCloth(c)); if (top && O.stripe) return toon(null, stripeTex(c, O.stripe, 1, 0, 0)); return MK3D.hq ? toon(null, cottonT(c)) : toon(c); }
function shoe(par, P, c, kid) { const g = new THREE.Group(); par.add(g); const L = P.legR * (kid ? 2.5 : 2.7), W = P.legR * 1.45, H = P.legR * 1.05;
  const up = mesh(G.sph(1, 24, 16), toon(c), .05, g); up.scale.set(W, H, L); up.position.set(0, H * .55, L * .25);
  const so = mesh(G.sph(1, 24, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), toon('#f4f1ea'), .04, g); so.scale.set(W * 1.06, H * .45, L * 1.04); so.position.set(0, H * .5, L * .25);
  if (kid) { const t2 = mesh(G.sph(1, 16, 10), toon('#f4f1ea'), 0, g); t2.scale.set(W * .7, H * .5, L * .45); t2.position.set(0, H * .75, L * .78); } return g; }
function buildHumanLegs(rig, pose, P, n, O, c) {
  const kid = !n.adult, skirt = !!O.skirt && !O.pants, shorts = !!O.shorts, pc = O.overalls || O.pants || (skirt ? null : c.pants);
  for (const s of [-1, 1]) { const g = new THREE.Group(); g.position.set(s * P.legX, P.hip, 0); pose.add(g); const L = P.legL;
    if (pc && !shorts) { const lg = mesh(G.cap(P.legR * 1.05, L * .92), clothM(pc, O), .05, g); lg.position.y = -L / 2; const cf = mesh(G.cyl(P.legR * 1.18, P.legR * 1.12, L * .1, 16), clothM(pc, O), .04, g); cf.position.y = -L * .92; }
    else { const lg = mesh(G.cap(P.legR * .85, L * .9), toon(c.skin), .05, g); lg.position.y = -L / 2; if (pc) { const sh = mesh(G.cap(P.legR * 1.18, L * .38), clothM(pc, O), .05, g); sh.position.y = -L * .2; }
      const sk = mesh(G.cyl(P.legR * .95, P.legR * .92, L * .14, 16), toon(kid ? '#ffffff' : (skirt ? '#d8b8a8' : '#ffffff')), .04, g); sk.position.y = -L * .9; }
    const sh = shoe(g, P, O.shoes || c.shoes, kid); sh.position.y = -L - P.legR * .6; rig.legs.push(g); } }
function buildHumanTorso(rig, body, P, n, O, c) {
  const R0 = P.torsoR, L = P.torsoL, kid = !n.adult, male = n.spec.gender !== 'f', shirt = O.shirt || c.shirt;
  const ch = male && !kid ? 1.12 : 1, wa = kid ? .96 : male ? .9 : .78, hp = kid ? .98 : male ? .95 : 1.08;
  const prof = [[R0 * hp * .98, -L * .52], [R0 * hp, -L * .4], [R0 * wa, -L * .1], [R0 * ch, L * .22], [R0 * ch * .95, L * .38], [R0 * .7, L * .5], [R0 * .36, L * .56], [R0 * .3, L * .6]];
  const tor = mesh(lathe(prof, 32), clothM(shirt, O, true), .045, body); tor.scale.z = .78;
  const neck = mesh(G.cyl(R0 * .32, R0 * .36, L * .24, 16), toon(c.skin), .04, body); neck.position.y = L * .62;
  const col = mesh(G.tor(R0 * .38, R0 * .07, 10, 28), toon(shadeC(shirt, .88)), .03, body); col.rotation.x = Math.PI / 2; col.position.y = L * .56; col.scale.z = .85;
  if (!kid && male && !O.overalls && !O.suit) for (let i = 0; i < 3; i++) { const b = mesh(G.sph(R0 * .045, 10, 8), toon(shadeC(shirt, .7)), 0, body); b.position.set(0, L * (.3 - i * .2), R0 * ch * .8); b.scale.z = .5; }
  const pc = O.overalls || O.pants;
  if (pc && !O.skirt) { const pp = [[0, -L * .62], [R0 * hp * 1.01, -L * .6], [R0 * hp * 1.03, -L * .48], [R0 * wa * 1.03, -L * .2], [0, -L * .2]]; const pt = mesh(lathe(pp, 32), clothM(pc, O), .04, body); pt.scale.z = .8;
    if (!O.overalls) { const bl = mesh(G.tor(R0 * wa * 1.03, R0 * .05, 8, 32), toon('#3a2a20'), 0, body); bl.rotation.x = Math.PI / 2; bl.position.y = -L * .22; bl.scale.y = .8; const bk = mesh(G.box(R0 * .2, R0 * .14, R0 * .05), toon('#d8b03a'), 0, body); bk.position.set(0, -L * .22, R0 * wa * .82); } }
  if (O.skirt) { const sl = kid ? L * .62 : L * .95, flare = kid ? 1.75 : 1.5, N = 40, prof2 = [[R0 * hp * flare, -L * .12 - sl], [R0 * hp * 1.08, -L * .4], [R0 * wa * 1.02, -L * .12]];
    const geo = lathe(prof2, N * 2); const pa = geo.attributes.position; for (let i = 0; i < pa.count; i++) { const y = pa.getY(i); if (y < -L * .12 - sl * .9) { const a = Math.atan2(pa.getZ(i), pa.getX(i)); const k = 1 + Math.sin(a * 9) * .05; pa.setX(i, pa.getX(i) * k); pa.setZ(i, pa.getZ(i) * k); pa.setY(i, y + Math.cos(a * 9) * .01); } } geo.computeVertexNormals();
    const sk = mesh(geo, clothM(O.skirt, O, O.skirt === shirt), .035, body); sk.material = sk.material.clone(); sk.material.side = THREE.DoubleSide; sk.scale.z = .85; }
}
function buildHumanArms(rig, pose, P, n, O, c) {
  const kid = !n.adult, shirt = O.shirt || c.shirt, shortSl = kid && !O.suit && !O.pajamas;
  for (const s of [-1, 1]) { const g = new THREE.Group(); g.position.set(s * P.shX, P.shY, 0); pose.add(g); const L = P.armL;
    const sl = mesh(G.cap(P.armR * 1.25, shortSl ? L * .3 : L * .82), clothM(shirt, O, true), .05, g); sl.position.y = shortSl ? -L * .2 : -L * .45;
    if (shortSl) { const fa = mesh(G.cap(P.armR * .9, L * .72), toon(c.skin), .05, g); fa.position.y = -L * .58; }
    else { const cf = mesh(G.cyl(P.armR * 1.28, P.armR * 1.3, L * .08, 14), toon(shadeC(shirt, .88)), .04, g); cf.position.y = -L * .9; }
    const hand = new THREE.Group(); hand.position.y = -L - P.armR * .6; g.add(hand);
    const palm = mesh(G.sph(P.armR * 1.25, 18, 14), toon(c.skin), .05, hand); palm.scale.set(.85, 1.15, .65);
    const th = mesh(G.cap(P.armR * .38, P.armR * .7), toon(c.skin), .05, hand); th.position.set(-s * P.armR * .7, P.armR * .25, P.armR * .45); th.rotation.set(-.5, 0, s * .8);
    const anchor = new THREE.Object3D(); anchor.position.set(0, -L - P.armR * 1.6, .06); g.add(anchor);
    g.userData.side = s; rig.arms.push(g); if (s > 0) rig.hand = anchor; else rig.handL = anchor; } }
function hairM(cl) { return MK3D.hq ? toon(null, ctex('hairT' + cl, 64, 256, (g) => { g.fillStyle = cl; g.fillRect(0, 0, 64, 256); const r = rng(5); for (let i = 0; i < 90; i++) { g.strokeStyle = r() < .5 ? shadeC(cl, .78) : lightC(cl, .18); g.globalAlpha = .5; g.lineWidth = 1 + r() * 2; const x = r() * 64; g.beginPath(); g.moveTo(x, 0); g.lineTo(x + (r() - .5) * 8, 256); g.stroke(); } g.globalAlpha = 1; }, [6, 1])) : toon(cl); }
function buildHumanHead(rig, head, hr, n, c) {
  const kid = !n.adult, male = n.spec.gender !== 'f';
  const sk = mesh(G.sph(hr, 40, 32), toon(c.skin), .035, head); sk.scale.set(kid ? 1 : .9, kid ? .98 : 1.1, kid ? .97 : .95);
  if (!kid) { const jw = mesh(G.sph(hr * .78, 28, 20), toon(c.skin), 0, head); jw.position.set(0, -hr * .38, hr * .12); jw.scale.set(male ? 1 : .9, .8, .9); }
  for (const s of [-1, 1]) { const e = new THREE.Group(); e.position.set(s * hr * (kid ? .97 : .88), -hr * .05, -hr * .02); e.rotation.y = s * .3; head.add(e);
    const o = mesh(G.sph(hr * .17, 16, 12), toon(c.skin), .06, e); o.scale.set(.45, 1, .75); const i = mesh(G.sph(hr * .1, 12, 8), toon(shadeC(c.skin, .85)), 0, e); i.position.x = s * hr * .03; i.scale.set(.3, .8, .6); }
  const ns = mesh(lathe([[0, 0], [hr * .085, hr * .02], [hr * .1, hr * .08], [hr * .06, hr * .16], [0, hr * .2]], 16), toon(shadeC(c.skin, .96)), .04, head); ns.rotation.x = Math.PI / 2 + .25; ns.position.set(0, -hr * .14, hr * (kid ? .9 : .86)); ns.scale.set(kid ? .9 : 1, kid ? .8 : 1.15, 1);
  buildHair2(head, hr, n, rig);
}
function buildHair2(head, hr, n, rig) {
  const h = n.hair || {}, st = h.style || 'short', cl = h.color || (n.old ? '#d9d9de' : n.c.hair), m = hairM(cl), kid = !n.adult, male = n.spec.gender !== 'f';
  const H = (geo, par, ol) => { const x = mesh(geo, m, ol == null ? .03 : ol, par || head); x.userData.hair = true; return x; };
  if (st === 'bald') { if (n.old) for (const s of [-1, 1]) { const p = H(G.sph(hr * .32, 16, 12)); p.position.set(s * hr * .82, hr * .05, -hr * .25); p.scale.set(.6, 1, 1.2); } return; }
  // «шапочка» волос: спереди линия роста выше, сзади ниже
  const capG = new THREE.Group(); head.add(capG); if (!kid) capG.scale.set(.9 * 1.02, 1.1 * 1.02, .95 * 1.02); else capG.scale.set(1.01, 1.0, 1.0);
  const cap = H(new THREE.SphereGeometry(hr * 1.05, 48, 24, 0, Math.PI * 2, 0, Math.PI * (st === 'short' && male ? .52 : .58)), capG); cap.rotation.x = -.42; cap.position.set(0, hr * .02, -hr * .04);
  // чёлка — несколько прядей
  const nl = st === 'short' && male ? 5 : 6; for (let i = 0; i < nl; i++) { const t = i / (nl - 1) - .5, a = t * 1.9;
    const lk = H(lathe([[0, 0], [hr * .09, hr * .05], [hr * .1, hr * .2], [hr * .05, hr * .34], [0, hr * .4]], 10), head, .02); lk.position.set(Math.sin(a) * hr * .92, hr * .58 - Math.abs(t) * hr * .1, Math.cos(a) * hr * .78);
    lk.rotation.set(Math.PI - .5 + Math.abs(t) * .2, a, -t * 1.2 + (male ? .35 : -.15)); lk.scale.set(1, male ? .75 : .9, .45); }
  if (st === 'short' && male) for (let i = 0; i < 5; i++) { const a = (i - 2) * .5; const tf = H(G.cone(hr * .12, hr * .32, 10), head, .02); tf.position.set(Math.sin(a) * hr * .45, hr * 1.0, Math.cos(a) * hr * .2 - hr * .1); tf.rotation.set(-.6, 0, -a * .7); }
  const curtain = (len, back) => { const g = new THREE.CylinderGeometry(hr * 1.02, hr * 1.18, len, 40, 6, true, back ? Math.PI * .55 : -Math.PI * .45, back ? Math.PI * .9 : Math.PI * 1.9); const x = H(g, head, .02); x.material = x.material.clone(); x.material.side = THREE.DoubleSide; x.position.set(0, -len / 2 + hr * .15, -hr * .06); return x; };
  if (st === 'long' || st === 'bob') { const len = st === 'bob' ? hr * 1.05 : hr * (kid ? 1.9 : 2.3); curtain(len, true);
    for (const s of [-1, 1]) { const sl = H(G.cap(hr * .16, len * .7), head, .02); sl.position.set(s * hr * .95, -len * .3 + hr * .1, hr * .25); sl.scale.set(.7, 1, .9); sl.rotation.z = s * .08; }
    const end = H(G.sph(hr * 1.12, 32, 12, 0, Math.PI * 2, Math.PI * .5, Math.PI * .5), head, .02); end.position.set(0, -len + hr * .2, -hr * .1); end.scale.set(1, .3, .78); }
  if (st === 'pigtails') for (const s of [-1, 1]) { const b = new THREE.Group(); b.position.set(s * hr * 1.0, hr * .1, -hr * .25); b.rotation.z = s * .5; head.add(b);
    const band = mesh(G.tor(hr * .1, hr * .04, 8, 16), toon('#ff4d6d'), .03, b); band.rotation.y = Math.PI / 2;
    for (let i = 0; i < 4; i++) { const p = H(G.sph(hr * (.2 - i * .03), 16, 12), b); p.position.set(s * hr * .05, -hr * (.14 + i * .2), 0); p.scale.set(.85, 1.15, .85); } }
  if (st === 'ponytail') { const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(0, hr * .55, -hr * .85), new THREE.Vector3(0, hr * .3, -hr * 1.3), new THREE.Vector3(0, -hr * .3, -hr * 1.35), new THREE.Vector3(0, -hr * .9, -hr * 1.15)]);
    H(taperTube(cv, 24, t => hr * (.2 - t * .14 + Math.sin(t * Math.PI) * .07), 12), head, .02); const band = mesh(G.tor(hr * .14, hr * .045, 8, 16), toon('#ff4d6d'), .03, head); band.position.set(0, hr * .5, -hr * .92); band.rotation.x = .7; }
  if (st === 'bun') { const b = H(G.sph(hr * .36, 24, 16)); b.position.set(0, hr * (n.old ? .85 : 1.0), -hr * .45); const band = mesh(G.tor(hr * .27, hr * .04, 8, 20), toon(n.old ? '#8a6a8a' : '#ff4d6d'), 0, head); band.position.set(0, hr * (n.old ? .78 : .9), -hr * .38); band.rotation.x = -1.1; }
  if (st === 'curly') for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, el = .2 + (i % 3) * .35; const p = H(G.sph(hr * .26, 14, 10)); p.position.set(Math.cos(a) * Math.cos(el) * hr, hr * .35 + Math.sin(el) * hr * .7, Math.sin(a) * Math.cos(el) * hr * .9 - hr * .08); }
  for (const a0 of n.acc) { const a = typeof a0 === 'string' ? { type: a0 } : a0;
    if (a.type === 'beard') { const bd = H(new THREE.SphereGeometry(hr * 1.0, 40, 16, Math.PI / 2 - Math.PI * .5, Math.PI, Math.PI * .63, Math.PI * .3)); bd.position.set(0, -hr * .02, hr * .04); bd.scale.set(kid ? 1 : .94, 1.15, 1.02); bd.material = bd.material.clone(); bd.material.side = THREE.DoubleSide;
      for (const s of [-1, 1]) { const sb = H(G.cap(hr * .13, hr * .42, 4, 10)); sb.position.set(s * hr * .74, -hr * .28, hr * .2); sb.rotation.set(.15, 0, -s * .25); }
      const ch = H(G.sph(hr * .3, 20, 14)); ch.position.set(0, -hr * .78, hr * .48); ch.scale.set(1.25, .85, .8); }
    if (a.type === 'beard' || a.type === 'mustache') for (const s of [-1, 1]) { const ms = H(G.cap(hr * .07, hr * .22, 4, 8)); ms.position.set(s * hr * .14, -hr * .3, hr * .9); ms.rotation.z = s * (Math.PI / 2 - .35); } }
}
function buildHair(head, hr, n) {
  const h = n.hair || {}, cl = h.color || (n.old ? '#d9d9d9' : n.c.hair), m = toon(cl), st = h.style || 'short';
  if (st === 'bald') { if (n.old) for (const s of [-1, 1]) { const p = mesh(G.sph(hr * .3, 14, 10), m, .05, head); p.position.set(s * hr * .85, hr * .1, -hr * .1); } return; }
  const capG = new THREE.SphereGeometry(hr * 1.06, 32, 16, 0, Math.PI * 2, 0, Math.PI * .45); const cap = mesh(capG, m, .03, head); cap.rotation.x = -.25; cap.position.z = -hr * .05;
  if (st === 'long') { const b = mesh(G.sph(hr * 1.05, 24, 16), m, .03, head); b.scale.set(1, 1.3, .7); b.position.set(0, -hr * .35, -hr * .35); }
  if (st === 'pigtails') for (const s of [-1, 1]) { const p = mesh(G.sph(hr * .32, 16, 12), m, .05, head); p.position.set(s * hr * 1.1, -hr * .05, -hr * .1); p.scale.set(.9, 1.2, .9); }
  if (st === 'bun') { const b = mesh(G.sph(hr * .35, 16, 12), m, .05, head); b.position.set(0, hr * 1.05, -hr * .3); }
  if (st === 'curly') for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; const p = mesh(G.sph(hr * .28, 12, 10), m, .04, head); p.position.set(Math.cos(a) * hr * .75, hr * .65 + Math.sin(a * 3) * hr * .08, Math.sin(a) * hr * .6 - hr * .1); }
}
function buildAnimalFace(head, hr, n, rig) {
  const c = n.c, k = n.kind;
  const ears = [];
  for (const s of [-1, 1]) {
    const e = new THREE.Group(); head.add(e); ears.push(e); e.userData.furK = .35;
    if (k === 'cat' || k === 'fox') { const big = k === 'fox' ? 1.3 : 1; e.position.set(s * hr * .58, hr * .72, 0); e.rotation.z = -s * .35;
      mesh(G.cone(hr * .34 * big, hr * .7 * big, 24), toon(c.body), .05, e).position.y = hr * .22 * big;
      const i = new THREE.Mesh(G.cone(hr * .2 * big, hr * .45 * big, 20), toon(k === 'fox' ? '#2b1d16' : c.inner)); i.position.set(0, hr * .18 * big, hr * .1); e.add(i); i.userData.carve = true; }
    else if (k === 'bear') { e.position.set(s * hr * .7, hr * .72, 0); mesh(G.sph(hr * .28, 20, 14), toon(c.body), .05, e); const i = new THREE.Mesh(G.sph(hr * .16, 16, 12), toon(c.inner)); i.position.z = hr * .14; i.scale.z = .5; e.add(i); }
    else if (k === 'mouse') { e.position.set(s * hr * .82, hr * .62, -hr * .05); const d = mesh(G.cyl(hr * .45, hr * .45, hr * .08, 28), toon(c.body), .04, e); d.rotation.x = Math.PI / 2; const i = new THREE.Mesh(G.cyl(hr * .3, hr * .3, hr * .09, 24), toon(c.inner)); i.rotation.x = Math.PI / 2; i.position.z = hr * .01; e.add(i); }
    else if (k === 'rabbit') { e.position.set(s * hr * .3, hr * .8, -hr * .05); e.rotation.z = -s * .12; mesh(G.cap(hr * .18, hr * 1.0), toon(c.body), .05, e).position.y = hr * .55; const i = new THREE.Mesh(G.cap(hr * .09, hr * .8), toon(c.inner)); i.position.set(0, hr * .55, hr * .1); e.add(i); }
    else if (k === 'dog') { // висячие уши щенка: из-под макушки вниз вдоль щёк, плоские, темнее шерсти — главное, что делает пса псом
      const lum = new THREE.Color(c.body).getHSL({}).l, ec = '#' + new THREE.Color(c.body).multiplyScalar(lum > .6 ? .42 : lum > .3 ? .26 : .5).getHexString(); // уши заметно темнее (как у хаски/бигля); яркость здесь — в линейных цветах
      e.position.set(s * hr * .8, hr * .52, -hr * .1); e.rotation.set(.1, -s * .4, 0); e.userData.furK = .26; // корень у макушки, под краем кепки; ухо чуть развёрнуто к зрителю; шерсть на ухе короткая, гладкая
      const rt = mesh(G.sph(1, 20, 14), toon(ec), .05, e); rt.scale.set(hr * .15, hr * .14, hr * .27); // складка — ухо «переламывается» и падает вниз
      const up = mesh(G.sph(1, 26, 20), toon(ec), .05, e); up.scale.set(hr * .075, hr * .32, hr * .33); up.position.set(s * hr * .24, -hr * .22, hr * .02); up.rotation.z = s * .72; // широкая верхняя часть уха
      const lo = mesh(G.sph(1, 22, 16), toon(ec), .05, e); lo.scale.set(hr * .07, hr * .3, hr * .27); lo.position.set(s * hr * .44, -hr * .62, hr * .03); lo.rotation.z = s * .38; } // нижняя — уже, кончик скруглён, висит у щеки
    else if (k === 'pig') { e.position.set(s * hr * .6, hr * .72, hr * .05); e.rotation.set(.6, 0, -s * .4); mesh(G.cone(hr * .25, hr * .4, 4), toon(c.body), .05, e); }
    else if (k === 'hedgehog' || k === 'lion' || k === 'squirrel') { e.position.set(s * hr * .62, hr * .7, hr * .1); mesh(G.sph(hr * .17, 14, 10), toon(c.body), .06, e); if (k === 'squirrel') { const tf = mesh(G.cone(hr * .14, hr * .35, 12), toon(c.inner), .06, e); tf.position.y = hr * .2; } }
    else if (k === 'wolf') { const big = 1.15; e.position.set(s * hr * .55, hr * .74, 0); e.rotation.z = -s * .3; mesh(G.cone(hr * .3 * big, hr * .62 * big, 24), toon(c.body), .05, e).position.y = hr * .2; const i = new THREE.Mesh(G.cone(hr * .17, hr * .4, 20), toon(c.inner)); i.position.set(0, hr * .16, hr * .09); e.add(i); }
    else if (k === 'owl') { e.position.set(s * hr * .55, hr * .78, 0); e.rotation.z = -s * .4; mesh(G.cone(hr * .14, hr * .38, 12), toon(c.inner), .06, e).position.y = hr * .12; }
    else if (k === 'elephant') { e.position.set(s * hr * .95, hr * .05, -hr * .1); e.rotation.y = s * .4; const d = mesh(G.sph(hr * .62, 24, 16), toon(c.body), .03, e); d.scale.set(.25, 1, 1.05); const i = new THREE.Mesh(G.sph(hr * .48, 20, 14), toon(c.inner)); i.scale.set(.2, .9, .9); i.position.x = s * .02; e.add(i); }
    else if (k === 'cow') { e.position.set(s * hr * .92, hr * .35, 0); e.rotation.z = s * .5; const m = mesh(G.sph(hr * .2, 16, 12), toon(c.body), .05, e); m.scale.set(1.6, .6, .7); const h2 = mesh(G.cone(hr * .08, hr * .3, 12), toon('#f2eadf'), .08, head); h2.position.set(s * hr * .38, hr * .95, 0); h2.rotation.z = -s * .4; }
    else if (k === 'dragon') { const h2 = mesh(G.cone(hr * .1, hr * .45, 12), toon(c.stripe), .07, head); h2.position.set(s * hr * .4, hr * .95, -hr * .1); h2.rotation.set(-.4, 0, -s * .25); e.position.set(s * hr * .85, hr * .3, 0); const f = mesh(G.cone(hr * .14, hr * .3, 4), toon(c.body), .06, e); f.rotation.z = -s * Math.PI / 2; }
    else if (k === 'robot') { if (s > 0) { const an = mesh(G.cyl(.015, .015, hr * .5, 6), toon('#6a7a8a'), .08, head); an.position.y = hr * 1.15; const b = mesh(G.sph(hr * .1, 12, 10), toon(c.inner), .08, head); b.position.y = hr * 1.42; rig.antenna = b; } e.position.set(s * hr * 1.0, 0, 0); const d = mesh(G.cyl(hr * .2, hr * .2, hr * .15, 16), toon('#6a7a8a'), .05, e); d.rotation.z = Math.PI / 2; }
  }
  rig.ears = ears;
  // морда
  const nose = (cc, r, y, z) => { const sm = noseMesh(k, cc, r); if (sm) { sm.position.set(0, y, z); sm.rotation.x = -.12; head.add(sm); rig.noseM = sm; return sm; } const m = mesh(G.sph(r, 16, 12), toon(cc), .1, head); m.position.set(0, y, z); m.scale.set(1.3, .9, .8); return m; };
  const ell = (cc, x, y, z, rx, ry, rz) => { const m = mesh(G.sph(1, 28, 20), toon(cc), 0, head); m.position.set(x * hr, y * hr, z * hr); m.scale.set(rx * hr, ry * hr, rz * hr); return m; };
  const SN = { // [переносица, морда, подушечки, подбородок, нос(y,z,r), рот(y,z), рот: 0 «:3» / 1 улыбка]
    cat:    { br: [0, -.03, .78, .15, .22, .3], mz: [0, -.27, .84, .36, .25, .38, 'body'], pd: [.155, -.31, 1.03, .19, .16, .16], ch: [0, -.47, .9, .16, .1, .13], no: [-.14, 1.2, .085], mo: [-.355, 1.15], mk: 0 },
    rabbit: { br: [0, -.03, .76, .16, .22, .27], mz: [0, -.26, .8, .34, .24, .33, 'body'], pd: [.16, -.3, .96, .21, .18, .17], ch: [0, -.46, .86, .15, .1, .12], no: [-.13, 1.12, .07], mo: [-.34, 1.08], mk: 0 },
    mouse:  { br: null, mz: [0, -.15, .88, .3, .25, .5, 'body'], pd: [.1, -.24, 1.18, .13, .11, .13], ch: [0, -.36, 1.06, .1, .07, .1], no: [-.13, 1.39, .075], mo: [-.305, 1.2], mk: 0 },
    dog:    { br: [0, .02, .98, .2, .19, .52], mz: [0, -.23, 1.08, .33, .25, .6, 'belly'], pd: [.14, -.31, 1.38, .19, .15, .2], ch: [0, -.47, 1.22, .16, .09, .18], no: [-.05, 1.68, .18], mo: [-.41, 1.52], mk: 1 }, // щенок: настоящая морда вперёд, переход от лба, нос большой на самом кончике
    bear:   { br: [0, -.02, .78, .17, .2, .28], mz: [0, -.28, .86, .36, .27, .38, 'belly'], pd: [.13, -.34, 1.03, .18, .14, .15], ch: [0, -.48, .93, .15, .09, .13], no: [-.15, 1.2, .13], mo: [-.41, 1.12], mk: 1 } };
  const sn = SN[k];
  if (sn) { const mc = sn.mz[6] === 'belly' ? c.belly : c.body;
    if (sn.br) ell(k === 'dog' ? c.belly : c.body, ...sn.br); ell(mc, ...sn.mz.slice(0, 6));
    if (k === 'dog') { const bl = ell(c.belly, 0, .34, .97, .095, .36, .2); bl.rotation.x = -.42; bl.userData.paint = true; } // белая «проточина» от морды вверх между глаз — как у колли и хаски for (const s of [-1, 1]) ell(c.belly, s * sn.pd[0], ...sn.pd.slice(1)); ell(c.belly, ...sn.ch);
    nose(c.nose, hr * sn.no[2], hr * sn.no[0], hr * sn.no[1]); rig.mouthAt = sn.mo; rig.mouthKind = sn.mk; rig.noseY = sn.no[0] - sn.no[2] * .8; rig.muzzle = { c: [0, (sn.mz[1] + sn.ch[1]) / 2, sn.mz[2] + .04], r: [sn.mz[3] + .05, (sn.mz[1] - sn.ch[1]) / 2 + sn.ch[4] + .07, sn.mz[5] + .06] }; if (k === 'cat' || k === 'mouse' || k === 'rabbit') rig.padAt = [sn.pd[0] + sn.pd[3] * .3, sn.pd[1] + .02]; }
  if (k === 'fox') { const sn = mesh(G.cone(hr * .38, hr * .55, 24), toon(c.belly), .04, head); sn.rotation.x = Math.PI / 2; sn.position.set(0, -hr * .25, hr * 1.0); nose(c.nose, hr * .1, -hr * .25, hr * 1.27); }
  if (k === 'pig') { const sn = mesh(G.cyl(hr * .3, hr * .32, hr * .25, 24), toon(c.nose), .05, head); sn.rotation.x = Math.PI / 2; sn.position.set(0, -hr * .22, hr * 1.02); for (const s of [-1, 1]) { const ns = new THREE.Mesh(G.sph(hr * .07, 10, 8), basic('#7a3040')); ns.position.set(s * hr * .11, -hr * .22, hr * 1.15); ns.scale.z = .4; head.add(ns); } }
  if (k === 'hedgehog') { const sn = mesh(G.cone(hr * .3, hr * .55, 20), toon(c.belly), .04, head); sn.rotation.x = Math.PI / 2; sn.position.set(0, -hr * .25, hr * .95); nose(c.nose, hr * .1, -hr * .25, hr * 1.22); }
  if (k === 'wolf') { const sn = mesh(G.cone(hr * .36, hr * .55, 24), toon(c.belly), .04, head); sn.rotation.x = Math.PI / 2; sn.position.set(0, -hr * .28, hr * 1.0); nose(c.nose, hr * .11, -hr * .27, hr * 1.27); }
  if (k === 'lion' || k === 'squirrel') { const sn = mesh(G.sph(hr * .38, 24, 16), toon(c.belly), .04, head); sn.position.set(0, -hr * .3, hr * .78); sn.scale.set(1, .7, .7); nose(c.nose, hr * .1, -hr * .14, hr * 1.04); }
  if (k === 'cow') { const sn = mesh(G.sph(hr * .48, 24, 16), toon(c.nose), .04, head); sn.position.set(0, -hr * .35, hr * .78); sn.scale.set(1.1, .7, .7); for (const s of [-1, 1]) { const ns = new THREE.Mesh(G.sph(hr * .06, 10, 8), basic('#7a3040')); ns.position.set(s * hr * .15, -hr * .3, hr * 1.1); head.add(ns); } }
  if (k === 'owl' || k === 'bird' || k === 'chick') { const b = mesh(G.cone(hr * .14, hr * .32, 12), toon(c.nose), .06, head); b.rotation.x = k === 'owl' ? Math.PI * .85 : Math.PI / 2; b.position.set(0, -hr * .12, hr * 1.02); }
  if (k === 'duck') { const b = mesh(G.sph(hr * .32, 20, 12), toon(c.nose), .05, head); b.scale.set(1.1, .32, 1.1); b.position.set(0, -hr * .2, hr * .95); }
  if (k === 'frog') { rig.wideMouth = true; for (const s of [-1, 1]) { const n2 = new THREE.Mesh(G.sph(hr * .04, 8, 6), basic('#2f6a20')); n2.position.set(s * hr * .1, -hr * .05, hr * .97); head.add(n2); } }
  if (k === 'elephant') { const pts = [new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, -hr * .25, hr * .25), new THREE.Vector3(0, -hr * .65, hr * .35), new THREE.Vector3(0, -hr * .85, hr * .55)]; const tr = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 20, hr * .14, 12), toon(c.body), .04, head); tr.position.set(0, -hr * .15, hr * .78); rig.trunk = tr; }
  if (k === 'dragon') { const sn = mesh(G.sph(hr * .45, 24, 16), toon(c.body), .04, head); sn.position.set(0, -hr * .28, hr * .72); sn.scale.set(1, .7, .9); for (const s of [-1, 1]) { const ns = new THREE.Mesh(G.sph(hr * .06, 10, 8), basic('#1f4a18')); ns.position.set(s * hr * .14, -hr * .2, hr * 1.1); head.add(ns); } }
  if (k === 'robot') { const vis = mesh(G.box(hr * 1.4, hr * .55, .05), toon('#2a3442'), 0, head); vis.position.set(0, hr * .12, hr * .93); }
  if (k === 'cat' || k === 'mouse' || k === 'rabbit') { const ms = k === 'mouse', sn2 = SN[k], ix = sn2 ? sn2.pd[0] + sn2.pd[3] * .35 : .2, iy = sn2 ? sn2.pd[1] + .03 : -.27, iz = sn2 ? sn2.pd[2] : 1.0, wl = ms ? .78 : .95; // из подушечек, назад вдоль щёк, кончики провисают
    const wc = new THREE.Color(c.body).getHSL({}).l > .6 ? '#e8e0d6' : '#fbf6ee';
    for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const L = hr * wl * (1 - Math.abs(i - 1) * .1), w = new THREE.Mesh(whiskerGeo(L, hr * .011, .16 + i * .05), whiskerMat(wc)); const a = .42 + (i - 1) * .06;
      w.rotation.set(0, s > 0 ? a : Math.PI - a, (1 - i) * .2); w.position.set(s * hr * (ix + (i - 1) * .025), hr * (iy - i * .055), hr * iz); w.userData.whisker = true; w.userData.shell = true; w.castShadow = false; head.add(w); } }
  if (n.pattern.includes('mask')) for (const s of [-1, 1]) { const m = new THREE.Mesh(G.sph(hr * .32, 16, 12), toon(c.stripe)); m.position.set(s * hr * .38, hr * .15, hr * .68); m.scale.set(1.2, .8, .4); head.add(m); }
  if (n.pattern.includes('patch')) { const m = new THREE.Mesh(G.sph(hr * .34, 16, 12), toon(c.stripe)); m.position.set(hr * .4, hr * .15, hr * .66); m.scale.set(1.1, 1, .4); head.add(m); }
}
function buildTail(pose, n, rig, P) {
  const c = n.c, k = n.kind; if (n.human) return;
  const t = new THREE.Group(); t.position.set(0, P.bodyY - .12, -P.bz * .85); pose.add(t); rig.tail = t;
  if (k === 'cat' || k === 'mouse') { const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(.08, .02, -.25), new THREE.Vector3(.2, .3, -.32), new THREE.Vector3(.12, .58, -.28)]);
    const map = k === 'cat' && n.pattern.includes('stripes') ? stripeTex(c.body, c.stripe, 6, 0, 128) : null;
    mesh(new THREE.TubeGeometry(curve, 30, k === 'cat' ? .052 : .02, 12), map ? toon(null, map) : toon(k === 'mouse' ? c.inner : c.body), .05, t);
    if (k === 'cat') { const tip = mesh(G.sph(.058, 14, 10), toon(n.pattern.includes('tailtip') ? c.belly : c.body), .05, t); tip.position.copy(curve.getPoint(1)); } }
  if (k === 'wolf' || k === 'squirrel') { const sq = k === 'squirrel'; const b = mesh(G.sph(sq ? .26 : .2, 24, 16), toon(c.body), .03, t); b.scale.set(.75, .75, sq ? 2.1 : 1.7); b.position.set(.05, sq ? .35 : .15, sq ? -.2 : -.28); b.rotation.x = sq ? 1.15 : .6; if (sq) { const cu = mesh(G.sph(.2, 20, 14), toon(c.body), .03, t); cu.position.set(.05, .78, -.12); } }
  else if (k === 'fox') { const b = mesh(G.sph(.2, 24, 16), toon(c.body), .03, t); b.scale.set(.75, .75, 1.7); b.position.set(.05, .18, -.28); b.rotation.x = .7; const tip = mesh(G.sph(.13, 18, 12), toon(c.belly), .03, t); tip.position.set(.07, .43, -.52); }
  else if (k === 'dog') { const V = (x, y, z) => new THREE.Vector3(x, y, z); // хвост бубликом вверх — виляет, когда радуется
    const curve = new THREE.CatmullRomCurve3([V(0, 0, 0), V(0, .07, -.12), V(0, .2, -.19), V(.02, .33, -.15)]);
    mesh(new THREE.TubeGeometry(curve, 24, .05, 12), toon(c.body), .05, t);
    if (n.pattern.includes('tailtip')) { const tip = mesh(G.sph(.045, 14, 10), toon(c.belly), .05, t); tip.position.copy(curve.getPoint(1)); } }
  else if (k === 'bear') { mesh(G.sph(.07, 14, 10), toon(c.body), .06, t); }
  else if (k === 'rabbit') { mesh(G.sph(.1, 16, 12), toon('#ffffff'), .05, t); }
  else if (k === 'fox' || k === 'wolf' || k === 'squirrel') {}
  else if (k === 'lion' || k === 'cow') { const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, -.1, -.2), new THREE.Vector3(.05, -.05, -.4)]); mesh(new THREE.TubeGeometry(curve, 16, .025, 8), toon(c.body), .1, t); const tf = mesh(G.sph(.07, 12, 10), toon(k === 'lion' ? c.stripe : '#2a2a2a'), .06, t); tf.position.set(.05, -.05, -.42); }
  else if (k === 'elephant') { const m = mesh(G.cap(.02, .2), toon(c.body), .1, t); m.rotation.x = .5; m.position.set(0, -.08, -.08); }
  else if (k === 'dragon') { const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(.1, -.15, -.3), new THREE.Vector3(.3, -.25, -.55), new THREE.Vector3(.55, -.2, -.7)]); mesh(new THREE.TubeGeometry(curve, 24, .07, 12), toon(c.body), .05, t); const sp = mesh(G.cone(.08, .18, 4), toon(c.stripe), .06, t); sp.position.set(.6, -.2, -.72); sp.rotation.z = -Math.PI / 2; }
  else if (k === 'owl' || k === 'bird' || k === 'duck' || k === 'chick') { const f = mesh(G.cone(.09, .2, 4), toon(k === 'duck' || k === 'chick' ? c.body : c.inner), .06, t); f.rotation.x = -2.2; f.position.set(0, .02, -.05); }
  else if (k === 'pig') { const pts = []; for (let i = 0; i < 30; i++) { const a = i / 29 * Math.PI * 4; pts.push(new THREE.Vector3(Math.cos(a) * .05, i * .004, -Math.sin(a) * .05 - i * .006)); } mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, .015, 8), toon(c.body), .1, t); }
}
function buildAcc(a, head, body, hr, rig, human) {
  const t = a.type, cl = a.color || ({ scarf: '#3d8fe0', bow: '#e8344e', hat: '#e8344e', crown: '#ffd23f', glasses: '#2b1d16', flower: '#ff7ab8', collar: '#e8344e' })[t];
  const nr = human ? rig.P.torsoR * 1.08 : Math.max(.13, rig.P.bx * .68), nk = nr / .22; // шея — по телосложению
  if (t === 'scarf') { // вязаный шарф: пухлое кольцо в два оборота на плечах, узел спереди сбоку, два конца с бахромой на грудке
    const sr = human ? nr : Math.max(nr, rig.P.bx * .9), th = .062 * Math.max(.8, nk), km = knitMat(cl), km2 = knitMat(shadeC(cl, .9));
    const sg = new THREE.Group(); sg.position.y = Math.min(rig.P.headY - hr * .97, rig.P.shY + th * .4); rig.pose.add(sg);
    const ring = mesh(G.tor(sr, th, 16, 48), km, .06, sg); ring.rotation.x = Math.PI / 2; ring.scale.set(1, 1, .9);
    const ring2 = mesh(G.tor(sr * .9, th * .85, 14, 44), km2, .05, sg); ring2.rotation.set(Math.PI / 2 + .1, .06, 0); ring2.position.y = th * 1.05; ring2.scale.set(1, 1, .9);
    const kx = sr * .38, kz = (sr + th * .55) * .9; const knot = mesh(G.sph(th * 1.35, 20, 14), km, .06, sg); knot.position.set(kx, -th * .35, kz); knot.scale.set(1.1, 1, .8);
    for (const [dx, a, L, c] of [[-.3, .14, .27, km], [.4, -.12, .2, km2]]) { const tail = new THREE.Group(); tail.position.set(kx + dx * th * 2, -th * .7, kz + th * .25); tail.rotation.set(-.22, 0, a); sg.add(tail);
      const tl = mesh(G.cap(th * .95, L, 4, 10), c, .05, tail); tl.position.y = -L / 2 - th * .4; tl.scale.set(1.3, 1, .45);
      for (let i = 0; i < 4; i++) { const fr = mesh(G.cyl(.008, .005, .05, 5), knitMat(shadeC(cl, .85)), 0, tail); fr.position.set((i - 1.5) * th * .58, -L - th * 1.0, 0); } }
    rig.scarf = sg; }
  if (t === 'collar') { const dog = rig.kind === 'dog', cr = dog ? Math.max(nr, rig.P.bx * .8) : nr * .92, y0 = rig.P.headY - hr * (dog ? .9 : .95);
    const s = mesh(G.tor(cr, dog ? .03 : .025, 0), toon(cl), .06, rig.pose); s.rotation.x = Math.PI / 2; s.position.y = y0; if (dog) { s.scale.set(1, 1, 1.5); s.userData.keepPts = Array.from({ length: 20 }, (_, i) => [new THREE.Vector3(Math.cos(i / 20 * 6.2832) * cr, Math.sin(i / 20 * 6.2832) * cr, 0), .03]); } // у пса — кожаный ошейник пошире; шерсть не растёт только под полоской
    if (!dog) { const b = mesh(G.sph(.04, 12, 10), toon('#ffd23f'), .08, rig.pose); b.position.set(0, rig.P.headY - hr * 1.05, nr * .92); }
    else { const gold = MK3D.hq ? new THREE.MeshPhysicalMaterial({ color: '#f2c14e', metalness: .85, roughness: .28, clearcoat: .6 }) : toon('#ffcf4a'); // жетон-медальон, как у домашнего пса
      const tg = new THREE.Group(); tg.position.set(0, y0 - .035, cr + .03); tg.rotation.x = -.18; rig.pose.add(tg); rig.dogTag = tg;
      const rg = mesh(G.tor(.014, .005, 8, 16), gold, .08, tg); rg.position.y = -.004; const d = mesh(G.cyl(.042, .042, .012, 28), gold, .08, tg); d.rotation.x = Math.PI / 2; d.position.y = -.05;
      const pw = new THREE.Mesh(G.sph(.012, 10, 8), basic('#b8892a')); pw.scale.z = .3; pw.position.set(0, -.056, .007); tg.add(pw); for (let i = 0; i < 3; i++) { const q = new THREE.Mesh(G.sph(.006, 8, 6), basic('#b8892a')); q.scale.z = .3; q.position.set((i - 1) * .012, -.038 + Math.abs(i - 1) * .004, .007); tg.add(q); } } }
  if (t === 'hat') { const cap = mesh(new THREE.SphereGeometry(hr * 1.08, 40, 20, 0, Math.PI * 2, 0, Math.PI * .42), toon(cl), .03, head); cap.position.y = hr * .16; cap.rotation.x = -.32; cap.scale.set(1.1, 1.02, 1.06); cap.userData.hatCut = hr * 1.08 * Math.cos(Math.PI * .42) - hr * .06; rig.hats = (rig.hats || []).concat(cap); cap.userData.capOld = true;
    const vz = new THREE.Group(); vz.position.set(0, hr * .72, hr * .52); vz.rotation.x = .1; head.add(vz); vz.userData.capOld = true; // козырёк — вперёд над глазами
    const br = mesh(new THREE.CylinderGeometry(hr * .72, hr * .72, hr * .04, 32, 1, false, -Math.PI / 2, Math.PI), toon(new THREE.Color(cl).multiplyScalar(.9).getStyle()), .04, vz); br.scale.set(.95, 1, 1.05);
    const bt = new THREE.Mesh(new THREE.TorusGeometry(hr * .03, hr * .03, 6, 10), toon(cl)); bt.position.set(0, hr * 1.1, -hr * .2); cap.add(bt); }
  if (t === 'crown') { const g = new THREE.Group(); g.position.y = hr * .85; head.add(g); mesh(G.cyl(hr * .45, hr * .45, hr * .2, 20, true), toon('#ffd23f'), .05, g).material.side = THREE.DoubleSide; for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; const c = mesh(G.cone(hr * .08, hr * .22, 8), toon('#ffd23f'), .08, g); c.position.set(Math.cos(a) * hr * .45, hr * .18, Math.sin(a) * hr * .45); } }
  if (t === 'glasses') { for (const s of [-1, 1]) { const r = mesh(G.tor(hr * .22, hr * .025, 0), basic(cl), 0, head); r.position.set(s * hr * .36, hr * .12, hr * .98); } const b = new THREE.Mesh(G.cyl(hr * .02, hr * .02, hr * .25, 6), basic(cl)); b.rotation.z = Math.PI / 2; b.position.set(0, hr * .14, hr * 1.0); head.add(b); }
  if (t === 'bow') { const g = new THREE.Group(); g.position.set(hr * .55, hr * .78, hr * .2); g.rotation.z = -.3; head.add(g); for (const s of [-1, 1]) { const c = mesh(G.cone(hr * .16, hr * .3, 4), toon(cl), .06, g); c.rotation.z = s * Math.PI / 2; c.position.x = s * hr * .14; } mesh(G.sph(hr * .07, 12, 10), toon(cl), .08, g); }
  if (t === 'flower') { const g = new THREE.Group(); g.position.set(-hr * .6, hr * .7, hr * .3); head.add(g); for (let i = 0; i < 5; i++) { const a = i * 1.256; const p = mesh(G.sph(hr * .09, 10, 8), toon(cl), .08, g); p.position.set(Math.cos(a) * hr * .12, Math.sin(a) * hr * .12, 0); } const c = new THREE.Mesh(G.sph(hr * .07, 10, 8), toon('#ffd23f')); g.add(c); }
}
function rigFor(lc) { const key = lc.code || global.MK.canon(lc.spec); let r = rigCache[key]; if (!r) { r = buildRig(lc.spec); rigCache[key] = r; } return r; }

// ---------- поза по состоянию ----------
const WAVE_TW0 = -1.2;   // поворот кисти при «привет», рад
function applyPose(rig, st, T) {
  const P = rig.P, act = st.act || {}, an = act.n, ap = act.p || 0, at = act.t || 0, wk = st.walk || {}, emo0 = st.emo || 'neutral', emo = emo0 === 'smile' ? 'happy' : emo0 === 'frown' ? 'angry' : emo0, ek = st.emoK != null ? st.emoK : 1;
  const sd = (rig.n.seed % 13) / 13;
  let lift = 0, bob = Math.sin(T * 2.2 + sd * 6) * .008, pitch = 0, lie = 0, rollA = 0, sq = 1, low = 0, hipYaw = 0, sideTilt = 0;
  const arm = [{ x: 0, z: .35 + Math.sin(T * 1.7 + sd) * .04 }, { x: 0, z: .35 + Math.sin(T * 1.7 + 2 + sd) * .04 }]; // [левая, правая]
  const leg = [0, 0]; const head = { x: 0, y: 0, z: Math.sin(T * 1.3 + sd * 5) * .04 };
  if (wk.on) { const ph = wk.ph, amp = wk.run ? .9 : .6; leg[0] = Math.sin(ph) * amp; leg[1] = Math.sin(ph + Math.PI) * amp; arm[0].x = -Math.sin(ph + Math.PI) * amp * .8; arm[1].x = -Math.sin(ph) * amp * .8; bob = Math.abs(Math.sin(ph)) * (wk.run ? .07 : .045); pitch = wk.run ? .18 : .05;
    if (wk.style === 'crawl') { pitch = .95; low = .12; arm[0].x = -1.6 + Math.sin(ph) * .4; arm[1].x = -1.6 + Math.sin(ph + Math.PI) * .4; arm[0].z = arm[1].z = .15; head.x = -.9; }
    if (wk.style === 'sneak') { pitch = .35; low = .1; bob *= .4; arm[0].x = arm[1].x = -.7; arm[0].z = arm[1].z = .6; } }
  const lsel = st.face < 0 ? 0 : 1; // «передняя» рука — правая (у развёрнутого героя тоже)
  const R_ = arm[1], L_ = arm[0];
  // жизнь в покое: дыхание, перенос веса, руки при разговоре
  const talk0 = clamp(st.talk || 0, 0, 1), dyn = rig._dyn || (rig._dyn = { t: T, y: 0, vy: 0, ear: 0, earV: 0, tl: 0, tlV: 0, yaw: 0, look: 0, lookT: 0, gest: 0 });
  if (!wk.on && !an) { sideTilt = Math.sin(T * .45 + sd * 9) * .025; head.y = Math.sin(T * .37 + sd * 4) * .12; }
  if (talk0 > .02 && !an && !wk.on) { const gp = Math.sin(T * 1.9 + sd * 3); R_.z = .45 + Math.max(0, gp) * .55 * (.4 + talk0); R_.x = -.35 - Math.max(0, gp) * .5; head.x += Math.sin(T * 7.5) * .05 * talk0; head.z += Math.sin(T * 2.3) * .05; }
  if (wk.on) { sideTilt = Math.sin(wk.ph) * (wk.run ? .07 : .05); head.z -= sideTilt * .6; }
  const base = { L: { x: L_.x, z: L_.z }, R: { x: R_.x, z: R_.z }, leg: leg.slice(), head: Object.assign({}, head), lift, pitch, sideTilt, hipYaw };
  switch (an) {
    case 'jump': { lift = Math.sin(ap * Math.PI) * .75; const s = ap < .14 ? Math.sin(ap / .14 * Math.PI) : ap > .86 ? Math.sin((ap - .86) / .14 * Math.PI) : 0; sq = 1 - s * .15; L_.z = R_.z = .35 + Math.sin(ap * Math.PI) * 2.2; leg[0] = leg[1] = -Math.sin(ap * Math.PI) * .5; break; }
    case 'wave': R_.z = 2.3 + Math.sin(at * 11) * .3; R_.x = -.55; R_.tw = global.WAVE_TW != null ? global.WAVE_TW : WAVE_TW0; head.z = .12; break;   // машет подушечками вперёд (кисть повёрнута вокруг лапы)
    case 'point': R_.x = -1.55; R_.z = .15; break;
    case 'water': R_.x = -1.15 - Math.sin(Math.min(1, ap / .2) * Math.PI / 2) * .25; R_.z = .25; head.x = .18; break;   // поливает: лапа с лейкой вперёд, смотрит вниз
    case 'think': R_.x = -2.3; R_.z = -.55; head.z = .15; head.x = -.1; break;
    case 'clap': { const k = Math.max(0, Math.sin(at * 14)); L_.x = R_.x = -1.3; L_.z = R_.z = -.15 + k * .4; break; }
    case 'laugh': bob = Math.abs(Math.sin(at * 16)) * .04; L_.x = R_.x = -.7; L_.z = R_.z = -.25; head.x = -.25; sideTilt = Math.sin(at * 8) * .06; break;
    case 'scared': L_.x = R_.x = -2.3; L_.z = R_.z = -.35; low = .08; break;
    case 'cry': L_.x = R_.x = -2.6; L_.z = R_.z = -.45; head.x = .2; break;
    case 'dance': { hipYaw = Math.sin(at * 3.5) * .35; bob = Math.abs(Math.sin(at * 7)) * .06; const up = Math.sin(at * 3.5) > 0; L_.z = up ? 2.6 : .9; R_.z = up ? .9 : 2.6; leg[0] = Math.max(0, Math.sin(at * 7)) * -.5; leg[1] = Math.max(0, Math.sin(at * 7 + Math.PI)) * -.5; head.z = Math.sin(at * 3.5) * .15; break; }
    case 'spin': hipYaw = ap * Math.PI * 2; L_.z = R_.z = 1.4; break;
    case 'nod': head.x = Math.max(0, Math.sin(at * 9)) * .35; break;
    case 'shake': head.y = Math.sin(at * 13) * .4; break;
    case 'bow': pitch = Math.sin(clamp(ap, 0, 1) * Math.PI) * .7; break;
    case 'hug': { const H = st._hug;
      if (H) { const k = H.k, sq = .5 + .5 * Math.sin(at * 5), inr = H.dir > 0 ? R_ : L_, out = H.dir > 0 ? L_ : R_; // сбоку, щека к щеке: ближняя лапа — другу на плечи (у второго — пониже, на спину), дальняя — к нему спереди
        inr.z = lerp(inr.z, (H.lead ? 1.12 : .72) + sq * .06, k); inr.x = lerp(inr.x, H.lead ? -.15 : .1, k);
        out.z = lerp(out.z, -.55, k); out.x = lerp(out.x, -1.1, k);
        head.z += -H.dir * .1 * k; sideTilt += -H.dir * .07 * k; bob += sq * .008 * k; }
      else { const k = Math.sin(clamp(ap, 0, 1) * Math.PI); L_.x = R_.x = -1.35; L_.z = R_.z = .55 - k * .7; pitch = .12; }
      break; }
    case 'scratch': R_.z = 2.5; R_.x = -.6 + Math.sin(at * 14) * .12; head.z = .2; break;
    case 'release': { const k = ease(clamp(ap / .18, 0, 1)); R_.z = lerp(.4, 2.7, k); R_.x = -.35; head.x = -.3 * k; break; }   // 15.12.2026: отпустил шарик — лапа вверх, смотрит ему вслед
    case 'inflate': { const k = Math.max(0, Math.sin(at * 4.2)); L_.x = R_.x = -2.0; L_.z = R_.z = -.3; head.x = -.12 * k; pitch = .06 * k; lift = .015 * k; break; }   // надувает шарик: лапки у рта, вдох-выдох
    case 'puff': { const k = Math.sin(clamp(ap, 0, 1) * Math.PI); head.x = -.16 * k; lift = .01 * k; break; }   // выдох: мордочка чуть вверх
    case 'yawn': case 'stretch': L_.z = R_.z = 2.8 + Math.sin(at * 2) * .08; head.x = -.3; lift = .02; break;
    case 'sneeze': head.x = ap < .45 ? -.3 * ap / .45 : ap < .62 ? .45 : 0; pitch = ap > .45 && ap < .62 ? .2 : 0; break;
    case 'eat': R_.x = -2.1 + Math.max(0, Math.sin(at * 6)) * .3; R_.z = -.35; break;
    case 'stomp': { const ph = at * 9; leg[0] = Math.max(0, Math.sin(ph)) * -.9; leg[1] = Math.max(0, Math.sin(ph + Math.PI)) * -.9; bob = Math.abs(Math.sin(ph)) * .08; L_.z = R_.z = .6; break; }
    case 'sing': head.z = Math.sin(at * 3) * .15; L_.z = R_.z = 1.1 + Math.sin(at * 3) * .2; L_.x = R_.x = -.5; break;
    case 'kick': { const k = Math.sin(clamp((ap - .2) / .5, 0, 1) * Math.PI); leg[1] = -1.5 * k; pitch = -.15 * k; L_.z = .8 * k + .35; break; }
    case 'throw': if (ap < .4) { R_.z = 2.7; R_.x = .5; } else { R_.x = lerp(.5, -1.7, ease((ap - .4) / .2)); R_.z = lerp(2.7, .4, ease((ap - .4) / .2)); } break;
    case 'shout': pitch = .2; L_.z = R_.z = .8; L_.x = R_.x = .4; break;
    case 'give': R_.x = -1.3 * Math.sin(clamp(ap, 0, 1) * Math.PI) - .2; break;
    case 'somersault': lift = Math.sin(ap * Math.PI) * .55; rollA = -ap * Math.PI * 2; L_.z = R_.z = 1.2; leg[0] = leg[1] = -1.0; break;
    case 'roll': lie = ease(Math.min(ap, 1 - ap) * 8); rollA = Math.sin(at * 6) * 1.0; L_.x = R_.x = -.8; break;
    case 'read': L_.x = R_.x = -1.2; L_.z = R_.z = -.28; head.x = .28 + Math.sin(at * 1.5) * .04; head.y = Math.sin(at * 1.1) * .12; break;
    case 'peer': L_.x = R_.x = -2.05; L_.z = R_.z = -.48; head.x = -.06; head.y = Math.sin(at * .9) * .25; hipYaw = Math.sin(at * .9) * .15; break;
    case 'dig': { const k = Math.max(0, Math.sin(at * 6)); L_.x = R_.x = -.75 + k * .5; L_.z = R_.z = -.12; pitch = .22 + k * .14; head.x = .2; leg[0] = .15; leg[1] = -.15; break; }
    case 'knock': R_.x = -1.55 + Math.max(0, Math.sin(at * 14)) * .3; R_.z = .05; head.z = .08; break;
    case 'push': pitch = .32; L_.x = R_.x = -1.45; L_.z = R_.z = .05; leg[0] = .35; leg[1] = -.4; bob = Math.abs(Math.sin(at * 5)) * .015; break;
    case 'pull': pitch = -.22; L_.x = R_.x = -1.35; L_.z = R_.z = -.05; leg[0] = -.35; leg[1] = .3; sideTilt = Math.sin(at * 5) * .05; break;
    case 'drink': R_.x = -2.25; R_.z = -.32; head.x = -.32; break;
    case 'paint': R_.x = -1.3 + Math.sin(at * 5) * .22; R_.z = .25 + Math.sin(at * 5 + 1) * .32; L_.x = -.6; head.z = .1; head.x = .06; break;
    case 'write': L_.x = -.95; L_.z = -.2; R_.x = -1.1 + Math.sin(at * 9) * .07; R_.z = -.1 + Math.sin(at * 7) * .1; head.x = .32; break;
    case 'play': L_.x = -1.05; L_.z = -.3; R_.x = -.85 + Math.sin(at * 12) * .16; R_.z = .12; head.z = Math.sin(at * 3) * .12; bob = Math.abs(Math.sin(at * 6)) * .02; break;
    case 'sniff': pitch = .14; head.x = .18 + Math.sin(at * 13) * .05; head.y = Math.sin(at * 1.7) * .2; break;
    case 'listen': head.z = .32; head.y = .25; R_.x = -2.35; R_.z = .45; break;
    case 'cheer': L_.z = R_.z = 2.85 + Math.sin(at * 9) * .15; L_.x = R_.x = -.2; lift = Math.abs(Math.sin(at * 6)) * .12; head.x = -.18; break;
    case 'lookaround': head.y = Math.sin(at * 2.2) * .75; R_.x = -2.0; R_.z = .25; hipYaw = Math.sin(at * 2.2) * .2; break;
    case 'shrug': L_.z = R_.z = .95; L_.x = R_.x = -.55; head.z = .16; lift = .02 * Math.sin(clamp(ap, 0, 1) * Math.PI); break;
  }
  if (an && !['jump', 'somersault', 'roll', 'spin', 'kick'].includes(an)) { const dur = ap > .02 ? at / ap : 9, bf = Math.min(ease(at / .22), ease((dur - at) / .25));
    if (bf < 1) { const L2 = (a, b) => lerp(a, b, bf); L_.x = L2(base.L.x, L_.x); L_.z = L2(base.L.z, L_.z); R_.x = L2(base.R.x, R_.x); R_.z = L2(base.R.z, R_.z); leg[0] = L2(base.leg[0], leg[0]); leg[1] = L2(base.leg[1], leg[1]);
      head.x = L2(base.head.x, head.x); head.y = L2(base.head.y, head.y); head.z = L2(base.head.z, head.z); pitch = L2(base.pitch, pitch); hipYaw = L2(base.hipYaw, hipYaw); sideTilt = L2(base.sideTilt, sideTilt); } }
  if (st.prop && !['water', 'wave', 'throw', 'point', 'give', 'eat', 'hug', 'read', 'peer', 'dig', 'knock', 'push', 'pull', 'drink', 'paint', 'write', 'play', 'cheer', 'listen', 'shrug', 'lookaround', 'release', 'inflate'].includes(an)) { R_.x = -.95; R_.z = .2; }
  const armTo = (x, z, k) => { L_.x = lerp(L_.x, x, k); R_.x = lerp(R_.x, x, k); L_.z = lerp(L_.z, z, k); R_.z = lerp(R_.z, z, k); };   // к позе эмоции и обратно — плавно, от того, как лапы стояли
  if (emo === 'scared' && an !== 'scared') armTo(-1.5, -.2, ek);   // испуг мягкий — лапки к груди, не к лицу
  if (!an && !wk.on) { const et = st.et || 0;   // мимика телом: мягко, понятно детям
    if (emo0 === 'sad' || emo0 === 'cry') { head.x += .2 * ek; sideTilt += .03 * ek; armTo(L_.x, Math.min(R_.z, .24), ek); }
    else if (emo0 === 'shy') { const g = et < 1.8 ? Math.min(1, et / .3) : Math.max(.35, 1 - (et - 1.8) / .5); head.x += .22 * ek * g; head.z += .13 * ek; armTo(-.45, .2, ek); }
    else if (emo0 === 'frown') { head.x += .1 * ek; }
    else if (emo0 === 'smile') { head.z += .07 * ek; }
    else if (emo0 === 'surprised') { head.x -= .1 * ek; } }
  // устойчивые позы
  const pers = st.persist, pk = ease((st.pt || 0) / .35), back = an === 'stand' ? 1 - ease(ap) : 0;
  const isP = (v) => pers === v ? pk : (an === 'stand' && st.prev === v ? back : 0);
  const fallen = Math.max(isP('fallen'), isP('lie'));
  const sit = Math.max(isP('sit'), isP('sleep'));
  const hide = isP('hide'), crouch = Math.max(isP('crouch'), hide);
  if (fallen) lie = Math.max(lie, fallen);
  if (sit) { low = Math.max(low, (P.hip - .05) * sit); leg[0] = leg[1] = -1.45 * sit; if (pers === 'sleep') head.x = .35 * sit, head.z = .25 * sit; }
  if (crouch) { low = Math.max(low, .25 * crouch); leg[0] = leg[1] = -.8 * crouch; pitch = .25 * crouch;
    if (hide) armTo(-2.6, -.6, hide);   // прячется — лапки закрывают мордочку
    else if (!an || an === 'stand') armTo(-.7, .24, crouch); }   // присел — лапки вперёд-вниз, к коленкам (а не у горла)
  // применяем
  rig.legs[0].rotation.x = leg[0]; rig.legs[1].rotation.x = leg[1];
  rig.arms.forEach((g, i) => { const a = arm[i], s = g.userData.side, tw = (a.tw || 0) * s; g.userData.tw = tw; if (tw) { g.rotation.order = 'XZY'; g.rotation.set(a.x, tw, s * a.z); } else { g.rotation.order = 'XYZ'; g.rotation.set(a.x, 0, s * a.z); } });
  rig.head.rotation.set(head.x, head.y, head.z);
  rig.pose.rotation.set(pitch, hipYaw, sideTilt + lie * Math.PI / 2);
  const hgt = rig.P.headY + rig.P.head;
  rig.pose.position.set(lie * hgt * .45, lift + bob - low + (sq < 1 ? 0 : 0), 0);
  rig.pose.scale.set(1 / Math.sqrt(sq), sq, 1 / Math.sqrt(sq));
  // перекат/кувырок — вокруг центра тела
  if (rollA) { const cy = lie ? .22 : hgt * .5; rig.rollG.position.set(0, cy, 0); rig.rollG.rotation.x = rollA; rig.pose.position.y += -cy + (lie ? .22 * 0 : 0); }
  else { rig.rollG.position.set(0, 0, 0); rig.rollG.rotation.x = 0; }
  if (lie) rig.pose.position.y += .16 * lie;
  groundFix(rig, Math.max(fallen, sit, crouch, an === 'roll' ? lie : 0), !!(lie > .5 && (rig.h6 || rig.bars)));   // герой образца лежит: на пол ложится тело (лапы старой модели длиннее и подпирали его над полом)
  { const dt = T - dyn.t; const y = rig.pose.position.y + rig.root.position.y, yaw = rig.yaw.rotation.y;
    if (dt > 0 && dt < .25) { const vy = (y - dyn.y) / dt, ay = (vy - dyn.vy) / dt, wy = (yaw - dyn.yaw) / dt;
      const spring = (x, v, target, k, d) => { const a = (target - x) * k - v * d; v += a * dt; x += v * dt; return [x, v]; };
      [dyn.ear, dyn.earV] = spring(dyn.ear, dyn.earV, clamp(-ay * .012, -.6, .6), 120, 9);
      [dyn.tl, dyn.tlV] = spring(dyn.tl, dyn.tlV, clamp(-wy * .25 - vy * .4, -.8, .8), 60, 6);
      dyn.vy = vy; } else { dyn.ear = dyn.earV = dyn.tl = dyn.tlV = 0; dyn.vy = 0; }
    dyn.t = T; dyn.y = y; dyn.yaw = yaw; }
  if (rig.ears) rig.ears.forEach((e, i) => { const s0 = e.userData.r0 || (e.userData.r0 = e.rotation.clone()); const tw = Math.max(0, Math.sin(T * .9 + sd * 20 + i * 1.7) - .97) * 8; e.rotation.x = s0.x + dyn.ear * .8 - tw * .15; e.rotation.z = s0.z + (i ? -1 : 1) * (dyn.ear * .4 + tw * .2); });
  if (rig.body) { const br = 1 + Math.sin(T * 1.7 + sd * 5) * .012 * (an ? .5 : 1); rig.body.scale.set(1 + (br - 1) * .5, br, 1 + (br - 1) * .8); }
  if (rig.tail) { rig.tail.rotation.y = Math.sin(T * (rig.kind === 'dog' && (emo === 'happy' || emo === 'laugh' || emo === 'smeh') ? 14 : 2.4) + sd * 4) * .3 + dyn.tl; rig.tail.rotation.x = (rig.tail.userData.rx0 != null ? rig.tail.userData.rx0 : (rig.tail.userData.rx0 = rig.tail.rotation.x)) + dyn.ear * .5; }
  if (rig.antenna) rig.antenna.material = basic(Math.sin(T * 4) > 0 ? '#ff4d6d' : '#ffd23f');
  if (rig.leds) rig.leds.forEach((l, i) => l.visible = Math.sin(T * 5 + i * 2) > -.3);
  if (rig.wings) rig.wings.forEach((w, i) => w.rotation.z = (i ? 1 : -1) * (.5 + Math.sin(T * (an === 'jump' || wk.on ? 14 : 2)) * .2));
  if (rig.trunk) rig.trunk.rotation.x = Math.sin(T * 1.6) * .15 + (an === 'laugh' || an === 'shout' ? -.6 : 0);
  if (rig.cape) rig.cape.rotation.x = -(wk.on ? .35 : .08) - Math.sin(T * 2) * .03;
  // лицо
  const talk = clamp(st.talk || 0, 0, 1);
  const bp = 3.1 + (rig.n.seed % 17) / 10, bt = (T + (rig.n.seed % 7)) % bp, dbl = Math.floor((T + (rig.n.seed % 7)) / bp) % 3 === 1; let blink = bt < .14 ? Math.sin(bt / .14 * Math.PI) : dbl && bt > .22 && bt < .36 ? Math.sin((bt - .22) / .14 * Math.PI) : 0;
  // 02.12 (Михаил: «как долго глаза закрыты»): при смехе глаза жмурятся только первые MK3D.laughEyes с (0,7), дальше открыты с весёлым прищуром —
  // раньше после «(смеясь)» и «Все: Ха-ха!» герой стоял с закрытыми глазами 2–3,5 с (за серию 15–36 с у каждого; проверка tools/multik/test/glaza.js)
  const speaking = talk > .02 && !!st.vz, LE = MK3D.laughEyes != null ? MK3D.laughEyes : .7, laughEmo = emo === 'laugh' && !speaking && !an && ek > .5;
  const laughing = (laughEmo && (st.et || 0) < LE) || (an === 'laugh' && at < LE) || (an === 'roll' && emo === 'laugh');
  let closed = pers === 'sleep' || laughing || (an === 'hug' && st._hug && st._hug.k > .6) || an === 'yawn' || (an === 'sneeze' && ap > .3 && ap < .62) || (an === 'roll' && emo === 'laugh');
  let lidOpen = rig.kind === 'cat' || rig.kind === 'dog' ? -0.8 : -0.75, browY = 0, browRot = 0, eyeS = 1, pupS = 1;
  if (emo === 'sleepy') lidOpen = .15; if (emo === 'smeh' || ((laughEmo || an === 'laugh') && !closed)) { lidOpen = -.5; browY = .2; }   /* смех для обложки (30.11, Михаил): глаза открыты, чуть прищур от улыбки */
  if (emo === 'surprised') { eyeS = 1.15; pupS = .7; browY = .5; } if (emo === 'scared') { eyeS = 1.1; pupS = .55; browRot = .35; }
  if (emo === 'angry') { lidOpen = -.25; browRot = -.45; } if (emo === 'sad' || emo === 'cry') { lidOpen = -.3; browRot = .4; }
  rig.eyes.forEach(e => {
    const cl = closed ? 1 : blink; e.g.scale.set(eyeS, eyeS * (1 - cl * .92), eyeS);
    e.lid.rotation.x = lerp(lidOpen, 1.3, cl > .85 ? 1 : 0); e.lid.rotation.z = (emo === 'angry' ? -.35 : emo === 'sad' || emo === 'cry' ? .35 : 0) * -e.s;
    e.ir.visible = e.pu.visible = emo !== 'love'; e.heart.visible = emo === 'love'; e.pu.scale.set(pupS, pupS * 1.15, .5);
    const sacc = Math.floor(T / (1.7 + sd) + sd * 9), sx = ((global.MK.hash32('s' + sacc + rig.n.seed) % 100) / 100 - .5) * .35, sy = ((global.MK.hash32('y' + sacc + rig.n.seed) % 100) / 100 - .5) * .2;
    const gx = (Math.abs(st.face) > .1 ? .25 : 0) + (an || talk > .1 ? 0 : sx); e.ir.position.x = e.pu.position.x = gx * e.eR * .5; e.ir.position.y = e.pu.position.y = (an ? 0 : sy) * e.eR * .4;
    e.brow.position.y = e.eR * (1.55 + browY); e.brow.rotation.z = Math.PI / 2 + browRot * e.s; if (e.browP) { const U = e.browP.material.userData.U; U.uLift.value = browY * 1.1 + (an === 'think' ? .25 : 0); U.uTilt.value = -browRot * 1.1; }
  });
  let open = talk;
  if (laughing) open = Math.max(open, .55 + Math.sin((an === 'laugh' ? at : T) * 16) * .25);
  if (an === 'yawn') open = Math.max(open, Math.sin(clamp(at / 1.6, 0, 1) * Math.PI) * 1.1);
  if (an === 'shout') open = Math.max(open, .95); if (an === 'eat') open = Math.max(open, Math.max(0, Math.sin(at * 12)) * .4); if (an === 'sing') open = Math.max(open, .4 + Math.sin(at * 9) * .3);
  if (emo === 'surprised') open = Math.max(open, .4);
  if (emo === 'smeh' && !speaking) open = Math.max(open, .62 * clamp(ek, 0, 1.4));   // смех для обложки: рот открыт ровно, без «хи-хи»-качания
  const smile = ['happy', 'love', 'laugh', 'shy', 'smeh'].includes(emo), sad = ['sad', 'cry', 'scared'].includes(emo);
  rig.open.visible = open > .06; rig.open.scale.set(1 + (smile ? .2 : 0), .25 + open * 1.1, 1);
  rig.smile.visible = !rig.open.visible && !sad; rig.smile.scale.setScalar((smile ? 1.15 : .75) * (rig.wideMouth ? 2.2 : 1));
  rig.frown.visible = !rig.open.visible && sad;
  rig.cheeks.forEach(c => c.material.opacity = emo === 'shy' || emo === 'love' ? .8 : .4); if (rig.blushP) rig.blushP.forEach(b => b.material.userData.U.uAmt.value = emo === 'shy' || emo === 'love' ? .85 : smile ? .55 : .42);
  if (rig.mouthPatch) { const U = rig.mouthPatch.material.userData.U, vz = st.vz; let o = open, w = .5, r = .12, sm = .3, cz = 0;
    if (speaking && !laughing) { o = Math.max(an === 'shout' ? .95 : 0, talk * (.5 + .7 * vz.o)); w = vz.w; r = vz.r; cz = vz.c * clamp(1 - talk, 0, 1); }
    if (smile) sm = .9; if (sad) sm = -.7; if (emo === 'angry') { sm = -.4; w = Math.max(w, .7); } if (emo === 'surprised') { r = Math.max(r, .85); w = Math.min(w, .35); }
    if (laughing) { sm = 1; w = .9; r = 0; } if (emo === 'smeh' && !speaking) { sm = 1; w = .95; r = 0; } if (an === 'yawn') { r = .75; w = .4; } if (an === 'sing') r = Math.max(r, .6); if (an === 'eat') { r = .3; sm = .5; }
    U.uOpen.value = clamp(o, 0, 1); U.uWide.value = w; U.uRound.value = r; U.uSmile.value = sm; U.uClose.value = cz;
    rig.smile.visible = rig.frown.visible = rig.open.visible = false; }
  if (rig.bars && global.MKBarsik) MKBarsik.frame(rig, st, T, { sun, hemi, rim, fog: scene.fog, envI: scene.environmentIntensity || 0 });
  if (global.BARSSoty) BARSSoty.setSun(sun);
  if (rig.h6 && global.BARSHeroes) BARSHeroes.frame(rig, st, T, { sun, hemi, rim, fog: scene.fog, envI: scene.environmentIntensity || 0 });
  if (rig.capM) { const hop = laughing ? Math.abs(Math.sin((an === 'laugh' ? at : T) * 16)) * rig.P.head * .08 : 0; rig.capM.position.copy(rig.capAxis).multiplyScalar(hop);
    if (rig.capBadge) { const b = rig.capBadge, p0 = b.userData.p0 || (b.userData.p0 = b.position.clone()); b.position.copy(p0).addScaledVector(rig.capAxis, hop); } }
}

// ---------- значки эффектов (спрайты) ----------
function glyphTex(txt, color, stroke) { const k = txt + color; if (texCache[k]) return texCache[k]; const t = canvasTex(128, 128, (g) => { g.font = '900 96px -apple-system, "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; if (stroke) { g.lineWidth = 12; g.strokeStyle = stroke; g.strokeText(txt, 64, 70); } g.fillStyle = color; g.fillText(txt, 64, 70); }); texCache[k] = t; return t; }
function bubbleTex(txt) { const k = 'b:' + txt; if (texCache[k]) return texCache[k]; const t = canvasTex(512, 256, (g) => { g.fillStyle = '#fff'; g.strokeStyle = '#2b1d16'; g.lineWidth = 10; g.beginPath(); g.ellipse(256, 110, 240, 95, 0, 0, 7); g.fill(); g.stroke(); g.beginPath(); g.ellipse(120, 215, 24, 18, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#2b1d16'; g.font = '800 64px -apple-system, "DejaVu Sans", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt.slice(0, 14), 256, 112); }); texCache[k] = t; return t; }
const spritePool = []; let spriteUsed = 0;
function sprite(tex, x, y, z, s, op) { let sp = spritePool[spriteUsed]; if (!sp) { sp = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false })); spritePool.push(sp); scene.add(sp); } spriteUsed++; sp.material.map = tex; sp.material.opacity = op == null ? 1 : op; sp.material.fog = true; sp.material.toneMapped = true; sp.material.needsUpdate = true; sp.position.set(x, y, z); sp.scale.set(s * (tex.image.width / tex.image.height), s, 1); sp.visible = true; return sp; }
function puffTex() { const k = 'puff'; if (texCache[k]) return texCache[k];   // 03.12.2026: облачко пара — мультяшное (белое, снизу голубоватое, с мягким голубым краем, видно и на снегу)
  const t = canvasTex(128, 128, (g) => { const C = [[64, 72, 30], [38, 78, 20], [90, 78, 20], [52, 52, 21], [78, 54, 19]]; g.filter = 'blur(1.5px)';
    g.fillStyle = 'rgba(118,150,198,.85)'; for (const [x, y, r] of C) { g.beginPath(); g.arc(x, y, r + 3.5, 0, Math.PI * 2); g.fill(); }
    const gr = g.createLinearGradient(0, 30, 0, 104); gr.addColorStop(0, '#ffffff'); gr.addColorStop(.55, '#f2f6fc'); gr.addColorStop(1, '#bfd1ea'); g.fillStyle = gr;
    for (const [x, y, r] of C) { g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill(); } }); texCache[k] = t; return t; }
function clearSprite(sp) { sp.material.fog = false; sp.material.toneMapped = false; return sp; }   // 03.12.2026: облачко пара — без тумана сцены и без тонмаппинга (в «как в кино» зимний туман делал его невидимым)
function haloTex(c) { const k = 'halo' + c; if (texCache[k]) return texCache[k]; const t = canvasTex(128, 128, (g) => { const gr = g.createRadialGradient(64, 64, 4, 64, 64, 62); gr.addColorStop(0, c); gr.addColorStop(.35, c + 'aa'); gr.addColorStop(1, c + '00'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); }); texCache[k] = t; return t; }
const themeCache = {}; let curTheme = null;
// 16.12.2026: украшение темы вынуть из общего запаса вещей по самому предмету: ключ бывает длиннее (вид, фаза), и новогодняя ёлка оставалась в запасе — её прятали каждый кадр (64, 73 — праздник без ёлки)
const dropProp = m => { for (const k in propCache) if (propCache[k] === m) delete propCache[k]; };
function showTheme(seg, T) {
  if (curTheme) curTheme.visible = false; const th = seg.theme; if (!th) return; const L = seg.lspec || {}; const indoor = L.type === 'room' || L.type === 'kitchen';
  const key = th + ':' + (indoor ? (L.type === 'kitchen' ? 'kit' : 'in') : 'out'); let g = themeCache[key];
  if (!g) { g = new THREE.Group(); const add = (type, x, z, sc, extra) => { const o = Object.assign({ id: 'th' + key + x + z, type }, extra || {}); const pm = propMesh(o); dropProp(pm); pm.position.set(x, 0, z); pm.scale.setScalar(sc || 1); pm.visible = true; g.add(pm); return pm; };
    if (th === 'halloween') { [[-4.2, -2.6, 1.3], [-2.4, -3.2, 1], [2.6, -3, 1.2], [4.4, -2.4, 1.4], [-5.2, -.6, 1.1], [5.3, -.4, 1]].forEach(([x, z, k]) => { const j = add('jack', x, z, k); j.userData.glowing = true; });
      g.userData.bats = [0, 1, 2].map(i => { const b = add('bat', -3 + i * 3, -4, 1.4); return b; }); add('garland', 0, -3.6, 1.5, { }); g.userData.halloween = true; }
    else if (th === 'newyear' && indoor) {   // 16.12.2026: дома — наряженная ёлка с подарками у окна и гирлянда по стене (без столбов: стойка стояла перед Барсиком), снеговик — только на улице
      add('garland', 0, -3.6, 1.5, { noPosts: true });
      if (L.type === 'room') { add('tree', -2.5, -2.6, 1.3, { kind: 'xmas' }); add('gift', -1.75, -1.9, 1.3); add('gift', -3.2, -1.8, 1.1, { color: '#3d8fe0' }); } }
    else if (th === 'newyear') { add('tree', -3.6, -2.8, 2.2, { kind: 'xmas' }); add('garland', 0, -3.6, 1.5); add('gift', -2.6, -2.2, 1.6); add('gift', -4.4, -1.9, 1.3, { color: '#3d8fe0' }); add('snowman', 4, -2.8, 1.3); }
    else if (th === 'birthday') { [-4, -2.6, 2.8, 4.2].forEach((x, i) => add('balloon', x, -2.4, 1.8, { color: ['#ff4d6d', '#3d8fe0', '#ffd23f', '#5fbf4a'][i] })); add('garland', 0, -3.6, 1.5); }
    themeCache[key] = g; scene.add(g); }
  g.visible = true; curTheme = g;
  if (g.userData.bats) g.userData.bats.forEach((b, i) => { b.position.x = ((T * .6 + i * 3.3) % 12) - 6; b.position.y = Math.sin(T * 2 + i) * .3 + .6; });
  if (g.userData.halloween) g.children.forEach(c => { if (c.userData.faceMat) { c.userData.faceMat.color.set(0xffc23a); sprite(haloTex('#ffb347'), c.position.x, c.position.y + .15 * c.scale.x, c.position.z + .05, .8 * c.scale.x * (1 + Math.sin(T * 4 + c.position.x) * .05), .7); } });
}
let fxCam = null;   // где будет камера в этом кадре — чтобы облачко мысли и значки над головой не обрезались верхом кадра
function fitAbove(hp, s, dx, dy, size) {   // над головой не влезает (крупный план) — сбоку от головы, ниже; у правого края — слева
  if (!fxCam) return [hp.x + dx * s, hp.y + dy * s];
  const ok = (x, y) => { const c = new THREE.Vector3(x, y + size * .5, hp.z).project(fxCam), l = new THREE.Vector3(x - size * .6, y, hp.z).project(fxCam), r = new THREE.Vector3(x + size * .6, y, hp.z).project(fxCam); return c.y < .93 && l.x > -.97 && r.x < .97 && c.z < 1; };
  const cand = [[dx, dy], [dx * 1.25, dy * .55], [dx * 1.35, dy * .2], [-dx, dy], [-dx * 1.25, dy * .55], [-dx * 1.35, dy * .2]];
  for (const [ax, ay] of cand) if (ok(hp.x + ax * s, hp.y + ay * s)) return [hp.x + ax * s, hp.y + ay * s];
  return [hp.x + dx * 1.35 * s, hp.y + dy * .2 * s]; }
function fxFor(rig, st, T) {
  if (MK3D._studio) return;   // обложка: героя снимаем отдельно на ровном фоне — без «!», сердечек и капель над головой
  const hp = new THREE.Vector3(); rig.head.getWorldPosition(hp); const s = rig.scale, an = (st.act || {}).n, at = (st.act || {}).t || 0, emo = st.emo;
  if (st.persist === 'sleep') for (let i = 0; i < 3; i++) { const p = (T * .45 + i / 3) % 1; sprite(glyphTex('Z', '#ffffff', '#2b3a6a'), hp.x + .3 + p * .3, hp.y + .3 + p * .7, hp.z, .25 * s, Math.sin(p * Math.PI)); }
  if (st.persist === 'fallen' && (st.pt || 0) < 3.5) for (let i = 0; i < 4; i++) { const a = T * 4 + i * Math.PI / 2; sprite(glyphTex('★', '#ffd23f', '#2b1d16'), hp.x + Math.cos(a) * .35, hp.y + .25, hp.z + Math.sin(a) * .35, .18 * s); }
  if (emo === 'love') for (let i = 0; i < 3; i++) { const p = (T * .5 + i / 3) % 1; sprite(glyphTex('♥', '#ff4d6d'), hp.x + Math.sin(i * 2 + T) * .35, hp.y + .4 + p * .6, hp.z, .22 * s, Math.sin(p * Math.PI)); }
  if (emo === 'surprised' && (st.et || 9) < 1.2) { const [gx, gy] = fitAbove(hp, s, .35, .55, .35 * s); sprite(glyphTex('!', '#ffd23f', '#2b1d16'), gx, gy, hp.z, .35 * s * clamp((st.et || 0) / .2, 0, 1)); }
  if (emo === 'scared' || an === 'scared') sprite(glyphTex('💧', '#7fc8ff'), hp.x + .38 * s, hp.y + .25 * s, hp.z + .1, .16 * s);
  if (emo === 'angry') sprite(glyphTex('✷', '#e8344e'), hp.x - .35 * s, hp.y + .45 * s, hp.z, .22 * s * (1 + Math.sin(T * 9) * .15));
  if (an === 'sing') for (let i = 0; i < 3; i++) { const p = (T * .6 + i / 3) % 1; sprite(glyphTex(i % 2 ? '♫' : '♪', ['#ff6fa8', '#3d8fe0', '#ffd23f'][i]), hp.x + .3 + p * .3, hp.y + .2 + p * .7, hp.z, .22 * s, Math.sin(p * Math.PI)); }
  if (an === 'think') { const [bx, by] = fitAbove(hp, s, .65, .65, .55 * s); sprite(bubbleTex(st.thinkText || '?'), bx, by, hp.z, .55 * s, ease(at / .3)); }
  if (emo === 'cry') for (const sd of [-1, 1]) { const p = (T * 1.6 + (sd > 0 ? .5 : 0)) % 1; sprite(glyphTex('💧', '#7fc8ff'), hp.x + sd * .12 * s, hp.y - .05 - p * .3, hp.z + .3 * s, .08 * s, 1 - p); }
  if (an === 'puff' && MK3D._coldAir) {   // 03.12.2026 (серия 46): на морозе выдох виден — облачко пара изо рта вперёд (вбок, если герой лицом к нам), растёт, поднимается и тает
    const fw = new THREE.Vector3(); rig.head.getWorldDirection(fw); fw.y = 0; if (fw.lengthSq() < 1e-4) fw.set(0, 0, 1); fw.normalize();
    if (Math.abs(fw.x) < .45) { fw.x += (st.face < 0 ? -1 : 1) * .9; fw.normalize(); }   // лицом к зрителю — облачко уходит в сторону, лицо не закрывает
    const p = st.act.p || 0, k0 = clamp((p - .1) / .75, 0, 1), mx = hp.x + fw.x * .34 * s, my = hp.y - .22 * s, mz = hp.z + fw.z * .34 * s + .08 * s;
    for (let i = 0; i < 4; i++) { const q = clamp(k0 * 1.3 - i * .1, 0, 1); if (q <= 0) continue; const d = (.12 + q * 1.25) * s, wob = Math.sin(i * 2.1 + T * 2.3) * .05 * s, sz = (.12 + Math.min(1, q * 1.5) * .62) * s * (1 - i * .1);
      clearSprite(sprite(puffTex(), mx + fw.x * (d + sz * .45) + fw.z * wob, my + q * q * .28 * s + i * .02 * s, mz + fw.z * (d + sz * .45) - fw.x * wob + i * .01, sz, .97 * Math.min(1, q * 4) * (1 - Math.pow(q, 2.2)) * (1 - i * .12))); } }
  if (an === 'sneeze' && st.act.p > .5 && st.act.p < .85) sprite(glyphTex('✺', '#cfe8ff'), hp.x + .3 * s, hp.y - .1, hp.z + .4, .25 * s, 1 - (st.act.p - .5) / .35);
}

// ---------- предметы ----------
const propCache = {};
// ---------- предметы: каждый собран из нескольких деталей и своих материалов (блеск, металл, дерево, бумага, ткань, воск, стекло) ----------
const V2 = (x, y) => new THREE.Vector2(x, y);
function lathe(pts, seg) { return new THREE.LatheGeometry(pts.map(([x, y]) => V2(Math.max(0, x), y)), seg || 32); }
// 11.12.2026 (серия 59 «Почему сосульки растут вниз?!»): сосулька — ледяной конус острием вниз, с наплывами-колечками; кончик на y=0, верх на y=len
function icicleGeo(len, rad, seed) { const pts = [[0, 0]]; for (let i = 1; i <= 12; i++) { const t = i / 12; pts.push([rad * Math.pow(t, .85) * (1 + .13 * Math.sin(t * 19 + seed) + .06 * Math.sin(t * 41 + seed * 1.7)), t * len]); } pts.push([0, len]); return lathe(pts, 16); }
let _iceM = null; function icicleMat() { if (_iceM) return _iceM; if (!MK3D.hq) return (_iceM = toon('#cfeeff'));
  _iceM = new THREE.MeshPhysicalMaterial({ color: '#e6f6ff', roughness: .12, clearcoat: 1, clearcoatRoughness: .05, transparent: true, opacity: .93, emissive: new THREE.Color('#7fc4ff'), emissiveIntensity: .32, envMapIntensity: 1.2 }); return _iceM; }
function taperTube(curve, n, rfn, radial) { // трубка с переменной толщиной (банан, морковка, стебли)
  radial = radial || 10; const fr = curve.computeFrenetFrames(n, false), P = [], N = [], U = [], I = [];
  for (let i = 0; i <= n; i++) { const t = i / n, c = curve.getPointAt(t), r = rfn(t); for (let j = 0; j <= radial; j++) { const a = j / radial * Math.PI * 2, nx = Math.cos(a), ny = Math.sin(a);
      const nn = fr.normals[i].clone().multiplyScalar(nx).add(fr.binormals[i].clone().multiplyScalar(ny)); P.push(c.x + nn.x * r, c.y + nn.y * r, c.z + nn.z * r); N.push(nn.x, nn.y, nn.z); U.push(j / radial, t); } }
  for (let i = 0; i < n; i++) for (let j = 0; j < radial; j++) { const a = i * (radial + 1) + j, b = a + radial + 1; I.push(a, a + 1, b, b, a + 1, b + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I); return g; }
function ext(shape, depth, bevel, curveSeg) { const b = bevel == null ? Math.min(.012, depth * .3) : bevel; const g = new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: b > 0, bevelThickness: b, bevelSize: b, bevelSegments: 3, curveSegments: curveSeg || 12 }); g.translate(0, 0, -depth / 2); return g; }
function rrect(w, h, r) { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s; }
function starShape(R, r, n) { const s = new THREE.Shape(); n = n || 5; for (let i = 0; i < n * 2; i++) { const a = Math.PI / 2 + i * Math.PI / n, q = i % 2 ? r : R; i ? s.lineTo(Math.cos(a) * q, Math.sin(a) * q) : s.moveTo(Math.cos(a) * q, Math.sin(a) * q); } s.closePath(); return s; }
const pmC = {};
function pmat(c, kind, map) { // материал предмета; в обычном режиме — мультяшный
  if (!MK3D.hq) return map ? toon(null, map) : toon(c);
  const key = (c || '') + kind + (map ? map.uuid : ''); if (pmC[key]) return pmC[key];
  const o = { color: map ? 0xffffff : col(c), map: map || null };
  let m;
  switch (kind) {
    case 'gloss': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .32, clearcoat: 1, clearcoatRoughness: .08, envMapIntensity: .9 })); break;
    case 'water': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .03, metalness: 0, clearcoat: 1, clearcoatRoughness: .02, envMapIntensity: 1.6, ior: 1.33, specularIntensity: 1 })); break;   // лужа: гладкая вода, отражает небо
    case 'plastic': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .42, clearcoat: .6, clearcoatRoughness: .2 })); break;
    case 'metal': m = new THREE.MeshStandardMaterial(Object.assign(o, { metalness: 1, roughness: .3, envMapIntensity: 1.3 })); break;
    case 'wood': m = new THREE.MeshStandardMaterial(Object.assign(o, { roughness: .72 })); break;
    case 'paper': m = new THREE.MeshStandardMaterial(Object.assign(o, { roughness: .95 })); break;
    case 'cloth': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .9, sheen: 1, sheenRoughness: .5, sheenColor: (map ? new THREE.Color(1, 1, 1) : col(c).lerp(new THREE.Color(1, 1, 1), .5)) })); break;
    case 'wax': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .55, sheen: .5, sheenColor: new THREE.Color(1, .97, .9), clearcoat: .2 })); break;
    case 'food': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .6, sheen: .3, sheenColor: new THREE.Color(1, 1, .95) })); break;
    case 'glass': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .05, transparent: true, opacity: .3, clearcoat: 1, depthWrite: false })); break;
    case 'glow': m = new THREE.MeshBasicMaterial(o); m.color.multiplyScalar(1.8); break;
    case 'ceramic': m = new THREE.MeshPhysicalMaterial(Object.assign(o, { roughness: .25, clearcoat: 1, clearcoatRoughness: .05 })); break;
    default: m = new THREE.MeshStandardMaterial(Object.assign(o, { roughness: .6 }));
  }
  return (pmC[key] = m); }
// ---------- рисунки для предметов ----------
function ctex(key, w, h, draw, rep) { if (envC[key]) return envC[key]; const t = canvasTex(w, h, draw); t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(rep[0], rep[1]); t.anisotropy = 4; return (envC[key] = t); }
const READ_FLAT = new Set(['map', 'letter', 'book', 'paper', 'newspaper']), EYE_HELD = new Set(['binoculars']);
const shadeC = (c, k) => '#' + new THREE.Color(c).multiplyScalar(k).getHexString();
const lightC = (c, k) => '#' + new THREE.Color(c).lerp(new THREE.Color(1, 1, 1), k).getHexString();
function stripesT(cols, vertical) { return ctex('stp' + cols.join() + vertical, 256, 256, (g) => { const n = cols.length; for (let i = 0; i < n; i++) { g.fillStyle = cols[i]; vertical ? g.fillRect(i * 256 / n, 0, 256 / n + 1, 256) : g.fillRect(0, i * 256 / n, 256, 256 / n + 1); } }); }
function appleT(c) { return ctex('apl' + c, 128, 128, (g) => { const gr = g.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, lightC(c, .1)); gr.addColorStop(.5, c); gr.addColorStop(1, shadeC(c, .8)); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const r = rng(5); g.globalAlpha = .35; for (let i = 0; i < 70; i++) { g.fillStyle = r() < .5 ? '#ffe9a0' : shadeC(c, .7); g.fillRect(r() * 128, r() * 128, 1 + r() * 2, 3 + r() * 6); } g.globalAlpha = 1; }); }
function speckT(c, sp, n) { return ctex('spk' + c + sp + n, 128, 128, (g) => { g.fillStyle = c; g.fillRect(0, 0, 128, 128); const r = rng(13); g.fillStyle = sp; for (let i = 0; i < n; i++) { g.beginPath(); g.arc(r() * 128, r() * 128, .6 + r() * 1.4, 0, 7); g.fill(); } }); }
function melonT() { return ctex('melon', 256, 128, (g) => { g.fillStyle = '#5aa83f'; g.fillRect(0, 0, 256, 128); g.fillStyle = '#1f5e2a'; for (let i = 0; i < 12; i++) { const x0 = i * 256 / 12; g.beginPath(); g.moveTo(x0, 0); for (let y = 0; y <= 128; y += 4) g.lineTo(x0 + Math.sin(y * .2 + i) * 5 + 6, y); for (let y = 128; y >= 0; y -= 4) g.lineTo(x0 + Math.sin(y * .2 + i) * 5 - 6, y); g.fill(); } }); }
function waffleT() { return ctex('waffle', 128, 128, (g) => { g.fillStyle = '#e2b26a'; g.fillRect(0, 0, 128, 128); g.strokeStyle = '#a8742f'; g.lineWidth = 4; for (let i = -128; i < 256; i += 22) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 128, 128); g.stroke(); g.beginPath(); g.moveTo(i + 128, 0); g.lineTo(i, 128); g.stroke(); } }, [3, 2]); }
function swirlT(a, b) { return ctex('swirl' + a + b, 256, 256, (g) => { g.fillStyle = a; g.fillRect(0, 0, 256, 256); g.strokeStyle = b; g.lineWidth = 14; g.lineCap = 'round'; g.beginPath(); for (let t = 0; t < 30; t += .05) { const r = t * 4.2, x = 128 + Math.cos(t) * r, y = 128 + Math.sin(t) * r; t ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); }); }
function giftT(c) { return ctex('gift' + c, 256, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); g.fillStyle = lightC(c, .55); for (let y = 16; y < 256; y += 40) for (let x = 16 + (y / 40 % 2) * 20; x < 256; x += 40) { g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill(); } }); }
function pagesT() { return ctex('pages', 64, 64, (g) => { g.fillStyle = '#fbf7ee'; g.fillRect(0, 0, 64, 64); g.strokeStyle = 'rgba(120,100,80,.25)'; for (let y = 2; y < 64; y += 3) { g.beginPath(); g.moveTo(0, y); g.lineTo(64, y); g.stroke(); } }); }
function cardboardT() { return ctex('cardb', 256, 256, (g) => { g.fillStyle = '#c99a5b'; g.fillRect(0, 0, 256, 256); const r = rng(3); for (let i = 0; i < 400; i++) { g.fillStyle = r() < .5 ? 'rgba(90,60,20,.12)' : 'rgba(255,230,180,.12)'; g.fillRect(r() * 256, r() * 256, 1 + r() * 3, 1 + r() * 3); } g.fillStyle = 'rgba(230,210,170,.85)'; g.fillRect(110, 0, 36, 256); }); }
function parchT(draw) { return ctex('parch' + (draw ? 'm' : ''), 256, 192, (g) => { g.fillStyle = '#efdcae'; g.fillRect(0, 0, 256, 192); const r = rng(8); for (let i = 0; i < 300; i++) { g.fillStyle = 'rgba(140,100,40,' + (r() * .12) + ')'; g.beginPath(); g.arc(r() * 256, r() * 192, 2 + r() * 10, 0, 7); g.fill(); }
  const ed = g.createRadialGradient(128, 96, 60, 128, 96, 150); ed.addColorStop(0, 'rgba(0,0,0,0)'); ed.addColorStop(1, 'rgba(110,70,20,.45)'); g.fillStyle = ed; g.fillRect(0, 0, 256, 192);
  if (draw) { g.fillStyle = 'rgba(90,150,90,.6)'; g.beginPath(); g.ellipse(80, 80, 50, 34, .4, 0, 7); g.fill(); g.beginPath(); g.ellipse(190, 120, 36, 24, -.3, 0, 7); g.fill(); g.strokeStyle = '#8a3a2a'; g.lineWidth = 3; g.setLineDash([8, 7]); g.beginPath(); g.moveTo(60, 150); g.bezierCurveTo(100, 110, 140, 160, 186, 116); g.stroke(); g.setLineDash([]);
    g.lineWidth = 5; g.beginPath(); g.moveTo(178, 108); g.lineTo(194, 124); g.moveTo(194, 108); g.lineTo(178, 124); g.stroke(); g.strokeStyle = 'rgba(60,40,20,.6)'; g.lineWidth = 2; g.beginPath(); g.arc(225, 40, 14, 0, 7); g.moveTo(225, 22); g.lineTo(225, 58); g.moveTo(207, 40); g.lineTo(243, 40); g.stroke(); } }); }
function clockT() { return ctex('clockf', 256, 256, (g) => { g.fillStyle = '#fffaf0'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#2b1d16'; g.font = 'bold 30px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2 - Math.PI / 2; if (i % 3 === 0) g.fillText(String(i), 128 + Math.cos(a) * 92, 128 + Math.sin(a) * 92); else { g.beginPath(); g.arc(128 + Math.cos(a) * 96, 128 + Math.sin(a) * 96, 4, 0, 7); g.fill(); } } }); }
function phoneT() { return ctex('phones', 128, 256, (g) => { const gr = g.createLinearGradient(0, 0, 128, 256); gr.addColorStop(0, '#5a7bff'); gr.addColorStop(1, '#c86bff'); g.fillStyle = gr; g.fillRect(0, 0, 128, 256); const cs = ['#ff6b6b', '#ffd23f', '#4cd964', '#5ac8fa', '#ff9f43', '#ffffff', '#a29bfe', '#fd79a8'];
  for (let i = 0; i < 16; i++) { const x = 14 + (i % 4) * 27, y = 40 + Math.floor(i / 4) * 34; g.fillStyle = cs[i % cs.length]; g.beginPath(); g.roundRect ? g.roundRect(x, y, 20, 20, 5) : g.rect(x, y, 20, 20); g.fill(); } g.fillStyle = 'rgba(255,255,255,.9)'; g.font = 'bold 22px sans-serif'; g.textAlign = 'center'; g.fillText('12:30', 64, 26); }); }
function weaveT(c) { return ctex('weave' + c, 128, 128, (g) => { g.fillStyle = shadeC(c, .7); g.fillRect(0, 0, 128, 128); for (let y = 0; y < 128; y += 16) for (let x = 0; x < 128; x += 16) { const o = ((x + y) / 16) % 2; const gr = o ? g.createLinearGradient(x, 0, x + 16, 0) : g.createLinearGradient(0, y, 0, y + 16); gr.addColorStop(0, shadeC(c, .8)); gr.addColorStop(.5, lightC(c, .2)); gr.addColorStop(1, shadeC(c, .8)); g.fillStyle = gr; g.beginPath(); g.roundRect ? g.roundRect(x + 1, y + 1, 14, 14, 4) : g.rect(x + 1, y + 1, 14, 14); g.fill(); } }, [6, 2]); }
/** серп месяца (растущий — светлая часть справа): диск с кратерами минус сдвинутый круг; thin — тонкий месяц, crescent — полумесяц */
function crescentT(ph) { return ctex('moon_' + ph, 256, 256, (g) => { const R = 112, c = 128; g.clearRect(0, 0, 256, 256);
  const gr = g.createRadialGradient(c - 20, c - 20, 10, c, c, R); gr.addColorStop(0, '#fffbe6'); gr.addColorStop(1, '#f3e2a8'); g.fillStyle = gr; g.beginPath(); g.arc(c, c, R, 0, 7); g.fill();
  const r = rng(78); for (let i = 0; i < 22; i++) { const a = r() * 7, d = r() * R * .85, rr = 4 + r() * 11; g.fillStyle = 'rgba(205,185,125,.35)'; g.beginPath(); g.arc(c + Math.cos(a) * d, c + Math.sin(a) * d, rr, 0, 7); g.fill(); }
  g.globalCompositeOperation = 'destination-out'; g.beginPath(); g.arc(c - (ph === 'thin' ? 40 : 72), c - (ph === 'thin' ? 6 : 10), R * 1.02, 0, 7); g.fill(); g.globalCompositeOperation = 'source-over'; }); }
function craterT() { return ctex('crater', 256, 128, (g) => { g.fillStyle = '#fff4cc'; g.fillRect(0, 0, 256, 128); const r = rng(77); for (let i = 0; i < 40; i++) { const x = r() * 256, y = r() * 128, rr = 3 + r() * 12; g.fillStyle = 'rgba(200,180,120,.35)'; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,240,.5)'; g.beginPath(); g.arc(x - 1, y - 1, rr, Math.PI * 1.1, Math.PI * 1.8); g.stroke(); } }); }
function coinT() { return ctex('coin', 128, 128, (g) => { g.fillStyle = '#808080'; g.fillRect(0, 0, 128, 128); g.fillStyle = '#ffffff'; g.beginPath(); const s = 40; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? s * .45 : s; i ? g.lineTo(64 + Math.cos(a) * q, 64 + Math.sin(a) * q) : g.moveTo(64 + Math.cos(a) * q, 64 + Math.sin(a) * q); } g.fill(); g.strokeStyle = '#ffffff'; g.lineWidth = 5; g.beginPath(); g.arc(64, 64, 56, 0, 7); g.stroke(); }); }
function compassT() { return ctex('compass', 128, 128, (g) => { g.fillStyle = '#fbf3e0'; g.fillRect(0, 0, 128, 128); g.strokeStyle = '#5a3a20'; g.lineWidth = 2; g.beginPath(); g.arc(64, 64, 56, 0, 7); g.stroke();
  g.fillStyle = '#2b1d16'; g.font = 'bold 22px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; [['С', 64, 18], ['Ю', 64, 110], ['В', 110, 64], ['З', 18, 64]].forEach(([c, x, y]) => g.fillText(c, x, y));
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; g.beginPath(); g.moveTo(64 + Math.cos(a) * 44, 64 + Math.sin(a) * 44); g.lineTo(64 + Math.cos(a) * 50, 64 + Math.sin(a) * 50); g.stroke(); } }); }
function wingT(c) { return ctex('wing' + c, 64, 64, (g) => { g.fillStyle = c; g.fillRect(0, 0, 64, 64); g.strokeStyle = '#2b1d16'; g.lineWidth = 5; g.beginPath(); g.arc(32, 32, 29, 0, 7); g.stroke(); g.fillStyle = '#ffffff'; g.beginPath(); g.arc(22, 26, 6, 0, 7); g.fill(); g.fillStyle = '#2b1d16'; g.beginPath(); g.arc(40, 36, 5, 0, 7); g.fill(); }); }
function pineT() { return ctex('pine', 128, 128, (g) => { g.fillStyle = '#6b4424'; g.fillRect(0, 0, 128, 128); for (let y = 0; y < 128; y += 14) for (let x = 0; x < 128; x += 16) { const xx = x + ((y / 14) % 2) * 8; const gr = g.createRadialGradient(xx, y + 10, 2, xx, y + 6, 12); gr.addColorStop(0, '#a87444'); gr.addColorStop(1, '#4a2c14'); g.fillStyle = gr; g.beginPath(); g.ellipse(xx, y + 7, 8, 7, 0, 0, 7); g.fill(); } }); }
function knitT(c) { return ctex('knit' + c, 128, 128, (g) => { g.fillStyle = shadeC(c, .82); g.fillRect(0, 0, 128, 128); for (let x = 0; x < 128; x += 16) for (let y = 0; y < 128; y += 12) { for (const s of [-1, 1]) { const gr = g.createLinearGradient(x + 8, y, x + 8 + s * 7, y + 10); gr.addColorStop(0, lightC(c, .25)); gr.addColorStop(1, shadeC(c, .9)); g.fillStyle = gr; g.beginPath(); g.ellipse(x + 8 + s * 3.5, y + 6, 3.6, 6.5, -s * .5, 0, 7); g.fill(); } } }, [6, 2]); }
function knitMat(c) { if (!MK3D.hq) return toon(c); const k = 'knit' + c; if (matCache[k]) return matCache[k]; return (matCache[k] = new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: knitT(c), bumpMap: knitT(c), bumpScale: 1.4, roughness: .92, sheen: 1, sheenRoughness: .45, sheenColor: col(c).lerp(new THREE.Color(1, 1, 1), .5) })); }
function cheeseT() { return ctex('cheese', 256, 128, (g) => { g.fillStyle = '#ffd23f'; g.fillRect(0, 0, 256, 128); const r = rng(4); for (let i = 0; i < 22; i++) { const x = r() * 256, y = 12 + r() * 104, rr = 4 + r() * 11; const gr = g.createRadialGradient(x - rr * .3, y - rr * .3, 1, x, y, rr); gr.addColorStop(0, '#c99a14'); gr.addColorStop(1, '#e8b820'); g.fillStyle = gr; g.beginPath(); g.ellipse(x, y, rr, rr * .85, 0, 0, 7); g.fill(); } }); }
function stoneT() { return ctex('stone', 256, 256, (g) => { g.fillStyle = '#b8b2a8'; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(80,70,60,.45)'; g.lineWidth = 3; for (let y = 0; y < 256; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke(); for (let x = ((y / 32) % 2) * 32; x < 256; x += 64) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 32); g.stroke(); } } const r = rng(6); for (let i = 0; i < 300; i++) { g.fillStyle = 'rgba(' + (r() < .5 ? '255,255,255' : '60,50,40') + ',.08)'; g.fillRect(r() * 256, r() * 256, 4, 4); } }, [2, 2]); }
function fabricT(a, b) { return ctex('fab' + a + b, 128, 128, (g) => { g.fillStyle = a; g.fillRect(0, 0, 128, 128); g.fillStyle = b; for (let i = 0; i < 4; i++) g.fillRect(i * 32, 0, 16, 128); }); }
function propMesh(p) {
  const key = p.id + p.type + (p.color || '') + (p.phase || '') + (p.low ? 'L' : '') + (p.skyMoon ? 'S' : '') + (p.main ? 'M' : '') + (p.frozen ? 'F' : '') + (p.bare ? 'B' : '') + (p.kind || ''); if (propCache[key]) return propCache[key];
  const g = new THREE.Group(), t = p.type, cl = p.color;
  const A = (geo, mat, par, ol) => mesh(geo, mat, ol == null ? .04 : ol, par || g); // деталь
  const P = (c, k, map) => pmat(c, k, map);
  switch (t) {
    case 'ball': { const b = A(G.sph(.17, 40, 28), P(null, 'gloss', cl ? stripesT([cl, '#ffffff', cl, '#ffffff', cl, '#ffffff'], true) : stripesT(['#e8344e', '#ffffff', '#3d8fe0', '#ffd23f', '#ffffff', '#5fbf4a'], true))); b.position.y = .17; b.rotation.z = .4;
      const cap = A(G.sph(.03, 16, 10), P('#ffffff', 'gloss'), b, 0); cap.position.y = .168; cap.scale.y = .35; break; }
    case 'apple': { const c0 = cl || '#e23b3b'; const b = A(lathe([[0, .005], [.05, 0], [.1, .025], [.125, .075], [.122, .135], [.095, .19], [.05, .205], [.018, .19], [0, .175]], 36), P(null, 'gloss', appleT(c0)));
      const st = A(taperTube(new THREE.CatmullRomCurve3([new THREE.Vector3(0, .17, 0), new THREE.Vector3(.005, .22, 0), new THREE.Vector3(.02, .25, 0)]), 8, tt => .009 - tt * .003, 6), P('#5a3a22', 'wood'), g, 0);
      const lf = A(leafGeo(false), P('#5fbf4a', 'plastic'), g, 0); lf.scale.setScalar(.08); lf.position.set(.022, .235, 0); lf.rotation.set(.2, 0, -1.1); break; }
    case 'fish': { const c0 = cl || '#4fa3e0';   // голубая: оранжевая рыбка терялась в лапах рыжего Барсика
    const body = new THREE.Group(); body.position.y = .1; g.add(body);
      const b = A(lathe([[0, -.16], [.03, -.14], [.06, -.08], [.07, 0], [.06, .07], [.035, .13], [0, .16]], 28), P(c0, 'gloss'), body); b.rotation.z = Math.PI / 2; b.scale.set(1, 1, .62);
      const tf = new THREE.Shape(); tf.moveTo(0, 0); tf.quadraticCurveTo(-.06, .07, -.1, .09); tf.quadraticCurveTo(-.08, 0, -.1, -.09); tf.quadraticCurveTo(-.06, -.07, 0, 0); const tl = A(ext(tf, .01, .003), P(shadeC(c0, .85), 'gloss'), body); tl.position.x = -.15;
      const df = new THREE.Shape(); df.moveTo(-.05, 0); df.quadraticCurveTo(0, .07, .06, 0); df.lineTo(-.05, 0); const d = A(ext(df, .008, .002), P(shadeC(c0, .85), 'gloss'), body); d.position.y = .055;
      for (const s of [-1, 1]) { const e = A(G.sph(.018, 14, 10), P('#ffffff', 'gloss'), body, 0); e.position.set(.1, .015, s * .036); const pu = A(G.sph(.01, 10, 8), P('#111111', 'gloss'), body, 0); pu.position.set(.112, .015, s * .044); } break; }
    case 'box': { const tx = cardboardT(); const b = A(G.box(.36, .26, .28), P(null, 'paper', tx)); b.position.y = .13;
      for (const s of [-1, 1]) { const f = new THREE.Group(); f.position.set(0, .26, s * .14); g.add(f); const fl = A(G.box(.36, .005, .13), P(null, 'paper', tx), f, .02); fl.position.z = s * .065; f.rotation.x = s * .55; } break; }
    case 'gift': { const c0 = cl || '#8d5cf6', rb = '#ffd23f'; const b = A(ext(rrect(.32, .32, .03), .28, .01), P(null, 'paper', giftT(c0))); b.rotation.x = -Math.PI / 2; b.position.y = .14 + .14 * 0; b.position.y = .14;
      A(G.box(.355, .265, .06), P(rb, 'gloss'), g, 0).position.y = .13; A(G.box(.06, .265, .355), P(rb, 'gloss'), g, 0).position.y = .13;
      // крышка на петле сзади — «Барсик открывает подарок»: крышка откидывается, из коробки звёздочки
      const lid = new THREE.Group(); lid.position.set(0, .262, -.17); g.add(lid); g.userData.lid = lid; g.userData.lidOpen = 1.95;
      const lp0 = A(G.box(.345, .055, .345), P(null, 'paper', giftT(c0)), lid, .02); lp0.position.set(0, .027, .17);
      A(G.box(.355, .062, .06), P(rb, 'gloss'), lid, 0).position.set(0, .027, .17); A(G.box(.06, .062, .355), P(rb, 'gloss'), lid, 0).position.set(0, .027, .17);
      for (const s of [-1, 1]) { const lp = A(new THREE.TorusGeometry(.055, .018, 12, 32), P(rb, 'gloss'), lid, .03); lp.position.set(s * .055, .073, .17); lp.rotation.z = -s * .55; lp.scale.set(1, .62, .45); }
      A(G.sph(.026, 14, 10), P(rb, 'gloss'), lid, 0).position.set(0, .06, .17); for (const s of [-1, 1]) { const tl = A(G.box(.028, .1, .006), P(rb, 'gloss'), lid, 0); tl.position.set(s * .025, .01, .352); tl.rotation.z = s * .35; } break; }
    case 'flower': { const c0 = cl || '#ff7ab8'; const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(.02, .15, 0), new THREE.Vector3(-.01, .3, .01), new THREE.Vector3(0, .38, 0)]);
      A(taperTube(cv, 16, tt => .009 - tt * .003, 6), P('#3f9a3a', 'plastic'), g, 0);
      for (const s of [-1, 1]) { const lf = A(leafGeo(false), P('#4fae45', 'plastic'), g, 0); lf.scale.setScalar(.1); lf.position.set(s * .006, .12 + (s > 0 ? .05 : 0), 0); lf.rotation.set(0, s > 0 ? 0 : Math.PI, -1 + s * .2); }
      const hd = new THREE.Group(); hd.position.y = .38; hd.rotation.x = .5; g.add(hd);
      const bas = new THREE.Matrix4().makeBasis(new THREE.Vector3(0, 0, 1), new THREE.Vector3(1, 0, 0), new THREE.Vector3(0, 1, 0)); for (let i = 0; i < 9; i++) { const gq = new THREE.Group(); gq.rotation.y = i / 9 * Math.PI * 2; hd.add(gq); const pe = A(leafGeo(false), P(c0, 'plastic'), gq, 0); pe.quaternion.setFromRotationMatrix(bas); pe.rotateX(-.35); pe.scale.set(.11, .085, .11); pe.material = pe.material; }
      const ctr = A(G.sph(.025, 16, 10), P(null, 'food', speckT('#ffc21a', '#c47a08', 60)), hd, 0); ctr.scale.y = .55; ctr.position.y = .008; break; }
    case 'book': { const c0 = cl || '#2f7de1'; const bk = new THREE.Group(); bk.position.y = .03; g.add(bk);
      for (const y of [-.024, .024]) { const cv = A(ext(rrect(.28, .2, .012), .008, .002), P(c0, 'plastic'), bk, .02); cv.rotation.x = -Math.PI / 2; cv.position.y = y; }
      const pg = A(G.box(.27, .04, .19), P(null, 'paper', pagesT()), bk, 0); pg.position.x = .005; const sp = A(G.cyl(.028, .028, .2, 16, true), P(c0, 'plastic'), bk, 0); sp.rotation.x = Math.PI / 2; sp.position.x = -.135; sp.scale.x = .6;
      const lb = A(G.box(.12, .003, .05), P('#ffd23f', 'gloss'), bk, 0); lb.position.set(.01, .03, 0); break; }
    case 'star': { const s = A(ext(starShape(.16, .075), .05, .015), P(cl || '#ffd23f', MK3D.hq ? 'gloss' : 'gloss')); s.position.y = .17; break; }
    case 'cake': { const c0 = cl || '#ff8fb1'; A(lathe([[0, 0], [.19, 0], [.19, .12], [0, .12]], 40), P(null, 'food', speckT('#f7d6a8', '#e8b878', 140))).position.y = 0;
      A(lathe([[0, .12], [.192, .12], [.198, .16], [.18, .175], [0, .175]], 40), P(c0, 'gloss')); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2, dl = .03 + (i % 3) * .015; const d = A(G.cap(.014, dl), P(c0, 'gloss'), g, 0); d.position.set(Math.cos(a) * .195, .13 - dl / 2, Math.sin(a) * .195); }
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; const b = A(G.sph(.022, 12, 10), P('#d8213a', 'gloss'), g, 0); b.position.set(Math.cos(a) * .13, .19, Math.sin(a) * .13); }
      const cd = A(G.cyl(.01, .01, .1, 10), P(null, 'wax', stripesT(['#7fb3ff', '#ffffff'], false)), g, 0); cd.position.y = .225; const fl = A(G.sph(.016, 10, 8), P('#ffb703', 'glow'), g, 0); fl.position.y = .29; fl.scale.y = 1.7; g.userData.flames = [fl]; break; }
    case 'bone': { const c0 = cl || '#fff3dc'; A(G.cap(.032, .2, 6, 14), P(c0, 'food')).rotation.z = Math.PI / 2; for (const s of [-1, 1]) for (const d of [-1, 1]) { const b = A(G.sph(.045, 16, 12), P(c0, 'food'), g, .04); b.position.set(s * .13, d * .03, 0); } g.children.forEach(c => c.position.y += .05); break; }
    case 'carrot': { const c0 = cl || '#ff8a1f'; const pts = []; for (let i = 0; i <= 20; i++) { const y = i / 20 * .28; const r = .048 * Math.pow(i / 20, .55) * (1 + Math.sin(i * 2.2) * .04); pts.push([r, y]); } pts.push([0, .285]);
      const b = A(lathe(pts, 24), P(c0, 'food')); b.position.y = 0;
      for (let i = 0; i < 5; i++) { const lf = A(leafGeo(true), P('#3f9a3a', 'plastic'), g, 0); lf.scale.set(.14, .14, .14); lf.position.y = .28; lf.rotation.set((i - 2) * .25, i * 1.2, (i - 2) * .2); }
      g.rotation.z = 0; break; }
    case 'cheese': {   // 17.12.2026 (серия 77 «Кто прогрыз сыр?!»): был плоский клин с точками — дырок не видно; теперь высокий кусок, на срезе к зрителю пять больших круглых дырок — настоящие углубления
      const W = .36, Hc = .21, fs = rrect(W, Hc, .018); for (const [hx, hy, hr] of [[-.105, .035, .042], [-.02, -.045, .034], [.06, .04, .05], [.125, -.05, .026], [-.12, -.06, .022]]) { const ho = new THREE.Path(); ho.absarc(hx, hy, hr, 0, Math.PI * 2, true); fs.holes.push(ho); }
      const fr = A(ext(fs, .05, .006, 28), P('#ffc93c', 'gloss')); fr.position.set(0, Hc / 2 + .006, .075); const inn = A(G.box(W - .03, Hc - .03, .004), P('#d98a14', 'wax'), g, 0); inn.position.set(0, Hc / 2 + .006, .052);
      const tri = new THREE.Shape(); tri.moveTo(-W / 2, 0); tri.lineTo(W / 2, 0); tri.lineTo(.03, .2); tri.lineTo(-.03, .2); tri.closePath(); const bd = A(ext(tri, Hc, .006), P('#ffd35a', 'gloss')); bd.rotation.x = -Math.PI / 2; bd.position.set(0, Hc / 2 + .006, .05);
      for (const [tx, tz, tr] of [[-.06, .0, .022], [.05, -.05, .028], [0, .03, .014]]) { const d = A(G.cyl(tr, tr, .003, 24), P('#e8a527', 'wax'), g, 0); d.position.set(tx, Hc + .013, tz); }
      g.userData.heldS = 1; g.userData.mainK = 1.9; g.userData.gripBack = .1; break; }
    case 'airball': case 'balloon': { const air = p.type === 'airball', c0 = cl || (air ? '#2f86e8' : '#ff4d6d'), bg = new THREE.Group(); g.add(bg);   /* 15.12.2026 (серия 69): шар — отдельной группой (ниточка тянется до лапы); airball — надут ртом: синий, без ниточки, лежит на боку */
      const b = A(lathe(new THREE.SplineCurve([[0, 0], [.02, .006], [.085, .06], [.15, .15], [.18, .255], [.16, .35], [.095, .41], [0, .43]].map(q => new THREE.Vector2(q[0], q[1]))).getPoints(34).map(v => [Math.max(0, v.x), v.y]), 40), P(c0, 'gloss'), bg, .03); b.position.y = .02;
      const kn = A(G.cone(.02, .03, 10), P(c0, 'gloss'), bg, 0); kn.position.y = .01; bg.position.y = air ? .02 : .6; g.userData.bal = bg; if (air) { g.userData.heldS = 1; break; }
      const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 1, 0), new THREE.Vector3(.03, .67, 0), new THREE.Vector3(-.02, .33, 0), new THREE.Vector3(.01, 0, 0)]), str = A(new THREE.TubeGeometry(cv, 24, .0045, 5), P('#f2f2f2', 'plastic'), g, 0); str.scale.y = .6; g.userData.str = str;
      g.userData.float = true; g.userData.overHead = true; break; }
    case 'key': { const c0 = cl || '#ffd23f'; const k = new THREE.Group(); k.position.y = .05; k.rotation.x = -Math.PI / 2 + .25; g.add(k);
      const bow = A(G.tor(.045, .014, 12, 32), P(c0, 'metal'), k, .03); bow.position.x = -.09; for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + Math.PI / 4; const lb = A(G.sph(.016, 10, 8), P(c0, 'metal'), k, 0); lb.position.set(-.09 + Math.cos(a) * .058, Math.sin(a) * .058, 0); }
      const sh = A(G.cyl(.011, .011, .17, 12), P(c0, 'metal'), k, .03); sh.rotation.z = Math.PI / 2; sh.position.x = .03; A(G.tor(.016, .006, 8, 16), P(c0, 'metal'), k, 0).position.x = -.04;
      for (const [x, h] of [[.09, .045], [.065, .03]]) { const tb = A(G.box(.016, h, .01), P(c0, 'metal'), k, 0); tb.position.set(x, -h / 2 - .005, 0); } break; }
    case 'cup': { const c0 = cl || '#ffffff'; A(lathe([[0, 0], [.065, 0], [.07, .005], [.085, .15], [.083, .16], [.075, .16], [.068, .02], [0, .02]], 36), P(c0, 'ceramic'));
      const band = A(lathe([[.077, .1], [.083, .1], [.085, .125], [.079, .125]], 36), P('#e8344e', 'ceramic'), g, 0); const tea = A(G.cyl(.074, .074, .004, 32), P('#7a4a2a', 'gloss'), g, 0); tea.position.y = .13;
      const h = A(G.tor(.04, .011, 12, 24, Math.PI * 1.15), P(c0, 'ceramic'), g, .03); h.position.set(.09, .085, 0); h.rotation.z = -Math.PI / 2 - .1; break; }
    case 'pumpkin': case 'jack': { const c0 = cl || '#ff8a1f', jack = t === 'jack'; const geo = G.sph(.17, 48, 32); const pp = geo.attributes.position, v = new THREE.Vector3();
      for (let i = 0; i < pp.count; i++) { v.fromBufferAttribute(pp, i); const a = Math.atan2(v.z, v.x), rib = 1 - .1 * Math.pow(1 - Math.abs(Math.cos(a * 4)), 2.2), yy = v.y / .17; const dimple = 1 - .25 * Math.pow(Math.max(0, Math.abs(yy) - .75) / .25, 2);
        v.x *= rib; v.z *= rib; v.y *= .78 * (Math.abs(yy) > .85 ? dimple : 1); pp.setXYZ(i, v.x, v.y, v.z); } geo.computeVertexNormals();
      const b = A(geo, P(c0, 'food'), g, .03); b.position.y = .135; b.scale.set(1.12, 1, 1.12);
      A(taperTube(new THREE.CatmullRomCurve3([new THREE.Vector3(0, .24, 0), new THREE.Vector3(.005, .29, 0), new THREE.Vector3(.03, .32, .01)]), 10, tt => .022 - tt * .01, 8), P('#6b7a3a', 'wood'), g, .04);
      const cv = new THREE.CatmullRomCurve3(Array.from({ length: 12 }, (_, i) => new THREE.Vector3(.03 + Math.cos(i * .9) * .025 + i * .006, .26 + Math.sin(i * .9) * .02, .02 + Math.sin(i * .9) * .025))); A(new THREE.TubeGeometry(cv, 40, .003, 4), P('#5a8a3a', 'plastic'), g, 0);
      if (jack) { const fm = new THREE.MeshBasicMaterial({ color: 0x3a1a08 }); fm.toneMapped = false; g.userData.faceMat = fm; const shp = (pts) => { const sh = new THREE.Shape(); pts.forEach((q, i) => i ? sh.lineTo(q[0], q[1]) : sh.moveTo(q[0], q[1])); return new THREE.ShapeGeometry(sh); };
        for (const sx of [-1, 1]) { const e = new THREE.Mesh(shp([[-.035, 0], [.035, 0], [0, .05]]), fm); e.position.set(sx * .065, .165, .176); e.rotation.y = sx * .35; e.rotation.x = -.2; g.add(e); }
        const mo = new THREE.Mesh(shp([[-.09, .02], [-.05, -.01], [-.03, .015], [0, -.02], [.03, .015], [.05, -.01], [.09, .02], [.06, -.04], [-.06, -.04]]), fm); mo.position.set(0, .095, .18); g.add(mo); fm.polygonOffset = true; fm.polygonOffsetFactor = -2;
        g.updateMatrixWorld(true); const rc = new THREE.Raycaster(), wv = new THREE.Vector3(); for (const fmesh of g.children.filter(o => o.material === fm)) { fmesh.rotation.set(0, 0, 0); fmesh.updateMatrixWorld(true); const pa = fmesh.geometry.attributes.position;
          for (let i = 0; i < pa.count; i++) { wv.set(pa.getX(i), pa.getY(i), 0).applyMatrix4(fmesh.matrixWorld); rc.set(new THREE.Vector3(wv.x, wv.y, 1), new THREE.Vector3(0, 0, -1)); const hit = rc.intersectObject(b, false)[0]; if (hit) { const loc = fmesh.worldToLocal(hit.point.clone()); pa.setZ(i, loc.z + .003); } }
          pa.needsUpdate = true; fmesh.geometry.computeVertexNormals(); }
        g.userData.glowY = .14; g.userData.glowS = .75; g.userData.glowC = '#ffb347'; }
      break; }
    case 'mushroom': { const c0 = cl || '#e8344e'; A(lathe([[0, 0], [.06, 0], [.05, .02], [.042, .08], [.045, .14], [0, .14]], 24), P('#f6efe2', 'food'));
      A(lathe([[0, .13], [.12, .13], [.16, .125], [.17, .14], [.14, .19], [.08, .225], [0, .23]], 36), P(c0, 'gloss')); const gl3 = A(G.cyl(.15, .15, .003, 36), P('#f3e6d0', 'food'), g, 0); gl3.position.y = .128;
      const capM = g.children[g.children.length - 2]; g.updateMatrixWorld(true); const rc = new THREE.Raycaster(), ctr = new THREE.Vector3(0, .12, 0); const r = rng(11);
      for (let i = 0; i < 10; i++) { const a = r() * Math.PI * 2, el = .2 + r() * 1.1; const dir = new THREE.Vector3(Math.cos(a) * Math.cos(el), Math.sin(el), Math.sin(a) * Math.cos(el)).normalize(); rc.set(ctr.clone().addScaledVector(dir, 1), dir.clone().negate()); const hit = rc.intersectObject(capM, false)[0]; if (!hit) continue;
        const d = A(G.sph(.016 + r() * .009, 14, 10), P('#ffffff', 'food'), g, 0); d.position.copy(hit.point); d.lookAt(hit.point.clone().add(hit.face.normal)); d.scale.z = .3; }
      break; }
    case 'umbrella': { const c0 = cl || '#3d8fe0'; const cn = new THREE.Group(); cn.position.y = .62; g.add(cn); const N = 8, segs = 10, P2 = [], I2 = [], C2 = [];
      const ca = new THREE.Color(c0), cb = new THREE.Color(lightC(c0, .45));
      for (let i = 0; i <= N * segs; i++) { const a = i / (N * segs) * Math.PI * 2, f = (i % segs) / segs, sag = Math.sin(f * Math.PI) * .035; for (let k = 0; k <= 6; k++) { const rr = k / 6 * .4, y = .2 * (1 - Math.pow(k / 6, 1.6)) - (k === 6 ? sag : sag * k / 6 * .5); P2.push(Math.cos(a) * rr * (1 - sag * .3 * k / 6), y, Math.sin(a) * rr * (1 - sag * .3 * k / 6)); const cc = Math.floor(i / segs) % 2 ? ca : cb; C2.push(cc.r, cc.g, cc.b); } }
      for (let i = 0; i < N * segs; i++) for (let k = 0; k < 6; k++) { const a = i * 7 + k, b = a + 7; I2.push(a, b, a + 1, b, b + 1, a + 1); }
      const ug = new THREE.BufferGeometry(); ug.setAttribute('position', new THREE.Float32BufferAttribute(P2, 3)); ug.setAttribute('color', new THREE.Float32BufferAttribute(C2, 3)); ug.setIndex(I2); ug.computeVertexNormals();
      const um = MK3D.hq ? new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: .45, clearcoat: .5, side: THREE.DoubleSide, sheen: .3 }) : new THREE.MeshToonMaterial({ vertexColors: true, gradientMap: grad, side: THREE.DoubleSide }); A(ug, um, cn, .02);
      A(G.cyl(.008, .008, .62, 8), P('#3a3a3a', 'metal'), g, 0).position.y = .31 + .02; A(G.sph(.014, 10, 8), P('#3a3a3a', 'metal'), cn, 0).position.y = .22; g.userData.heldS = 1.3; g.userData.overHead = true;   // в лапе — над головой, как настоящий зонтик
      const hv = new THREE.CatmullRomCurve3([new THREE.Vector3(0, .05, 0), new THREE.Vector3(0, 0, 0), new THREE.Vector3(.03, -.04, 0), new THREE.Vector3(.07, -.01, 0), new THREE.Vector3(.07, .03, 0)]); const hh = A(new THREE.TubeGeometry(hv, 16, .014, 8), P('#7a4e30', 'wood'), g, .03); hh.position.y = .04; break; }
    case 'candy': { const c0 = cl || '#ff6fa8'; const tx = stripesT([c0, '#ffffff'], true); tx.repeat.set(3, 1); const b = A(G.sph(.065, 28, 18), P(null, 'gloss', tx)); b.scale.set(1.35, 1, 1); b.position.y = .07; b.rotation.x = .6;
      for (const s of [-1, 1]) { const w = A(lathe([[0, 0], [.035, .01], [.05, .05], [.065, .08], [.03, .07], [0, .085]], 10), P(c0, 'gloss'), g, .02); w.rotation.z = -s * Math.PI / 2; w.position.set(s * .07, .07, 0); } break; }
    case 'icecream': { const c0 = cl || '#ffb3c8'; const cn = A(lathe([[0, 0], [.07, .2], [.075, .21], [0, .21]], 28), P(null, 'food', waffleT())); cn.position.y = 0;
      for (const [c1, y, r] of [[c0, .245, .078], ['#fff3e0', .33, .066]]) { const s = A(G.sph(r, 28, 20), P(c1, 'food'), g, .03); s.position.y = y; const rim = A(G.tor(r * .95, r * .22, 10, 28), P(c1, 'food'), g, 0); rim.rotation.x = Math.PI / 2; rim.position.y = y - r * .55; }
      const r = rng(2); const cols = ['#ff4d6d', '#3d8fe0', '#ffd23f', '#5fbf4a', '#ffffff']; for (let i = 0; i < 18; i++) { const u = r() * 2 - 1, a = r() * 6.28, s2 = Math.sqrt(1 - u * u); if (u < -.2) continue; const sp = A(G.cap(.004, .012, 2, 6), P(cols[i % 5], 'gloss'), g, 0); sp.position.set(s2 * Math.cos(a) * .067, .33 + u * .067, s2 * Math.sin(a) * .067); sp.rotation.set(r() * 3, r() * 3, r() * 3); }
      const ch = A(G.sph(.02, 14, 10), P('#d8213a', 'gloss'), g, 0); ch.position.y = .405; break; }
    case 'lollipop': { const c0 = cl || '#ff4d6d'; A(G.cyl(.008, .008, .3, 8), P('#ffffff', 'paper'), g, 0).position.y = .15; const l = A(new THREE.CylinderGeometry(.1, .1, .03, 40), P(null, 'gloss', swirlT(c0, '#ffffff')), g, .03); l.rotation.x = Math.PI / 2; l.position.y = .38;
      const rb = A(G.tor(.016, .006, 8, 16), P('#5fbf4a', 'gloss'), g, 0); rb.position.y = .285; rb.scale.x = 1.6; break; }
    case 'banana': { const c0 = cl || '#ffd23f'; const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(-.13, .11, 0), new THREE.Vector3(-.06, .05, 0), new THREE.Vector3(.04, .04, 0), new THREE.Vector3(.13, .11, 0)]);
      const bgeo = taperTube(cv, 24, tt => .038 * Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, tt * .96 + .02))), .55) + .004, 5); bgeo.computeBoundingBox(); const bc = bgeo.boundingBox.getCenter(new THREE.Vector3()); bgeo.translate(-bc.x, -bc.y, -bc.z); const b = A(bgeo, P(c0, 'food')); b.position.copy(bc); for (const [tt, c1] of [[0, '#5a3a22'], [1, '#6a7a2a']]) { const q = cv.getPointAt(tt); const e = A(G.sph(.01, 8, 6), P(c1, 'wood'), g, 0); e.position.copy(q); } break; }
    case 'pear': { const c0 = cl || '#b8d84a'; A(lathe([[0, 0], [.06, .005], [.105, .05], [.112, .1], [.085, .16], [.055, .21], [.045, .25], [.02, .275], [0, .28]], 36), P(null, 'gloss', speckT(c0, shadeC(c0, .7), 120)));
      A(taperTube(new THREE.CatmullRomCurve3([new THREE.Vector3(0, .27, 0), new THREE.Vector3(.01, .31, 0), new THREE.Vector3(.025, .33, 0)]), 8, tt => .007 - tt * .002, 6), P('#5a3a22', 'wood'), g, 0); break; }
    case 'watermelon': { const w = A(G.sph(.22, 40, 28), P(null, 'gloss', melonT())); w.scale.set(1.18, .92, .92); w.position.y = .2; w.rotation.z = Math.PI / 2; break; }
    case 'honey': { A(lathe([[0, 0], [.1, 0], [.13, .06], [.135, .13], [.11, .2], [.08, .22], [.085, .24], [.075, .25], [0, .25]], 36), P('#c88a30', 'ceramic'));
      const lab = A(lathe([[.133, .09], [.137, .09], [.137, .15], [.133, .15]], 36), P('#fff3d0', 'paper'), g, 0);
      A(lathe([[0, .245], [.075, .245], [.075, .255], [0, .26]], 24), P('#ffb514', 'gloss'), g, 0); for (let i = 0; i < 5; i++) { const a = i * 1.3, dl = .03 + (i % 3) * .02; const d = A(G.cap(.012, dl), P('#ffb514', 'gloss'), g, 0); d.position.set(Math.cos(a) * .088, .235 - dl / 2, Math.sin(a) * .088); }
      const dp = A(G.cyl(.006, .006, .22, 8), P('#a8743f', 'wood'), g, 0); dp.position.set(.03, .3, 0); dp.rotation.z = -.35; const dh = A(lathe([[0, 0], [.02, .005], [.022, .03], [.02, .045], [0, .05]], 12), P('#a8743f', 'wood'), g, 0); dh.position.set(-.005, .2, 0); dh.rotation.z = -.35; break; }
    case 'wateringcan': { const c0 = cl || '#4caf6a'; const b = A(lathe([[0, 0], [.1, 0], [.115, .02], [.115, .17], [.1, .19], [.04, .2], [0, .2]], 32), P(c0, 'plastic')); b.scale.z = .8;   // лейка: носик вдоль +x, ручка сверху-сзади
      const sp = A(G.cyl(.012, .022, .26, 12), P(c0, 'plastic'), g, 0); sp.position.set(.17, .14, 0); sp.rotation.z = -1.0; const rs = A(G.cyl(.035, .014, .04, 16), P(shadeC(c0, .85), 'plastic'), g, 0); rs.position.set(.285, .215, 0); rs.rotation.z = -1.0;
      const hd = A(G.tor(.075, .012, 8, 24, Math.PI * 1.1), P(shadeC(c0, .85), 'plastic'), g, 0); hd.position.set(-.04, .2, 0); hd.rotation.z = .25;
      g.userData.spout = new THREE.Vector3(.31, .23, 0); g.userData.heldS = 1; g.userData.overHead = true; break; }
    case 'bucket': { const c0 = cl || '#3d8fe0'; const b = A(lathe([[0, 0], [.11, 0], [.15, .22], [.16, .225], [.155, .235], [.14, .23], [.1, .015], [0, .015]], 36), P(c0, 'plastic')); b.material.side = THREE.DoubleSide;
      for (const y of [.06, .16]) { const rr = .11 + (y / .22) * .04; const band = A(G.tor(rr + .004, .005, 8, 40), P(shadeC(c0, .85), 'plastic'), g, 0); band.rotation.x = Math.PI / 2; band.position.y = y; }
      const hd = A(G.tor(.155, .006, 8, 32, Math.PI), P('#9a9a9a', 'metal'), g, 0); hd.position.y = .225; hd.rotation.y = .3; break; }
    case 'shovel': { const c0 = cl || '#e8344e'; const hd = A(G.cyl(.012, .012, .36, 10), P('#d9a066', 'wood'), g, .03); hd.position.y = .3; const tg = A(G.cap(.014, .07, 4, 8), P(c0, 'plastic'), g, .03); tg.rotation.z = Math.PI / 2; tg.position.y = .49;
      const bs = new THREE.Shape(); bs.moveTo(-.06, 0); bs.lineTo(.06, 0); bs.lineTo(.065, -.1); bs.quadraticCurveTo(0, -.18, -.065, -.1); bs.closePath(); const bl = A(ext(bs, .01, .004), P(c0, 'plastic')); bl.position.y = .13; const pp = bl.geometry.attributes.position; for (let i = 0; i < pp.count; i++) pp.setZ(i, pp.getZ(i) + Math.pow(pp.getX(i) / .065, 2) * .02); bl.geometry.computeVertexNormals(); break; }
    case 'car': { const c0 = cl || '#e8344e'; const side = new THREE.Shape(); side.moveTo(-.19, .04); side.lineTo(.19, .04); side.quadraticCurveTo(.21, .04, .21, .07); side.lineTo(.2, .11); side.lineTo(.08, .12); side.lineTo(.04, .19); side.quadraticCurveTo(0, .2, -.08, .2); side.lineTo(-.13, .2); side.lineTo(-.17, .12); side.lineTo(-.2, .11); side.lineTo(-.21, .06); side.quadraticCurveTo(-.21, .04, -.19, .04);
      A(ext(side, .17, .02), P(c0, 'gloss'));
      const ws = new THREE.Shape(); ws.moveTo(.035, .125); ws.lineTo(.075, .125); ws.lineTo(.04, .182); ws.lineTo(.0, .186); ws.closePath(); for (const z of [-.096, .096]) { for (const dx of [0, -.15]) { const w = A(new THREE.ShapeGeometry(ws), P('#233040', 'glass'), g, 0); w.material = pmat('#6fa8d8', 'gloss'); w.position.set(dx, 0, z); if (dx) w.scale.x = -1, w.position.x = -.08; } }
      for (const x of [-.12, .12]) for (const z of [-.09, .09]) { const tw = A(G.tor(.034, .016, 12, 24), P('#2a2a2a', 'plastic'), g, .03); tw.position.set(x, .05, z); const hc = A(G.cyl(.022, .022, .03, 16), P('#d8d8d8', 'metal'), g, 0); hc.rotation.x = Math.PI / 2; hc.position.set(x, .05, z); }
      for (const z of [-.05, .05]) { const hl = A(G.sph(.018, 12, 8), P('#fff6c8', 'glow'), g, 0); hl.position.set(.205, .085, z); hl.scale.x = .5; } break; }
    case 'teddy': { const c0 = cl || '#b07a4a', m0 = P(c0, 'cloth'), mi = P(lightC(c0, .35), 'cloth'); const add = (geo, mat, x, y, z, sx, sy, sz) => { const e = A(geo, mat, g, .03); e.position.set(x, y, z); if (sx) e.scale.set(sx, sy, sz); return e; };
      add(G.sph(.11, 24, 18), m0, 0, .13, 0, 1, 1.1, .9); add(G.sph(.065, 18, 12), mi, 0, .12, .07, 1, 1.1, .5); add(G.sph(.09, 24, 18), m0, 0, .3, 0); for (const s of [-1, 1]) { add(G.sph(.035, 14, 10), m0, s * .07, .375, 0); add(G.sph(.02, 12, 8), mi, s * .07, .375, .015, 1, 1, .5); add(G.sph(.04, 14, 10), m0, s * .1, .16, .03, 1, 1.4, 1); add(G.sph(.045, 14, 10), m0, s * .06, .04, .03, 1, .8, 1.2); }
      add(G.sph(.04, 16, 12), mi, 0, .28, .07, 1.2, .9, .8); add(G.sph(.014, 10, 8), P('#2b1d16', 'gloss'), 0, .29, .105); for (const s of [-1, 1]) add(G.sph(.012, 10, 8), P('#111111', 'gloss'), s * .033, .32, .075);
      const bw = add(G.tor(.018, .008, 8, 16), P('#e8344e', 'gloss'), 0, .215, .08); bw.scale.set(1.8, 1, 1); break; }
    case 'drum': { const c0 = cl || '#e8344e'; A(G.cyl(.15, .15, .14, 40, true), P(c0, 'gloss')).position.y = .08; for (const y of [.012, .148]) { const rim = A(G.tor(.152, .009, 8, 40), P('#d8d8d8', 'metal'), g, 0); rim.rotation.x = Math.PI / 2; rim.position.y = y; }
      A(G.cyl(.15, .15, .004, 40), P('#fbf6ea', 'paper'), g, 0).position.y = .15; A(G.cyl(.15, .15, .004, 40), P('#fbf6ea', 'paper'), g, 0).position.y = .01;
      for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2, a2 = (i + .5) / 10 * Math.PI * 2; const c1 = new THREE.LineCurve3(new THREE.Vector3(Math.cos(a) * .153, .018, Math.sin(a) * .153), new THREE.Vector3(Math.cos(a2) * .153, .142, Math.sin(a2) * .153)); A(new THREE.TubeGeometry(c1, 2, .003, 4), P('#ffffff', 'cloth'), g, 0); }
      for (const s of [-1, 1]) { const st = A(G.cyl(.006, .008, .26, 8), P('#d9a066', 'wood'), g, 0); st.position.set(s * .05, .2, .05); st.rotation.set(.3, 0, s * .9); const tip = A(G.sph(.013, 10, 8), P('#d9a066', 'wood'), st, 0); tip.position.y = .13; } break; }
    case 'guitar': { const c0 = cl || '#c88a30'; const gs = new THREE.Shape(); gs.moveTo(0, 0); gs.bezierCurveTo(.13, 0, .14, .12, .08, .16); gs.bezierCurveTo(.05, .18, .1, .25, .07, .29); gs.bezierCurveTo(.04, .33, -.04, .33, -.07, .29); gs.bezierCurveTo(-.1, .25, -.05, .18, -.08, .16); gs.bezierCurveTo(-.14, .12, -.13, 0, 0, 0);
      const bd = A(ext(gs, .06, .01), P(null, 'wood', grainTex(c0)), g, .03); const hole = A(G.cyl(.032, .032, .002, 24), P('#1c120a', 'paper'), g, 0); hole.rotation.x = Math.PI / 2; hole.position.set(0, .17, .041); const rr = A(G.tor(.036, .004, 6, 24), P('#3a2414', 'wood'), g, 0); rr.position.set(0, .17, .04);
      const nk = A(G.box(.03, .26, .02), P('#5a3a22', 'wood'), g, .02); nk.position.set(0, .44, .02); const hs = A(G.box(.05, .07, .018), P('#3a2414', 'wood'), g, .02); hs.position.set(0, .6, .02);
      for (let i = 0; i < 4; i++) { const sx = (i - 1.5) * .006; const sg = A(G.cyl(.0012, .0012, .5, 4), P('#e8e8e8', 'metal'), g, 0); sg.position.set(sx, .33, .043); } const br = A(G.box(.06, .01, .006), P('#3a2414', 'wood'), g, 0); br.position.set(0, .08, .043);
      g.rotation.x = -.1; g.position.y = 0; break; }
    case 'wand': { A(G.cyl(.008, .01, .3, 10), P('#2a1d33', 'gloss'), g, .03).position.y = .15; A(G.cyl(.0105, .0105, .05, 10), P('#ffffff', 'gloss'), g, 0).position.y = .045;
      const s = A(ext(starShape(.06, .027), .016, .006), P(cl || '#ffd23f', 'glow'), g, .03); s.position.y = .33; g.userData.glowY = .33; g.userData.glowS = .35; g.userData.glowC = '#fff2a8'; g.userData.alwaysGlow = true; break; }
    case 'lantern': { const fr = P('#3a3f4a', 'metal'); A(lathe([[0, 0], [.07, 0], [.07, .02], [.06, .025], [0, .025]], 24), fr); A(lathe([[0, .2], [.065, .2], [.075, .21], [.05, .25], [.02, .26], [0, .26]], 24), fr, g, .03);
      for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + Math.PI / 4; const pst = A(G.cyl(.004, .004, .18, 6), fr, g, 0); pst.position.set(Math.cos(a) * .058, .11, Math.sin(a) * .058); }
      const gl = A(G.cyl(.056, .056, .17, 24, true), pmat('#fff4c8', 'glass'), g, 0); gl.position.y = .11; A(G.cyl(.016, .016, .06, 12), P('#fff7e0', 'wax'), g, 0).position.y = .055;
      const fl = A(G.sph(.014, 10, 8), P('#ffb703', 'glow'), g, 0); fl.position.y = .1; fl.scale.y = 1.8; g.userData.flames = [fl]; const rg = A(G.tor(.03, .004, 6, 16), fr, g, 0); rg.position.y = .28;
      g.userData.glowY = .11; g.userData.glowS = .45; g.userData.glowC = '#ffd27a'; g.userData.alwaysGlow = true; break; }
    case 'map': { const geo = new THREE.PlaneGeometry(.32, .22, 24, 2); const pp = geo.attributes.position; for (let i = 0; i < pp.count; i++) { const x = pp.getX(i); const u = (x + .16) / .32; pp.setZ(i, (Math.pow(Math.max(0, .15 - u) / .15, 2) + Math.pow(Math.max(0, u - .85) / .15, 2)) * .03); } geo.computeVertexNormals();
      const m0 = A(geo, P(null, 'paper', parchT(true)), g, 0); m0.material = m0.material.clone ? m0.material : m0.material; m0.material.side = THREE.DoubleSide; m0.rotation.x = -Math.PI / 2; m0.position.y = .005;
      for (const s of [-1, 1]) { const rl = A(G.cyl(.012, .012, .22, 16), P(null, 'paper', parchT(false)), g, 0); rl.rotation.x = Math.PI / 2; rl.position.set(s * .165, .016, 0); } g.userData.heldRot = [Math.PI / 2 - .35, 0, 0]; g.userData.heldS = 1.15; break; }
    case 'letter': { const c0 = cl || '#fbf6ea'; const env = A(G.box(.24, .006, .16), P(c0, 'paper'), g, .02); env.position.y = .004; const fl = new THREE.Shape(); fl.moveTo(-.12, 0); fl.lineTo(.12, 0); fl.lineTo(0, -.09); fl.closePath();
      const f = A(new THREE.ShapeGeometry(fl), P(shadeC(c0, .93), 'paper'), g, 0); f.rotation.x = -Math.PI / 2; f.position.set(0, .0075, -.08); const sl = A(G.cyl(.022, .022, .006, 20), P('#c0283c', 'wax'), g, 0); sl.position.set(0, .01, .005); g.userData.heldRot = [Math.PI / 2 - .35, 0, 0]; g.userData.heldS = 1.1; break; }
    case 'basket': { const c0 = cl || '#c9944f'; const tx = weaveT(c0); const b = A(lathe([[0, 0], [.12, 0], [.165, .14], [.172, .145], [.168, .155], [.155, .15], [.112, .012], [0, .012]], 32), P(null, 'wood', tx)); b.material.side = THREE.DoubleSide;
      const rim = A(G.tor(.168, .012, 8, 40), P(shadeC(c0, .9), 'wood'), g, 0); rim.rotation.x = Math.PI / 2; rim.position.y = .15; const hd = A(G.tor(.16, .012, 8, 32, Math.PI), P(shadeC(c0, .9), 'wood'), g, .02); hd.position.y = .15;
      const ap = [[.05, .02, '#e23b3b'], [-.04, -.04, '#e23b3b'], [-.03, .06, '#b8d84a']]; for (const [x, z, c1] of ap) { const a2 = A(G.sph(.045, 16, 12), P(c1, 'gloss'), g, 0); a2.position.set(x, .13, z); } break; }
    case 'chest': { const c0 = cl || '#8a5a3a', wd = P(null, 'wood', grainTex(c0)), mt = P('#d8a93a', 'metal'); A(G.box(.4, .2, .26), wd, g, .03).position.y = .1;
      const hinge = new THREE.Group(); hinge.position.set(0, .2, -.13); g.add(hinge); g.userData.lid = hinge; g.userData.lidOpen = 1.7;   // крышка сундука на петле — открывается
      const lidS = new THREE.Shape(); lidS.moveTo(-.13, 0); lidS.lineTo(.13, 0); lidS.absarc(0, 0, .13, 0, Math.PI, false); const lid = A(ext(lidS, .4, .006), wd, hinge, .03); lid.rotation.y = Math.PI / 2; lid.position.set(0, 0, .13); lid.scale.y = .6;
      for (const x of [-.15, .15]) { const bd = A(G.box(.03, .205, .27), mt, g, 0); bd.position.set(x, .1, 0); const lb = new THREE.Mesh(new THREE.TorusGeometry(.131, .008, 6, 24, Math.PI), mt); lb.position.set(x, 0, .13); lb.rotation.y = Math.PI / 2; lb.scale.y = .62; hinge.add(lb); }
      const lk = A(G.box(.06, .07, .015), mt, g, .02); lk.position.set(0, .19, .135); const kh = A(G.cyl(.007, .007, .02, 8), P('#2a1a0a', 'paper'), g, 0); kh.rotation.x = Math.PI / 2; kh.position.set(0, .185, .14); break; }
    case 'coin': { const c0 = cl || '#ffd23f'; const c2 = A(lathe([[0, -.009], [.058, -.009], [.062, -.005], [.062, .005], [.058, .009], [0, .009]], 40), MK3D.hq ? (() => { const m = pmat(c0, 'metal').clone(); m.bumpMap = coinT(); m.bumpScale = 3; return m; })() : P(c0, 'metal'), g, .03); c2.rotation.x = Math.PI / 2 - .3; c2.position.y = .065; break; }
    case 'egg': { A(lathe(Array.from({ length: 25 }, (_, i) => { const a = i / 24 * Math.PI; const y = (1 - Math.cos(a)) / 2; return [Math.sin(a) * .064 * (1 - .16 * y), y * .165]; }), 40), P(null, 'gloss', speckT(cl || '#fff4e0', '#d8c0a0', 50))); break; }
    case 'pie': { A(lathe([[0, 0], [.15, 0], [.18, .05], [.19, .06], [.18, .065], [0, .065]], 40), P('#e8e2d6', 'ceramic'));
      A(lathe([[0, .07], [.17, .06], [.18, .075], [.17, .085], [0, .09]], 40), P(cl || '#e8b870', 'food')); for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; const b = A(G.sph(.016, 10, 8), P('#d9a050', 'food'), g, 0); b.position.set(Math.cos(a) * .175, .075, Math.sin(a) * .175); b.scale.set(1, .8, 1.4); b.rotation.y = -a; }
      for (let i = -2; i <= 2; i++) for (const rot of [0, Math.PI / 2]) { const st = A(G.box(.3 * Math.cos(Math.asin(Math.min(.95, Math.abs(i) * .055 / .15))), .01, .022), P('#e0a858', 'food'), g, 0); st.position.set(rot ? 0 : 0, .092, 0); st.rotation.y = rot; st.translateZ(i * .055); }
      break; }
    case 'cookie': { const geo = G.cyl(.08, .08, .018, 40, false); const pp = geo.attributes.position; for (let i = 0; i < pp.count; i++) { if (pp.getY(i) > 0) pp.setY(i, pp.getY(i) + Math.sin(pp.getX(i) * 90) * Math.cos(pp.getZ(i) * 80) * .002); } geo.computeVertexNormals(); const ck = A(geo, P(null, 'food', speckT(cl || '#d9a066', '#b07a3a', 80))); ck.position.y = .01;
      const r = rng(21); for (let i = 0; i < 9; i++) { const a = r() * 6.28, rr = r() * .065; const ch = A(G.sph(.009, 8, 6), P('#3a2010', 'gloss'), g, 0); ch.position.set(Math.cos(a) * rr, .02, Math.sin(a) * rr); ch.scale.y = .7; } break; }
    case 'milk': { const gl = A(lathe([[0, 0], [.055, 0], [.06, .01], [.06, .17], [.045, .21], [.03, .24], [.032, .26], [0, .26]], 32), pmat('#e8f2ff', 'glass'), g, 0);
      A(lathe([[0, .005], [.054, .005], [.055, .015], [.055, .165], [.042, .2], [0, .2]], 32), P('#ffffff', 'food'), g, .03); A(G.cyl(.034, .034, .02, 20), P(cl || '#3d8fe0', 'gloss'), g, 0).position.y = .265;
      A(lathe([[.0605, .07], [.0625, .07], [.0625, .12], [.0605, .12]], 32), P('#3d8fe0', 'paper'), g, 0); break; }
    case 'clock': { const c0 = cl || '#e8344e'; const b = A(lathe([[0, -.03], [.11, -.03], [.125, -.015], [.125, .015], [.11, .03], [0, .03]], 40), P(c0, 'gloss'), g, .03); b.rotation.x = Math.PI / 2; b.position.y = .16;
      const f = A(new THREE.CircleGeometry(.1, 40), P(null, 'paper', clockT()), g, 0); f.position.set(0, .16, .031); const gl2 = A(G.sph(.1, 32, 16, 0, Math.PI * 2, 0, .5), pmat('#ffffff', 'glass'), g, 0); gl2.rotation.x = Math.PI / 2; gl2.position.set(0, .16, .012); gl2.scale.z = .25;
      const h1 = A(G.box(.008, .055, .003), P('#2b1d16', 'paper'), g, 0); h1.position.set(.014, .18, .034); h1.rotation.z = -.5; const h2 = A(G.box(.006, .08, .003), P('#2b1d16', 'paper'), g, 0); h2.position.set(-.02, .19, .035); h2.rotation.z = .5;
      for (const s of [-1, 1]) { const bl = A(G.sph(.04, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), P('#d8d8d8', 'metal'), g, .02); bl.position.set(s * .07, .27, 0); bl.rotation.z = -s * .5; const lg = A(G.cyl(.008, .01, .05, 8), P('#d8d8d8', 'metal'), g, 0); lg.position.set(s * .07, .03, 0); lg.rotation.z = s * .4; }
      const hm = A(G.cyl(.006, .006, .14, 8), P('#d8d8d8', 'metal'), g, 0); hm.rotation.z = Math.PI / 2; hm.position.y = .3; break; }
    case 'candle': { const c0 = cl || '#fff3e0'; A(lathe([[0, 0], [.09, 0], [.095, .012], [.03, .016], [0, .016]], 32), P('#d8a93a', 'metal'));
      A(lathe([[0, .016], [.035, .016], [.035, .17], [.03, .18], [0, .178]], 24), P(c0, 'wax')); for (let i = 0; i < 4; i++) { const a = i * 1.7, dl = .02 + i * .012; const d = A(G.cap(.006, dl), P(c0, 'wax'), g, 0); d.position.set(Math.cos(a) * .034, .17 - dl / 2, Math.sin(a) * .034); }
      A(G.cyl(.002, .002, .02, 4), P('#2b1d16', 'paper'), g, 0).position.y = .19; const fl = A(lathe([[0, 0], [.012, .008], [.014, .02], [.008, .04], [0, .055]], 16), P('#ffb703', 'glow'), g, 0); fl.position.y = .195; const fi = A(lathe([[0, 0], [.006, .006], [.006, .016], [0, .025]], 12), P('#fff6c8', 'glow'), g, 0); fi.position.y = .197;
      g.userData.flames = [fl]; g.userData.glowY = .22; g.userData.glowS = .3; g.userData.glowC = '#ffd27a'; g.userData.alwaysGlow = true; break; }
    case 'leaf': { const c0 = cl || '#e8842a'; const sh = new THREE.Shape(); const N0 = 60; for (let i = 0; i <= N0; i++) { const u = i / N0, side = u < .5 ? 1 : -1, v = u < .5 ? u * 2 : (1 - u) * 2; const y = v * .2, w = Math.sin(Math.PI * Math.pow(v, .8)) * .07 * (1 + .18 * Math.sin(v * Math.PI * 6)); const x = side * w; i ? sh.lineTo(x, y) : sh.moveTo(x, y); }
      const geo = new THREE.ShapeGeometry(sh, 4); const pp = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < pp.count; i++) { const x = pp.getX(i), y = pp.getY(i); pp.setZ(i, Math.pow(x / .07, 2) * .012 + Math.pow(y / .2, 2) * .025); uv.setXY(i, x / .14 + .5, y / .2); } geo.computeVertexNormals();
      const lt = ctex('leafT' + c0, 64, 128, (q) => { const gr = q.createLinearGradient(0, 128, 0, 0); gr.addColorStop(0, shadeC(c0, .85)); gr.addColorStop(1, lightC(c0, .15)); q.fillStyle = gr; q.fillRect(0, 0, 64, 128); q.strokeStyle = shadeC(c0, .65); q.lineWidth = 2.5; q.beginPath(); q.moveTo(32, 128); q.lineTo(32, 4); q.stroke(); q.lineWidth = 1.2; for (let y = 112; y > 16; y -= 14) { q.beginPath(); q.moveTo(32, y); q.lineTo(8, y - 16); q.moveTo(32, y); q.lineTo(56, y - 16); q.stroke(); } });
      const lf = A(geo, P(null, 'plastic', lt), g, 0); lf.material.side = THREE.DoubleSide; lf.rotation.x = -Math.PI / 2 + .12; lf.position.set(0, .012, .1); const st2 = A(G.cyl(.003, .002, .05, 5), P(shadeC(c0, .6), 'wood'), g, 0); st2.rotation.x = Math.PI / 2; st2.position.set(0, .01, .12); break; }
    case 'rock': { const geo = new THREE.IcosahedronGeometry(.13, 3); const pp = geo.attributes.position, v = new THREE.Vector3(); for (let i = 0; i < pp.count; i++) { v.fromBufferAttribute(pp, i); const k = 1 + Math.sin(v.x * 30 + v.y * 11) * .08 + Math.sin(v.z * 25) * .06 + Math.sin(v.y * 40) * .02; pp.setXYZ(i, v.x * k, v.y * k * .7, v.z * k); } geo.computeVertexNormals();
      const r2 = A(geo, P(null, 'wood', speckT(cl || '#9a968c', '#77736a', 300))); r2.position.y = .07; break; }
    case 'stick': { const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(-.25, .02, 0), new THREE.Vector3(-.08, .03, .02), new THREE.Vector3(.08, .02, -.01), new THREE.Vector3(.25, .03, 0)]); A(taperTube(cv, 20, tt => .02 - tt * .008, 8), P(null, 'wood', barkTex()));
      for (const [tt, dir] of [[.35, 1], [.65, -1]]) { const q = cv.getPointAt(tt); const tw = new THREE.CatmullRomCurve3([q, q.clone().add(new THREE.Vector3(.04, .03, dir * .05)), q.clone().add(new THREE.Vector3(.08, .04, dir * .08))]); A(taperTube(tw, 8, x => .008 - x * .005, 6), P(null, 'wood', barkTex()), g, 0); const lf = A(leafGeo(false), P('#5fbf4a', 'plastic'), g, 0); lf.scale.setScalar(.06); lf.position.copy(tw.getPointAt(1)); lf.rotation.set(-1, 0, -1.2); } break; }
    case 'phone': { const c0 = cl || '#2a2a2a'; const ph = A(ext(rrect(.08, .16, .014), .012, .003), P(c0, 'gloss')); ph.position.y = .085; const sc = A(new THREE.PlaneGeometry(.07, .145), P(null, 'glow', phoneT()), g, 0); sc.position.set(0, .085, .0095); sc.material = MK3D.hq ? new THREE.MeshBasicMaterial({ map: phoneT() }) : toon(null, phoneT());
      const cm = A(G.cyl(.006, .006, .004, 12), P('#111', 'gloss'), g, 0); cm.rotation.x = Math.PI / 2; cm.position.set(-.022, .145, -.009); break; }
    case 'kite': { const c0 = cl || '#ff6fa8', top = new THREE.Group(); top.position.y = .95; g.add(top); const quad = (pts, c1) => { const sh = new THREE.Shape(); pts.forEach(([x, y], i) => i ? sh.lineTo(x, y) : sh.moveTo(x, y)); const q = A(new THREE.ShapeGeometry(sh), P(c1, 'cloth'), top, 0); q.material.side = THREE.DoubleSide; return q; };
      quad([[0, .2], [.13, .03], [0, .03]], c0); quad([[0, .2], [-.13, .03], [0, .03]], '#ffd23f'); quad([[0, -.24], [.13, .03], [0, .03]], '#3d8fe0'); quad([[0, -.24], [-.13, .03], [0, .03]], lightC(c0, .3));
      for (const [a, b] of [[[0, .2, .003], [0, -.24, .003]], [[-.13, .03, .003], [.13, .03, .003]]]) A(new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(...a), new THREE.Vector3(...b)), 2, .003, 5), P('#7a4e30', 'wood'), top, 0);
      const tail = new THREE.CatmullRomCurve3([new THREE.Vector3(0, -.24, 0), new THREE.Vector3(.04, -.35, 0), new THREE.Vector3(-.03, -.47, 0), new THREE.Vector3(.02, -.58, 0)]); A(new THREE.TubeGeometry(tail, 20, .002, 4), P('#555', 'plastic'), top, 0);
      for (let i = 1; i <= 3; i++) { const q = tail.getPointAt(i / 4); for (const s of [-1, 1]) { const bw = A(G.cone(.018, .035, 4), P(['#ff4d6d', '#ffd23f', '#5fbf4a'][i - 1], 'cloth'), top, 0); bw.position.copy(q).x += s * .017; bw.rotation.z = s * Math.PI / 2; } }
      A(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, .95, 0), new THREE.Vector3(.05, .5, .02), new THREE.Vector3(0, 0, 0)]), 20, .0015, 4), P('#ffffff', 'plastic'), g, 0); g.userData.float = true; break; }
    case 'bag': { const c0 = cl || '#c0283c'; const bs = new THREE.Shape(); bs.moveTo(-.14, 0); bs.lineTo(.14, 0); bs.quadraticCurveTo(.15, .0, .14, .03); bs.lineTo(.11, .19); bs.lineTo(-.11, .19); bs.lineTo(-.14, .03); bs.quadraticCurveTo(-.15, 0, -.14, 0);
      A(ext(bs, .09, .015), P(c0, 'gloss'), g, .03).position.y = .01; const fl = A(ext(rrect(.23, .08, .03), .01, .004), P(shadeC(c0, .88), 'gloss'), g, 0); fl.position.set(0, .16, .056); A(G.box(.03, .02, .01), P('#d8a93a', 'metal'), g, 0).position.set(0, .12, .064);
      const hd = A(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(-.08, .2, 0), new THREE.Vector3(-.06, .29, 0), new THREE.Vector3(.06, .29, 0), new THREE.Vector3(.08, .2, 0)]), 20, .009, 8), P('#5a3a2a', 'gloss'), g, .03); break; }
    case 'door': { const wd = P(null, 'wood', grainTex(cl || '#a8673a')), fr = P(null, 'wood', grainTex('#7a4e30')); const ds = new THREE.Shape(); ds.moveTo(-.26, 0); ds.lineTo(.26, 0); ds.lineTo(.26, .82); ds.absarc(0, .82, .26, 0, Math.PI, false); ds.lineTo(-.26, 0);
      const fs = new THREE.Shape(); fs.moveTo(-.33, 0); fs.lineTo(.33, 0); fs.lineTo(.33, .82); fs.absarc(0, .82, .33, 0, Math.PI, false); fs.lineTo(-.33, 0); fs.holes.push(ds);
      A(ext(fs, .1, .01), fr, g, .02); const leaf = new THREE.Group(); leaf.position.x = -.26; g.add(leaf); const lg = new THREE.Group(); lg.position.x = .26; leaf.add(lg); const d = A(ext(ds, .05, .008), wd, lg, .02); d.position.z = .0;
      for (const [x, y, w, h] of [[-.12, .15, .16, .3], [.12, .15, .16, .3], [-.12, .55, .16, .3], [.12, .55, .16, .3]]) { const pn = A(ext(rrect(w, h, .02), .01, .006), wd, lg, 0); pn.position.set(x, y + h / 2, .03); }
      const kn = A(G.sph(.025, 14, 10), P('#d8a93a', 'metal'), lg, 0); kn.position.set(.19, .5, .05); for (const y of [.15, .85]) { const hg = A(G.box(.08, .03, .01), P('#3a3a3a', 'metal'), lg, 0); hg.position.set(-.22, y, .03); }
      const light = new THREE.Mesh(new THREE.ShapeGeometry(ds, 24), new THREE.MeshBasicMaterial({ color: '#fff1b8', toneMapped: false, transparent: true, opacity: 0 })); light.position.z = .012; g.add(light); g.userData.leaf = leaf; g.userData.doorLight = light;
      const st = A(G.box(.8, .04, .18), P(null, 'wood', stoneT()), g, 0); st.position.y = .02; g.userData.glowY = .6; g.userData.glowS = 1.6; g.userData.glowC = '#ffe08a'; break; }
    case 'moon': { if (p.phase === 'thin' || p.phase === 'crescent') {   // месяц: светится только серп (картинка всегда лицом к камере)
        const my = p.low ? 1.75 : p.skyMoon ? 5 : 4.2, ms = p.skyMoon ? 3 : 1.2, sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: crescentT(p.phase), transparent: true, toneMapped: false, depthWrite: false, fog: false, color: cl || '#ffffff' })); sp.scale.set(ms, ms, 1); sp.position.y = my; g.add(sp);
        g.userData.glowY = my; g.userData.glowS = (p.phase === 'thin' ? 1.5 : 1.9) * (p.skyMoon ? 2.4 : 1); g.userData.glowC = '#fff3c4'; g.userData.alwaysGlow = true; break; }
      const mo = A(G.sph(p.skyMoon ? 1.25 : .5, 48, 32), MK3D.hq || p.skyMoon ? new THREE.MeshBasicMaterial({ map: craterT(), toneMapped: false, fog: false }) : basic(cl || '#fff3c4'), g, 0); mo.position.y = p.low ? 1.75 : p.skyMoon ? 5 : 4.2; mo.castShadow = false; g.userData.glowY = mo.position.y; g.userData.glowS = p.skyMoon ? 6.5 : 2.6; /* skyMoon — ночная луна, о которой говорят: крупная и яркая, далеко в небе */ g.userData.glowC = '#fff3c4'; g.userData.alwaysGlow = true; break; }   // low — луна на обложке: между героями, а не высоко в небе
    case 'ghost': { const pts = [[.34, 0], [.32, .12], [.29, .3], [.275, .45]]; for (let i = 1; i <= 16; i++) { const a = i / 16 * Math.PI / 2; pts.push([Math.cos(a) * .275, .45 + Math.sin(a) * .3]); } pts.push([0, .75]);
      const geo = lathe(pts, 56); const pp = geo.attributes.position; for (let i = 0; i < pp.count; i++) { if (pp.getY(i) < .01) { const a = Math.atan2(pp.getZ(i), pp.getX(i)); pp.setY(i, pp.getY(i) + Math.sin(a * 7) * .035 + .035); } } geo.computeVertexNormals();
      const gm = MK3D.hq ? new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: .6, transparent: true, opacity: .88, side: THREE.DoubleSide, sheen: .6, emissive: '#cfe0ff', emissiveIntensity: .25 }) : toon('#ffffff'); const b = A(geo, gm, g, .03); b.position.y = .25;
      for (const sx of [-1, 1]) { const e = A(G.sph(.035, 14, 10), P('#1b1428', 'gloss'), g, 0); e.position.set(sx * .08, .82, .262); e.scale.set(.8, 1.2, .5); const ar = A(G.sph(.06, 14, 10), gm, g, 0); ar.position.set(sx * .3, .62, .02); ar.scale.set(1.3, .7, .7); }
      const mo = A(G.sph(.026, 14, 10), P('#1b1428', 'gloss'), g, 0); mo.position.set(0, .7, .282); mo.scale.set(1.3, .8, .4); g.userData.float = true; break; }
    case 'bat': { const c0 = cl || '#3a2a4a'; const b = A(G.sph(.06, 16, 12), P(c0, 'cloth'), g, .04); b.position.y = 1.6; b.scale.y = 1.2; const hd = A(G.sph(.045, 16, 12), P(c0, 'cloth'), g, .04); hd.position.y = 1.68;
      for (const sx of [-1, 1]) { const ws = new THREE.Shape(); ws.moveTo(0, 0); ws.lineTo(.08, .05); ws.lineTo(.2, .04); ws.quadraticCurveTo(.17, -.01, .16, -.04); ws.quadraticCurveTo(.13, -.01, .11, -.04); ws.quadraticCurveTo(.08, -.01, .06, -.04); ws.quadraticCurveTo(.04, -.02, 0, -.03); ws.closePath();
        const w = A(new THREE.ShapeGeometry(ws), P(shadeC(c0, 1.1), 'cloth'), g, 0); w.material.side = THREE.DoubleSide; w.position.set(sx * .03, 1.62, 0); w.scale.x = sx; const ea = A(G.cone(.018, .04, 6), P(c0, 'cloth'), g, 0); ea.position.set(sx * .025, 1.73, 0); ea.rotation.z = -sx * .2;
        const ey = A(G.sph(.01, 8, 6), P('#ffd23f', 'glow'), g, 0); ey.position.set(sx * .018, 1.69, .038); } g.userData.float = true; break; }
    case 'garland': { const pts = []; for (let i = 0; i <= 12; i++) { const k = i / 12; pts.push(new THREE.Vector3((k - .5) * 3, 1.9 - Math.sin(k * Math.PI) * .35, 0)); } const cv = new THREE.CatmullRomCurve3(pts); A(new THREE.TubeGeometry(cv, 40, .008, 5), P('#2b2b2b', 'plastic'), g, 0);
      for (let i = 1; i < 16; i++) { const q = cv.getPoint(i / 16); const c1 = ['#ffd23f', '#ff4d6d', '#3d8fe0', '#5fbf4a', '#ff8a1f'][i % 5]; const bl = A(lathe([[0, 0], [.02, .01], [.026, .035], [.018, .055], [0, .06]], 12), P(c1, 'glow'), g, 0); bl.position.copy(q); bl.position.y -= .07; const cp = A(G.cyl(.01, .01, .015, 8), P('#555', 'metal'), g, 0); cp.position.copy(q); cp.position.y -= .012; }
      if (!p.noPosts) for (const sx of [-1.55, 1.55]) A(G.cyl(.03, .035, 2, 10), P(null, 'wood', barkTex()), g, .02).position.set(sx, 1, 0); g.userData.bulbs = true; break; }
    case 'tree': { const kd = p.kind || 'leafy', conif = kd === 'fir' || kd === 'xmas';
      if (MK3D.hq) { const tq = treeHQ(g, 0, 0, .55, conif ? 'fir' : kd, cl || (conif ? '#2f8f4e' : null), p.bare && !conif ? 'bare' : undefined); if (kd === 'xmas') { const st = A(ext(starShape(.12, .05), .03, .01), P('#ffd23f', 'glow'), g, 0); st.position.y = 3.62 * .55 + .08;   /* 09.12.2026: звезда — на макушке (было 2.25·.55+.25 — пряталась в хвое) */
        const LC = ['#ff3d5a', '#ffd23f', '#3d8fe0', '#5fdc6a', '#ff8a1f', '#c86bff'], rq = rng(57); let n = 0;   /* 09.12.2026: огоньки на новогодней ёлке (серия 57 «Почему ёлку украшают огоньками?!») — по ярусам, снаружи хвои */
        for (let i = 0; i < 4; i++) { const R = 1.15 - i * .24, H = 1.15, y = 1.25 + i * .58, m = 15 - i * 3; for (let k = 0; k < m; k++) { const tt = .45 + .5 * ((k * .618 + i * .3) % 1), a2 = k * 2.39996 + i * .7, rad = R * .85 * tt + .2, b = A(G.sph(.075, 10, 8), P(LC[n++ % 6], 'glow'), tq, 0); b.position.set(Math.cos(a2) * rad, y + H / 2 - tt * H * .95 + .05, Math.sin(a2) * rad); } } } break; }
      const tr = A(G.cyl(.08, .12, .6, 10), toon(kd === 'birch' ? '#f2efe6' : '#7a4e30')); tr.position.y = .3;
      if (conif) for (let i = 0; i < 3; i++) { const c2 = A(G.cone(.5 - i * .12, .6, 14), toon(cl || '#2f8f4e')); c2.position.y = .7 + i * .35; }
      else if (p.bare) for (const [a, b] of [[-.22, .85], [.24, .9], [0, 1.0]]) { const c2 = A(G.cyl(.012, .02, .45, 6), toon('#5a4636')); c2.position.set(a * .5, b, 0); c2.rotation.z = -a * 2.2; }
      else for (const [a, b, R0] of [[0, .95, .42], [-.25, .8, .3], [.27, .82, .3]]) { const c2 = A(G.sph(R0, 18, 14), toon(cl || (kd === 'birch' ? '#8cc65a' : '#4e9a4a'))); c2.position.set(a, b, 0); } break; }
    case 'easel': { const wd = P('#b07a4a', 'wood'), lg = (x0, z0, x1, z1) => { const cv = new THREE.LineCurve3(new THREE.Vector3(x0, 0, z0), new THREE.Vector3(x1, .92, z1)); A(new THREE.TubeGeometry(cv, 2, .014, 6), wd, g, .01); };
      lg(-.22, .1, -.06, -.02); lg(.22, .1, .06, -.02); lg(0, -.32, 0, -.06);
      const tray = A(G.box(.56, .025, .07), wd, g, .01); tray.position.set(0, .36, .05); tray.rotation.x = -.12;
      const cv = document.createElement('canvas'); cv.width = 320; cv.height = 256; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
      const board = new THREE.Group(); board.position.set(0, .64, .02); board.rotation.x = -.12; g.add(board);
      A(G.box(.52, .42, .02), P('#e9e4d8', 'paper'), board, .01);
      const face = new THREE.Mesh(new THREE.PlaneGeometry(.5, .4), new THREE.MeshStandardMaterial({ map: tx, roughness: .85 })); face.position.z = .0105; board.add(face);
      g.userData.paintC = cv; g.userData.paintTex = tx; g.userData.paintQ = -1; drawPicture(cv, 0);
      // баночки с красками у ножек
      ['#e8344e', '#ffd23f', '#3d8fe0', '#5fbf4a', '#8d5cf6'].forEach((c2, i) => { const j = A(G.cyl(.035, .035, .06, 14), P('#f4f4f4', 'gloss'), g, .01); j.position.set(-.3 + i * .13, .03, .26 + (i % 2) * .05); const pt = A(G.cyl(.03, .03, .012, 14), P(c2, 'gloss'), g, 0); pt.position.set(j.position.x, .061, j.position.z); });
      break; }
    case 'snowman': { const sn = P(null, 'wax', speckT('#ffffff', '#e4ecf6', 200)); for (const [r2, y] of [[.3, .28], [.22, .72], [.16, 1.04]]) { const s = A(G.sph(r2, 32, 24), sn); s.position.y = y; s.scale.y = .92; }
      const n2 = A(lathe([[0, 0], [.03, .01], [.02, .1], [0, .15]], 12), P('#ff8a1f', 'food'), g, 0); n2.rotation.x = Math.PI / 2; n2.position.set(0, 1.04, .15);
      for (const sx of [-1, 1]) { A(G.sph(.018, 10, 8), P('#1b1b1b', 'gloss'), g, 0).position.set(sx * .055, 1.1, .14); const arm = new THREE.CatmullRomCurve3([new THREE.Vector3(sx * .2, .78, 0), new THREE.Vector3(sx * .35, .9, 0), new THREE.Vector3(sx * .45, 1.0, .02)]); A(taperTube(arm, 10, tt => .012 - tt * .007, 6), P(null, 'wood', barkTex()), g, 0); }
      for (let i = 0; i < 3; i++) A(G.sph(.02, 10, 8), P('#1b1b1b', 'gloss'), g, 0).position.set(0, .64 + i * .09, .21 - Math.abs(i - 1) * .01);
      const sc = A(G.tor(.15, .035, 10, 32), P(null, 'cloth', fabricT('#e8344e', '#ffffff')), g, .02); sc.rotation.x = Math.PI / 2; sc.position.y = .9; const hat = A(G.cyl(.11, .1, .14, 24), P('#2a2a2a', 'cloth'), g, .03); hat.position.y = 1.24; A(G.cyl(.16, .16, .015, 24), P('#2a2a2a', 'cloth'), g, .03).position.y = 1.17; break; }
    case 'fire': { for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; const st = A(new THREE.IcosahedronGeometry(.06, 1), P('#8a8680', 'wood'), g, 0); st.position.set(Math.cos(a) * .28, .03, Math.sin(a) * .28); st.scale.y = .7; }
      for (let i = 0; i < 4; i++) { const lg = A(G.cyl(.035, .04, .42, 10), P(null, 'wood', barkTex()), g, .02); lg.rotation.set(Math.PI / 2 - .5, 0, 0); lg.position.y = .1; const gq = new THREE.Group(); gq.rotation.y = i / 4 * Math.PI * 2; gq.add(lg); g.add(gq); lg.position.z = .08; }
      const fl = []; for (const [r2, h, c1, x, z] of [[.15, .45, '#ff6a00', 0, 0], [.1, .36, '#ffa514', .06, .03], [.09, .3, '#ffa514', -.06, -.02], [.06, .22, '#fff0a0', 0, .02]]) { const f = A(lathe([[0, 0], [r2, r2 * .5], [r2 * .8, h * .5], [r2 * .3, h * .8], [0, h]], 16), P(c1, 'glow'), g, 0); f.position.set(x, .08, z); fl.push(f); }
      g.userData.flames = fl; g.userData.glowY = .35; g.userData.glowS = 1.5; g.userData.glowC = '#ffb347'; g.userData.alwaysGlow = true; break; }
    case 'tent': { const c0 = cl || '#e8344e'; const ts = new THREE.Shape(); ts.moveTo(-.7, 0); ts.lineTo(.7, 0); ts.lineTo(0, 1); ts.closePath(); const tn = A(ext(ts, 1.4, .02), P(null, 'cloth', fabricT(c0, shadeC(c0, .9))), g, .02); tn.rotation.y = Math.PI / 2;
      const dr = new THREE.Shape(); dr.moveTo(-.28, 0); dr.lineTo(.28, 0); dr.lineTo(0, .6); dr.closePath(); const d = A(new THREE.ShapeGeometry(dr), P('#3a2a2a', 'cloth'), g, 0); d.position.set(.705, 0, 0); d.rotation.y = Math.PI / 2;
      const fl = A(new THREE.ShapeGeometry(dr), P(lightC(c0, .2), 'cloth'), g, 0); fl.material.side = THREE.DoubleSide; fl.position.set(.72, 0, -.05); fl.rotation.y = Math.PI / 2 + .9; fl.scale.set(.5, 1, 1);
      for (const sx of [-1, 1]) { const ln = A(new THREE.TubeGeometry(new THREE.LineCurve3(new THREE.Vector3(sx * .7, .98, 0), new THREE.Vector3(sx * 1.1, 0, 0)), 2, .004, 4), P('#e8e2d0', 'cloth'), g, 0); } break; }
    case 'castle': { const st = P(null, 'wood', stoneT()), rf = P(cl || '#e8344e', 'plastic'); A(G.box(1.2, .8, .5), st).position.y = .4;
      for (let i = 0; i < 6; i++) A(G.box(.12, .12, .52), st, g, 0).position.set(-.52 + i * .21, .86, 0);
      for (const sx of [-.66, .66]) { A(G.cyl(.2, .22, 1.25, 24), st).position.set(sx, .62, 0); const r2 = A(G.cone(.27, .5, 24), rf); r2.position.set(sx, 1.5, 0); const pl = A(G.cyl(.006, .006, .25, 6), P('#555', 'metal'), g, 0); pl.position.set(sx, 1.85, 0); const fg = A(new THREE.PlaneGeometry(.14, .08), P('#ffd23f', 'cloth'), g, 0); fg.material.side = THREE.DoubleSide; fg.position.set(sx + .07, 1.93, 0); }
      const gs2 = new THREE.Shape(); gs2.moveTo(-.16, 0); gs2.lineTo(.16, 0); gs2.lineTo(.16, .28); gs2.absarc(0, .28, .16, 0, Math.PI, false); gs2.closePath(); const gt = A(new THREE.ShapeGeometry(gs2), P('#5a3a22', 'wood'), g, 0); gt.position.set(0, 0, .252);
      for (const sx of [-.33, .33]) { const w = A(new THREE.PlaneGeometry(.08, .14), P('#2a3a5a', 'gloss'), g, 0); w.position.set(sx, .55, .252); } break; }
    case 'rainbow': { const cols = ['#e8344e', '#ff8a1f', '#ffd23f', '#5fbf4a', '#3d8fe0', '#8d5cf6']; if (MK3D.hq) g.userData.fadeMats = []; cols.forEach((c2, i) => { const a = A(G.tor(2.2 - i * .1, .05, 8, 64, Math.PI), MK3D.hq ? new THREE.MeshBasicMaterial({ color: c2, transparent: true, opacity: .85, toneMapped: false }) : basic(c2), g, 0); a.castShadow = false; a.scale.z = .3; if (MK3D.hq) g.userData.fadeMats.push(a.material); });
      if (MK3D.hq) for (const sx of [-1.95, 1.95]) { const cg = new THREE.Group(); cg.position.set(sx * 1.02, 0, 0); g.add(cg); cumulus(cg, rng(sx > 0 ? 3 : 4), false); cg.scale.setScalar(.17); } break; }
    case 'binoculars': { const c0 = cl || '#2b2f36'; const b = new THREE.Group(); b.position.y = .06; g.add(b);
      for (const s of [-1, 1]) { const tb = A(G.cyl(.042, .048, .15, 24), P(c0, 'plastic'), b); tb.rotation.x = Math.PI / 2; tb.position.x = s * .052;
        const rb = A(G.cyl(.05, .05, .05, 24), P('#15171b', 'plastic'), b, 0); rb.rotation.x = Math.PI / 2; rb.position.set(s * .052, 0, .02);
        const ey = A(G.cyl(.026, .03, .035, 20), P('#111111', 'plastic'), b, 0); ey.rotation.x = Math.PI / 2; ey.position.set(s * .052, 0, -.09);
        const ln = A(G.cyl(.036, .036, .004, 24), P('#8fc8ff', 'glass'), b, 0); ln.rotation.x = Math.PI / 2; ln.position.set(s * .052, 0, .077); }
      A(G.box(.05, .028, .07), P(c0, 'plastic'), b).position.y = .012; const wh = A(G.cyl(.014, .014, .04, 14), P('#9aa0a8', 'metal'), b, 0); wh.rotation.z = Math.PI / 2; wh.position.set(0, .03, -.02); break; }
    case 'magnifier': { const lp = new THREE.Group(); lp.position.y = .035; lp.rotation.x = -Math.PI / 2 + .25; g.add(lp);
      A(G.tor(.07, .012, 12, 40), P('#c9a227', 'metal'), lp); const gl = A(G.cyl(.068, .068, .006, 32), P('#cfeaff', 'glass'), lp, 0); gl.rotation.x = Math.PI / 2;
      const h = A(G.cap(.016, .12, 6, 12), P(cl || '#8a4b2a', 'wood'), lp); h.position.y = -.15; g.userData.heldRot = [Math.PI / 2 - .25, 0, 0]; g.userData.heldS = 1; break; }
    case 'compass': { const c0 = cl || '#c9a227'; A(G.cyl(.08, .085, .03, 40), P(c0, 'metal')).position.y = .015;
      const face = A(G.cyl(.069, .069, .004, 40), P(null, 'paper', compassT()), g, 0); face.position.y = .032; g.userData.gripBack = .072; g.userData.topY = .034;   // держат за дальний край: лапа не закрывает стрелку (21.11.2026)
      const rim = A(G.tor(.073, .008, 10, 40), P(c0, 'metal'), g, 0); rim.rotation.x = Math.PI / 2; rim.position.y = .033;
      for (const [s, c2] of [[1, '#e8344e'], [-1, '#f5f5f5']]) { const nd = A(G.cone(.012, .05, 4), P(c2, 'gloss'), g, 0); nd.rotation.z = -s * Math.PI / 2; nd.position.set(s * .025, .038, 0); nd.scale.z = .35; }
      const lp = A(G.tor(.016, .005, 8, 16), P(c0, 'metal'), g, 0); lp.position.set(0, .03, -.09); break; }
    case 'backpack': { const c0 = cl || '#e8584e'; const b = A(ext(rrect(.26, .32, .07), .14, .03), P(c0, 'cloth')); b.position.set(0, .16, -.07);
      const pk = A(ext(rrect(.18, .13, .04), .05, .02), P(shadeC(c0, .85), 'cloth')); pk.position.set(0, .1, .07);
      const fl = A(ext(rrect(.27, .12, .05), .15, .02), P(shadeC(c0, .9), 'cloth')); fl.position.set(0, .28, -.075);
      for (const s of [-1, 1]) { const bk = A(G.box(.03, .03, .012), P('#d9d9d9', 'metal'), g, 0); bk.position.set(s * .07, .25, .085); const st = A(G.tor(.12, .016, 8, 20, Math.PI), P(shadeC(c0, .7), 'cloth'), g, 0); st.rotation.y = Math.PI / 2; st.position.set(s * .08, .16, -.08); } break; }
    case 'hat': { const c0 = cl || '#e8c46a'; A(lathe([[0, 0], [.22, 0], [.23, .012], [.125, .022], [.112, .13], [.09, .158], [0, .165]], 40), P(null, 'cloth', weaveT(c0)));
      const band = A(G.cyl(.116, .118, .032, 40, true), P('#d8213a', 'cloth'), g, 0); band.position.y = .045; break; }
    case 'glasses': { const c0 = cl || '#2b2f36'; const gg = new THREE.Group(); gg.position.y = .045; g.add(gg);
      for (const s of [-1, 1]) { A(G.tor(.04, .006, 10, 32), P(c0, 'plastic'), gg, 0).position.x = s * .05; const l = A(G.cyl(.038, .038, .003, 24), P('#cfe8ff', 'glass'), gg, 0); l.rotation.x = Math.PI / 2; l.position.x = s * .05;
        const arm = A(G.box(.005, .005, .12), P(c0, 'plastic'), gg, 0); arm.position.set(s * .09, 0, -.06); }
      A(G.tor(.012, .005, 8, 12, Math.PI), P(c0, 'plastic'), gg, 0).position.y = .004; break; }
    case 'ladder': { const c0 = cl || '#a0703f'; const lg = new THREE.Group(); lg.rotation.x = -.12; g.add(lg);
      for (const s of [-1, 1]) A(G.box(.04, 1.2, .04), P(c0, 'wood'), lg).position.set(s * .16, .6, 0);
      for (let i = 0; i < 6; i++) { const st = A(G.cyl(.016, .016, .32, 10), P(shadeC(c0, .9), 'wood'), lg); st.rotation.z = Math.PI / 2; st.position.y = .12 + i * .19; } break; }
    case 'rope': { const c0 = cl || '#c8a46a'; for (let i = 0; i < 4; i++) { const t2 = A(G.tor(.11 - i * .012, .016, 10, 40), P(null, 'cloth', stripesT([c0, shadeC(c0, .78)], true)), g, .02); t2.rotation.x = Math.PI / 2; t2.position.y = .016 + i * .03; }
      A(taperTube(new THREE.CatmullRomCurve3([new THREE.Vector3(.1, .1, 0), new THREE.Vector3(.18, .05, .05), new THREE.Vector3(.26, .015, .02)]), 10, () => .015, 8), P(c0, 'cloth'), g, 0); break; }
    case 'rod': { const c0 = cl || '#3d6fd8'; const v3 = (x, y, z) => new THREE.Vector3(x, y, z || 0);
      A(taperTube(new THREE.CatmullRomCurve3([v3(0, 0), v3(.04, .4), v3(.13, .8), v3(.28, 1.1)]), 20, tt => .013 - tt * .009, 6), P(c0, 'gloss'), g, 0);
      const rl = A(G.cyl(.03, .03, .025, 20), P('#c9c9c9', 'metal'), g, 0); rl.rotation.x = Math.PI / 2; rl.position.set(.012, .15, .02);
      A(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([v3(.28, 1.1), v3(.31, .8), v3(.32, .5)]), 12, .002, 4), P('#eeeeee', 'plastic'), g, 0);
      A(G.sph(.02, 12, 10), P('#e8344e', 'gloss'), g, 0).position.set(.32, .49, 0); A(G.cap(.006, .03, 4, 6), P('#ffffff', 'gloss'), g, 0).position.set(.32, .52, 0); g.userData.heldRot = [.5, 0, -.25]; g.userData.overHead = true; break; }   // удочку держит наклонно вперёд, а не опускает в песок под мордочку
    case 'boat': { // лодочка (15.11): острый нос, круглая корма, светлое дерево внутри, скамейка, мачта с парусом и флажком — узнаётся с первого взгляда (раньше была «миска»)
      const c0 = cl || '#e0533d', L = .62, Wd = .27, D = .2;
      const shell = (k) => { const gm = new THREE.SphereGeometry(1, 40, 14, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), pa = gm.attributes.position;
        for (let i2 = 0; i2 < pa.count; i2++) { const x = pa.getX(i2), y = pa.getY(i2), z = pa.getZ(i2), f = x > 0 ? Math.max(.03, 1 - Math.pow(x, 1.5) * .97) : 1 - Math.pow(-x, 4) * .3;
          pa.setXYZ(i2, x * L * k, (y * D + (x > 0 ? .07 * x * x : .02 * x * x)) * k, z * Wd * f * k); }
        gm.computeVertexNormals(); return gm; };
      const out = A(shell(1), P(c0, 'gloss')); out.position.y = D;
      const inM = P('#e9cf9c', 'wood').clone(); inM.side = THREE.BackSide; const inn = A(shell(.93), inM, g, 0); inn.position.y = D + .012;
      const rimP = []; for (let i2 = 0; i2 <= 64; i2++) { const a2 = i2 / 64 * Math.PI * 2, x = Math.cos(a2), z = Math.sin(a2), f = x > 0 ? Math.max(.03, 1 - Math.pow(x, 1.5) * .97) : 1 - Math.pow(-x, 4) * .3; rimP.push(new THREE.Vector3(x * L, D + (x > 0 ? .07 * x * x : .02 * x * x), z * Wd * f)); }
      A(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(rimP, true), 96, .016, 8, true), P('#ffffff', 'gloss'), g, 0);   // белый бортик по краю
      A(G.box(.06, .025, Wd * 1.7), P('#c8a46a', 'wood'), g).position.set(-.08, D - .02, 0);   // скамейка
      const mast = A(G.cyl(.014, .016, .78, 10), P('#b98a52', 'wood'), g); mast.position.set(.06, D + .37, 0);
      const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(0, .62); sh.lineTo(-.4, .04); sh.lineTo(0, 0);
      const sm = P('#fffaf0', 'paper').clone(); sm.side = THREE.DoubleSide; const sail = A(new THREE.ShapeGeometry(sh), sm, g, 0); sail.position.set(.05, D + .1, 0);
      const fm = P('#ff3b3b', 'paper').clone(); fm.side = THREE.DoubleSide; const fs = new THREE.Shape(); fs.moveTo(0, 0); fs.lineTo(.13, -.04); fs.lineTo(0, -.08); fs.lineTo(0, 0);
      const flag = A(new THREE.ShapeGeometry(fs), fm, g, 0); flag.position.set(.07, D + .76, 0); break; }
    case 'bike': { const c0 = cl || '#2f7de1'; const b = new THREE.Group(); g.add(b); const v = (x, y) => new THREE.Vector3(x, y, 0);
      for (const x of [-.32, .32]) { A(G.tor(.17, .022, 12, 40), P('#222222', 'plastic'), b).position.set(x, .19, 0); const hub = A(G.cyl(.02, .02, .05, 12), P('#bbbbbb', 'metal'), b, 0); hub.rotation.x = Math.PI / 2; hub.position.set(x, .19, 0);
        for (let k = 0; k < 8; k++) { const sp = A(G.cyl(.003, .003, .33, 4), P('#cccccc', 'metal'), b, 0); sp.position.set(x, .19, 0); sp.rotation.z = k / 8 * Math.PI; } }
      const tube = (a, e, r, c2) => { const d = e.clone().sub(a); const m = A(G.cyl(r, r, d.length(), 10), P(c2 || c0, 'gloss'), b, .02); m.position.copy(a.clone().add(e).multiplyScalar(.5)); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); };
      tube(v(-.32, .19), v(-.05, .19), .016); tube(v(-.05, .19), v(-.12, .46), .016); tube(v(-.12, .46), v(.22, .45), .016); tube(v(.22, .45), v(-.05, .19), .016); tube(v(.32, .19), v(.24, .58), .016); tube(v(-.32, .19), v(-.12, .46), .013);
      A(G.box(.13, .03, .075), P('#3a2a20', 'cloth'), b).position.set(-.13, .5, 0); const hb = A(G.cyl(.012, .012, .3, 10), P('#333333', 'metal'), b, 0); hb.rotation.x = Math.PI / 2; hb.position.set(.25, .6, 0);
      for (const s of [-1, 1]) { const gr = A(G.cyl(.018, .018, .06, 10), P('#222222', 'plastic'), b, 0); gr.rotation.x = Math.PI / 2; gr.position.set(.25, .6, s * .15); } A(G.cyl(.04, .04, .02, 16), P('#555555', 'metal'), b, 0).position.set(-.05, .19, .03); break; }
    case 'scooter': { const c0 = cl || '#5fbf4a'; A(ext(rrect(.5, .1, .04), .025, .008), P(c0, 'gloss')).rotation.x = -Math.PI / 2; g.children[g.children.length - 1].position.set(0, .07, .05);
      for (const x of [-.24, .24]) { const w = A(G.cyl(.06, .06, .04, 24), P('#222222', 'plastic'), g); w.rotation.x = Math.PI / 2; w.position.set(x, .06, 0); }
      const st = A(G.cyl(.016, .016, .72, 12), P('#bbbbbb', 'metal')); st.position.set(.25, .43, 0); st.rotation.z = .12;
      const hb = A(G.cyl(.013, .013, .3, 10), P('#bbbbbb', 'metal')); hb.rotation.x = Math.PI / 2; hb.position.set(.21, .78, 0); for (const s of [-1, 1]) { const gr = A(G.cyl(.02, .02, .07, 10), P(c0, 'plastic'), g, 0); gr.rotation.x = Math.PI / 2; gr.position.set(.21, .78, s * .13); } break; }
    case 'telescope': { const c0 = cl || '#2f4fa8'; const tp = new THREE.Group(); tp.position.y = .62; tp.rotation.z = .45; g.add(tp);
      A(G.cyl(.05, .065, .5, 28), P(c0, 'gloss'), tp).rotation.z = Math.PI / 2; for (const x of [-.2, .05]) { const rg = A(G.tor(.062, .01, 10, 28), P('#c9a227', 'metal'), tp, 0); rg.rotation.y = Math.PI / 2; rg.position.x = x; }
      const ey = A(G.cyl(.022, .026, .08, 16), P('#222222', 'plastic'), tp); ey.rotation.z = Math.PI / 2; ey.position.x = -.28;
      for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2; const lg = A(G.cyl(.012, .012, .66, 8), P('#8a5a32', 'wood')); lg.position.set(Math.cos(a) * .12, .31, Math.sin(a) * .12); lg.rotation.set(Math.sin(a) * .2, 0, -Math.cos(a) * .2); } break; }
    case 'rocket': { const c0 = cl || '#e8344e'; A(lathe([[0, .12], [.13, .14], [.16, .3], [.16, .7], [.13, .95], [.06, 1.1], [0, 1.15]], 36), P('#f2f2f2', 'gloss'));
      A(lathe([[0, .95], [.13, .95], [.06, 1.1], [0, 1.15]], 36), P(c0, 'gloss'), g, 0);
      for (let k = 0; k < 3; k++) { const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(.17, -.05); sh.lineTo(.15, .2); sh.lineTo(0, .32); sh.closePath(); const f = A(ext(sh, .02, .006), P(c0, 'gloss')); const a = k / 3 * Math.PI * 2; f.position.set(Math.cos(a) * .13, .12, Math.sin(a) * .13); f.rotation.y = -a; }
      const win = A(G.cyl(.06, .06, .02, 28), P('#7fc8ff', 'glass'), g, 0); win.rotation.x = Math.PI / 2; win.position.set(0, .68, .155); const wr = A(G.tor(.065, .012, 10, 28), P('#bbbbbb', 'metal'), g, 0); wr.position.set(0, .68, .158);
      const fl = A(G.cone(.08, .2, 16), P('#ffb703', 'glow'), g, 0); fl.rotation.x = Math.PI; fl.position.y = .04; g.userData.flames = [fl]; break; }
    case 'crown': { const c0 = cl || '#ffd23f'; A(G.cyl(.11, .11, .07, 40, true), P(c0, 'metal')).position.y = .035;
      for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; const sp = A(G.cone(.03, .09, 10), P(c0, 'metal'), g, 0); sp.position.set(Math.cos(a) * .105, .11, Math.sin(a) * .105); A(G.sph(.016, 12, 10), P('#ffffff', 'gloss'), g, 0).position.set(Math.cos(a) * .105, .16, Math.sin(a) * .105);
        A(G.sph(.014, 12, 10), P(k % 2 ? '#e8344e' : '#3d8fe0', 'gloss'), g, 0).position.set(Math.cos(a + .52) * .112, .035, Math.sin(a + .52) * .112); } break; }
    case 'flag': { const c0 = cl || '#e8344e'; A(G.cyl(.012, .012, .9, 10), P('#d9d9d9', 'metal')).position.y = .45; A(G.sph(.022, 12, 10), P('#ffd23f', 'metal'), g, 0).position.y = .91;
      const geo = new THREE.PlaneGeometry(.36, .24, 16, 4); const pp = geo.attributes.position; for (let i = 0; i < pp.count; i++) { const x = pp.getX(i) + .18; pp.setZ(i, Math.sin(x * 14) * .025 * x / .36); } geo.computeVertexNormals();
      const fm = A(geo, P(null, 'cloth', stripesT([c0, '#ffffff', c0], false)), g, 0); fm.material.side = THREE.DoubleSide; fm.position.set(.19, .76, 0); break; }
    case 'paints': { const c0 = cl || '#e8c48a'; const sh = new THREE.Shape(); sh.absellipse(0, 0, .17, .12, 0, Math.PI * 2, false); const hole = new THREE.Path(); hole.absellipse(-.1, .03, .025, .02, 0, Math.PI * 2, true); sh.holes.push(hole);
      const pl = A(ext(sh, .015, .006), P(c0, 'wood')); pl.rotation.x = -Math.PI / 2; pl.position.y = .015;
      ['#e8344e', '#ffd23f', '#3d8fe0', '#5fbf4a', '#8d5cf6', '#ff8a1f'].forEach((c2, i) => { const a = -1.2 + i * .45; const bl = A(G.sph(.026, 14, 10), P(c2, 'gloss'), g, 0); bl.scale.y = .35; bl.position.set(Math.cos(a) * .11 + .02, .033, Math.sin(a) * .07); });
      const br = new THREE.Group(); br.position.set(.03, .045, .02); br.rotation.set(0, .5, -.12); g.add(br); A(G.cyl(.008, .006, .26, 10), P('#d8213a', 'wood'), br).rotation.z = Math.PI / 2;
      const tip = A(G.cone(.012, .05, 10), P('#3d8fe0', 'cloth'), br, 0); tip.rotation.z = Math.PI / 2; tip.position.x = .15; break; }
    case 'pencil': { const c0 = cl || '#ffd23f'; const pc = new THREE.Group(); pc.position.y = .015; pc.rotation.z = Math.PI / 2; g.add(pc);
      A(G.cyl(.014, .014, .22, 6), P(c0, 'plastic'), pc); const tp = A(G.cone(.014, .045, 6), P('#f2d2a0', 'wood'), pc, 0); tp.position.y = .132; A(G.cone(.005, .015, 8), P('#333333', 'plastic'), pc, 0).position.y = .148;
      const er = A(G.cyl(.014, .014, .025, 12), P('#ff8fb1', 'plastic'), pc, 0); er.position.y = -.122; A(G.cyl(.0145, .0145, .012, 12), P('#c9c9c9', 'metal'), pc, 0).position.y = -.106; break; }
    case 'pot': { const c0 = cl || '#9aa3ad'; A(lathe([[0, 0], [.15, 0], [.16, .01], [.16, .17], [.152, .17], [.152, .015], [0, .015]], 40), P(c0, 'metal'));
      const ld = A(lathe([[0, .19], [.165, .17], [.168, .175], [0, .2]], 40), P(c0, 'metal'), g, 0); A(G.sph(.02, 12, 10), P('#222222', 'plastic'), g, 0).position.y = .205;
      for (const s of [-1, 1]) { const h = A(G.tor(.028, .008, 8, 16, Math.PI), P('#222222', 'plastic'), g, 0); h.position.set(s * .17, .13, 0); h.rotation.set(0, s > 0 ? 0 : Math.PI, -Math.PI / 2); } break; }
    case 'puddle': { // лужа (15.11, для серии 31): плоская вода с неровным краем и тёмным мокрым ободком — лежит на земле/асфальте
      const blob = (rx, rz, seed) => { const sh = new THREE.Shape(), N = 64; for (let i = 0; i <= N; i++) { const a = i / N * Math.PI * 2, k = 1 + .12 * Math.sin(a * 3 + seed) + .07 * Math.sin(a * 5 + seed * 2.3) + .04 * Math.sin(a * 9 + seed * .7); const x = Math.cos(a) * rx * k, z = Math.sin(a) * rz * k; if (i) sh.lineTo(x, z); else sh.moveTo(x, z); } return new THREE.ShapeGeometry(sh, 2); };
      const rim = A(blob(.92, .6, 1.3), P(cl ? shadeC(cl, .45) : '#3c3f44', 'paper'), g, 0); rim.rotation.x = -Math.PI / 2; rim.position.y = .004; rim.material = rim.material.clone(); rim.material.transparent = true; rim.material.opacity = .55; rim.material.depthWrite = false;
      if (p.frozen) { rim.material.color.set('#f2f8fc'); rim.material.opacity = .85;   // 22.11.2026 (серия 37): лужа замёрзла — лёд: светло-голубой, блестит, белый иней по краю, трещинки
        const ic = A(blob(.8, .52, 1.3), P('#bfe0f2', 'gloss'), g, 0); ic.rotation.x = -Math.PI / 2; ic.position.y = .01; ic.renderOrder = 1;
        const cr = [[-.35, -.1, .5, .3], [.1, .12, .42, -.5], [.3, -.15, .3, 1.1], [-.1, .2, .28, 2.2]]; for (const [x, z, l, a] of cr) { const c = A(G.box(l, .002, .008), P('#ffffff', 'gloss'), g, 0); c.position.set(x, .013, z); c.rotation.y = a; }
        for (const [x, z, r] of [[-.2, -.12, .1], [.25, .08, .07]]) { const h = A(new THREE.CircleGeometry(r, 20), P('#ffffff', 'gloss'), g, 0); h.rotation.x = -Math.PI / 2; h.position.set(x, .012, z); h.scale.set(1.8, .5, 1); h.material = h.material.clone(); h.material.transparent = true; h.material.opacity = .45; }
        break; }
      const w = A(blob(.8, .52, 1.3), P(cl || '#5f7488', 'water'), g, 0); w.rotation.x = -Math.PI / 2; w.position.y = .008; w.renderOrder = 1; break; }
    case 'bowl': {   // 21.11.2026: миска с водой (серия 33 — шишка в воде): керамика снаружи, вода внутри видна сверху
      const c0 = cl || '#f4f1ea'; A(lathe([[0, 0], [.07, 0], [.11, .02], [.145, .06], [.15, .075], [.142, .077], [.135, .062], [.1, .025], [0, .02]], 40), P(c0, 'ceramic'));
      A(G.tor(.146, .006, 8, 40), P('#5aa0d8', 'gloss'), g, 0).rotation.x = Math.PI / 2; g.children[g.children.length - 1].position.y = .076;
      const wt = new THREE.Mesh(new THREE.CircleGeometry(.132, 40), new THREE.MeshStandardMaterial({ color: '#5fb6ec', roughness: .12, metalness: 0, transparent: true, opacity: .82, envMapIntensity: 1.2 })); wt.rotation.x = -Math.PI / 2; wt.position.y = .058; g.add(wt); g.userData.waterY = .058; g.userData.water = wt;
      if (p.frozen) { wt.material.color.set('#d6edf9'); wt.material.opacity = .97; wt.material.roughness = .05; wt.position.y = .062;   // 22.11.2026 (серия 37): вода в миске замёрзла — лёд с белыми трещинками
        for (const [l, a] of [[.2, .4], [.16, -.9], [.12, 1.9]]) { const c = A(G.box(l, .002, .005), P('#ffffff', 'gloss'), g, 0); c.position.y = .064; c.rotation.y = a; } }
      break; }
    case 'plate': { const c0 = cl || '#ffffff'; A(lathe([[0, 0], [.07, 0], [.08, .006], [.14, .022], [.15, .03], [.145, .032], [.08, .012], [0, .012]], 40), P(c0, 'ceramic'));
      const rm = A(G.tor(.135, .004, 8, 48), P('#3d8fe0', 'ceramic'), g, 0); rm.rotation.x = Math.PI / 2; rm.position.y = .027; break; }
    case 'spoon': { const c0 = cl || '#c9c9c9'; const sp = new THREE.Group(); sp.position.y = .012; g.add(sp); const bw = A(G.sph(.03, 20, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), P(c0, 'metal'), sp, 0); bw.scale.set(1, .35, 1.4); bw.position.x = .08; bw.material = bw.material; bw.rotation.x = Math.PI;
      const hd = A(G.box(.16, .006, .016), P(c0, 'metal'), sp, 0); hd.position.set(-.02, .006, 0); break; }
    case 'teapot': { const c0 = cl || '#5fbfd8'; A(lathe([[0, 0], [.09, 0], [.12, .04], [.13, .1], [.11, .16], [.06, .18], [0, .18]], 36), P(c0, 'ceramic'));
      A(lathe([[0, .17], [.065, .17], [.05, .2], [0, .21]], 24), P(c0, 'ceramic'), g, 0); A(G.sph(.018, 12, 10), P('#ffffff', 'ceramic'), g, 0).position.y = .215;
      const sp = A(taperTube(new THREE.CatmullRomCurve3([new THREE.Vector3(.11, .07, 0), new THREE.Vector3(.17, .1, 0), new THREE.Vector3(.2, .16, 0)]), 10, tt => .022 - tt * .01, 10), P(c0, 'ceramic'), g, 0);
      const h = A(G.tor(.055, .013, 10, 20, Math.PI * 1.2), P(c0, 'ceramic'), g, 0); h.position.set(-.13, .1, 0); h.rotation.z = Math.PI / 2 + .3;
      for (let k = 0; k < 5; k++) { const d = A(G.sph(.012, 10, 8), P('#ffffff', 'ceramic'), g, 0); const a = k * 1.25; d.position.set(Math.cos(a) * .128, .09, Math.sin(a) * .128); d.scale.set(.4, 1, 1); d.lookAt(0, .09, 0); } break; }
    case 'sandwich': { const sw = new THREE.Group(); g.add(sw); const brd = (y) => { const b = A(ext(rrect(.22, .2, .05), .03, .012), P('#e6b46a', 'food'), sw); b.rotation.x = -Math.PI / 2; b.position.y = y; const crumb = A(ext(rrect(.2, .18, .04), .032, .004), P('#fbecd0', 'food'), sw, 0); crumb.rotation.x = -Math.PI / 2; crumb.position.y = y + .0005; };
      brd(0); const lt = A(G.cyl(.13, .13, .01, 16), P('#5fbf4a', 'food'), sw, 0); lt.position.y = .036; lt.scale.z = .9;
      const ch = A(G.box(.2, .012, .19), P('#ffd23f', 'food'), sw, 0); ch.position.y = .046; ch.rotation.y = .4; const tm = A(G.cyl(.06, .06, .012, 20), P('#e8344e', 'food'), sw, 0); tm.position.set(.03, .058, 0); brd(.064); break; }
    case 'pizza': { A(G.cyl(.2, .2, .025, 48), P('#e6b46a', 'food')).position.y = .012; const sc2 = A(G.cyl(.175, .175, .008, 48), P('#d8452e', 'food'), g, 0); sc2.position.y = .027;
      const chz = A(G.cyl(.17, .17, .006, 48), P(null, 'food', speckT('#ffdf7a', '#f4c24a', 120)), g, 0); chz.position.y = .032; const r = rng(21);
      for (let k = 0; k < 9; k++) { const a = r() * 6.28, rr = .03 + r() * .12; const pe = A(G.cyl(.022, .022, .006, 16), P('#b8322a', 'food'), g, 0); pe.position.set(Math.cos(a) * rr, .036, Math.sin(a) * rr); }
      for (let k = 0; k < 5; k++) { const a = r() * 6.28, rr = .04 + r() * .11; const lf = A(leafGeo(false), P('#3f9a3a', 'plastic'), g, 0); lf.scale.setScalar(.04); lf.rotation.x = -Math.PI / 2; lf.position.set(Math.cos(a) * rr, .04, Math.sin(a) * rr); } break; }
    case 'strawberry': { const c0 = cl || '#e8344e'; const b = A(lathe([[0, 0], [.03, .008], [.06, .05], [.07, .1], [.06, .13], [0, .14]], 28), P(null, 'food', speckT(c0, '#ffe08a', 90))); b.position.y = 0;
      for (let k = 0; k < 5; k++) { const lf = A(leafGeo(false), P('#3f9a3a', 'plastic'), g, 0); lf.scale.setScalar(.06); lf.position.y = .135; lf.rotation.set(-1.2, k * 1.25, 0); } A(G.cyl(.005, .005, .04, 6), P('#3f9a3a', 'plastic'), g, 0).position.y = .155; break; }
    case 'grapes': { const c0 = cl || '#8d5cf6'; const r = rng(31); for (let k = 0; k < 22; k++) { const lv = Math.floor(k / 5), a = r() * 6.28, rr = .055 - lv * .009; const b = A(G.sph(.028, 14, 10), P(c0, 'gloss'), g, 0); b.position.set(Math.cos(a) * rr, .26 - lv * .045 - r() * .01, Math.sin(a) * rr); }
      A(G.cyl(.005, .005, .06, 6), P('#6b4a2a', 'wood'), g, 0).position.y = .3; const lf = A(leafGeo(false), P('#4fae45', 'plastic'), g, 0); lf.scale.setScalar(.12); lf.position.set(.02, .31, 0); lf.rotation.z = -1; break; }
    case 'cherry': { const c0 = cl || '#c4142e'; for (const s of [-1, 1]) { A(G.sph(.04, 20, 14), P(c0, 'gloss'), g, 0).position.set(s * .04, .04, 0);
        A(taperTube(new THREE.CatmullRomCurve3([new THREE.Vector3(s * .04, .075, 0), new THREE.Vector3(s * .025, .15, 0), new THREE.Vector3(0, .2, 0)]), 8, () => .004, 5), P('#4a6a2a', 'plastic'), g, 0); }
      const lf = A(leafGeo(false), P('#4fae45', 'plastic'), g, 0); lf.scale.setScalar(.08); lf.position.set(.005, .2, 0); lf.rotation.z = -.9; break; }
    case 'acorn': { A(lathe([[0, 0], [.025, .006], [.045, .04], [.045, .07], [0, .075]], 24), P('#b8742f', 'gloss'));
      const cp = A(lathe([[0, .1], [.048, .08], [.05, .065], [.04, .06], [0, .07]], 24), P(null, 'wood', speckT('#7a5230', '#5a3a1e', 160)), g, 0); A(G.cyl(.006, .006, .025, 6), P('#5a3a1e', 'wood'), g, 0).position.y = .11; break; }
    case 'sprout': { // росток (20.11, для серии 34): жёлудь лежит на боку в холмике земли, из его носика — стебелёк с листиками (листики двусторонние — видно с любой стороны)
      const V = (x, y, z) => new THREE.Vector3(x, y, z), sg = new THREE.Group(); sg.scale.setScalar(1.3); g.add(sg);
      const mo = A(G.sph(.1, 24, 10, 0, Math.PI * 2, 0, Math.PI / 2), P(null, 'wood', speckT('#6b4a2e', '#4a321e', 220)), sg, 0); mo.scale.set(1.3, .22, 1);   // холмик влажной земли
      const ac = new THREE.Group(); ac.position.set(0, .04, 0); ac.rotation.set(0, 0, Math.PI / 2 + .15); sg.add(ac);   // жёлудь на боку: шляпка влево, носик вправо — к стебельку
      A(lathe([[0, 0], [.025, .006], [.045, .04], [.045, .07], [0, .075]], 24), P('#b8742f', 'gloss'), ac);
      A(lathe([[0, .1], [.048, .08], [.05, .065], [.04, .06], [0, .07]], 24), P(null, 'wood', speckT('#7a5230', '#5a3a1e', 160)), ac, 0);
      A(taperTube(new THREE.CatmullRomCurve3([V(.0, .04, 0), V(.018, .02, .005), V(.03, -.005, .005)]), 6, tt => .006 - tt * .003, 5), P('#efe3c8', 'plastic'), sg, 0);   // белый корешок — в землю
      const cv = new THREE.CatmullRomCurve3([V(.0, .045, 0), V(.03, .12, 0), V(.005, .21, 0), V(.02, .29, 0)]);
      A(taperTube(cv, 18, tt => .012 - tt * .004, 7), P('#6db33f', 'plastic'), sg, 0);
      for (const [x, y, sc, rz] of [[.022, .13, .1, -1.2], [.008, .19, .1, 1.15], [.02, .285, .12, -.55], [.02, .285, .11, .6]]) {   // листик вправо, листик влево, два сверху «рогаткой»
        const lf = A(leafGeo(false), P('#7fcf4f', 'plastic'), sg, 0); lf.material = lf.material.clone(); lf.material.side = THREE.DoubleSide; lf.scale.setScalar(sc); lf.position.set(x, y, 0); lf.rotation.set(.12, 0, rz); }
      break; }
    case 'pinecone': {   // 21.11.2026: шишка из чешуек — раскрывается и закрывается (p._open): сухая раскрыта, мокрая сомкнута (серия 33)
      const core = A(G.cap(.017, .15, 6, 12), P('#5a3a1e', 'wood'), g, 0); core.position.y = .1; A(G.cyl(.006, .008, .025, 8), P('#5a3a1e', 'wood'), g, 0).position.y = .003;
      const sg = G.sph(1, 10, 8), m1 = P('#8d5b30', 'wood'), m2 = P('#74482a', 'wood'), sc = [], N = 64, GA = Math.PI * (3 - Math.sqrt(5));
      for (let i = 0; i < N; i++) { const f = i / (N - 1), y = .016 + f * .178, prof = Math.sin(Math.PI * Math.pow(Math.min(.97, f * .93 + .04), .8)), rc = .012 + .011 * prof;
        const pv = new THREE.Group(); pv.position.y = y; pv.rotation.y = i * GA; g.add(pv); const hg = new THREE.Group(); hg.position.x = rc; pv.add(hg);
        const L = .02 + .052 * prof, W = .015 + .024 * prof, s = A(sg, i % 2 ? m1 : m2, hg, .06); s.scale.set(.0095, L / 2, W / 2); s.position.y = L * .45; s.rotation.z = .12; hg.userData.k = prof; sc.push(hg); }
      g.userData.scales = sc; g.userData.scaleA = [.36, 1.02]; for (const h of sc) h.rotation.z = -1.02; break; }
    case 'frost': {   // 22.11.2026 (серия 38): иней на стекле — белые веточки и звёздочки растут от краёв; «дышит на окно» — в середине тает круглый глазок
      const cv = document.createElement('canvas'); cv.width = 512; cv.height = 390; const cx2 = cv.getContext('2d'), base = document.createElement('canvas'); base.width = 512; base.height = 390; const b2 = base.getContext('2d'), rr = rng(38);
      const fern = (x, y, a, len, w, dep) => { if (dep <= 0 || len < 4) return; const x2 = x + Math.cos(a) * len, y2 = y + Math.sin(a) * len; b2.lineWidth = w; b2.beginPath(); b2.moveTo(x, y); b2.lineTo(x2, y2); b2.stroke(); const n = 4 + (rr() * 3 | 0); for (let k = 1; k <= n; k++) { const t = k / (n + 1), px = x + (x2 - x) * t, py = y + (y2 - y) * t, ll = len * (.42 - t * .25); fern(px, py, a + .75, ll, w * .7, dep - 1); fern(px, py, a - .75, ll, w * .7, dep - 1); } };
      b2.strokeStyle = 'rgba(255,255,255,.92)'; b2.lineCap = 'round';
      const g0 = b2.createRadialGradient(256, 195, 40, 256, 195, 330); g0.addColorStop(0, 'rgba(232,243,255,.62)'); g0.addColorStop(.5, 'rgba(236,246,255,.7)'); g0.addColorStop(1, 'rgba(242,249,255,.9)'); b2.fillStyle = g0; b2.fillRect(0, 0, 512, 390);   /* 22.11.2026: иней покрывает всё стекло (в 38 середина была чистой — глазок не было видно) */
      for (let i = 0; i < 34; i++) { const side = i % 4, t = rr(); const x = side === 0 ? t * 512 : side === 1 ? 512 : side === 2 ? t * 512 : 0, y = side === 0 ? 390 : side === 1 ? t * 390 : side === 2 ? 0 : t * 390; const a = Math.atan2(195 - y, 256 - x) + (rr() - .5) * .9; fern(x, y, a, 90 + rr() * 110, 4.2, 3); }
      for (let i = 0; i < 16; i++) { const x = 40 + rr() * 432, y = 30 + rr() * 330; fern(x, y, rr() * 6.28, 50 + rr() * 60, 3.4, 3); }
      for (let i = 0; i < 9; i++) { const x = 40 + rr() * 432, y = 30 + rr() * 330, s2 = 7 + rr() * 9; b2.lineWidth = 2; for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; b2.beginPath(); b2.moveTo(x, y); b2.lineTo(x + Math.cos(a) * s2, y + Math.sin(a) * s2); b2.stroke(); } }
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
      const draw = k => { cx2.clearRect(0, 0, 512, 390); cx2.globalCompositeOperation = 'source-over'; cx2.drawImage(base, 0, 0); if (k > .01) { cx2.globalCompositeOperation = 'destination-out'; const R2 = 92 * k, gr = cx2.createRadialGradient(256, 225, R2 * .82, 256, 225, R2); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); cx2.fillStyle = gr; cx2.beginPath(); cx2.arc(256, 225, R2, 0, 7); cx2.fill(); cx2.globalCompositeOperation = 'source-over'; cx2.strokeStyle = 'rgba(190,225,255,.75)'; cx2.lineWidth = 5; cx2.beginPath(); cx2.arc(256, 225, R2 * .9, 0, 7); cx2.stroke(); }   /* мокрый ободок — глазок видно и издали */ tex.needsUpdate = true; };
      draw(0); const pl = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, color: new THREE.Color(1.08, 1.12, 1.18) })); g.add(pl);
      g.userData.frost = { k: 0, set(k) { k = Math.round(k * 20) / 20; if (k !== this.k) { this.k = k; draw(k); } } }; g.userData.sz = .45; break; }
    case 'snowball': { const c0 = cl || '#ffffff'; const sm = P(null, 'wax', speckT(c0, '#e4ecf6', 160)).clone(); if (sm.emissive) { sm.emissive.set('#c4dcf6'); sm.emissiveIntensity = .45; } const b = A(G.sph(.09, 28, 20), sm); b.position.y = .09; break; }   // 22.11.2026: снег как у снеговика (в тёплой кухне «пищевой» снежок был похож на булочку)
    case 'sled': { const c0 = cl || '#d8213a'; for (const s of [-1, 1]) { const rn = A(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(-.32, .01, s * .14), new THREE.Vector3(.28, .01, s * .14), new THREE.Vector3(.36, .06, s * .14), new THREE.Vector3(.33, .12, s * .14)]), 24, .012, 8), P('#c9c9c9', 'metal'), g, 0);
        for (const x of [-.2, .1]) A(G.box(.015, .1, .015), P('#c9c9c9', 'metal'), g, 0).position.set(x, .06, s * .14); }
      for (let k = 0; k < 4; k++) A(G.box(.11, .02, .36), P(c0, 'wood'), g).position.set(-.22 + k * .13, .12, 0); break; }
    case 'bell': { const c0 = cl || '#ffd23f'; A(lathe([[0, .01], [.085, .01], [.09, .015], [.08, .03], [.055, .08], [.045, .17], [.03, .2], [0, .2]], 32), P(c0, 'metal')).position.y = 0;
      A(G.sph(.018, 12, 10), P('#888888', 'metal'), g, 0).position.y = .015; const rb = A(G.tor(.02, .007, 8, 16), P('#d8213a', 'cloth'), g, 0); rb.position.y = .22; break; }
    case 'snowflake': {   // 23.11.2026 (серия 39): снежинка — шесть лучиков с веточками, ледяная, светится; синяя подложка-контур — видна на белом снегу и белой шерсти (в сборке 39 без неё сливалась); в лапе стоит лицом к камере, «крупно» — спереди, как зеркальце
      const mt = P('#e6f6ff', 'gloss').clone(); if (mt.emissive) { mt.emissive.set('#8fd0ff'); mt.emissiveIntensity = .6; }
      const mb = P('#2a6fc0', 'gloss').clone(); if (mb.emissive) { mb.emissive.set('#123a78'); mb.emissiveIntensity = .25; }
      const bar = (L, W) => { const s = new THREE.Shape(); s.moveTo(0, -W / 2); s.lineTo(L - W * .6, -W / 2); s.lineTo(L, 0); s.lineTo(L - W * .6, W / 2); s.lineTo(0, W / 2); s.closePath(); return ext(s, .01, .003, 4); };
      const sg = new THREE.Group(); sg.position.y = .014; sg.rotation.x = -Math.PI / 2; g.add(sg); const R = .12;
      const layer = (k, m, z, dl) => { const lg = new THREE.Group(); lg.position.z = z; sg.add(lg);
        for (let i = 0; i < 6; i++) { const ag = new THREE.Group(); ag.rotation.z = i * Math.PI / 3; lg.add(ag); A(bar(R + dl, .017 * k), m, ag, 0);
          for (const [t0, l0, w0] of [[.38, .42, .013], [.66, .3, .011], [.86, .14, .009]]) for (const sgn of [-1, 1]) { const b = A(bar(R * l0 + dl, w0 * k), m, ag, 0); b.position.x = R * t0; b.rotation.z = sgn * Math.PI / 3; } }
        A(ext(starShape(.034 + dl, .03 + dl, 6), .012, .003, 4), m, lg, 0); };
      layer(2.1, mb, -.008, .008); layer(1, mt, 0, 0);
      g.userData.heldRot = [Math.PI / 2, 0, 0]; g.userData.heldS = 1; g.userData.sz = .26; break; }
    case 'icicle': {   // 11.12.2026 (серия 59): сосулька — лежит на снегу боком; в лапе — стоит острием вниз (heldRot), видно наплывы и капельку на кончике
      const ig = new THREE.Group(); ig.rotation.z = Math.PI / 2; ig.position.set(.17, .04, 0); g.add(ig);
      A(icicleGeo(.34, .042, 2.1), icicleMat(), ig, 0);
      const core = A(icicleGeo(.3, .016, 4.3), P('#4f9fe6', 'gloss'), ig, 0); core.position.y = .03;   // голубая серединка — сосулька читается на белом снегу и белой шерсти
      const dr = A(G.sph(.011, 12, 10), P('#bfe6ff', 'water'), ig, 0); dr.position.y = -.008; dr.scale.set(1, 1.4, 1);   // капелька на кончике
      g.userData.heldRot = [0, 0, -Math.PI / 2]; g.userData.heldS = 1; g.userData.sz = .34; break; }
    case 'mirror': { const c0 = cl || '#ff8fb1'; const mg = new THREE.Group(); mg.position.y = .02; mg.rotation.x = -Math.PI / 2 + .2; g.add(mg);
      A(G.tor(.08, .014, 12, 40), P(c0, 'gloss'), mg); const gl = A(G.cyl(.078, .078, .006, 32), P('#e8f2ff', 'metal'), mg, 0); gl.rotation.set(Math.PI / 2, Math.PI / 2, 0);   /* 21.11.2026: отражение стояло на боку (серия 28) — повернул стекло на четверть оборота */ g.userData.glass = gl;
      const h = A(G.cap(.014, .1, 6, 12), P(c0, 'gloss'), mg); h.position.y = -.15; g.userData.heldRot = [Math.PI / 2 - .2, 0, 0]; g.userData.heldS = 1; break; }
    case 'bauble': { const c0 = cl || '#d81f3a', R = .13, bg = new THREE.Group(); bg.position.y = R; g.add(bg);   // 17.12.2026 (серия 74): ёлочный шар — выпуклое зеркало: в лапах отражает лицо того, кто держит, нос огромный (baubleTex), лежит — комната и окно
      const sg = G.sph(R, 56, 40).clone(), ps = sg.attributes.position, uv = sg.attributes.uv; for (let i = 0; i < ps.count; i++) uv.setXY(i, .5 + .5 * ps.getX(i) / R, .5 + .5 * ps.getY(i) / R);   // картинка — прямо на зрителя, как отражение
      const b = A(sg, new THREE.MeshBasicMaterial({ map: baubleTex(null, c0) }), bg); g.userData.glass = b; g.userData.col = c0;
      const cp = A(G.cyl(.028, .032, .032, 20), P('#f2c14e', 'metal'), bg, 0); cp.position.y = R + .008; const rn = A(G.tor(.018, .005, 10, 24), P('#f2c14e', 'metal'), bg, 0); rn.position.y = R + .036;
      g.userData.topY = R; g.userData.heldS = 1; g.userData.sz = .27; break; }
    case 'jar': { const c0 = cl || '#d8213a'; A(lathe([[0, 0], [.07, 0], [.075, .01], [.075, .15], [.06, .16], [.06, .17], [0, .17]], 32), P('#ffffff', 'glass'));
      const jm = A(lathe([[0, .005], [.07, .005], [.07, .13], [0, .13]], 32), P(c0, 'gloss'), g, 0); const ld = A(lathe([[0, .17], [.068, .165], [.075, .19], [.06, .2], [0, .2]], 32), P(null, 'cloth', giftT('#e8344e')), g, 0);
      const lb = A(G.cyl(.0765, .0765, .05, 32, true), P('#fbf3e0', 'paper'), g, 0); lb.position.y = .07; break; }
    case 'feather': { const c0 = cl || '#5fbfd8'; const fg = new THREE.Group(); fg.position.y = .01; fg.rotation.set(-Math.PI / 2 + .1, 0, .6); g.add(fg); const lf = A(leafGeo(true), P(c0, 'cloth'), fg, 0); lf.scale.set(.5, .65, .5); lf.material.side = THREE.DoubleSide;
      A(G.cyl(.003, .002, .28, 6), P('#f5f5f5', 'plastic'), fg, 0).position.y = .12; break; }
    case 'plane': { const c0 = cl || '#ff8a1f'; const pg = new THREE.Group(); pg.position.y = .1; g.add(pg); const fu = A(G.cap(.04, .24, 8, 16), P(c0, 'gloss'), pg); fu.rotation.z = Math.PI / 2;
      A(ext(rrect(.09, .46, .03), .015, .005), P('#3d8fe0', 'gloss'), pg).rotation.x = -Math.PI / 2; pg.children[pg.children.length - 1].position.set(.02, 0, .0075);
      const tl = A(ext(rrect(.06, .18, .02), .012, .004), P('#3d8fe0', 'gloss'), pg); tl.rotation.x = -Math.PI / 2; tl.position.set(-.15, .02, .006); const fin = A(ext(rrect(.06, .08, .02), .01, .004), P('#3d8fe0', 'gloss'), pg); fin.position.set(-.15, .06, -.005);
      const pr = A(G.box(.008, .14, .02), P('#333333', 'plastic'), pg, 0); pr.position.x = .17; A(G.sph(.018, 12, 10), P('#ffd23f', 'gloss'), pg, 0).position.x = .165; const cb = A(G.sph(.03, 14, 10), P('#8fd0ff', 'glass'), pg, 0); cb.position.set(.05, .035, 0); cb.scale.set(1.5, 1, 1); break; }
    case 'pillow': { const c0 = cl || '#9ec8ff'; const pw = A(G.sph(.2, 28, 18), P(null, 'cloth', giftT(c0))); pw.scale.set(1.1, .32, .75); pw.position.y = .065; break; }
    case 'butterfly': { const c0 = cl || '#ff8a1f'; const bf = new THREE.Group(); bf.position.y = .55; g.add(bf); A(G.cap(.01, .08, 4, 8), P('#2b1d16', 'plastic'), bf, 0).rotation.x = Math.PI / 2;
      for (const s of [-1, 1]) { const wg = new THREE.Group(); wg.rotation.z = s * .75; bf.add(wg); const w1 = A(new THREE.CircleGeometry(.06, 20), P(null, 'cloth', wingT(c0)), wg, 0); w1.material.side = THREE.DoubleSide; w1.position.set(s * .062, 0, .025); w1.rotation.x = -Math.PI / 2; w1.scale.set(1, 1.25, 1);
        const w2 = A(new THREE.CircleGeometry(.042, 20), P(null, 'cloth', wingT(shadeC(c0, .85))), wg, 0); w2.material.side = THREE.DoubleSide; w2.position.set(s * .045, 0, -.04); w2.rotation.x = -Math.PI / 2; } g.userData.float = true; break; }
    case 'net': { const c0 = cl || '#8a5a32'; const ng = new THREE.Group(); ng.rotation.z = .35; g.add(ng); A(G.cyl(.012, .012, .7, 8), P(c0, 'wood'), ng).position.y = .35;
      const rg = A(G.tor(.11, .008, 8, 32), P('#c9c9c9', 'metal'), ng, 0); rg.position.y = .8; const nt = A(G.cone(.11, .22, 20, 1, true), P('#ffffff', 'cloth'), ng, 0); nt.material = pmat('#f2f2f2', 'glass'); nt.position.y = .7; nt.rotation.x = Math.PI; break; }
    case 'flute': { const c0 = cl || '#c8a46a'; const fl = new THREE.Group(); fl.position.y = .02; fl.rotation.z = Math.PI / 2; g.add(fl); A(G.cyl(.014, .016, .3, 16), P(c0, 'wood'), fl);
      for (let k = 0; k < 5; k++) { const h = A(G.cyl(.005, .005, .004, 10), P('#3a2a20', 'plastic'), fl, 0); h.position.set(0, -.08 + k * .04, .014); h.rotation.x = Math.PI / 2; } break; }
    default: A(G.sph(.12), P(cl || '#cccccc', 'plastic')).position.y = .12;
  }
  g.traverse(o => { if (o.isMesh && o.castShadow !== false && !(o.material && o.material.isMeshBasicMaterial)) o.castShadow = true; });
  if (p.main) { g.updateMatrixWorld(true); const v = new THREE.Box3().setFromObject(g).getSize(new THREE.Vector3()); g.userData.sz = Math.max(v.x, v.y, v.z) || .2; }   // главный предмет в лапах — крупнее (см. рисование)
  propCache[key] = g; return g;
}


// ---------- декорации ----------
const locCache = {};
const SKY = { day: ['#5aaef0', '#d8f0ff'], evening: ['#5a4fa8', '#ffb07a'], night: ['#08103a', '#2a3a7a'] };
function skyTex(time, type) { const k = 'sky' + time + type; if (texCache[k]) return texCache[k]; const s = type === 'space' ? ['#05051a', '#1b1450'] : type === 'room' || type === 'kitchen' ? ['#f7e3c4', '#f7e3c4'] : SKY[time] || SKY.day; const t = canvasTex(4, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, s[0]); gr.addColorStop(1, s[1]); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); }); texCache[k] = t; return t; }
function plane(w, d, c, map) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), toon(c, map)); m.rotation.x = -Math.PI / 2; m.receiveShadow = true; return m; }
function tree(g, x, z, s, kind, cl, snow) { if (MK3D.hq) return treeHQ(g, x, z, s, kind, cl, snow); const t = new THREE.Group(); t.position.set(x, 0, z); t.scale.setScalar(s); g.add(t); mesh(G.cyl(.15, .22, 1.6, 10), toon('#7a4e30'), .04, t).position.y = .8;
  if (kind === 'fir') { for (let i = 0; i < 3; i++) { const c = mesh(G.cone(1.1 - i * .25, 1.2, 10), toon(cl || '#3d7a5a'), .03, t); c.position.y = 1.4 + i * .65; if (snow) { const sn = new THREE.Mesh(G.cone(.7 - i * .18, .5, 10), toon('#ffffff')); sn.position.y = 1.85 + i * .65; t.add(sn); } } return; }
  for (const [a, b, c, r] of [[0, 2.1, 0, .9], [-.5, 1.8, .2, .65], [.5, 1.85, -.1, .7], [.1, 2.6, 0, .6]]) { const l = mesh(new THREE.IcosahedronGeometry(r, 2), toon(cl || '#4e9a4a'), .03, t); l.position.set(a, b, c); } }
function bush(g, x, z, s, cl) { if (MK3D.hq) return bushHQ(g, x, z, s, cl); const b = mesh(new THREE.IcosahedronGeometry(.5 * s, 2), toon(cl || '#3c8f37'), .03, g); b.position.set(x, .3 * s, z); b.scale.y = .75; }
function flowers(g, r, n, x0, x1, z0, z1, skip) { if (MK3D.hq) return flowersHQ(g, r, n, x0, x1, z0, z1, skip);
  // обычный режим: цветы кустиками (стебель, головка, серединка) вместо разноцветных бусин, плюс пучки травы
  const cols = ['#ff6fa8', '#ffd23f', '#ffffff', '#a974ff', '#ff8a3d']; const stemG = G.cyl(.007, .009, .13, 5), headG = G.sph(.05, 10, 6), midG = G.sph(.02, 8, 6), stemM = toon('#3f8f3a'), midM = toon('#ffd23f'), heads = cols.map(c => toon(c));
  let made = 0, guard = 0; const want = Math.round(n * .55);
  while (made < want && guard++ < want * 6) { const cx = lerp(x0, x1, r()), cz = lerp(z0, z1, r()); if (skip && skip(cx, cz)) continue; const k = 2 + ((r() * 4) | 0), ci = (r() * cols.length) | 0;
    for (let j = 0; j < k && made < want; j++) { const x = cx + (r() - .5) * .5, z = cz + (r() - .5) * .32; if (skip && skip(x, z)) continue; const f = new THREE.Group(); f.position.set(x, 0, z);
      const st = new THREE.Mesh(stemG, stemM); st.position.y = .065; f.add(st); const h = new THREE.Mesh(headG, heads[ci]); h.position.y = .14; h.scale.set(1, .38, 1); f.add(h); const m = new THREE.Mesh(midG, midM); m.position.y = .158; f.add(m); f.scale.setScalar(.8 + r() * .5); g.add(f); made++; } }
  const N = 900, tuft = new THREE.InstancedMesh(new THREE.ConeGeometry(.03, .16, 4), toon('#55a845'), N); const M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), sc = new THREE.Vector3(), p = new THREE.Vector3(); let ti = 0;
  for (let i = 0; i < N; i++) { const x = lerp(x0 - 5, x1 + 5, r()), z = lerp(z0 - 5, z1 + 1, r()); if (skip && skip(x, z)) continue; e.set((r() - .5) * .5, r() * 3, (r() - .5) * .5); q.setFromEuler(e); const k = .6 + r() * .8; sc.set(k, k * (.7 + r() * .6), k); p.set(x, .055 * k, z); M.compose(p, q, sc); tuft.setMatrixAt(ti++, M); }
  tuft.count = ti; tuft.instanceMatrix.needsUpdate = true; tuft.castShadow = false; g.add(tuft); }
function house(g, x, z, wall, roof) { const h = new THREE.Group(); h.position.set(x, 0, z); g.add(h); mesh(G.box(4, 2.6, 3), toon(wall), .01, h).position.y = 1.3; const rf = mesh(G.cone(3.2, 1.8, 4), toon(roof), .01, h); rf.position.y = 3.5; rf.rotation.y = Math.PI / 4; rf.scale.set(1, 1, .8);
  mesh(G.box(.8, 1.5, .1), toon('#8a5a3a'), .03, h).position.set(0, .75, 1.52); for (const xx of [-1.2, 1.2]) mesh(G.box(.8, .7, .08), toon('#9fd6ff'), .04, h).position.set(xx, 1.7, 1.52); mesh(G.box(.4, 1, .4), toon('#a04a3a'), .03, h).position.set(1, 3.8, 0);
  if (MK3D.hq) { h.children[0].material = new THREE.MeshStandardMaterial({ color: 0xffffff, map: sidingTex(wall), roughness: .85 }); h.children[1].material = new THREE.MeshStandardMaterial({ color: 0xffffff, map: shingleTex(roof), roughness: .8 }); }
  return h; }
function fence(g, z, cl, gapX) { if (MK3D.hq) return fenceHQ(g, z, cl, gapX); for (let x = -12; x <= 12; x += .5) { if (gapX != null && Math.abs(x - gapX) < .8) continue; mesh(G.box(.16, .9, .06), toon(cl), .06, g).position.set(x, .45, z); } for (const y of [.3, .65]) mesh(G.box(24, .1, .05), toon('#d9b070'), 0, g).position.set(0, y, z - .02); }

// ================= декорации «как в кино»: трава из травинок, листья, кора, доски забора, цветы, камни =================
// всё повторяющееся рисуется «пачкой» (InstancedMesh): тысячи травинок и листьев — один вызов видеокарты, поэтому быстро
const windU = { value: 0 }, envC = {};
function wind(mat, amp, mode) { mat.onBeforeCompile = (sh) => { sh.uniforms.uWind = windU; sh.vertexShader = 'uniform float uWind;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
  #ifdef USE_INSTANCING
  vec3 ip = vec3(instanceMatrix[3][0], instanceMatrix[3][1], instanceMatrix[3][2]);
  #else
  vec3 ip = vec3(0.0);
  #endif
  float ww = sin(uWind * 1.6 + ip.x * .8 + ip.z * .5) * .6 + sin(uWind * 2.9 + ip.x * 2.1 - ip.z) * .3;
  ${mode === 'blade' ? 'transformed.z += ww * ' + amp.toFixed(3) + ' * position.y * position.y;' : 'transformed.x += ww * ' + amp.toFixed(3) + ' * position.y; transformed.z += ww * ' + (amp * .6).toFixed(3) + ' * position.y;'}`); };
  mat.customProgramCacheKey = () => 'wind' + mode + amp; return mat; }
function bladeGeo() { if (envC.blade) return envC.blade; const S = 4, P = [], N = [], C = [], I = [];
  for (let i = 0; i <= S; i++) { const y = i / S, hw = i === S ? 0 : .5 * Math.pow(1 - y, .75), z = .22 * y * y, c = .38 + .72 * y; P.push(-hw, y, z, hw, y, z); N.push(0, 1, .25, 0, 1, .25); C.push(c * .95, c, c * .9, c * .95, c, c * .9); }
  for (let i = 0; i < S; i++) { const a = i * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); return (envC.blade = g); }
function leafGeo(narrow) { const k = 'leaf' + (narrow ? 'n' : ''); if (envC[k]) return envC[k]; const w = narrow ? .16 : .42, sh = new THREE.Shape(); sh.moveTo(0, 0); sh.quadraticCurveTo(w, .35, 0, 1); sh.quadraticCurveTo(-w, .35, 0, 0);
  const g = new THREE.ShapeGeometry(sh, 6); const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { uv.setXY(i, p.getX(i) / (2 * w) + .5, p.getY(i)); p.setZ(i, -Math.abs(p.getX(i)) * .25 + p.getY(i) * p.getY(i) * .08); } g.computeVertexNormals(); return (envC[k] = g); }
function leafTex() { if (envC.leafT) return envC.leafT; return (envC.leafT = canvasTex(64, 128, (g) => { const gr = g.createLinearGradient(0, 128, 0, 0); gr.addColorStop(0, '#c8c8c8'); gr.addColorStop(1, '#ffffff'); g.fillStyle = gr; g.fillRect(0, 0, 64, 128);
  g.strokeStyle = 'rgba(255,255,230,.55)'; g.lineWidth = 2; g.beginPath(); g.moveTo(32, 128); g.lineTo(32, 6); g.stroke(); g.lineWidth = 1; g.strokeStyle = 'rgba(255,255,230,.3)'; for (let y = 110; y > 16; y -= 16) { g.beginPath(); g.moveTo(32, y); g.lineTo(10, y - 14); g.moveTo(32, y); g.lineTo(54, y - 14); g.stroke(); } })); }
function barkTex() { if (envC.bark) return envC.bark; const r = rng(9); const t = canvasTex(128, 256, (g) => { g.fillStyle = '#7a5032'; g.fillRect(0, 0, 128, 256);
  for (let i = 0; i < 70; i++) { const x = r() * 128, w = 1 + r() * 4; g.strokeStyle = r() < .6 ? 'rgba(50,30,15,.45)' : 'rgba(160,120,80,.35)'; g.lineWidth = w; g.beginPath(); g.moveTo(x, 0); for (let y = 0; y <= 256; y += 16) g.lineTo(x + Math.sin(y * .05 + i) * 3, y); g.stroke(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); return (envC.bark = t); }
function grainTex(base) { const k = 'grain' + base; if (envC[k]) return envC[k]; const r = rng(17); const t = canvasTex(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 90; i++) { const x = r() * 256; g.strokeStyle = r() < .55 ? 'rgba(90,55,25,.22)' : 'rgba(255,240,210,.25)'; g.lineWidth = .6 + r() * 1.8; g.beginPath(); g.moveTo(x, 0); for (let y = 0; y <= 256; y += 8) g.lineTo(x + Math.sin(y * .03 + i * 1.7) * 2.5, y); g.stroke(); }
  for (let i = 0; i < 3; i++) { const x = r() * 256, y = r() * 256; g.strokeStyle = 'rgba(90,55,25,.35)'; g.lineWidth = 1.2; for (let k2 = 1; k2 < 4; k2++) { g.beginPath(); g.ellipse(x, y, 3 * k2, 7 * k2, 0, 0, 7); g.stroke(); } } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return (envC[k] = t); }
function groundTex(base) { const k = 'gr' + base; if (envC[k]) return envC[k]; const r = rng(23), b = new THREE.Color(base); const t = canvasTex(512, 512, (g) => { g.fillStyle = base; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 900; i++) { const x = r() * 512, y = r() * 512, rr = 4 + r() * 22, l = (r() - .5) * .22; const c = b.clone().offsetHSL((r() - .5) * .03, 0, l); g.fillStyle = '#' + c.getHexString(); g.globalAlpha = .35; g.beginPath(); g.ellipse(x, y, rr, rr * .7, r() * 3, 0, 7); g.fill(); } g.globalAlpha = 1; });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(36, 36); return (envC[k] = t); }
let _m4, _q, _q2, _v, _s, _c;
function tmpInit() { _m4 = new THREE.Matrix4(); _q = new THREE.Quaternion(); _q2 = new THREE.Quaternion(); _v = new THREE.Vector3(); _s = new THREE.Vector3(); _c = new THREE.Color(); }
function grassField(g, r, green, skip, opts) { // трава: ~150–200 тыс. отдельных травинок, гуще у камеры, качаются от ветра
  if (MK3D.hq && global.BARSSoty && BARSSoty.on) { try { const sg = BARSSoty.grassField(THREE, g, r, green, skip, opts, { windU }); if (sg) return sg; } catch (e) { console.log('соты:', e && e.message); } } /* БАРС: луг из сот с прошитым светом */
  opts = opts || {}; const items = []; const base = new THREE.Color(green), dark = base.clone().multiplyScalar(.7), light = base.clone().lerp(new THREE.Color('#d8e86a'), .25);
  const band = (z0, z1, dens) => { for (let z = z0; z < z1; z += .25) { const half = 3 + (5.5 - z) * .78; const n = Math.round(dens * .25 * half * 2); for (let i = 0; i < n; i++) { const x = (r() - .5) * 2 * half, zz = z + r() * .25; if (skip && skip(x, zz)) continue; items.push([x, zz]); } } };
  band(-1.5, 5.6, 1500); band(-4, -1.5, 850); band(-7, -4, 420);
  const mat = wind(new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, side: THREE.DoubleSide, roughness: .85, metalness: 0, envMapIntensity: .5 }), .28, 'blade');
  const im = new THREE.InstancedMesh(bladeGeo(), mat, items.length); im.castShadow = false; im.receiveShadow = true; im.frustumCulled = false;
  items.forEach(([x, z], i) => { const nearRow = (Math.abs(z) < .55 || Math.abs(z + .9) < .4) && Math.abs(x) < 6; const h = (nearRow ? .028 + r() * .028 : .042 + r() * .042) * (r() < .04 ? 1.6 : 1);
    _q.setFromEuler(new THREE.Euler((r() - .5) * .35, r() * Math.PI * 2, (r() - .5) * .35)); _v.set(x, 0, z); _s.set(.009 + r() * .007, h, h); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4);
    const k = r(); _c.copy(k < .5 ? dark : base).lerp(light, r() * .6); if (r() < .05) _c.lerp(new THREE.Color('#c8c070'), .35); im.setColorAt(i, _c); });
  im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; g.add(im); return im; }
function leafCloud(par, pts, cols, size, narrow) { // много листьев одной «пачкой»; pts: [pos, dir]
  const mat = wind(new THREE.MeshStandardMaterial({ color: 0xffffff, map: leafTex(), side: THREE.DoubleSide, roughness: .7, metalness: 0, envMapIntensity: .6 }), narrow ? .02 : .04, 'leaf');
  const im = new THREE.InstancedMesh(leafGeo(narrow), mat, pts.length); im.castShadow = true; im.receiveShadow = true; im.frustumCulled = true; const r = rng(pts.length * 7 + 3); // листва вне кадра (и вне тени) не рисуется: границы считаются по всем листьям
  pts.forEach(([p, d], i) => { _q.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d); _q2.setFromAxisAngle(d, r() * Math.PI * 2); _q.premultiply(_q2); const sz = size * (.75 + r() * .5); _s.set(sz, sz, sz); _m4.compose(p, _q, _s); im.setMatrixAt(i, _m4);
    _c.set(cols[(r() * cols.length) | 0]).offsetHSL((r() - .5) * .02, 0, (r() - .5) * .06 + (d.y > .3 ? .04 : d.y < -.3 ? -.05 : 0)); im.setColorAt(i, _c); });
  im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; par.add(im); return im; }
function crown(t, cx, cy, cz, R, cols, r) { // крона-шар: тёмная серединка + листья по поверхности, кончиком наружу и чуть вниз
  const inner = new THREE.Mesh(G.sph(R * .9, 20, 14), matte(new THREE.Color(cols[0]).multiplyScalar(.55).getStyle())); inner.position.set(cx, cy, cz); inner.castShadow = true; inner.receiveShadow = true; t.add(inner);
  const n = Math.round(4 * Math.PI * R * R * 560), pts = [];
  for (let i = 0; i < n; i++) { const u = r() * 2 - 1, a = r() * Math.PI * 2, s2 = Math.sqrt(1 - u * u); const d = new THREE.Vector3(s2 * Math.cos(a), u, s2 * Math.sin(a)); const p = new THREE.Vector3(cx, cy, cz).addScaledVector(d, R * (.86 + r() * .16));
    const dir = d.clone().add(new THREE.Vector3((r() - .5) * .6, -.35, (r() - .5) * .6)).normalize(); pts.push([p, dir]); }
  leafCloud(t, pts, cols, .13, false); }
function drawPicture(cv, k, pic) { const g = cv.getContext('2d'), W = cv.width, H = cv.height; g.fillStyle = '#fbf8f0'; g.fillRect(0, 0, W, H);
  if (pic && pic !== 'meadow') return drawPictureOf(g, W, H, k, pic);   // 04.12.2026: на холсте — то, что герой сказал, что рисует (снежинка, льдинка, ёлка…); без темы — луг, как раньше
  const r = rng(77), layer = (a, b, fn) => { const q = Math.max(0, Math.min(1, (k - a) / (b - a))); if (q <= 0) return; g.save(); g.beginPath(); g.rect(0, 0, W * q, H); g.clip(); fn(); g.restore(); };
  const blob = (x, y, rx, ry, c, a) => { g.fillStyle = c; g.globalAlpha = a == null ? .9 : a; g.beginPath(); g.ellipse(x, y, rx, ry, (r() - .5) * .4, 0, 7); g.fill(); g.globalAlpha = 1; };
  layer(0, .3, () => { for (let i = 0; i < 70; i++) blob(r() * W, r() * H * .55, 30 + r() * 30, 10 + r() * 10, ['#9fd3f5', '#b4ddf7', '#8cc8ef'][i % 3], .55);
    for (let i = 0; i < 90; i++) blob(r() * W, H * .55 + r() * H * .45, 34 + r() * 30, 12 + r() * 12, ['#6fbf4a', '#82c95a', '#5aac3e'][i % 3], .6); });
  layer(.25, .55, () => { for (let i = 0; i < 46; i++) { const x = 10 + r() * (W - 20), y = H * .6 + r() * H * .36, c = ['#e8344e', '#ffd23f', '#ff8fb1', '#ffffff', '#8d5cf6'][i % 5]; for (let j = 0; j < 5; j++) blob(x + Math.cos(j * 1.26) * 5, y + Math.sin(j * 1.26) * 5, 4, 4, c, 1); blob(x, y, 3, 3, '#ffb020', 1); } });
  layer(.5, .78, () => { blob(W * .82, H * .17, 26, 26, '#ffd23f', 1); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.28; g.strokeStyle = '#ffc21a'; g.lineWidth = 4; g.beginPath(); g.moveTo(W * .82 + Math.cos(a) * 32, H * .17 + Math.sin(a) * 32); g.lineTo(W * .82 + Math.cos(a) * 44, H * .17 + Math.sin(a) * 44); g.stroke(); }
    g.fillStyle = '#a8673a'; g.fillRect(W * .12, H * .58, 64, 9); g.fillRect(W * .12 + 6, H * .58 + 9, 6, 16); g.fillRect(W * .12 + 52, H * .58 + 9, 6, 16); blob(W * .42, H * .66, 28, 9, '#f4a3c4', .8); });
  layer(.75, 1.001, () => { g.strokeStyle = '#e8d2a4'; g.lineCap = 'round'; g.lineWidth = 16; g.beginPath(); g.moveTo(W * .55, H); g.bezierCurveTo(W * .7, H * .85, W * .4, H * .72, W * .6, H * .56); g.stroke(); g.lineWidth = 5; g.strokeStyle = '#d4b880'; g.stroke();
    g.fillStyle = '#f4dfae'; g.fillRect(W * .55, H * .4, 44, 30); g.fillStyle = '#c4553f'; g.beginPath(); g.moveTo(W * .55 - 6, H * .4); g.lineTo(W * .55 + 22, H * .4 - 20); g.lineTo(W * .55 + 50, H * .4); g.fill(); g.fillStyle = '#3f6fb0'; g.beginPath(); g.ellipse(W * .55 + 22, H * .4 + 22, 7, 9, 0, 0, 7); g.fill(); }); }
// 04.12.2026: детский рисунок на холсте мольберта по теме (multik-script.js picOf): проступает слева направо по мере мазков (k 0…1)
function drawPictureOf(g, W, H, k, pic) { const r = rng(91), layer = (a, b, fn) => { const q = Math.max(0, Math.min(1, (k - a) / (b - a))); if (q <= 0) return; g.save(); g.beginPath(); g.rect(0, 0, W * q, H); g.clip(); fn(); g.restore(); };
  const blob = (x, y, rx, ry, c, a) => { g.fillStyle = c; g.globalAlpha = a == null ? .9 : a; g.beginPath(); g.ellipse(x, y, rx, ry, (r() - .5) * .4, 0, 7); g.fill(); g.globalAlpha = 1; };
  const sky = (cols, y1) => { for (let i = 0; i < 70; i++) blob(r() * W, r() * H * y1, 30 + r() * 30, 10 + r() * 10, cols[i % cols.length], .6); };
  const snowGround = (y0) => { for (let i = 0; i < 80; i++) blob(r() * W, H * y0 + r() * H * (1 - y0), 34 + r() * 30, 10 + r() * 10, ['#ffffff', '#eaf3fc', '#dbeafa'][i % 3], .85); };
  const winterBg = () => { sky(['#9fd3f5', '#b4ddf7', '#8cc8ef'], .62); snowGround(.6); };
  const flake = (x, y, R, col, lw) => { g.save(); g.strokeStyle = col; g.lineCap = 'round'; g.lineWidth = lw; for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 - Math.PI / 2, ca = Math.cos(a), sa = Math.sin(a); g.beginPath(); g.moveTo(x, y); g.lineTo(x + ca * R, y + sa * R); g.stroke();
      for (const [t, l] of [[.45, .34], [.72, .24]]) for (const sg of [-1, 1]) { const bx = x + ca * R * t, by = y + sa * R * t, b2 = a + sg * Math.PI / 3; g.beginPath(); g.moveTo(bx, by); g.lineTo(bx + Math.cos(b2) * R * l, by + Math.sin(b2) * R * l); g.stroke(); } } g.restore(); };
  const fir = (x, yb, h, snow) => { g.fillStyle = '#7a4a2a'; g.fillRect(x - h * .05, yb - h * .14, h * .1, h * .14); for (let i = 0; i < 3; i++) { const w = h * (.42 - i * .1), y = yb - h * .12 - i * h * .26; g.fillStyle = ['#2f8a4c', '#3a9a58', '#46a864'][i]; g.beginPath(); g.moveTo(x - w, y); g.lineTo(x + w, y); g.lineTo(x, y - h * .38); g.closePath(); g.fill();
      if (snow) { g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(x - w * .55, y - h * .14); g.lineTo(x + w * .55, y - h * .14); g.lineTo(x, y - h * .38); g.closePath(); g.fill(); } } };
  const sunAt = (x, y, R) => { blob(x, y, R, R, '#ffd23f', 1); g.strokeStyle = '#ffc21a'; g.lineWidth = 4; for (let i = 0; i < 10; i++) { const a = i / 10 * 6.28; g.beginPath(); g.moveTo(x + Math.cos(a) * R * 1.25, y + Math.sin(a) * R * 1.25); g.lineTo(x + Math.cos(a) * R * 1.7, y + Math.sin(a) * R * 1.7); g.stroke(); } };
  const cloudAt = (x, y, s) => { for (const [dx, dy, rr] of [[0, 0, 1], [-.9, .2, .7], [.9, .2, .75], [-.4, -.4, .7], [.45, -.35, .65]]) blob(x + dx * 26 * s, y + dy * 26 * s, 26 * s * rr, 22 * s * rr, '#ffffff', 1); };
  const dots = (n, y1) => { for (let i = 0; i < n; i++) blob(r() * W, r() * H * y1, 2.5, 2.5, '#ffffff', 1); };
  // 09.12.2026 (Михаил: «перепроверял, когда картинку рисуешь, чтобы соответствовала описанию, что говорят?»): рисунки-объяснения к сериям 51–53
  const arrowD = (x1, y1, x2, y2, c, lw) => { g.save(); g.strokeStyle = c; g.fillStyle = c; g.lineWidth = lw || 5; g.lineCap = 'round'; g.setLineDash([11, 8]); const a = Math.atan2(y2 - y1, x2 - x1);
    g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2 - Math.cos(a) * 14, y2 - Math.sin(a) * 14); g.stroke(); g.setLineDash([]); g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - Math.cos(a - .5) * 20, y2 - Math.sin(a - .5) * 20); g.lineTo(x2 - Math.cos(a + .5) * 20, y2 - Math.sin(a + .5) * 20); g.closePath(); g.fill(); g.restore(); };
  const fishD = (x, y, s, c, dir) => { g.save(); g.translate(x, y); g.scale(dir || 1, 1); g.fillStyle = c; g.beginPath(); g.ellipse(0, 0, 26 * s, 13 * s, 0, 0, 7); g.fill();
    g.beginPath(); g.moveTo(-20 * s, 0); g.lineTo(-38 * s, -12 * s); g.lineTo(-38 * s, 12 * s); g.closePath(); g.fill(); g.strokeStyle = '#7a3a10'; g.lineWidth = 2.2 * s + .5; g.lineCap = 'round';
    g.beginPath(); g.arc(13 * s, -2 * s, 4 * s, .1 * Math.PI, .9 * Math.PI); g.stroke(); g.globalAlpha = .5; g.beginPath(); g.moveTo(-2 * s, -9 * s); g.quadraticCurveTo(2 * s, 0, -2 * s, 9 * s); g.stroke(); g.restore(); };
  const bubbles = (x, y, s) => { g.save(); g.strokeStyle = '#d8efff'; g.lineWidth = 2; for (const [dx, dy, rr] of [[0, 0, 3], [5, -12, 4], [1, -27, 5]]) { g.beginPath(); g.arc(x + dx * s, y + dy * s, rr * s, 0, 7); g.stroke(); } g.restore(); };
  if (pic === 'cheeks') {   // 09.12.2026: щёчки на морозе (серия 54 «Почему на морозе краснеют щёки?!»): мороз щиплет щёки → сердечко гонит тёплую кровь по сосудикам → под тонкой кожей видно красное — румянец
    const cx = W * .5, cy = H * .42, R = H * .29, chY = cy + R * .3, chX = R * .56;
    layer(0, .3, () => { sky(['#bfe3fa', '#d4ecfb', '#a9d8f7'], 1); flake(W * .1, H * .16, 17, '#ffffff', 3.5); flake(W * .9, H * .14, 15, '#ffffff', 3.5); flake(W * .08, H * .62, 11, '#ffffff', 3); flake(W * .93, H * .58, 12, '#ffffff', 3);
      arrowD(W * .15, H * .27, cx - R * .98, cy + R * .1, '#4f9be0', 4); arrowD(W * .86, H * .25, cx + R * .98, cy + R * .1, '#4f9be0', 4); });
    layer(.25, .55, () => { g.fillStyle = '#f2a65a'; for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(cx + sx * R * .82, cy - R * .42); g.lineTo(cx + sx * R * .7, cy - R * 1.22); g.lineTo(cx + sx * R * .18, cy - R * .86); g.closePath(); g.fill(); }
      g.fillStyle = '#ffc9d2'; for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(cx + sx * R * .7, cy - R * .55); g.lineTo(cx + sx * R * .66, cy - R * 1.02); g.lineTo(cx + sx * R * .32, cy - R * .8); g.closePath(); g.fill(); }
      blob(cx, cy, R, R * .9, '#f2a65a', 1); g.strokeStyle = '#d9853a'; g.lineWidth = 4; g.lineCap = 'round'; for (const sx of [-1, 1]) for (const dy of [-.62, -.48]) { g.beginPath(); g.moveTo(cx + sx * R * .08, cy + R * dy); g.lineTo(cx + sx * R * .3, cy + R * (dy + .04)); g.stroke(); }
      for (const sx of [-1, 1]) { blob(cx + sx * R * .36, cy - R * .12, R * .17, R * .2, '#ffffff', 1); blob(cx + sx * R * .37, cy - R * .1, R * .11, R * .14, '#3a9a4a', 1); blob(cx + sx * R * .37, cy - R * .1, R * .05, R * .07, '#1a1a1a', 1); blob(cx + sx * R * .33, cy - R * .16, R * .035, R * .035, '#ffffff', 1); }
      blob(cx, cy + R * .14, R * .08, R * .06, '#e86a7a', 1); g.strokeStyle = '#7a3a10'; g.lineWidth = 3; g.beginPath(); g.arc(cx - R * .1, cy + R * .24, R * .1, .1 * Math.PI, .9 * Math.PI); g.arc(cx + R * .1, cy + R * .24, R * .1, .1 * Math.PI, .9 * Math.PI); g.stroke();
      g.fillStyle = '#2f6fd0'; g.beginPath(); g.ellipse(cx, cy + R * .92, R * .95, R * .2, 0, 0, 7); g.fill(); g.fillRect(cx + R * .35, cy + R * .92, R * .22, R * .42); });
    layer(.5, .8, () => { for (const sx of [-1, 1]) { const x = cx + sx * chX, y = chY; g.save(); g.globalAlpha = .92; const gr = g.createRadialGradient(x, y, 2, x, y, R * .32); gr.addColorStop(0, '#ff2f4f'); gr.addColorStop(.55, 'rgba(255,70,95,.75)'); gr.addColorStop(1, 'rgba(255,90,110,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(x, y, R * .32, R * .26, 0, 0, 7); g.fill(); g.restore();
        g.strokeStyle = 'rgba(190,16,46,.75)'; g.lineWidth = 1.4; g.lineCap = 'round'; for (const [a, l] of [[-.5, .2], [.2, .22], [.9, .17], [2.4, .19], [3.3, .16]]) { const ax = x + Math.cos(a) * R * l, ay = y + Math.sin(a) * R * l * .8; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a + .5) * R * l * .6, y + Math.sin(a + .5) * R * l * .5, ax, ay); g.stroke();
          g.beginPath(); g.moveTo(x + (ax - x) * .6, y + (ay - y) * .6); g.lineTo(x + (ax - x) * .6 + Math.cos(a - .9) * R * .07, y + (ay - y) * .6 + Math.sin(a - .9) * R * .06); g.stroke(); } } });
    layer(.72, 1.001, () => { const hx = W * .5, hy = H * .9, s = 15; g.fillStyle = '#e8344e'; g.beginPath(); g.moveTo(hx, hy + s * .9); g.bezierCurveTo(hx - s * 1.6, hy - s * .1, hx - s * .8, hy - s * 1.3, hx, hy - s * .45); g.bezierCurveTo(hx + s * .8, hy - s * 1.3, hx + s * 1.6, hy - s * .1, hx, hy + s * .9); g.fill();
      blob(hx - s * .4, hy - s * .55, s * .18, s * .12, '#ffffff', .8); arrowD(hx - s * 1.3, hy - s * .4, cx - chX - R * .05, chY + R * .26, '#e8344e', 4); arrowD(hx + s * 1.3, hy - s * .4, cx + chX + R * .05, chY + R * .26, '#e8344e', 4); }); return; }
  if (pic === 'sunpath') {   // 09.12.2026: солнышко летом и зимой (серия 55 «Почему зимой так рано темнеет?!»): слева лето — солнце высоко, длинная дуга, длинный день; справа зима — низкая короткая дуга, длинная ночь со звёздами
    const hz = H * .74, arc = (x0, x1, top, col, k) => { g.save(); g.strokeStyle = col; g.lineWidth = 4; g.lineCap = 'round'; g.setLineDash([9, 8]); g.beginPath(); const N = 24; for (let i = 0; i <= N * k; i++) { const t = i / N, x = x0 + (x1 - x0) * t, y = hz - (hz - top) * Math.sin(Math.PI * t); i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); g.restore(); };
    layer(0, .45, () => { const gs = g.createLinearGradient(0, 0, 0, hz); gs.addColorStop(0, '#4aa3f0'); gs.addColorStop(1, '#bfe4ff'); g.fillStyle = gs; g.fillRect(0, 0, W / 2, hz); g.fillStyle = '#6fbf4a'; g.fillRect(0, hz, W / 2, H - hz); for (let i = 0; i < 18; i++) blob(r() * W * .5, hz + 6 + r() * (H - hz - 10), 14 + r() * 10, 5 + r() * 3, ['#5aac3e', '#82c95a'][i % 2], .8);
      arc(W * .04, W * .46, H * .1, '#ffb020', 1); sunAt(W * .25, H * .14, 15); g.fillStyle = '#ffd23f'; g.fillRect(W * .04, H * .86, W * .42, H * .06); g.strokeStyle = '#d08a10'; g.lineWidth = 2; g.strokeRect(W * .04, H * .86, W * .42, H * .06); });
    layer(.4, .85, () => { g.fillStyle = '#1d2a6b'; g.fillRect(W / 2, 0, W / 2, hz); const gs = g.createRadialGradient(W * .75, hz, 4, W * .75, hz, W * .2); gs.addColorStop(0, 'rgba(255,170,90,.85)'); gs.addColorStop(1, 'rgba(255,150,90,0)'); g.fillStyle = gs; g.fillRect(W / 2, H * .3, W / 2, hz - H * .3);
      for (let i = 0; i < 12; i++) blob(W * (.53 + r() * .44), H * (.05 + r() * .4), 2.2, 2.2, '#fff6c8', 1); g.fillStyle = '#f4f9ff'; g.fillRect(W / 2, hz, W / 2, H - hz); for (let i = 0; i < 8; i++) blob(W * (.52 + i * .065), hz, 18, 8, '#ffffff', 1);
      arc(W * .64, W * .86, H * .5, '#ffb020', 1); sunAt(W * .75, H * .52, 11); g.fillStyle = '#ffd23f'; g.fillRect(W * .64, H * .86, W * .22, H * .06); g.fillStyle = '#24347c'; g.fillRect(W * .54, H * .86, W * .1, H * .06); g.fillRect(W * .86, H * .86, W * .1, H * .06); g.strokeStyle = '#d08a10'; g.lineWidth = 2; g.strokeRect(W * .54, H * .86, W * .42, H * .06); });
    layer(.8, 1.001, () => { g.strokeStyle = '#c4553f'; g.lineWidth = 4; g.beginPath(); g.moveTo(W / 2, H * .03); g.lineTo(W / 2, H * .97); g.stroke(); for (const [x, s] of [[.86, 1], [.93, .7]]) { g.fillStyle = '#fff3b0'; g.beginPath(); for (let j = 0; j < 10; j++) { const a = j * Math.PI / 5 - Math.PI / 2, rr = j % 2 ? 3 * s : 7 * s; g.lineTo(W * x + Math.cos(a) * rr, H * .12 + Math.sin(a) * rr); } g.fill(); } }); return; }
  if (pic === 'xmaslights') {   // 09.12.2026: ёлка с огоньками в самую длинную ночь (серия 57 «Почему ёлку украшают огоньками?!»): тёмная ночь, в окнах свет, на ёлке огоньки и звезда, у края — солнышко поворачивает к весне
    const hz = H * .76;
    layer(0, .3, () => { const gs = g.createLinearGradient(0, 0, 0, hz); gs.addColorStop(0, '#0f1850'); gs.addColorStop(1, '#2a3a88'); g.fillStyle = gs; g.fillRect(0, 0, W, hz); for (let i = 0; i < 22; i++) blob(r() * W, r() * hz * .8, 1.8, 1.8, '#fff6c8', 1);
      blob(W * .86, H * .14, 14, 14, '#fff3b0', 1); blob(W * .835, H * .12, 13, 13, '#16205e', 1); g.fillStyle = '#f4f9ff'; g.fillRect(0, hz, W, H - hz); for (let i = 0; i < 9; i++) blob(W * i / 8, hz, 22, 9, '#ffffff', 1); });
    layer(.25, .6, () => { for (const [x, w, h] of [[.03, .16, .2], [.2, .12, .15]]) { g.fillStyle = '#7a4a3a'; g.fillRect(W * x, hz - H * h, W * w, H * h); g.fillStyle = '#c4553f'; g.beginPath(); g.moveTo(W * (x - .02), hz - H * h); g.lineTo(W * (x + w / 2), hz - H * (h + .1)); g.lineTo(W * (x + w + .02), hz - H * h); g.fill();
        g.fillStyle = '#ffd23f'; g.fillRect(W * (x + w * .2), hz - H * h * .7, W * w * .25, H * h * .28); g.fillRect(W * (x + w * .58), hz - H * h * .7, W * w * .25, H * h * .28); g.fillStyle = '#ffffff'; g.fillRect(W * (x - .015), hz - H * (h + .005), W * (w + .03), 4); }
      fir(W * .6, hz + H * .05, H * .66, true); });
    layer(.55, .85, () => { const cols = ['#ff3d5a', '#ffd23f', '#3d8fe0', '#5fdc6a', '#ff8a1f', '#c86bff']; let n = 0; for (let row = 0; row < 3; row++) { const yb = hz + H * .05 - H * .66 * (.12 + row * .26), w = H * .66 * (.42 - row * .1);
        for (let i = 0; i < 6 - row; i++) { const t = (i + .5) / (6 - row), x = W * .6 - w * .85 + 2 * w * .85 * t, y = yb - H * .04 - Math.sin(t * Math.PI) * H * .03; g.save(); g.globalAlpha = .45; blob(x, y, 7, 7, cols[n % 6], 1); g.restore(); blob(x, y, 3.6, 3.6, cols[n % 6], 1); n++; } }
      const sx = W * .6, sy = hz + H * .05 - H * .66 * 1.0; g.fillStyle = '#ffd23f'; g.beginPath(); for (let j = 0; j < 10; j++) { const a = j * Math.PI / 5 - Math.PI / 2, rr = j % 2 ? 5 : 12; g.lineTo(sx + Math.cos(a) * rr, sy + Math.sin(a) * rr); } g.closePath(); g.fill(); });
    layer(.8, 1.001, () => { g.save(); g.beginPath(); g.rect(0, 0, W, hz); g.clip(); sunAt(W * .97, hz + 4, 12); g.restore(); g.save(); g.strokeStyle = '#ffd23f'; g.lineWidth = 3.5; g.lineCap = 'round'; g.setLineDash([8, 7]); g.beginPath(); g.arc(W * .97, hz + 30, H * .3, Math.PI * 1.12, Math.PI * 1.42); g.stroke(); g.restore();
      const a = Math.PI * 1.42, ex = W * .97 + Math.cos(a) * H * .3, ey = hz + 30 + Math.sin(a) * H * .3; g.fillStyle = '#ffd23f'; g.beginPath(); g.moveTo(ex + 8, ey + 2); g.lineTo(ex - 6, ey - 8); g.lineTo(ex - 4, ey + 9); g.closePath(); g.fill(); }); return; }
  if (pic === 'soundwaves') {   // 09.12.2026: как звенит колокольчик (серия 56 «Почему колокольчик звенит?!»): язычок стучит → стенки дрожат → волны воздуха бегут кругами → ушко слышит
    const bx = W * .27, by = H * .45, R = H * .2;
    layer(0, .3, () => { sky(['#fff1cf', '#fde7b8', '#fbe0a8'], 1); });
    layer(.25, .55, () => { g.strokeStyle = '#8a5a1a'; g.lineWidth = 5; g.beginPath(); g.moveTo(bx, by - R * 1.25); g.lineTo(bx, by - R * .95); g.stroke(); g.beginPath(); g.arc(bx, by - R * 1.32, 7, 0, 7); g.stroke();
      const gb = g.createLinearGradient(bx - R, 0, bx + R, 0); gb.addColorStop(0, '#f7c64a'); gb.addColorStop(.45, '#ffe58a'); gb.addColorStop(1, '#c98a1a'); g.fillStyle = gb; g.beginPath(); g.moveTo(bx - R * .55, by - R * .9); g.quadraticCurveTo(bx, by - R * 1.2, bx + R * .55, by - R * .9); g.quadraticCurveTo(bx + R * .7, by - R * .1, bx + R, by + R * .55); g.lineTo(bx - R, by + R * .55); g.quadraticCurveTo(bx - R * .7, by - R * .1, bx - R * .55, by - R * .9); g.fill();
      g.strokeStyle = '#8a5a1a'; g.lineWidth = 3; g.stroke(); blob(bx + R * .22, by + R * .72, R * .17, R * .17, '#8a5a1a', 1); g.strokeStyle = '#8a5a1a'; g.lineWidth = 3; g.beginPath(); g.moveTo(bx, by); g.lineTo(bx + R * .22, by + R * .6); g.stroke();
      g.strokeStyle = '#e8344e'; g.lineWidth = 3; g.lineCap = 'round'; for (const sx of [-1, 1]) for (const k of [1.15, 1.3]) { g.beginPath(); g.arc(bx, by + R * .1, R * k, sx > 0 ? -.35 : Math.PI - .25, sx > 0 ? .25 : Math.PI + .35); g.stroke(); } });
    layer(.5, .82, () => { g.lineCap = 'round'; for (let i = 0; i < 4; i++) { g.strokeStyle = ['#3d8fe0', '#4f9be0', '#6aaee8', '#86c0ee'][i]; g.lineWidth = 5 - i * .6; g.beginPath(); g.arc(bx + R * .4, by, R * (1.7 + i * .62), -.55, .55); g.stroke(); } });
    layer(.78, 1.001, () => { const ex = W * .86, ey = H * .45; g.fillStyle = '#f2a65a'; g.beginPath(); g.ellipse(ex, ey, H * .085, H * .15, 0, 0, 7); g.fill(); g.strokeStyle = '#c07a3a'; g.lineWidth = 3; g.stroke();
      g.fillStyle = '#ffc9a8'; g.beginPath(); g.ellipse(ex - H * .01, ey, H * .045, H * .09, 0, 0, 7); g.fill(); g.strokeStyle = '#c07a3a'; g.lineWidth = 3; g.beginPath(); g.arc(ex - H * .005, ey + H * .015, H * .035, Math.PI * .7, Math.PI * 1.7); g.stroke();
      for (const [dx, dy] of [[-.02, -.2], [.05, -.24]]) { g.fillStyle = '#3d8fe0'; g.beginPath(); g.ellipse(ex + W * dx, ey + H * dy, 4, 6, -.3, 0, 7); g.fill(); g.fillRect(ex + W * dx + 2.5, ey + H * dy - 16, 2.5, 16); } }); return; }
  if (pic === 'pond') {   // пруд в разрезе (серия 53 «Как рыбки зимуют подо льдом?!»): сверху снег, под ним лёд, под льдом вода, у дна тепло — там дремлют рыбки, в иле спит лягушка
    const yS = H * .19, yI = H * .29, yW = H * .44, yB = H * .85;
    layer(0, .3, () => { sky(['#9fd3f5', '#b4ddf7', '#8cc8ef'], .22); g.fillStyle = '#ffffff'; g.fillRect(0, yS + 8, W, yI - yS - 6); for (let x = -10; x < W + 22; x += 24) blob(x, yS + 10, 17, 10, '#ffffff', 1); });
    layer(.25, .5, () => { g.fillStyle = '#c4ecff'; g.fillRect(0, yI, W, yW - yI); g.strokeStyle = '#ffffff'; g.lineWidth = 5; g.lineCap = 'round';
      for (const [x, y, l] of [[.06, .35, .16], [.42, .38, .13], [.7, .34, .15]]) { g.beginPath(); g.moveTo(W * x, H * y); g.lineTo(W * (x + l), H * (y - .02)); g.stroke(); }
      g.strokeStyle = '#5aa8e0'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, yI); g.lineTo(W, yI); g.moveTo(0, yW); g.lineTo(W, yW); g.stroke(); });
    layer(.45, .75, () => { const gr = g.createLinearGradient(0, yW, 0, yB); gr.addColorStop(0, '#6fb6ee'); gr.addColorStop(1, '#2f74c4'); g.fillStyle = gr; g.fillRect(0, yW, W, yB - yW);
      const wg = g.createLinearGradient(0, yB - H * .18, 0, yB); wg.addColorStop(0, 'rgba(255,196,90,0)'); wg.addColorStop(1, 'rgba(255,186,80,.6)'); g.fillStyle = wg; g.fillRect(0, yB - H * .18, W, H * .18);
      fishD(W * .36, yB - H * .075, 1.05, '#ff8a1f', 1); fishD(W * .66, yB - H * .1, .85, '#ffb020', -1); fishD(W * .88, yB - H * .055, .7, '#ff6a3a', 1); bubbles(W * .42, yB - H * .15, 1); bubbles(W * .62, yB - H * .17, .8); });
    layer(.75, 1.001, () => { g.fillStyle = '#7a5a3a'; g.fillRect(0, yB, W, H - yB); for (let i = 0; i < 16; i++) blob(r() * W, yB + 4 + r() * (H - yB - 4), 10 + r() * 10, 3 + r() * 3, ['#694a2e', '#8c6c48'][i % 2], .9);
      const fx = W * .13, fy = yB + 3; g.fillStyle = '#5fae3e'; g.beginPath(); g.ellipse(fx, fy, 24, 12, 0, Math.PI, 2 * Math.PI); g.fill(); for (const dx of [-10, 10]) { g.beginPath(); g.arc(fx + dx, fy - 11, 6.5, 0, 7); g.fill(); }
      g.strokeStyle = '#1f3a14'; g.lineWidth = 2; for (const dx of [-10, 10]) { g.beginPath(); g.arc(fx + dx, fy - 11, 3.5, .15 * Math.PI, .85 * Math.PI); g.stroke(); }
      g.strokeStyle = '#3f8f3a'; g.lineWidth = 4; g.lineCap = 'round'; for (const [x, h] of [[.5, .2], [.53, .15], [.95, .18]]) { g.beginPath(); g.moveTo(W * x, yB + 2); g.quadraticCurveTo(W * x + 8, yB - H * h * .5, W * x - 2, yB - H * h); g.stroke(); } }); return; }
  if (pic === 'moonsnow') {   // путь света ночью (серия 51 «Почему ночью на снегу светло?!»): солнце светит на луну → луна на снег → снег нам в глаза
    layer(0, .3, () => { g.fillStyle = '#22307a'; g.fillRect(0, 0, W, H * .72); sky(['#1d2a6b', '#2a3a88', '#18235c'], .72); for (let i = 0; i < 14; i++) blob(W * (.25 + r() * .7), H * (.05 + r() * .55), 2.2, 2.2, '#fff6c8', 1); });
    layer(.25, .55, () => { sunAt(W * .09, H * .15, 20); blob(W * .74, H * .2, 27, 27, '#fff3b0', 1); blob(W * .7, H * .17, 6, 5, '#efe0a0', 1); blob(W * .79, H * .25, 5, 4, '#efe0a0', 1); arrowD(W * .2, H * .16, W * .63, H * .19, '#ffd23f'); });
    layer(.5, .78, () => { g.fillStyle = '#f4f9ff'; g.fillRect(0, H * .74, W, H * .26); for (let i = 0; i < 12; i++) blob(W * i / 11, H * .74, 26, 12, ['#ffffff', '#eef6ff'][i % 2], 1);
      for (const [x, y] of [[.5, .86], [.66, .8], [.82, .9], [.4, .93], [.92, .8]]) { g.strokeStyle = '#9fd0ff'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(W * x - 6, H * y); g.lineTo(W * x + 6, H * y); g.moveTo(W * x, H * y - 6); g.lineTo(W * x, H * y + 6); g.stroke(); }
      arrowD(W * .72, H * .32, W * .62, H * .76, '#fff3b0'); });
    layer(.72, 1.001, () => { const x = W * .2, y = H * .68; g.fillStyle = '#f2a65a'; g.beginPath(); g.moveTo(x - 24, y - 10); g.lineTo(x - 18, y - 40); g.lineTo(x - 4, y - 22); g.closePath(); g.fill(); g.beginPath(); g.moveTo(x + 24, y - 10); g.lineTo(x + 18, y - 40); g.lineTo(x + 4, y - 22); g.closePath(); g.fill();
      blob(x, y, 27, 24, '#f2a65a', 1); g.fillStyle = '#2f6fd0'; g.fillRect(x - 24, y + 18, 48, 9); for (const dx of [-10, 10]) { blob(x + dx, y - 4, 7, 8, '#ffffff', 1); blob(x + dx + 1, y - 3, 4.5, 5.5, '#3a9a4a', 1); blob(x + dx + 2, y - 5, 1.6, 1.6, '#ffffff', 1); }
      blob(x, y + 7, 3.5, 2.5, '#c0504d', 1); arrowD(W * .56, H * .82, x + 33, y - 3, '#bfe4ff'); }); return; }
  if (pic === 'flakes2') {   // сухие снежинки и липкие (серия 52 «Почему снежок не лепится?!»): в мороз колючие снежинки не цепляются и снежок рассыпается; около нуля на снежинках водичка — слипаются в крепкий снежок
    layer(0, .3, () => { g.save(); g.beginPath(); g.rect(0, 0, W / 2, H); g.clip(); g.fillStyle = '#3f6fc8'; g.fillRect(0, 0, W / 2, H); sky(['#3566c0', '#4a7cd0', '#2f5cb0'], 1); g.restore(); });
    layer(.2, .5, () => { flake(W * .13, H * .18, 20, '#ffffff', 4); flake(W * .36, H * .3, 17, '#ffffff', 4); flake(W * .16, H * .5, 15, '#ffffff', 3.5); flake(W * .38, H * .58, 13, '#ffffff', 3);
      for (const [x, y, rr] of [[.12, .82, 13], [.24, .86, 10], [.34, .8, 11], [.42, .88, 8], [.2, .74, 7], [.3, .93, 6], [.07, .92, 6]]) { g.fillStyle = '#ffffff'; g.beginPath(); for (let j = 0; j < 7; j++) { const a = j / 7 * 6.28, q = rr * (.7 + r() * .5); g.lineTo(W * x + Math.cos(a) * q, H * y + Math.sin(a) * q); } g.closePath(); g.fill(); }
      for (let i = 0; i < 16; i++) blob(W * (.04 + r() * .42), H * (.68 + r() * .3), 2, 2, '#ffffff', 1); });
    layer(.48, .74, () => { g.save(); g.beginPath(); g.rect(W / 2, 0, W / 2, H); g.clip(); g.fillStyle = '#a9d6f5'; g.fillRect(W / 2, 0, W / 2, H); for (let i = 0; i < 40; i++) blob(W * .5 + r() * W * .5, r() * H, 26 + r() * 24, 10 + r() * 8, ['#b8def7', '#9fd0f2'][i % 2], .6); g.restore();
      g.strokeStyle = '#c4553f'; g.lineWidth = 4; g.beginPath(); g.moveTo(W * .5, H * .04); g.lineTo(W * .5, H * .96); g.stroke(); flake(W * .66, H * .22, 18, '#ffffff', 4); flake(W * .8, H * .25, 18, '#ffffff', 4); blob(W * .73, H * .235, 5, 6, '#3d8fe0', 1); blob(W * .727, H * .225, 1.6, 1.8, '#ffffff', 1); });
    layer(.7, 1.001, () => { const x = W * .75, y = H * .66, R = 46; blob(x, y, R, R, '#ffffff', 1); g.strokeStyle = '#7fa8d8'; g.lineWidth = 2.5; g.beginPath(); g.arc(x, y, R, 0, 7); g.stroke();
      flake(x - 14, y - 10, 13, '#cfe4f7', 2.5); flake(x + 16, y + 12, 12, '#cfe4f7', 2.5); for (const [dx, dy] of [[-28, 10], [22, -22], [4, 30], [30, 20]]) { blob(x + dx, y + dy, 4.5, 5.5, '#3d8fe0', 1); blob(x + dx - .5, y + dy - 1.5, 1.4, 1.6, '#ffffff', 1); } }); return; }
  if (pic === 'snowflake') { layer(0, .3, () => { sky(['#5b8fd8', '#6f9fe0', '#4f84cf'], 1); }); layer(.25, .85, () => { flake(W * .5, H * .48, H * .36, '#ffffff', 11); flake(W * .5, H * .48, H * .36, '#7fc4f5', 4); blob(W * .5, H * .48, 10, 10, '#ffffff', 1); });
    layer(.8, 1.001, () => { flake(W * .14, H * .2, 22, '#ffffff', 4); flake(W * .86, H * .78, 26, '#ffffff', 4); flake(W * .84, H * .18, 16, '#ffffff', 3); dots(16, 1); }); return; }
  if (pic === 'earth') {   // 12.12.2026 (серия 64 «Где Новый год наступает раньше?!»): тёмно-синее небо со звёздами, слева солнышко, справа Земля-шарик: бок к солнышку — день (голубое море, зелёная земля), другой бок — ночь (тёмный, огоньки городов), вокруг стрелка — Земля крутится
    layer(0, .3, () => { g.fillStyle = '#1a2766'; g.fillRect(0, 0, W, H); sky(['#16235e', '#1d2c70', '#24357e'], 1); for (let i = 0; i < 40; i++) blob(r() * W, r() * H, 1.8, 1.8, '#ffffff', .9); });
    layer(.2, .45, () => { sunAt(W * .15, H * .5, 40); for (let i = 0; i < 5; i++) { g.strokeStyle = 'rgba(255,220,90,.55)'; g.lineWidth = 3; g.beginPath(); g.moveTo(W * .27, H * (.38 + i * .06)); g.lineTo(W * .45, H * (.38 + i * .06)); g.stroke(); } });
    const cx = W * .66, cy = H * .52, R = H * .32;
    layer(.4, .8, () => { g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 7); g.clip(); g.fillStyle = '#2f8fe0'; g.fillRect(cx - R, cy - R, R * 2, R * 2);
      for (const [dx, dy, rx, ry] of [[-.45, -.35, .32, .2], [-.2, .15, .28, .34], [.35, -.1, .3, .22], [.1, .55, .26, .14], [-.6, .45, .2, .16]]) blob(cx + dx * R, cy + dy * R, rx * R, ry * R, '#4caf50', 1);
      g.fillStyle = 'rgba(8,14,48,.82)'; g.fillRect(cx, cy - R, R, R * 2);   // ночь — бок от солнышка
      for (let i = 0; i < 14; i++) blob(cx + R * (.12 + r() * .8), cy + R * (r() * 1.6 - .8), 2.6, 2.6, '#ffd54f', 1);   // огоньки городов ночью
      g.restore(); g.strokeStyle = '#0d2a5c'; g.lineWidth = 4; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.stroke(); });
    layer(.75, 1.001, () => { g.save(); g.strokeStyle = '#ff7043'; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.ellipse(cx, cy, R * 1.22, R * .34, 0, Math.PI * .15, Math.PI * .85); g.stroke();
      const ax = cx + Math.cos(Math.PI * .15) * R * 1.22, ay = cy + Math.sin(Math.PI * .15) * R * .34; g.fillStyle = '#ff7043'; g.beginPath(); g.moveTo(ax + 4, ay - 14); g.lineTo(ax + 18, ay + 4); g.lineTo(ax - 6, ay + 8); g.closePath(); g.fill(); g.restore(); }); return; }
  if (pic === 'metalwood') {   // 12.12.2026 (серия 61 «Почему язык прилипает к железу?!»): слева деревянный брусок, справа железный, снизу у каждого тёплая лапка; красные стрелки — тепло: в дерево одна маленькая, в железо три большие; вокруг мороз (снежинки)
    const arrowUp = (x, y1, y2, w) => { g.save(); g.fillStyle = '#e53935'; g.strokeStyle = '#8e1b18'; g.lineWidth = 2; const hw = w * 1.9, hh = w * 2.2; g.beginPath(); g.moveTo(x - w / 2, y1); g.lineTo(x - w / 2, y2 + hh); g.lineTo(x - hw / 2, y2 + hh); g.lineTo(x, y2); g.lineTo(x + hw / 2, y2 + hh); g.lineTo(x + w / 2, y2 + hh); g.lineTo(x + w / 2, y1); g.closePath(); g.fill(); g.stroke(); g.restore(); };
    const paw = (x, y, s) => { blob(x, y, 30 * s, 22 * s, '#f2a65a', 1); g.strokeStyle = '#b8682a'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, y, 30 * s, 22 * s, 0, 0, 7); g.stroke(); for (const [dx, dy] of [[-18, -20], [-6, -26], [6, -26], [18, -20]]) blob(x + dx * s, y + dy * s, 7 * s, 8 * s, '#f2a65a', 1); blob(x, y + 2 * s, 12 * s, 9 * s, '#f7c6c6', 1); };
    layer(0, .3, () => { sky(['#b9dcf7', '#a9d2f4', '#c8e4f9'], 1); for (let i = 0; i < 9; i++) flake(W * (.08 + r() * .84), H * (.06 + r() * .3), 9 + r() * 7, '#ffffff', 2.5); });
    layer(.22, .5, () => { const x = W * .28, w = W * .13; g.fillStyle = '#b07a45'; g.strokeStyle = '#6b4423'; g.lineWidth = 4; g.fillRect(x - w / 2, H * .2, w, H * .5); g.strokeRect(x - w / 2, H * .2, w, H * .5);   // дерево
      g.strokeStyle = '#8a5a30'; g.lineWidth = 2.5; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(x - w * .35 + i * w * .23, H * .22); g.bezierCurveTo(x - w * .2 + i * w * .23, H * .38, x - w * .45 + i * w * .23, H * .52, x - w * .3 + i * w * .23, H * .68); g.stroke(); }
      paw(x, H * .84, 1.1); arrowUp(x, H * .76, H * .6, 7); });
    layer(.48, .74, () => { g.strokeStyle = '#c4553f'; g.lineWidth = 4; g.beginPath(); g.moveTo(W * .5, H * .04); g.lineTo(W * .5, H * .96); g.stroke(); });
    layer(.6, 1.001, () => { const x = W * .72, w = W * .13; const gr = g.createLinearGradient(x - w / 2, 0, x + w / 2, 0); gr.addColorStop(0, '#7d8794'); gr.addColorStop(.35, '#e9eef3'); gr.addColorStop(.6, '#a7b1bc'); gr.addColorStop(1, '#69737f');
      g.fillStyle = gr; g.strokeStyle = '#3d4550'; g.lineWidth = 4; g.fillRect(x - w / 2, H * .2, w, H * .5); g.strokeRect(x - w / 2, H * .2, w, H * .5);   // железо
      for (let i = 0; i < 26; i++) blob(x - w / 2 + r() * w, H * .2 + r() * H * .5, 2.2, 2.2, '#ffffff', .95);   // иней
      paw(x, H * .84, 1.1); arrowUp(x - w * .32, H * .76, H * .3, 13); arrowUp(x, H * .76, H * .24, 15); arrowUp(x + w * .32, H * .76, H * .3, 13); }); return; }
  if (pic === 'birds') {   // 12.12.2026 (серия 60 «Почему птички зимой круглые?!»): слева летом — худенький воробей на зелёной веточке, пёрышки прижаты, солнышко; справа зимой — тот же воробей на снежной ветке, круглый пушистый шарик, внутри пунктир — сама птичка такого же размера, между пёрышками голубые кружочки воздуха, вокруг тёплое свечение
    const bird = (x, y, s, fat) => { g.save(); g.lineJoin = 'round';
      const bx = fat ? 44 : 30, by = fat ? 40 : 21;
      g.fillStyle = '#7a4e2a'; g.beginPath(); g.moveTo(x + bx * .7 * s, y - 4 * s); g.lineTo(x + (bx + 30) * s, y + (fat ? 6 : 10) * s); g.lineTo(x + (bx + 26) * s, y + (fat ? 18 : 20) * s); g.lineTo(x + bx * .6 * s, y + 10 * s); g.closePath(); g.fill();   // хвостик
      if (fat) { g.fillStyle = 'rgba(255,190,90,.28)'; g.beginPath(); g.ellipse(x, y - 8 * s, (bx + 16) * s, (by + 16) * s, 0, 0, 7); g.fill();   // тепло вокруг
        g.fillStyle = '#a8743f'; for (let i = 0; i < 26; i++) { const a = i / 26 * 6.283; g.beginPath(); g.arc(x + Math.cos(a) * bx * s, y - 8 * s + Math.sin(a) * by * s, 9 * s, 0, 7); g.fill(); } }   // пушистый край
      g.fillStyle = '#a8743f'; g.strokeStyle = '#5a3a1e'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, y - (fat ? 8 : 0) * s, bx * s, by * s, fat ? 0 : -.12, 0, 7); g.fill(); g.stroke();   // тело
      g.fillStyle = '#f1e2c6'; g.beginPath(); g.ellipse(x - bx * .3 * s, y + (fat ? 6 : 6) * s, bx * .55 * s, by * .6 * s, 0, 0, 7); g.fill();   // светлый животик
      g.fillStyle = '#6e4423'; g.beginPath(); g.ellipse(x + bx * .2 * s, y - (fat ? 12 : 4) * s, bx * .5 * s, by * .42 * s, -.25, 0, 7); g.fill();   // крылышко
      g.strokeStyle = '#3e2814'; g.lineWidth = 2; for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(x + (bx * .02 + i * 6) * s, y - (fat ? 16 : 7) * s + i * 4 * s); g.lineTo(x + (bx * .5 + i * 6) * s, y - (fat ? 8 : 2) * s + i * 4 * s); g.stroke(); }
      const hx = x - bx * (fat ? .55 : .85) * s, hy = y - (fat ? by * .75 : by * 1.05) * s, hr = (fat ? 17 : 15) * s;   // голова
      g.fillStyle = '#a8743f'; g.strokeStyle = '#5a3a1e'; g.lineWidth = 3; g.beginPath(); g.arc(hx, hy, hr, 0, 7); g.fill(); g.stroke();
      g.fillStyle = '#7a4e2a'; g.beginPath(); g.arc(hx, hy - hr * .25, hr * .85, Math.PI * 1.05, Math.PI * 1.95); g.fill();   // шапочка
      g.fillStyle = '#e8a52a'; g.beginPath(); g.moveTo(hx - hr * .85, hy - 2 * s); g.lineTo(hx - hr * 1.55, hy + 2 * s); g.lineTo(hx - hr * .85, hy + 5 * s); g.closePath(); g.fill();   // клювик
      g.fillStyle = '#1e1a18'; g.beginPath(); g.arc(hx - hr * .35, hy - 2 * s, 3.4 * s, 0, 7); g.fill(); g.fillStyle = '#ffffff'; g.beginPath(); g.arc(hx - hr * .42, hy - 3.4 * s, 1.2 * s, 0, 7); g.fill();
      if (!fat) { g.strokeStyle = '#c47a2a'; g.lineWidth = 3; for (const dx of [-6, 6]) { g.beginPath(); g.moveTo(x + dx * s, y + by * .9 * s); g.lineTo(x + dx * s, y + (by + 12) * s); g.stroke(); } }   // лапки (зимой спрятаны в пёрышки)
      if (fat) { g.setLineDash([7 * s, 6 * s]); g.strokeStyle = '#3e2814'; g.lineWidth = 2.5; g.beginPath(); g.ellipse(x + 2 * s, y - 2 * s, 30 * s, 21 * s, -.12, 0, 7); g.stroke(); g.setLineDash([]);   // сама птичка внутри — такая же, как летом
        for (const [dx, dy, rr] of [[-34, -26, 6], [30, -30, 5.5], [38, 2, 6], [-38, 8, 5], [14, 26, 5.5], [-14, -40, 5], [36, -16, 4.5], [-24, 26, 4.5]]) { g.fillStyle = 'rgba(150,215,255,.95)'; g.strokeStyle = '#ffffff'; g.lineWidth = 2; g.beginPath(); g.arc(x + dx * s, y - 8 * s + dy * s, rr * s, 0, 7); g.fill(); g.stroke(); } }   // воздух между пёрышками
      g.restore(); };
    const branch = (x0, x1, y, col, snow) => { g.strokeStyle = col; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y - 6); g.stroke();
      if (snow) { for (let i = 0; i < 9; i++) blob(x0 + (x1 - x0) * (.06 + i * .11), y - 8 - (i % 2) * 2, 16, 7, ['#ffffff', '#f3f8fd'][i % 2], 1); }
      else for (let i = 0; i < 5; i++) blob(x0 + (x1 - x0) * (.1 + i * .2), y - 10 - (i % 2) * 8, 13, 7, ['#4caf50', '#66bb6a', '#3d9b45'][i % 3], 1); };
    layer(0, .28, () => { g.save(); g.beginPath(); g.rect(0, 0, W / 2, H); g.clip(); for (let i = 0; i < 45; i++) blob(r() * W * .5, r() * H, 26 + r() * 24, 10 + r() * 8, ['#9fd3f5', '#b4ddf7', '#a8e0b0'][i % 3], .6); sunAt(W * .1, H * .14, 13); g.restore(); });
    layer(.22, .5, () => { branch(W * .04, W * .46, H * .74, '#7a4a2a', false); bird(W * .25, H * .6, 1.25, false); });
    layer(.48, .72, () => { g.save(); g.beginPath(); g.rect(W / 2, 0, W / 2, H); g.clip(); for (let i = 0; i < 45; i++) blob(W * .5 + r() * W * .5, r() * H, 26 + r() * 24, 10 + r() * 8, ['#7fb2e8', '#93bfee', '#a9cdf2'][i % 3], .7); for (let i = 0; i < 14; i++) blob(W * .52 + r() * W * .46, r() * H * .5, 2.5, 2.5, '#ffffff', 1); g.restore();
      g.strokeStyle = '#c4553f'; g.lineWidth = 4; g.beginPath(); g.moveTo(W * .5, H * .04); g.lineTo(W * .5, H * .96); g.stroke(); });
    layer(.7, 1.001, () => { branch(W * .54, W * .96, H * .8, '#6a3e22', true); for (let i = 0; i < 30; i++) blob(W * .52 + r() * W * .46, H * .88 + r() * H * .12, 30 + r() * 20, 9 + r() * 6, ['#ffffff', '#eaf3fc'][i % 2], .9); bird(W * .76, H * .64, 1.2, true); }); return; }
  if (pic === 'icicles') {   // 11.12.2026 (серия 59 «Почему сосульки растут вниз?!»): край крыши со снегом, с него свисают сосульки острием вниз; солнышко греет — капелька бежит по сосульке к самому кончику (пунктир вниз) и висит там
    layer(0, .3, () => { winterBg(); });
    layer(.2, .55, () => { g.fillStyle = '#b84a3a'; g.beginPath(); g.moveTo(-10, H * .06); g.lineTo(W + 10, H * .18); g.lineTo(W + 10, H * .3); g.lineTo(-10, H * .2); g.closePath(); g.fill();   // крыша
      g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(-10, H * .0); g.lineTo(W + 10, H * .12); g.lineTo(W + 10, H * .2); g.lineTo(-10, H * .09); g.closePath(); g.fill(); g.strokeStyle = '#9fc4e8'; g.lineWidth = 2; g.stroke(); });   // снег на крыше
    const eave = x => H * (.2 + .1 * x / W);   // нижний край крыши
    const ic = (x, len, w) => { const y = eave(x) - 2; w = W * w / 512; g.fillStyle = '#6cbcf2'; g.strokeStyle = '#1f5fb0'; g.lineWidth = 4; g.beginPath(); g.moveTo(x - w, y); g.lineTo(x + w, y + 2); g.lineTo(x + w * .12, y + len); g.lineTo(x - w * .12, y + len); g.closePath(); g.fill(); g.stroke();
      g.strokeStyle = '#ffffff'; g.lineWidth = Math.max(3, w * .22); g.lineCap = 'round'; g.beginPath(); g.moveTo(x - w * .42, y + 8); g.lineTo(x - w * .1, y + len * .62); g.stroke(); return [x, y + len]; };
    let tip = null; layer(.4, .8, () => { const L = [[.14, .26, 26], [.29, .4, 32], [.44, .54, 38], [.6, .36, 30], [.75, .46, 34], [.89, .24, 24]]; for (const [fx, fl, fw] of L) { const t = ic(W * fx, H * fl, fw); if (fx === .44) tip = t; } });
    layer(.75, 1.001, () => { sunAt(W * .1, H * .42, 16); const x = W * .44, y0 = eave(x) + 10, t = [x, eave(x) - 2 + H * .54];
      arrowD(x + W * .1, y0 + 6, x + W * .1, t[1] - 4, '#1f5fb0', 5); blob(t[0], t[1] + 12, 7, 10, '#2a7fe0', 1); blob(t[0] - 2, t[1] + 9, 2, 3, '#ffffff', 1); dots(8, .5); }); return; }
  if (pic === 'ice' || pic === 'icewater') { layer(0, .3, () => { winterBg(); }); layer(.25, .8, () => { const x0 = W * .28, y0 = H * .3, w = W * .44, h = H * .42;
      g.fillStyle = 'rgba(120,200,245,.75)'; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + w, y0); g.lineTo(x0 + w, y0 + h); g.lineTo(x0, y0 + h); g.closePath(); g.fill();
      g.fillStyle = 'rgba(200,238,255,.9)'; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + w * .18, y0 - h * .22); g.lineTo(x0 + w * 1.18, y0 - h * .22); g.lineTo(x0 + w, y0); g.closePath(); g.fill();
      g.fillStyle = 'rgba(70,150,220,.85)'; g.beginPath(); g.moveTo(x0 + w, y0); g.lineTo(x0 + w * 1.18, y0 - h * .22); g.lineTo(x0 + w * 1.18, y0 + h * .78); g.lineTo(x0 + w, y0 + h); g.closePath(); g.fill();
      g.strokeStyle = '#ffffff'; g.lineWidth = 6; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0 + w * .12, y0 + h * .2); g.lineTo(x0 + w * .5, y0 + h * .14); g.stroke(); g.lineWidth = 4; g.beginPath(); g.moveTo(x0 + w * .12, y0 + h * .36); g.lineTo(x0 + w * .3, y0 + h * .33); g.stroke();
      g.strokeStyle = '#2f6fb8'; g.lineWidth = 3; g.strokeRect(x0, y0, w, h); });
    layer(.75, 1.001, () => { if (pic === 'icewater') { g.strokeStyle = '#2a7fe0'; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); const x0 = W * .3, y = H * .2; g.moveTo(x0, y); for (let i = 1; i <= 8; i++) g.lineTo(x0 + i * W * .055, y + (i % 2 ? -6 : 6)); g.stroke(); for (const [dx, dy] of [[.36, .12], [.58, .1], [.66, .14]]) blob(W * dx, H * dy, 5, 7, '#2a7fe0', 1); }
      else { flake(W * .13, H * .2, 18, '#ffffff', 4); flake(W * .88, H * .82, 20, '#ffffff', 4); } dots(10, .55); }); return; }
  if (pic === 'fir' || pic === 'firbirch' || pic === 'winter' || pic === 'snowman' || pic === 'breath') { layer(0, .3, () => { winterBg(); });
    if (pic === 'fir' || pic === 'firbirch') layer(.25, .75, () => { fir(pic === 'fir' ? W * .5 : W * .32, H * .92, H * .82, false); });
    if (pic === 'firbirch') layer(.6, .95, () => { const x = W * .7, yb = H * .9; g.fillStyle = '#f4f1ea'; g.fillRect(x - 7, yb - H * .62, 14, H * .62); g.fillStyle = '#222'; for (let i = 0; i < 7; i++) g.fillRect(x - 7 + (i % 2) * 6, yb - H * .58 + i * H * .08, 8, 3);
      g.strokeStyle = '#4a4038'; g.lineWidth = 3; for (const [y, sx] of [[.45, -1], [.5, 1], [.62, -1], [.67, 1], [.36, 1]]) { g.beginPath(); g.moveTo(x, H * y); g.lineTo(x + sx * 34, H * y - 26); g.stroke(); } });
    if (pic === 'winter') layer(.25, .9, () => { fir(W * .22, H * .86, H * .5, true); fir(W * .78, H * .9, H * .62, true); sunAt(W * .5, H * .22, 18); });
    if (pic === 'snowman') layer(.25, .9, () => { for (const [y, rr] of [[.78, 46], [.52, 34], [.32, 24]]) { blob(W * .5, H * y, rr, rr, '#ffffff', 1); g.strokeStyle = '#7fa8d8'; g.lineWidth = 2; g.beginPath(); g.arc(W * .5, H * y, rr, 0, 7); g.stroke(); }
      blob(W * .5 - 8, H * .3, 3, 3, '#222', 1); blob(W * .5 + 8, H * .3, 3, 3, '#222', 1); g.fillStyle = '#ff8a1f'; g.beginPath(); g.moveTo(W * .5, H * .33); g.lineTo(W * .5 + 22, H * .345); g.lineTo(W * .5, H * .36); g.fill(); g.fillStyle = '#e8344e'; g.fillRect(W * .5 - 28, H * .4, 56, 8); });
    if (pic === 'breath') layer(.25, .95, () => { const C = [['#f2a65a', 'cat'], ['#a9a9b8', 'mouse'], ['#8a8a92', 'dog'], ['#ffffff', 'hare'], ['#8a5a36', 'bear']];
      C.forEach(([c, kind], i) => { const x = W * (.12 + i * .19), y = H * .72; if (kind === 'hare') { blob(x - 7, y - 30, 5, 14, c, 1); blob(x + 7, y - 30, 5, 14, c, 1); } else if (kind === 'mouse') { blob(x - 16, y - 14, 10, 10, c, 1); blob(x + 16, y - 14, 10, 10, c, 1); } else if (kind === 'cat') { g.fillStyle = c; g.beginPath(); g.moveTo(x - 16, y - 8); g.lineTo(x - 12, y - 26); g.lineTo(x - 2, y - 12); g.fill(); g.beginPath(); g.moveTo(x + 16, y - 8); g.lineTo(x + 12, y - 26); g.lineTo(x + 2, y - 12); g.fill(); } else blob(x - 13, y - 14, 7, 7, c, 1), blob(x + 13, y - 14, 7, 7, c, 1);
        blob(x, y, 17, 16, c, 1); g.strokeStyle = '#555'; g.lineWidth = 1.5; g.beginPath(); g.ellipse(x, y, 17, 16, 0, 0, 7); g.stroke(); blob(x - 5, y - 3, 2, 2, '#222', 1); blob(x + 5, y - 3, 2, 2, '#222', 1); blob(x, y + 6, 3, 2, '#c0504d', 1);
        cloudAt(x + 4, y - 44, .42); }); });
    layer(.85, 1.001, () => { dots(22, .6); }); return; }
  if (pic === 'cloud') { layer(0, .3, () => { sky(['#7fc0f0', '#96ccf3', '#6fb6ec'], 1); }); layer(.25, .85, () => { cloudAt(W * .35, H * .42, 1.3); cloudAt(W * .72, H * .3, .9); }); layer(.8, 1.001, () => { sunAt(W * .85, H * .72, 16); }); return; }
  if (pic === 'stars') { layer(0, .35, () => { sky(['#1d2a6b', '#24347c', '#18235c'], 1); }); layer(.3, 1.001, () => { blob(W * .78, H * .24, 24, 24, '#fff3b0', 1); blob(W * .74, H * .2, 22, 22, '#24347c', 1); for (let i = 0; i < 9; i++) { const x = W * (.08 + r() * .6), y = H * (.1 + r() * .8), R = 7 + r() * 6; g.fillStyle = '#ffd23f'; g.beginPath(); for (let j = 0; j < 10; j++) { const a = j * Math.PI / 5 - Math.PI / 2, rr = j % 2 ? R * .45 : R; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.fill(); } }); return; }
  if (pic === 'rainbow') { layer(0, .3, () => { sky(['#9fd3f5', '#b4ddf7'], .7); for (let i = 0; i < 60; i++) blob(r() * W, H * .7 + r() * H * .3, 30, 10, ['#6fbf4a', '#82c95a'][i % 2], .6); }); layer(.25, 1.001, () => { ['#e8344e', '#ff8a1f', '#ffd23f', '#5fbf4a', '#3d8fe0', '#8d5cf6'].forEach((c, i) => { g.strokeStyle = c; g.lineWidth = 10; g.beginPath(); g.arc(W * .5, H * .85, W * .4 - i * 10, Math.PI, 0); g.stroke(); }); }); return; }
  if (pic === 'butterfly') { layer(0, .3, () => { sky(['#fff1cf', '#fde7b8'], 1); }); layer(.25, 1.001, () => { for (const sx of [-1, 1]) { blob(W * .5 + sx * 34, H * .4, 34, 28, '#ff8a1f', 1); blob(W * .5 + sx * 26, H * .66, 24, 20, '#ffb020', 1); blob(W * .5 + sx * 40, H * .38, 8, 8, '#5a2a10', 1); } blob(W * .5, H * .52, 6, 34, '#3a2418', 1); }); return; }
  if (pic === 'clock') { layer(0, .3, () => { sky(['#fbe3c8', '#f7d6b4'], 1); }); layer(.25, 1.001, () => { blob(W * .5, H * .52, 70, 70, '#e8344e', 1); blob(W * .5, H * .52, 56, 56, '#fff6e6', 1); blob(W * .5 - 46, H * .2, 18, 14, '#e8344e', 1); blob(W * .5 + 46, H * .2, 18, 14, '#e8344e', 1); g.strokeStyle = '#222'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.moveTo(W * .5, H * .52); g.lineTo(W * .5, H * .52 - 38); g.moveTo(W * .5, H * .52); g.lineTo(W * .5 + 26, H * .52 + 8); g.stroke(); }); return; }
  if (pic === 'den') { layer(0, .3, () => { sky(['#8fc6ef', '#a6d3f3', '#7dbbe9'], .6); snowGround(.6); });   // 05.12.2026: медведь спит в берлоге под снегом (серия 49 «Почему медведи спят всю зиму?!»)
    layer(.25, .6, () => { fir(W * .12, H * .92, H * .6, true); fir(W * .89, H * .9, H * .5, true);
      g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(W * .5, H * .86, W * .38, H * .42, 0, Math.PI, 2 * Math.PI); g.closePath(); g.fill(); g.strokeStyle = '#9cc3e6'; g.lineWidth = 3; g.stroke();
      g.fillStyle = '#4a3426'; g.beginPath(); g.ellipse(W * .5, H * .86, W * .21, H * .24, 0, Math.PI, 2 * Math.PI); g.closePath(); g.fill(); });
    layer(.55, .9, () => { const c = '#8a5a36', x = W * .43, y = H * .75; g.fillStyle = c; g.beginPath(); g.ellipse(W * .56, H * .81, W * .12, H * .07, 0, 0, 7); g.fill();
      for (const sx of [-15, 15]) { g.beginPath(); g.arc(x + sx, y - 15, 8, 0, 7); g.fill(); } g.beginPath(); g.ellipse(x, y, 24, 20, 0, 0, 7); g.fill();
      g.fillStyle = '#c89a6a'; g.beginPath(); g.ellipse(x - 3, y + 7, 10, 7, 0, 0, 7); g.fill(); g.fillStyle = '#2a1a10'; g.beginPath(); g.ellipse(x - 3, y + 4, 3.5, 2.5, 0, 0, 7); g.fill();
      g.strokeStyle = '#2a1a10'; g.lineWidth = 2.2; g.lineCap = 'round'; for (const sx of [-10, 6]) { g.beginPath(); g.arc(x + sx, y - 6, 4.5, .15 * Math.PI, .85 * Math.PI); g.stroke(); } });
    layer(.85, 1.001, () => { g.strokeStyle = '#4f97d8'; g.lineWidth = 2.5; for (const [dx, dy, rr] of [[30, -28, 5], [44, -46, 7], [62, -68, 9]]) { g.beginPath(); g.arc(W * .43 + dx, H * .75 + dy, rr, 0, 7); g.stroke(); } dots(18, .5); }); return; }
  if (pic === 'hare') {   // 06.12.2026: заяц летом серый на траве, зимой белый на снегу — его почти не видно (серия 50 «Почему Филю не видно на снегу?!»)
    const hare = (x, y, s, body, line, tips) => { g.save(); g.lineWidth = 2; g.strokeStyle = line; g.fillStyle = body;
      for (const [dx, a] of [[-9, -.18], [9, .14]]) { g.save(); g.translate(x + dx * s, y - 52 * s); g.rotate(a); g.beginPath(); g.ellipse(0, -22 * s, 8 * s, 26 * s, 0, 0, 7); g.fill(); if (line) g.stroke();
        if (tips) { g.fillStyle = tips; g.beginPath(); g.ellipse(0, -42 * s, 5.5 * s, 7 * s, 0, 0, 7); g.fill(); } g.restore(); g.fillStyle = body; }
      g.beginPath(); g.ellipse(x + 4 * s, y, 34 * s, 26 * s, 0, 0, 7); g.fill(); if (line) g.stroke();
      g.beginPath(); g.ellipse(x + 36 * s, y + 4 * s, 9 * s, 8 * s, 0, 0, 7); g.fill(); if (line) g.stroke();
      g.beginPath(); g.ellipse(x - 12 * s, y - 36 * s, 21 * s, 18 * s, 0, 0, 7); g.fill(); if (line) g.stroke();
      g.fillStyle = '#1e1a18'; g.beginPath(); g.ellipse(x - 19 * s, y - 39 * s, 3.4 * s, 4 * s, 0, 0, 7); g.fill(); g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(x - 20 * s, y - 40.5 * s, 1.2 * s, 1.4 * s, 0, 0, 7); g.fill();
      g.fillStyle = '#d9707e'; g.beginPath(); g.ellipse(x - 31 * s, y - 32 * s, 3.2 * s, 2.6 * s, 0, 0, 7); g.fill(); g.restore(); };
    layer(0, .28, () => { g.save(); g.beginPath(); g.rect(0, 0, W / 2, H); g.clip(); for (let i = 0; i < 40; i++) blob(r() * W * .5, r() * H * .55, 26 + r() * 24, 10 + r() * 8, ['#9fd3f5', '#b4ddf7'][i % 2], .6);
      for (let i = 0; i < 55; i++) blob(r() * W * .5, H * .55 + r() * H * .45, 28 + r() * 24, 10 + r() * 10, ['#6fbf4a', '#82c95a', '#5aac3e'][i % 3], .65); sunAt(W * .1, H * .14, 13); g.restore(); });
    layer(.25, .5, () => { hare(W * .27, H * .74, 1.35, '#9a8068', '#5e4a3a', null); });
    layer(.48, .74, () => { g.save(); g.beginPath(); g.rect(W / 2, 0, W / 2, H); g.clip(); for (let i = 0; i < 40; i++) blob(W * .5 + r() * W * .5, r() * H * .55, 26 + r() * 24, 10 + r() * 8, ['#c9def2', '#d8e8f6'][i % 2], .7);
      for (let i = 0; i < 55; i++) blob(W * .5 + r() * W * .5, H * .55 + r() * H * .45, 28 + r() * 24, 10 + r() * 10, ['#ffffff', '#f3f8fd', '#eaf3fc'][i % 3], .9); g.restore();
      g.strokeStyle = '#c4553f'; g.lineWidth = 4; g.beginPath(); g.moveTo(W * .5, H * .04); g.lineTo(W * .5, H * .96); g.stroke(); });
    layer(.7, 1.001, () => { hare(W * .77, H * .74, 1.35, '#fbfdff', 'rgba(170,195,220,.55)', '#2a2420'); for (let i = 0; i < 12; i++) blob(W * .52 + r() * W * .46, r() * H * .5, 2.5, 2.5, '#ffffff', 1); });
    return; }
  layer(0, 1.001, () => { winterBg(); }); }
function birchTex() { if (envC.birch) return envC.birch; const r = rng(23); const t = canvasTex(128, 512, (g) => { g.fillStyle = '#f1eee6'; g.fillRect(0, 0, 128, 512);
    for (let i = 0; i < 26; i++) { g.fillStyle = 'rgba(200,194,182,.35)'; g.fillRect(0, r() * 512, 128, 1 + r() * 2); }
    for (let i = 0; i < 170; i++) { const y = r() * 512, x = r() * 128, w = 6 + r() * 30, h = 1.4 + r() * 3.6; g.fillStyle = r() < .78 ? 'rgba(32,28,24,' + (.55 + r() * .4) + ')' : 'rgba(130,118,100,.5)'; g.beginPath(); g.ellipse(x, y, w / 2, h / 2, (r() - .5) * .12, 0, 7); g.fill(); }
    const gr = g.createLinearGradient(0, 420, 0, 512); gr.addColorStop(0, 'rgba(46,38,30,0)'); gr.addColorStop(1, 'rgba(46,38,30,.85)'); g.fillStyle = gr; g.fillRect(0, 420, 128, 92); });
  t.wrapS = THREE.RepeatWrapping; t.repeat.set(2, 1); return (envC.birch = t); }
// 02.12.2026: зимой лиственное дерево голое — веточки и снег на них (берёза, дуб, яблоня); ёлка зимой зелёная
function bareTwigs(t, r, mat, y0, y1, n, len) { const snowM = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .9 });
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + r() * .6, k = i / Math.max(1, n - 1), yb = y0 + (y1 - y0) * (.15 + .85 * ((i * 7) % n) / n), L = len * (.75 + r() * .4) * (1 - .4 * (yb - y0) / (y1 - y0 + 1e-6));
    const dx = Math.cos(a), dz = Math.sin(a) * .7, p0 = new THREE.Vector3(0, yb, 0), p1 = new THREE.Vector3(dx * L * .42, yb + L * .3, dz * L * .42), p2 = new THREE.Vector3(dx * L * .85, yb + L * .75, dz * L * .85);
    const cv = new THREE.CatmullRomCurve3([p0, p1, p2]); const br = new THREE.Mesh(new THREE.TubeGeometry(cv, 8, .026 * len, 6), mat); br.castShadow = true; t.add(br);
    for (let j = 0; j < 2; j++) { const s0 = cv.getPoint(.45 + j * .3), aa = a + (j ? .8 : -.8), q = new THREE.Vector3(s0.x + Math.cos(aa) * L * .32, s0.y + L * .32, s0.z + Math.sin(aa) * .7 * L * .32);
      const tw = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([s0, s0.clone().lerp(q, .5).add(new THREE.Vector3(0, .02 * len, 0)), q]), 5, .011 * len, 5), mat); t.add(tw); }
    for (const u of [.35, .7]) { const sp = cv.getPoint(u); const sn = new THREE.Mesh(G.sph(.045 * len, 8, 6), snowM); sn.scale.set(1.5, .42, 1.1); sn.position.set(sp.x, sp.y + .028 * len, sp.z); t.add(sn); } } }
function treeHQ(g, x, z, s, kind, cl, snow) {
  const t = new THREE.Group(); t.position.set(x, 0, z); t.scale.setScalar(s); g.add(t); const r = rng(global.MK.hash32(x.toFixed(2) + ',' + z.toFixed(2)));
  const bark = new THREE.MeshStandardMaterial({ color: 0xffffff, map: barkTex(), roughness: .95, metalness: 0 });
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(.12, .24, 1.9, 14, 4), bark); tr.position.y = .95; tr.castShadow = tr.receiveShadow = true; t.add(tr);
  for (let i = 0; i < 3; i++) { const sx = (r() < .5 ? -1 : 1); const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 1.2 + i * .25, 0), new THREE.Vector3(sx * .25, 1.6 + i * .25, (r() - .5) * .3), new THREE.Vector3(sx * (.45 + r() * .2), 1.9 + i * .2, (r() - .5) * .4)]);
    const br = new THREE.Mesh(new THREE.TubeGeometry(cv, 8, .05 - i * .008, 8), bark); br.castShadow = true; t.add(br); }
  if (kind === 'fir') { const cols = snow ? ['#2f6a4c', '#3a7a58'] : [cl || '#2f6a4c', '#3d7a5a', '#2a5e44'];
    for (let i = 0; i < 4; i++) { const R = 1.15 - i * .24, H = 1.15, y = 1.25 + i * .58; const ic = new THREE.Mesh(G.cone(R * .85, H * .95, 14), matte(new THREE.Color(cols[0]).multiplyScalar(.6).getStyle())); ic.position.y = y; ic.castShadow = true; t.add(ic);
      const n = Math.round(Math.PI * R * Math.hypot(R, H) * 850), pts = [];
      for (let k = 0; k < n; k++) { const tt = Math.sqrt(r()), a = r() * Math.PI * 2, rad = R * tt; const p = new THREE.Vector3(Math.cos(a) * rad, y + H / 2 - tt * H, Math.sin(a) * rad); const dir = new THREE.Vector3(Math.cos(a), -.55 + (r() - .5) * .3, Math.sin(a)).normalize(); pts.push([p, dir]); }
      leafCloud(t, pts, cols, .18, true);
      if (snow) { const sn = new THREE.Mesh(G.cone(R * .75, .45, 14), matte('#ffffff')); sn.position.y = y + H * .32; t.add(sn); } }
    return t; }
  if (kind === 'birch') { tr.material = new THREE.MeshStandardMaterial({ color: 0xffffff, map: birchTex(), roughness: .8 }); tr.geometry.dispose(); tr.geometry = new THREE.CylinderGeometry(.09, .15, 2.9, 16, 4); tr.position.y = 1.45;
    const tw = new THREE.MeshStandardMaterial({ color: '#4a4038', roughness: .9 }); t.children.forEach(c => { if (c !== tr && c.isMesh) c.material = tw; });
    const bc = cl ? [cl] : ['#7cbf4e', '#93cc5c', '#68ad40', '#a2d468'];
    // крона берёзы — не шар, а лёгкие отдельные облачка листвы вдоль верха ствола, на тонких тёмных ветках, с просветами
    const CL = [[-.42, 1.95, .12, .34], [.44, 2.15, -.08, .36], [-.3, 2.5, -.2, .38], [.36, 2.75, .18, .37], [-.38, 3.0, .14, .32], [.2, 3.25, -.16, .33], [0, 3.55, 0, .3], [.5, 2.45, .3, .28], [-.55, 2.3, -.25, .27]];
    for (const [a, b, c] of CL) { const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(0, b - .35, 0), new THREE.Vector3(a * .5, b - .1, c * .5), new THREE.Vector3(a * .9, b - .02, c * .9)]); const br = new THREE.Mesh(new THREE.TubeGeometry(cv, 6, .018, 5), tw); br.castShadow = true; t.add(br); }
    if (snow === 'bare') { bareTwigs(t, r, tw, 1.5, 3.2, 10, 1.0); return t; }
    for (const [a, b, c, R] of CL) crownD(t, a, b, c, R, bc, r, 430, .085);
    return t; }
  if (snow === 'bare') { bareTwigs(t, r, bark, 1.1, 1.9, 9, 1.25); return t; }
  const cols = cl ? [cl] : ['#4e9a4a', '#5aa850', '#3f8a3e', '#6ab45a'];
  for (const [a, b, c, R] of [[0, 2.2, 0, .95], [-.55, 1.9, .2, .7], [.55, 1.95, -.1, .75], [.1, 2.75, 0, .62]]) crown(t, a, b, c, R, cols, r);
  if (kind === 'apple') { const n = 26, im = new THREE.InstancedMesh(G.sph(1, 12, 10), new THREE.MeshStandardMaterial({ color: '#d8283a', roughness: .35 }), n);
    for (let i = 0; i < n; i++) { const [a, b, c, R] = [[0, 2.2, 0, .95], [-.55, 1.9, .2, .7], [.55, 1.95, -.1, .75]][i % 3]; const u = r() * .9 - .5, ang = r() * 6.28, s2 = Math.sqrt(1 - u * u); _v.set(a + s2 * Math.cos(ang) * R * .98, b + u * R * .98, c + s2 * Math.sin(ang) * R * .98); _q.identity(); _s.setScalar(.075); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); }
    im.instanceMatrix.needsUpdate = true; im.castShadow = true; t.add(im); }
  return t; }
function bushHQ(g, x, z, s, cl) { const t = new THREE.Group(); t.position.set(x, 0, z); g.add(t); const r = rng(global.MK.hash32('b' + x + z)); const cols = [cl || '#3c8f37', '#4a9e42', '#357f33'];
  for (const [a, b, c, R] of [[0, .32, 0, .5], [-.35, .24, .1, .36], [.38, .26, -.05, .38]]) crown(t, a * s, b * s, c * s, R * s, cols, r); }
function flowersHQ(g, r, n, x0, x1, z0, z1, skip) { const cols = ['#ff6fa8', '#ffd23f', '#ffffff', '#a974ff', '#ff8a3d', '#ff4d6d', '#7fc8ff'];
  if (!envC.petal) { const sh = new THREE.Shape(); for (let i = 0; i <= 60; i++) { const a = i / 60 * Math.PI * 2, rr = .18 + .82 * Math.pow(Math.abs(Math.cos(a * 2.5)), .6); const px = Math.cos(a) * rr, py = Math.sin(a) * rr; i ? sh.lineTo(px, py) : sh.moveTo(px, py); } const pg = new THREE.ShapeGeometry(sh, 2); pg.rotateX(-Math.PI / 2); const pp = pg.attributes.position; for (let i = 0; i < pp.count; i++) { const d = Math.hypot(pp.getX(i), pp.getZ(i)); pp.setY(i, d * d * .18); } pg.computeVertexNormals(); envC.petal = pg; }
  const ok = []; for (let i = 0; i < n; i++) { const x = lerp(x0, x1, r()), z = lerp(z0, z1, r()); if (skip && skip(x, z)) continue; if (Math.abs(z) < .5 && Math.abs(x) < 6) continue; ok.push([x, z]); }
  const stem = new THREE.InstancedMesh(new THREE.CylinderGeometry(.5, .5, 1, 5).translate(0, .5, 0), new THREE.MeshStandardMaterial({ color: '#4a8f3a', roughness: .8 }), ok.length);
  const head = new THREE.InstancedMesh(envC.petal, new THREE.MeshStandardMaterial({ color: 0xffffff, side: THREE.DoubleSide, roughness: .55 }), ok.length);
  const mid = new THREE.InstancedMesh(G.sph(1, 8, 6), new THREE.MeshStandardMaterial({ color: '#ffc21a', roughness: .6 }), ok.length);
  ok.forEach(([x, z], i) => { const h = .1 + r() * .12, sz = .035 + r() * .025; _q.setFromEuler(new THREE.Euler((r() - .5) * .2, 0, (r() - .5) * .2)); _v.set(x, 0, z); _s.set(.006, h, .006); _m4.compose(_v, _q, _s); stem.setMatrixAt(i, _m4);
    _v.set(x, h, z); _q.setFromEuler(new THREE.Euler(.35 + (r() - .5) * .4, r() * 6.28, (r() - .5) * .3)); _s.set(sz, sz, sz); _m4.compose(_v, _q, _s); head.setMatrixAt(i, _m4); _s.set(sz * .3, sz * .2, sz * .3); _v.y += .004; _m4.compose(_v, _q, _s); mid.setMatrixAt(i, _m4);
    head.setColorAt(i, _c.set(cols[i % cols.length])); });
  for (const im of [stem, head, mid]) { im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; im.castShadow = false; im.receiveShadow = true; im.frustumCulled = false; g.add(im); } }
function rocksHQ(g, r, n) { const geo = new THREE.IcosahedronGeometry(1, 2); const p = geo.attributes.position; for (let i = 0; i < p.count; i++) { _v.fromBufferAttribute(p, i); const k = 1 + (Math.sin(_v.x * 5.1 + _v.y * 3.3) * .08 + Math.sin(_v.z * 7.7) * .06); p.setXYZ(i, _v.x * k, _v.y * k * .7, _v.z * k); } geo.computeVertexNormals();
  const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .9 }), n);
  for (let i = 0; i < n; i++) { const sd = r() < .5 ? -1 : 1, x = sd * (4.5 + r() * 5), z = -3 + r() * 6, sz = .06 + r() * .16; _v.set(x, sz * .25, z); _q.setFromEuler(new THREE.Euler(0, r() * 6, 0)); _s.set(sz * (1 + r() * .4), sz, sz); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set('#9a968c').offsetHSL(0, 0, (r() - .5) * .15)); }
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = im.receiveShadow = true; g.add(im); }
function fenceHQ(g, z, cl, gapX) { const r = rng(global.MK.hash32('f' + z)); const w = .15, h = .9;
  if (!envC.picket) { const sh = new THREE.Shape(); sh.moveTo(-w / 2, 0); sh.lineTo(-w / 2, h - w * .55); sh.lineTo(0, h); sh.lineTo(w / 2, h - w * .55); sh.lineTo(w / 2, 0); sh.lineTo(-w / 2, 0);
    const eg = new THREE.ExtrudeGeometry(sh, { depth: .035, bevelEnabled: true, bevelThickness: .006, bevelSize: .007, bevelSegments: 2, curveSegments: 2 }); const uv = eg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 3, uv.getY(i) * .9); envC.picket = eg; }
  const xs = []; for (let x = -12; x <= 12; x += .5) { if (gapX != null && Math.abs(x - gapX) < .8) continue; xs.push(x); }
  const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, map: grainTex(cl), roughness: .85 }); const im = new THREE.InstancedMesh(envC.picket, mat, xs.length);
  xs.forEach((x, i) => { _v.set(x + (r() - .5) * .02, -.02 + r() * .03, z); _q.setFromEuler(new THREE.Euler((r() - .5) * .03, (r() - .5) * .04, (r() - .5) * .05)); _s.set(1, .96 + r() * .08, 1); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(0xffffff).multiplyScalar(.88 + r() * .14)); });
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = im.receiveShadow = true; g.add(im);
  const rt = grainTex('#d9b070').clone(); rt.needsUpdate = true; rt.rotation = Math.PI / 2; rt.repeat.set(1, 30);
  for (const y of [.3, .65]) { const rail = new THREE.Mesh(new THREE.BoxGeometry(24.4, .09, .04), new THREE.MeshStandardMaterial({ color: 0xffffff, map: rt, roughness: .85 })); rail.position.set(0, y, z - .025); rail.castShadow = rail.receiveShadow = true; g.add(rail); }
  const nails = new THREE.InstancedMesh(G.sph(.008, 6, 4), new THREE.MeshStandardMaterial({ color: '#555', roughness: .4, metalness: .6 }), xs.length * 2); let ni = 0;
  xs.forEach(x => { for (const y of [.3, .65]) { _v.set(x, y, z + .042); _q.identity(); _s.set(1, 1, 1); _m4.compose(_v, _q, _s); nails.setMatrixAt(ni++, _m4); } }); nails.instanceMatrix.needsUpdate = true; g.add(nails); }
function dirtTex(c, rx, ry) { const k = 'dt' + c + rx + ry; if (envC[k]) return envC[k]; const r = rng(41), b = new THREE.Color(c); const t = canvasTex(512, 512, (g) => { g.fillStyle = c; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 1400; i++) { const x = r() * 512, y = r() * 512, rr = 3 + r() * 16; g.fillStyle = '#' + b.clone().offsetHSL(0, -.05, (r() - .5) * .14).getHexString(); g.globalAlpha = .4; g.beginPath(); g.ellipse(x, y, rr, rr * .6, r() * 3, 0, 7); g.fill(); }
  g.globalAlpha = 1; for (let i = 0; i < 260; i++) { const x = r() * 512, y = r() * 512, rr = 1.5 + r() * 3.5; g.fillStyle = '#' + b.clone().offsetHSL(0, -.15, -.12 + r() * .25).getHexString(); g.beginPath(); g.ellipse(x, y, rr, rr * .75, r() * 3, 0, 7); g.fill(); g.fillStyle = 'rgba(0,0,0,.18)'; g.beginPath(); g.ellipse(x + 1, y + 1.2, rr, rr * .5, 0, 0, Math.PI); g.fill(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); return (envC[k] = t); }
function cumulus(cg, r, eve) { // пушистое облако: плоское снизу, «кочки» сверху, светится изнутри — без серых пятен
  const m = new THREE.MeshStandardMaterial({ color: eve ? '#ffe2dc' : '#ffffff', roughness: 1, metalness: 0, emissive: eve ? '#f0b0a8' : '#d4e2f2', emissiveIntensity: .55, envMapIntensity: .4 });
  const w = 2.6 + r() * 1.6; for (let k = 0; k < 26; k++) { const t = r(), x = (t - .5) * w * 2, top = Math.cos((t - .5) * Math.PI); const rr = (.45 + r() * .55) * (.6 + top * .7); const y = rr * .55 + r() * top * .9;
    const b = new THREE.Mesh(G.sph(rr, 18, 14), m); b.position.set(x, y, (r() - .5) * 1.2); b.scale.y = .85; b.castShadow = false; b.receiveShadow = false; cg.add(b); }
  cg.scale.setScalar(.8 + r() * .35); }
function sidingTex(c) { const k = 'sd' + c; if (envC[k]) return envC[k]; const t = canvasTex(256, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 256; y += 21) { g.fillStyle = 'rgba(0,0,0,.10)'; g.fillRect(0, y, 256, 3); g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(0, y + 3, 256, 2); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2); return (envC[k] = t); }
function shingleTex(c) { const k = 'sh' + c; if (envC[k]) return envC[k]; const cv = document.createElement('canvas'); cv.width = cv.height = 512; const g = cv.getContext('2d'); g.fillStyle = c; g.fillRect(0, 0, 512, 512); g.globalCompositeOperation = 'multiply'; const tile = scaleTile('col'); for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) g.drawImage(tile, i * 64, j * 64, 64.5, 64.5); g.globalCompositeOperation = 'multiply'; g.drawImage(tile, 0, 0, 0, 0);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3); return (envC[k] = t); }
function woodTex(base) { return canvasTex(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(70,40,20,.3)'; g.lineWidth = 3; for (let y = 0; y < 256; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(256, y); g.stroke(); } }); }
function tileTex(base, line, n) { return canvasTex(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256); g.strokeStyle = line; g.lineWidth = 3; for (let i = 0; i <= n; i++) { const p = i * 256 / n; g.beginPath(); g.moveTo(p, 0); g.lineTo(p, 256); g.moveTo(0, p); g.lineTo(256, p); g.stroke(); } }); }
function dotsTex(base, dot) { return canvasTex(256, 256, (g) => { g.fillStyle = base; g.fillRect(0, 0, 256, 256); g.fillStyle = dot; for (let y = 16; y < 256; y += 48) for (let x = 16 + (y / 48 % 2) * 24; x < 256; x += 48) { g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill(); } }); }
function buildLoc(spec) {
  if (isCine(spec)) return cineLoc(spec);
  const g = new THREE.Group(), type = spec.type || 'meadow', time = spec.time || 'day', r = rng(global.MK.hash32(String(spec.seed || 1) + type)), night = time === 'night';
  const green = night ? '#2f6b45' : time === 'evening' ? '#6aa84f' : '#79c95a';
  const rep = (t, n) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(n, n); return t; };
  if (['forest', 'meadow', 'yard', 'playground', 'winter'].includes(type)) {
    const snow = type === 'winter';
    const gp = plane(120, 120, snow ? '#f2f6fc' : green); if (MK3D.hq && !snow) gp.material = new THREE.MeshStandardMaterial({ color: 0xffffff, map: groundTex(type === 'forest' ? (night ? '#3d4c34' : '#4d5c2f') : new THREE.Color(green).multiplyScalar(.8).getStyle()), roughness: .95 }); g.add(gp);
    const soft = (d, x, z) => d < -.1 ? false : d > .14 ? true : (global.MK.hash32(x.toFixed(3) + z.toFixed(3)) % 100) / 100 < (d + .1) / .24; // d — насколько глубоко внутри тропинки
    const skipG = (x, z) => (type === 'yard' && (soft(Math.min(.7 - Math.abs(x + 3.6), z + 6.2, 3.8 - z), x, z) || (x > -5.7 && x < -1.5 && z < -5.4))) || (type === 'forest' && soft(Math.min(z - .2, 1.6 - z), x, z)) || (type === 'playground' && Math.abs(x) < 1.3 && z > -5.3 && z < -2.7);
    for (let i = 0; i < 6; i++) { const hc = snow ? '#e8f0fa' : night ? '#24453a' : '#98d07a'; const h = new THREE.Mesh(G.sph(8 + r() * 6, 40, 20), MK3D.hq && !snow ? new THREE.MeshStandardMaterial({ color: 0xffffff, map: (() => { const t = groundTex(hc).clone(); t.needsUpdate = true; t.repeat.set(10, 5); return t; })(), roughness: .95 }) : toon(hc)); h.position.set(-40 + i * 16, -4, -35 - r() * 10); h.scale.y = .5; g.add(h); }
    if (type === 'yard') { house(g, -3.6, -7, '#f6d7a7', '#d9534f'); fence(g, -4.2, '#e8c48a', -3.6); const pth = plane(1.4, 10, '#d8c3a0'); if (MK3D.hq) pth.material = new THREE.MeshStandardMaterial({ color: 0xffffff, map: dirtTex('#d8c3a0', 1, 7), roughness: .95 }); pth.position.set(-3.6, .01, -1.2); g.add(pth); tree(g, 3.6, -6, 1.3); tree(g, 6, -9, 1.1); tree(g, -8.5, -8, 1.2); tree(g, 8.5, -5.5, .9); }
    if (type === 'forest' || type === 'winter') { const cine = MK3D.hq && type === 'forest'; for (let i = 0; i < 26; i++) { const x = (r() - .5) * 30, z = -3 - r() * 16; if (Math.abs(x) < 1.5 && z > -5) continue; if (cine && (z > -12 || r() < .5)) continue; tree(g, x, z, (.9 + r() * .6) * (cine ? 1.6 : 1), snow || r() < .4 || cine ? 'fir' : 'round', snow ? '#2f6a4c' : null, snow); }
      if (!snow) { const pth = plane(40, 1.4, '#d9b77a'); if (MK3D.hq) pth.material = new THREE.MeshStandardMaterial({ color: 0xffffff, map: dirtTex(night && !cine ? '#d9b77a' : '#8f7a52', 28, 1), roughness: .95 }); pth.position.set(0, .01, .9); g.add(pth); for (let i = 0; i < 8; i++) { const mx = (r() - .5) * 14, mz = -1.5 - r() * 2; mesh(G.cyl(.04, .05, .14, 8), toon('#f2eadf'), .1, g).position.set(mx, .07, mz); const cp = mesh(new THREE.SphereGeometry(.12, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), toon('#e8344e'), .08, g); cp.position.set(mx, .13, mz); } } }
    if (type === 'meadow') { for (let i = 0; i < 6; i++) tree(g, (r() - .5) * 34, -10 - r() * 10, 1 + r() * .4); fence(g, -6, '#e8c48a'); }
    if (type === 'playground') { const sw = new THREE.Group(); sw.position.set(-3.5, 0, -2.5); g.add(sw); for (const s of [-1, 1]) { const p = mesh(G.cyl(.06, .06, 2.4, 8), toon('#e8344e'), .05, sw); p.position.set(s * 1.2, 1.2, 0); } mesh(G.cyl(.06, .06, 2.5, 8), toon('#e8344e'), .05, sw).position.y = 2.4; sw.children[2].rotation.z = Math.PI / 2;
      for (const s of [-.5, .5]) { mesh(G.box(.5, .06, .3), toon('#ffd23f'), .05, sw).position.set(s, .6, 0); }
      const sl = new THREE.Group(); sl.position.set(3.5, 0, -2.8); g.add(sl); mesh(G.box(.8, .1, .8), toon('#3d8fe0'), .04, sl).position.y = 1.6; for (const s of [-1, 1]) mesh(G.cyl(.05, .05, 1.6, 8), toon('#2f6fb8'), .05, sl).position.set(s * .35, .8, -.35); const ramp = mesh(G.box(.7, .06, 2.2), toon('#ff8a1f'), .03, sl); ramp.position.set(0, .85, 1.3); ramp.rotation.x = .75;
      const sb = mesh(G.box(2.4, .2, 2.4), toon('#f1d38a'), .03, g); if (MK3D.hq) sb.material = new THREE.MeshStandardMaterial({ color: 0xffffff, map: dirtTex('#f1d38a', 1, 1), roughness: .95 }); sb.position.set(0, .1, -4); tree(g, 7, -7, 1.2); tree(g, -7.5, -7, 1.1); }
    if (snow) { const sm = new THREE.Group(); sm.position.set(3.8, 0, -2); g.add(sm); [[.6, .55], [.42, 1.4], [.3, 2.0]].forEach(([rr, y]) => mesh(G.sph(rr, 24, 18), toon('#ffffff'), .03, sm).position.y = y); const nose = mesh(G.cone(.06, .3, 10), toon('#ff8a1f'), .06, sm); nose.rotation.x = Math.PI / 2; nose.position.set(0, 2.0, .35); }
    if (!snow) flowers(g, r, type === 'meadow' ? 180 : 70, -9, 9, -3.5, 3, skipG);
    if (MK3D.hq && !snow) { const cine = type === 'forest'; grassField(g, r, cine ? (night ? '#3f6a3a' : time === 'evening' ? '#5f7a34' : '#4f7d33') : green, skipG, { forest: cine && !night }); if (!cine) rocksHQ(g, r, 10); }
    for (const [x, z] of [[-6.5, 2.5], [6.5, 2.8], [-8, -1], [8, -1.5]]) bush(g, x, z, 1 + r() * .4, snow ? '#e8f0fa' : night ? '#173a27' : '#3c8f37');
  } else if (type === 'room' || type === 'kitchen') {
    const kit = type === 'kitchen';
    g.add(Object.assign(plane(30, 20, '#ffffff', rep(woodTex(kit ? '#d8c4a0' : '#c88a55'), 6)), {}));
    const wallMap = kit ? rep(tileTex('#f3efe6', 'rgba(120,140,170,.35)', 4), 6) : rep(dotsTex((spec.opts && spec.opts.wall) || '#f7e3c4', 'rgba(214,150,110,.35)'), 6);
    const back = new THREE.Mesh(new THREE.PlaneGeometry(30, 6), toon('#ffffff', wallMap)); back.position.set(0, 3, -3.6); back.receiveShadow = true; g.add(back);
    const side = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), toon('#ffffff', wallMap)); side.position.set(-7.5, 3, 3); side.rotation.y = Math.PI / 2; g.add(side);
    mesh(G.box(30, .2, .1), toon('#8a5a3a'), 0, g).position.set(0, .1, -3.55);
    const win = new THREE.Group(); win.position.set(kit ? 0 : 2.2, 2.3, -3.55); g.add(win); const sky = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.8), basic(SKY[time] ? SKY[time][1] : '#cfeaff')); sky.position.z = .01; win.add(sky);
    for (const [w, h, x, y] of [[2.4, .14, 0, .95], [2.4, .14, 0, -.95], [.14, 2, -1.15, 0], [.14, 2, 1.15, 0], [.08, 1.8, 0, 0], [2.2, .08, 0, 0]]) mesh(G.box(w, h, .08), toon('#ffffff'), .04, win).position.set(x, y, .05);
    for (const s of [-1, 1]) mesh(G.box(.5, 2.4, .08), toon(kit ? '#9ad0c2' : '#e86a5f'), .03, win).position.set(s * 1.45, -.05, .1);
    if (kit) { const cnt = new THREE.Group(); cnt.position.set(-4, 0, -3.1); g.add(cnt); mesh(G.box(5, .95, .9), toon('#7fc4a4'), .02, cnt).position.y = .475; mesh(G.box(5.1, .08, 1), toon('#d9c7a8'), .02, cnt).position.y = .99; mesh(G.box(5, .8, .5), toon('#7fc4a4'), .02, cnt).position.set(0, 2.6, -.2);
      const fr = mesh(G.box(1.1, 2.4, .9), toon('#fafafa'), .02, g); fr.position.set(5.3, 1.2, -3); const tb = new THREE.Group(); tb.position.set(4, 0, -1.4); g.add(tb); tb.userData.tag = 'table'; cnt.userData.tag = 'counter'; mesh(G.cyl(.9, .9, .08, 28), toon('#c88a55'), .03, tb).position.y = .78; mesh(G.cyl(.08, .12, .78, 10), toon('#8a5a3a'), .05, tb).position.y = .39; }
    else { const sofa = new THREE.Group(); sofa.position.set(5, 0, -2.8); g.add(sofa); sofa.userData.tag = 'sofa'; mesh(G.box(3, .5, 1), toon('#5f9e8f'), .03, sofa).position.y = .35; mesh(G.box(3, .8, .3), toon('#5f9e8f'), .03, sofa).position.set(0, .8, -.4); for (const s of [-1, 1]) mesh(G.box(.3, .6, 1), toon('#5f9e8f'), .03, sofa).position.set(s * 1.5, .5, 0);
      const rug = new THREE.Mesh(G.cyl(2.2, 2.2, .02, 40), toon('#4e7fc9')); rug.position.set(0, .01, .2); rug.receiveShadow = true; g.add(rug);
      const sh = new THREE.Group(); sh.position.set(-4, 2.2, -3.45); g.add(sh); mesh(G.box(2, .08, .3), toon('#8a5a3a'), .03, sh); for (let i = 0; i < 7; i++) mesh(G.box(.2, .45 + (i % 3) * .08, .25), toon(['#e8344e', '#3d8fe0', '#ffd23f', '#5fbf4a'][i % 4]), .04, sh).position.set(-.8 + i * .26, .27, 0);
      const pl = new THREE.Group(); pl.position.set(-6.3, 0, -2.6); g.add(pl); mesh(G.cyl(.3, .22, .5, 12), toon('#c96'), .04, pl).position.y = .25; for (let i = 0; i < 6; i++) { const l = mesh(G.sph(.25, 10, 8), toon('#4fa63f'), .04, pl); l.position.set(Math.cos(i) * .25, .75 + (i % 2) * .2, Math.sin(i) * .25); l.scale.set(.6, 1.3, .4); } }
  } else if (type === 'street') {
    g.add(plane(120, 120, '#c9c4bb')); const road = plane(120, 5, '#4a4a50'); road.position.set(0, .01, 5.2); g.add(road); for (let x = -40; x < 40; x += 3) { const l = plane(1.4, .15, '#ffffff'); l.position.set(x, .02, 5.2); g.add(l); }
    const cols = ['#e86a5f', '#f2c94c', '#7fc4a4', '#8d7ad9', '#f29e4c', '#5fa8e8']; let x = -22;
    while (x < 22) { const w = 3 + r() * 2, h = 4 + r() * 5, cl = cols[(r() * cols.length) | 0]; const b = new THREE.Group(); b.position.set(x + w / 2, 0, -5.5); g.add(b); mesh(G.box(w - .1, h, 3), toon(cl), .01, b).position.y = h / 2;
      for (let yy = 1.4; yy < h - .6; yy += 1.2) for (let xx = -w / 2 + .6; xx < w / 2 - .4; xx += .9) mesh(G.box(.5, .7, .05), toon(night && r() < .6 ? '#ffe28a' : '#cfeaff'), .05, b).position.set(xx, yy, 1.52); mesh(G.box(.8, 1.4, .05), toon('#5a3a2a'), .04, b).position.set(0, .7, 1.52); x += w; }
    for (let i = -2; i <= 2; i++) { const lp = new THREE.Group(); lp.position.set(i * 5 + 2.5, 0, -3.3); g.add(lp); mesh(G.cyl(.06, .08, 3.2, 8), toon('#3a3f4a'), .04, lp).position.y = 1.6; const lmp = mesh(G.sph(.18, 12, 10), toon(night ? '#fff2a8' : '#eeeeee'), .05, lp); lmp.position.y = 3.25; if (night) { const pl = new THREE.PointLight(0xfff2a8, 3, 6); pl.position.y = 3; lp.add(pl); } }
  } else if (type === 'beach') {
    g.add(plane(120, 60, '#f0d38f')); const sea = new THREE.Mesh(new THREE.PlaneGeometry(200, 80), new THREE.MeshToonMaterial({ color: night ? 0x173a6a : 0x2f8fd6, gradientMap: grad })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, .02, -44); g.add(sea); g.userData.sea = sea;
    const isl = new THREE.Mesh(G.sph(6, 24, 12), toon('#7cc06a')); isl.position.set(20, -3.5, -60); isl.scale.y = .6; g.add(isl);
    const palm = new THREE.Group(); palm.position.set(5.5, 0, -2.5); g.add(palm); for (let i = 0; i < 8; i++) { const sgm = mesh(G.cyl(.16 - i * .01, .18 - i * .01, .5, 10), toon('#8a5a3a'), .03, palm); sgm.position.set(Math.sin(i * .25) * i * .08, .25 + i * .48, 0); } for (let i = 0; i < 6; i++) { const l = mesh(G.sph(.9, 12, 8), toon('#3f9a3a'), .02, palm); l.scale.set(1.4, .12, .4); const a = i / 6 * Math.PI * 2; l.position.set(.5 + Math.cos(a) * .9, 3.9, Math.sin(a) * .9); l.rotation.y = -a; l.rotation.z = -.3; }
    const um = new THREE.Group(); um.position.set(-4.5, 0, -1.8); g.add(um); mesh(G.cyl(.04, .04, 2.6, 8), toon('#6b4a32'), .05, um).position.y = 1.3; const top = mesh(G.cone(1.5, .7, 12), toon(null, canvasTex(256, 16, (c) => { for (let i = 0; i < 12; i++) { c.fillStyle = i % 2 ? '#ffffff' : '#e8344e'; c.fillRect(i * 256 / 12, 0, 256 / 12 + 1, 16); } })), .03, um); top.position.y = 2.7;
    for (let i = 0; i < 10; i++) { const sh = new THREE.Mesh(G.sph(.07, 8, 6), toon(['#ff9fb2', '#ffffff', '#ffd23f'][i % 3])); sh.position.set((r() - .5) * 14, .03, (r() - .5) * 5); sh.scale.y = .5; g.add(sh); }
  } else if (type === 'space') {
    const gr = plane(120, 120, '#9a9aa8'); g.add(gr); for (let i = 0; i < 18; i++) { const c = new THREE.Mesh(G.cyl(.5 + r() * 1.2, .7 + r() * 1.3, .12, 20), toon('#b4b4c0')); c.position.set((r() - .5) * 30, .03, -2 - r() * 18); c.receiveShadow = true; g.add(c); }
    const pl = new THREE.Mesh(G.sph(6, 32, 24), toon('#d9673a')); pl.position.set(18, 14, -60); g.add(pl); const ring = new THREE.Mesh(G.tor(10, .4), basic('#ffe0b0')); ring.position.copy(pl.position); ring.rotation.x = 1.2; g.add(ring);
    const sm = new THREE.Mesh(G.sph(2, 24, 16), toon('#8fd0ff')); sm.position.set(-20, 12, -55); g.add(sm);
    const rk = new THREE.Group(); rk.position.set(-5.5, 0, -3); g.add(rk); mesh(G.cap(.55, 2.2), toon('#eeeeee'), .03, rk).position.y = 1.7; const nz = mesh(G.cone(.55, .9, 20), toon('#e8344e'), .03, rk); nz.position.y = 3.45; const wd = mesh(G.sph(.22, 16, 12), toon('#7fd0ff'), .06, rk); wd.position.set(0, 2.1, .5); for (let i = 0; i < 3; i++) { const fn = mesh(G.box(.06, .8, .6), toon('#e8344e'), .04, rk); const a = i / 3 * Math.PI * 2; fn.position.set(Math.cos(a) * .55, .45, Math.sin(a) * .55); fn.rotation.y = -a; }
    const pts = new Float32Array(1500 * 3); for (let i = 0; i < 1500; i++) { const th = r() * Math.PI * 2, ph = r() * Math.PI * .45; pts[i * 3] = Math.cos(th) * Math.cos(ph) * 90; pts[i * 3 + 1] = Math.sin(ph) * 90 + 3; pts[i * 3 + 2] = Math.sin(th) * Math.cos(ph) * 90; } const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(pts, 3)); g.add(new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xffffff, size: .25 })));
  }
  if (night && type !== 'space' && type !== 'room' && type !== 'kitchen' && !(MK3D.hq && type === 'forest')) { const pts = new Float32Array(600 * 3); for (let i = 0; i < 600; i++) { const th = r() * Math.PI, ph = .15 + r() * Math.PI * .4; pts[i * 3] = Math.cos(th) * 80; pts[i * 3 + 1] = Math.sin(ph) * 60 + 8; pts[i * 3 + 2] = -Math.abs(Math.sin(th) * 80) - 10; } const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(pts, 3)); g.add(new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xffffff, size: .3 }))); const moon = new THREE.Mesh(G.sph(3, 24, 16), basic('#fff6c8')); moon.position.set(25, 30, -70); g.add(moon); }
  // облака
  if (!['space', 'room', 'kitchen'].includes(type) && !night) { g.userData.clouds = []; for (let i = 0; i < 6; i++) { const cg = new THREE.Group(); if (MK3D.hq) cumulus(cg, r, time === 'evening'); else for (let k = 0; k < 5; k++) { const c = new THREE.Mesh(G.sph(.9 + r() * .7, 16, 12), toon(time === 'evening' ? '#ffd6d6' : '#ffffff')); c.position.set(k * 1.1 - 2.2, (r() - .5) * .6, 0); cg.add(c); } cg.position.set(-30 + i * 12, 9 + r() * 4, -30 - r() * 8); g.add(cg); g.userData.clouds.push(cg); } }
  // погода
  const weather = spec.weather || (type === 'winter' ? 'snow' : 'none');
  if (weather === 'rain' || weather === 'snow') { const N = weather === 'rain' ? 900 : 700, pts = new Float32Array(N * 3), seeds = []; for (let i = 0; i < N; i++) seeds.push([(r() - .5) * 26, r() * 12, -8 + r() * 14, .6 + r() * .4]); const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pts, 3));
    const pm = new THREE.Points(pg, new THREE.PointsMaterial({ color: weather === 'rain' ? 0xbcd4ff : 0xffffff, size: weather === 'rain' ? .06 : .09, transparent: true, opacity: .9 })); g.add(pm); g.userData.weather = { pm, seeds, rain: weather === 'rain' }; }
  g.userData.type = type; g.userData.time = time; g.userData.weather0 = weather;
  if (MK3D.hq) decorateHQ(g, spec, rng(global.MK.hash32('deco' + (spec.seed || 1) + type)));
  g.traverse(o => { if (o.isMesh && o.castShadow === false && !o.material.isMeshBasicMaterial) { o.castShadow = true; } });
  return g;
}

// ---------- места «как в кино»: текстуры и мелочи, из которых складывается настоящая декорация ----------
function brickT(c) { return ctex('brick' + c, 256, 256, (g) => { g.fillStyle = shadeC(c, .75); g.fillRect(0, 0, 256, 256); const r = rng(9); for (let y = 0; y < 256; y += 32) for (let x = -64 + ((y / 32) % 2) * 32; x < 256; x += 64) { g.fillStyle = shadeC(c, .9 + r() * .2); g.fillRect(x + 3, y + 3, 58, 26); g.fillStyle = 'rgba(255,255,255,.06)'; g.fillRect(x + 3, y + 3, 58, 4); } }, [2, 3]); }
function plasterT(c) { return ctex('pl' + c, 256, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); const r = rng(4); for (let i = 0; i < 2500; i++) { g.fillStyle = r() < .5 ? 'rgba(0,0,0,.035)' : 'rgba(255,255,255,.05)'; g.fillRect(r() * 256, r() * 256, 2, 2); } g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(0, 248, 256, 8); }, [2, 2]); }
function asphaltT() { return ctex('asph', 256, 256, (g) => { g.fillStyle = '#4a4a52'; g.fillRect(0, 0, 256, 256); const r = rng(5); for (let i = 0; i < 4000; i++) { g.fillStyle = r() < .5 ? 'rgba(0,0,0,.18)' : 'rgba(255,255,255,.1)'; g.fillRect(r() * 256, r() * 256, 1 + r() * 2, 1 + r() * 2); } }, [30, 2]); }
function tilesT(c, n) { return ctex('tl' + c + n, 256, 256, (g) => { g.fillStyle = shadeC(c, .78); g.fillRect(0, 0, 256, 256); const s = 256 / n, r = rng(7); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { g.fillStyle = shadeC(c, .94 + r() * .1); g.fillRect(x * s + 2, y * s + 2, s - 4, s - 4); } }); }
function sandT() { return ctex('sand', 512, 512, (g) => { g.fillStyle = '#ecd08e'; g.fillRect(0, 0, 512, 512); const r = rng(8); for (let i = 0; i < 14000; i++) { g.fillStyle = r() < .5 ? 'rgba(150,110,50,.18)' : 'rgba(255,250,230,.22)'; g.fillRect(r() * 512, r() * 512, 1.5, 1.5); }
  g.strokeStyle = 'rgba(160,120,60,.15)'; g.lineWidth = 3; for (let y = 10; y < 512; y += 22) { g.beginPath(); for (let x = 0; x <= 512; x += 16) g.lineTo(x, y + Math.sin(x * .03 + y) * 5); g.stroke(); } }, [24, 12]); }
function snowT() { return ctex('snow', 256, 256, (g) => { g.fillStyle = '#f4f8fd'; g.fillRect(0, 0, 256, 256); const r = rng(9); for (let i = 0; i < 900; i++) { g.fillStyle = r() < .6 ? 'rgba(170,190,220,.18)' : 'rgba(255,255,255,.9)'; g.beginPath(); g.arc(r() * 256, r() * 256, .6 + r() * 2.5, 0, 7); g.fill(); } }, [30, 30]); }
function moonGroundT() { return ctex('mground', 512, 512, (g) => { g.fillStyle = '#a3a3ae'; g.fillRect(0, 0, 512, 512); const r = rng(10); for (let i = 0; i < 60; i++) { const x = r() * 512, y = r() * 512, rr = 6 + r() * 30; g.fillStyle = 'rgba(70,70,85,.22)'; g.beginPath(); g.arc(x, y, rr, 0, 7); g.fill(); g.strokeStyle = 'rgba(230,230,240,.3)'; g.lineWidth = 2; g.beginPath(); g.arc(x - 1, y - 1, rr, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
  for (let i = 0; i < 5000; i++) { g.fillStyle = r() < .5 ? 'rgba(0,0,0,.12)' : 'rgba(255,255,255,.12)'; g.fillRect(r() * 512, r() * 512, 1.5, 1.5); } }, [10, 10]); }
function wallpaperT(c) { return ctex('wp' + c, 256, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); g.fillStyle = shadeC(c, .93); for (let x = 0; x < 256; x += 32) g.fillRect(x, 0, 12, 256); g.fillStyle = lightC(c, .4); for (let y = 16; y < 256; y += 64) for (let x = 22; x < 256; x += 64) { g.beginPath(); for (let k = 0; k < 5; k++) { const a = k / 5 * Math.PI * 2; g.ellipse(x + Math.cos(a) * 6, y + Math.sin(a) * 6, 4, 4, 0, 0, 7); } g.fill(); } }, [6, 2]); }
function parquetT(c) { return ctex('pq' + c, 512, 512, (g) => { const r = rng(12); for (let y = 0; y < 512; y += 32) { let x = -((y / 32) % 3) * 70; while (x < 512) { const w = 120 + r() * 80; g.fillStyle = shadeC(c, .82 + r() * .3); g.fillRect(x, y, w, 32); g.strokeStyle = 'rgba(60,30,10,.25)'; g.lineWidth = 2; g.strokeRect(x, y, w, 32);
    g.strokeStyle = 'rgba(80,40,10,.12)'; g.lineWidth = 1; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(x, y + 6 + k * 7 + r() * 3); g.bezierCurveTo(x + w * .3, y + 4 + k * 7, x + w * .6, y + 9 + k * 7, x + w, y + 6 + k * 7); g.stroke(); } x += w; } } }, [4, 4]); }
function rugT(a, b) { return ctex('rug' + a + b, 256, 256, (g) => { g.fillStyle = a; g.fillRect(0, 0, 256, 256); g.strokeStyle = b; for (let k = 0; k < 6; k++) { g.lineWidth = 8 - k; g.beginPath(); g.arc(128, 128, 120 - k * 20, 0, 7); g.stroke(); } g.fillStyle = lightC(a, .4); for (let k = 0; k < 12; k++) { const t = k / 12 * Math.PI * 2; g.beginPath(); g.arc(128 + Math.cos(t) * 70, 128 + Math.sin(t) * 70, 8, 0, 7); g.fill(); } }); }
function stdM(c, map, rough) { return new THREE.MeshStandardMaterial({ color: map ? 0xffffff : c, map: map || null, roughness: rough == null ? .85 : rough }); }
function placeProp(g, type, x, y, z, sc, ry, extra) { const o = Object.assign({ id: 'deco' + type + x + z, type }, extra || {}); const m = propMesh(o); delete propCache[o.id + o.type + (o.color || '')]; m.position.set(x, y, z); m.scale.setScalar(sc || 1); m.rotation.y = ry || 0; m.visible = true; g.add(m); return m; }
// ================= лес «как в кино»: высокие стволы в дымке, полог листвы с пятнами солнца, мшистые камни, бревно, папоротники =================
const MOSS_GLSL = `varying vec3 vMW; varying vec3 vMN; uniform float uMossTop, uMossBase, uBaseH; uniform vec3 uMossCol;
float mh3(vec3 p){ return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float mnoise(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(mh3(i), mh3(i + vec3(1,0,0)), f.x), mix(mh3(i + vec3(0,1,0)), mh3(i + vec3(1,1,0)), f.x), f.y), mix(mix(mh3(i + vec3(0,0,1)), mh3(i + vec3(1,0,1)), f.x), mix(mh3(i + vec3(0,1,1)), mh3(i + vec3(1,1,1)), f.x), f.y), f.z); }
`;
function mossy(mat, top, base, baseH) { // мох сверху и у основания (по мировой нормали и высоте), пятнами
  const u = { uMossTop: { value: top }, uMossBase: { value: base }, uBaseH: { value: baseH || 1.2 }, uMossCol: { value: new THREE.Color('#5f8f3a') } };
  mat.onBeforeCompile = (sh) => { Object.assign(sh.uniforms, u);
    sh.vertexShader = 'varying vec3 vMW; varying vec3 vMN;\n' + sh.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>
  { vec4 mw = vec4(transformed, 1.0); vec3 mn = objectNormal;
    #ifdef USE_INSTANCING
      mw = instanceMatrix * mw; mn = mat3(instanceMatrix) * mn;
    #endif
    vMW = (modelMatrix * mw).xyz; vMN = normalize(mat3(modelMatrix) * mn); }`);
    sh.fragmentShader = MOSS_GLSL + sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
  { float n = mnoise(vMW * 3.1) * .65 + mnoise(vMW * 9.3) * .35;
    float m = smoothstep(.25, .8, vMN.y + (n - .5) * .7) * uMossTop + smoothstep(uBaseH, 0.0, vMW.y) * uMossBase * (.5 + n);
    diffuseColor.rgb = mix(diffuseColor.rgb, uMossCol * (.7 + .6 * n), clamp(m, 0.0, 1.0)); }`); };
  mat.customProgramCacheKey = () => 'mossy'; return mat; }
function canopyTex() { if (envC.canopy) return envC.canopy; const r = rng(77); const t = canvasTex(512, 512, (g) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 95; i++) { const x = r() * 512, y = r() * 512, R = 8 + r() * 34; const gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.7, 'rgba(0,0,0,.9)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(x, y, R, R * (.6 + r() * .6), r() * 3, 0, 7); g.fill(); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3); t.colorSpace = THREE.NoColorSpace; return (envC.canopy = t); }
function mistTex(time) { const k = 'mist' + time; if (texCache[k]) return texCache[k]; const s = time === 'night' ? ['#3a4c78', '#1a2a48'] : time === 'evening' ? ['#f3dcc0', '#cdb79c'] : ['#dcebe3', '#a9cbbd'];
  const t = canvasTex(4, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, s[0]); gr.addColorStop(1, s[1]); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); }); texCache[k] = t; return t; }
function noise3(x, y, z) { const h = (a, b, c) => { const v = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return v - Math.floor(v); }; const ix = Math.floor(x), iy = Math.floor(y), iz = Math.floor(z), fx = x - ix, fy = y - iy, fz = z - iz, sx = fx * fx * (3 - 2 * fx), sy = fy * fy * (3 - 2 * fy), sz = fz * fz * (3 - 2 * fz);
  const L = (a, b, t) => a + (b - a) * t; return L(L(L(h(ix, iy, iz), h(ix + 1, iy, iz), sx), L(h(ix, iy + 1, iz), h(ix + 1, iy + 1, iz), sx), sy), L(L(h(ix, iy, iz + 1), h(ix + 1, iy, iz + 1), sx), L(h(ix, iy + 1, iz + 1), h(ix + 1, iy + 1, iz + 1), sx), sy), sz); }
function frondGeo() { if (envC.frond) return envC.frond; const P = [], C = [], I = []; const N = 16, base = new THREE.Color('#2f5e22'), tip = new THREE.Color('#79b047');
  const spine = t => new THREE.Vector3(0, Math.sin(t * Math.PI * .62) * .5, t * .95);
  for (let i = 0; i < N; i++) { const t0 = i / N, t1 = (i + 1) / N, a = spine(t0), b = spine(t1), len = .2 * (1 - t0 * .78) * (i < 2 ? .5 : 1);
    for (const sd of [-1, 1]) { const o = P.length / 3, tipP = a.clone().lerp(b, .5).add(new THREE.Vector3(sd * len, -len * .25, len * .15));
      P.push(a.x, a.y, a.z, b.x, b.y, b.z, tipP.x, tipP.y, tipP.z); for (const tt of [t0, t1, (t0 + t1) / 2]) { const c = base.clone().lerp(tip, tt); C.push(c.r, c.g, c.b); } I.push(o, o + 1, o + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeVertexNormals(); return (envC.frond = g); }
function forestHQ(g, spec, r) {
  const eve = (spec.time || 'day') === 'evening', night = (spec.time || 'day') === 'night';
  // стволы: высокие, уходят за кадр, корни расширяются у земли, мох у основания
  const barkM = mossy(new THREE.MeshStandardMaterial({ color: 0xffffff, map: barkTex(), roughness: .95, metalness: 0 }), .45, .85, 1.5);
  const trunk = (x, z, R, H) => { const geo = new THREE.CylinderGeometry(R * .72, R, H, 20, 14); geo.translate(0, H / 2, 0); const p = geo.attributes.position, uv = geo.attributes.uv;
    for (let i = 0; i < p.count; i++) { const y = p.getY(i), a = Math.atan2(p.getZ(i), p.getX(i)), k = 1 + .6 * Math.exp(-y / (R * 1.2)) * (.6 + .4 * Math.sin(a * 5)) + .03 * Math.sin(a * 9 + y * 1.7); p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); uv.setXY(i, uv.getX(i) * Math.max(1, Math.round(R * 6)), uv.getY(i) * H / 2.2); }
    geo.computeVertexNormals(); const m = new THREE.Mesh(geo, barkM); m.position.set(x, 0, z); m.rotation.y = r() * 6; m.castShadow = true; m.receiveShadow = true; g.add(m); return m; };
  for (let i = 0; i < 48; i++) { const z = -3 - Math.pow(r(), .85) * 32, x = (r() - .5) * (14 + (-z) * 1.5); if (Math.abs(x) < 2.4 && z > -10) continue; trunk(x, z, .2 + r() * .32 + (-z) * .005, 15 + r() * 8); }
  trunk(-4.4, -2.6, .5, 20); trunk(4.6, -3.2, .44, 20); trunk(-7.2, .6, .62, 20); trunk(7.8, 1.2, .58, 20); // по краям кадра — как кулисы
  // мшистые валуны
  const rockM = mossy(new THREE.MeshStandardMaterial({ color: '#86837a', roughness: .92 }), 1.0, .3, .5);
  const boulder = (x, z, sx, sy, sz, seed) => { const geo = new THREE.SphereGeometry(1, 72, 48), p = geo.attributes.position, v = new THREE.Vector3();
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const n = noise3(v.x * 1.6 + seed, v.y * 1.6, v.z * 1.6) * .32 + noise3(v.x * 4 + seed, v.y * 4, v.z * 4) * .1; v.multiplyScalar(.82 + n); if (v.y < -.25) v.y = -.25 + (v.y + .25) * .3; p.setXYZ(i, v.x, v.y, v.z); }
    geo.computeVertexNormals(); const m = new THREE.Mesh(geo, rockM); m.scale.set(sx, sy, sz); m.position.set(x, sy * .22, z); m.rotation.y = seed; m.castShadow = true; m.receiveShadow = true; g.add(m); if (global.BARSSoty && !night) BARSSoty.nalet(THREE, m, { n: 4, h: .025 / Math.max(sx, sy, sz), freq: 260, far: 14, fuzz: [1, 1.1, .8], rimK: .8, up: true }); }; /* БАРС · налёт: пух мха на валунах */
  boulder(3.6, -4.2, 1.4, 1.25, 1.1, 1.3); boulder(-5.2, -6.8, 1.0, .75, .9, 4.1); boulder(6.5, -10, 1.3, 1, 1.2, 2.2); boulder(-2.6, -11, .7, .5, .7, 5.5);
  // поваленное бревно во мху
  { const geo = new THREE.CylinderGeometry(.34, .4, 5.2, 18, 8); const m = new THREE.Mesh(geo, mossy(new THREE.MeshStandardMaterial({ color: 0xffffff, map: barkTex(), roughness: .95 }), .9, 0, .1)); m.rotation.set(0, .35, Math.PI / 2); m.position.set(-3.8, .32, -4.6); m.castShadow = true; m.receiveShadow = true; g.add(m); if (global.BARSSoty && !night) BARSSoty.nalet(THREE, m, { n: 4, h: .022, freq: 260, far: 14, fuzz: [1, 1.1, .8], rimK: .8, up: true }); }
  // папоротники кустами: у стволов и камней, не там, где стоят герои
  { const spots = []; for (let i = 0; i < 46; i++) { const z = -1.6 - r() * 12, x = (r() - .5) * 18; if (Math.abs(x) < 2.6 && z > -4) continue; if (z > .2 && z < 1.6) continue; spots.push([x, z]); } spots.push([2.6, -3.2], [4.8, -4.6], [-4.6, -3.4], [-2.8, -5.4], [5.5, -2.4]);
    const fm = new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, side: THREE.DoubleSide, roughness: .7, emissive: new THREE.Color('#1c3a10'), emissiveIntensity: .25 });
    const per = 9, im = new THREE.InstancedMesh(frondGeo(), wind(fm, .18, 'blade'), spots.length * per); im.castShadow = true; im.receiveShadow = true; let k = 0;
    for (const [x, z] of spots) { const sc = .7 + r() * .7; for (let j = 0; j < per; j++) { _q.setFromEuler(new THREE.Euler(-.15 + r() * .25, j / per * Math.PI * 2 + r() * .4, 0, 'YXZ')); _v.set(x, 0, z); _s.setScalar(sc * (.8 + r() * .4)); _m4.compose(_v, _q, _s); im.setMatrixAt(k++, _m4); } }
    im.instanceMatrix.needsUpdate = true; g.add(im); }
  // полог листвы над кадром: его не видно, но он отбрасывает на землю и героев пятна солнца
  { const ceil = new THREE.Mesh(new THREE.PlaneGeometry(90, 70), new THREE.MeshStandardMaterial({ color: night ? '#16263a' : eve ? '#3a4a24' : '#2c4a26', alphaMap: canopyTex(), alphaTest: .5, side: THREE.DoubleSide, roughness: 1 })); ceil.rotation.x = -Math.PI / 2; ceil.position.set(0, 7.6, -22); ceil.userData.keep = true; g.add(ceil); }
  { const can = new THREE.Mesh(new THREE.PlaneGeometry(46, 46), new THREE.MeshBasicMaterial({ alphaMap: canopyTex(), alphaTest: .5, colorWrite: false, depthWrite: false, side: THREE.DoubleSide })); can.rotation.x = -Math.PI / 2; can.position.set(0, 6.4, -4); can.castShadow = true; can.receiveShadow = false; can.userData.keep = true; g.add(can); }
  if (night) { // ночью: светлячки и чуть светящиеся грибочки — волшебно, но не страшно
    const fl = []; for (let i = 0; i < 90; i++) fl.push([(r() - .5) * 20, .3 + r() * 2.2, -12 + r() * 13]); glowPoints(g, fl, '#e0ff8a', .2, 0);
    g.traverse(o => { if (o.isMesh && o.geometry && o.geometry.type === 'SphereGeometry' && o.material && o.material.color && o.material.color.r > .7 && o.material.color.g < .35) { o.material = o.material.clone(); o.material.emissive = new THREE.Color('#ff5a7a'); o.material.emissiveIntensity = .35; } });
    const sp = []; for (let i = 0; i < 26; i++) { const x = (r() - .5) * 16, z = -2 - r() * 9; if (Math.abs(x) < 2.6 && z > -4) continue; sp.push([x, .06, z]); }
    const mu = new THREE.InstancedMesh(G.sph(1, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#8af0ff', emissive: '#4ad8ff', emissiveIntensity: 1.4, roughness: .4 }), sp.length); sp.forEach(([x, y, z], i) => { const k = .05 + r() * .05; _m4.compose(_v.set(x, y + k * .6, z), _q.identity(), _s.set(k, k * .7, k)); mu.setMatrixAt(i, _m4); }); mu.instanceMatrix.needsUpdate = true; g.add(mu);
    const st = new THREE.InstancedMesh(G.cyl(.25, .3, 1, 6), new THREE.MeshStandardMaterial({ color: '#e8f4f0', emissive: '#6ad8e8', emissiveIntensity: .5 }), sp.length); sp.forEach(([x, y, z], i) => { _m4.compose(_v.set(x, .03, z), _q.identity(), _s.set(.05, .07, .05)); st.setMatrixAt(i, _m4); }); st.instanceMatrix.needsUpdate = true; g.add(st); }
}
function decorateHQ(g, spec, r) {
  const type = spec.type || 'meadow', time = spec.time || 'day', night = time === 'night';
  if (type === 'forest') forestHQ(g, spec, r);
  const swapMat = (fn) => g.traverse(o => { if (o.isMesh && o.material && !o.userData.keep) { const nm = fn(o); if (nm) o.material = nm; } });
  if (type === 'street') {
    const PAL = ['#e86a5f', '#f2c94c', '#7fc4a4', '#8d7ad9', '#f29e4c', '#5fa8e8']; let bi = 0;
    swapMat(o => { const geo = o.geometry.parameters || {};
      if (o.geometry.type === 'PlaneGeometry' && geo.width === 120 && geo.height === 5) return stdM(null, asphaltT(), .9);
      if (o.geometry.type === 'PlaneGeometry' && geo.width === 120) return stdM(null, tilesT('#c9c4bb', 4), .9);
      if (o.geometry.type === 'BoxGeometry' && geo.height > 3 && geo.depth === 3) { const k = bi++; return stdM(null, k % 3 === 1 ? brickT('#c8644a') : plasterT(PAL[(k * 2 + 1) % PAL.length]), .9); }
      return null; });
    g.children.filter(b => b.isGroup && b.position.z === -5.5).forEach((b, i) => { const box = b.children[0]; if (!box) return; const w = box.geometry.parameters.width, h = box.geometry.parameters.height;
      if (i % 2 === 0) { const aw = new THREE.Mesh(new THREE.BoxGeometry(1.3, .04, .6), stdM(null, stripesT(['#e8344e', '#ffffff'], true), .8)); aw.position.set(0, 1.62, 1.75); aw.rotation.x = .45; aw.castShadow = true; b.add(aw);
        const val = new THREE.Mesh(new THREE.BoxGeometry(1.3, .12, .02), stdM(null, stripesT(['#e8344e', '#ffffff'], true), .8)); val.position.set(0, 1.46, 2.02); b.add(val); }
      for (let yy = 1.4; yy < h - .6; yy += 1.2) for (let xx = -w / 2 + .6; xx < w / 2 - .4; xx += .9) { const sill = new THREE.Mesh(new THREE.BoxGeometry(.62, .06, .14), stdM('#f4f1ea')); sill.position.set(xx, yy - .4, 1.58); sill.castShadow = true; b.add(sill);
        if (r() < .25 && yy < 3) { const bx = new THREE.Mesh(new THREE.BoxGeometry(.56, .14, .16), stdM('#8a5a3a')); bx.position.set(xx, yy - .3, 1.62); b.add(bx); for (let k = 0; k < 4; k++) { const f = new THREE.Mesh(G.sph(.05, 8, 6), stdM(['#ff4d6d', '#ffd23f', '#ff8fb1', '#ffffff'][k], null, .6)); f.position.set(xx - .2 + k * .13, yy - .18, 1.64); b.add(f); } } } });
    for (const x of [-7, 2, 9]) { const t = treeHQ(g, x, -3.4, .65); }
    placeProp(g, 'car', -6.2, 0, -3.3, 4.2, 0, { color: '#3d8fe0' }); placeProp(g, 'car', 7.4, 0, -3.3, 4.2, Math.PI, { color: '#ffd23f' });
    const bench = new THREE.Group(); bench.position.set(4.5, 0, -3.2); g.add(bench); for (let k = 0; k < 3; k++) { const sl = new THREE.Mesh(new THREE.BoxGeometry(1.6, .05, .12), stdM(null, grainTex('#a8673a'))); sl.position.set(0, .45, -.15 + k * .14); sl.castShadow = true; bench.add(sl); } for (const x of [-.7, .7]) { const lg = new THREE.Mesh(new THREE.BoxGeometry(.06, .45, .45), stdM('#3a3f4a', null, .4)); lg.position.set(x, .22, 0); bench.add(lg); }
    const hy = new THREE.Group(); hy.position.set(-1.5, 0, -3.1); g.add(hy); const hb = new THREE.Mesh(G.cyl(.09, .1, .45, 14), stdM('#e8344e', null, .4)); hb.position.y = .22; hy.add(hb); const ht = new THREE.Mesh(G.sph(.1, 14, 8), stdM('#e8344e', null, .4)); ht.position.y = .45; hy.add(ht);
    const curb = new THREE.Mesh(new THREE.BoxGeometry(120, .12, .25), stdM('#b8b2a8')); curb.position.set(0, .06, 2.62); curb.receiveShadow = true; g.add(curb); }
  if (type === 'beach') {
    swapMat(o => { const geo = o.geometry.parameters || {}; if (o.geometry.type === 'PlaneGeometry' && geo.width === 120) return stdM(null, sandT(), .95); return null; });
    if (g.userData.sea) { const sea = g.userData.sea; sea.geometry = new THREE.PlaneGeometry(200, 80, 120, 40); sea.position.y = .25; sea.material = new THREE.MeshPhysicalMaterial({ color: night ? 0x123060 : 0x1278c0, roughness: .55, clearcoat: 0, envMapIntensity: .2, fog: false, transparent: true, opacity: .96 });
      sea.material.onBeforeCompile = sh => { sh.uniforms.uWind = windU; sh.vertexShader = 'uniform float uWind;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed.z += sin(position.x * .35 + uWind * 1.3) * .04 + sin(position.y * .5 + uWind * 1.7) * .03;');
        sh.fragmentShader = sh.fragmentShader.replace('#include <dithering_fragment>', '#include <dithering_fragment>\n'); }; sea.material.customProgramCacheKey = () => 'sea';
      const foam = new THREE.Mesh(new THREE.PlaneGeometry(200, .5), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .7 })); foam.rotation.x = -Math.PI / 2; foam.position.set(0, .28, -4.1); g.add(foam); g.userData.foam = foam; }
    const palm = g.children.find(o => o.isGroup && o.position.x === 5.5); if (palm) { palm.children.filter(c => c.geometry && c.geometry.type === 'SphereGeometry').forEach(c => c.visible = false); const pts = [];
      for (let k = 0; k < 7; k++) { const a = k / 7 * Math.PI * 2, cv = new THREE.QuadraticBezierCurve3(new THREE.Vector3(.5, 3.9, 0), new THREE.Vector3(.5 + Math.cos(a) * 1, 4.3, Math.sin(a) * 1), new THREE.Vector3(.5 + Math.cos(a) * 1.9, 3.3, Math.sin(a) * 1.9));
        for (let q = 0; q < 34; q++) { const t = q / 34, p = cv.getPoint(t), tg = cv.getTangent(t), sd = new THREE.Vector3(-Math.sin(a), 0, Math.cos(a)); for (const s2 of [-1, 1]) pts.push([p.clone(), sd.clone().multiplyScalar(s2).add(tg.clone().multiplyScalar(.35)).add(new THREE.Vector3(0, -.45, 0)).normalize()]); } }
      leafCloud(palm, pts, ['#3f9a3a', '#4fae45', '#358a32'], .42, true); for (let k = 0; k < 3; k++) { const cn = new THREE.Mesh(G.sph(.13, 14, 10), stdM('#6b4a2a', null, .6)); cn.position.set(.5 + Math.cos(k * 2) * .18, 3.75, Math.sin(k * 2) * .18); palm.add(cn); } }
    placeProp(g, 'bucket', -2.4, 0, -.9, 1.3, .4, { color: '#ff8a3d' }); placeProp(g, 'shovel', -2.0, 0, -.7, 1.3, -.6, { color: '#3d8fe0' }); placeProp(g, 'ball', 2.8, 0, -1.4, 1.6, 0);
    const sc = placeProp(g, 'castle', -6, 0, -1.6, .55, .3, { color: '#e8c88a' }); sc.traverse(o => { if (o.isMesh && o.material && o.material.map) o.material = stdM('#e2c584', sandT(), .95); });
    const tw = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 2), stdM(null, stripesT(['#3d8fe0', '#ffffff', '#ffd23f', '#ffffff'], true), .9)); tw.rotation.set(-Math.PI / 2, 0, .3); tw.position.set(-4.3, .015, 1.2); tw.receiveShadow = true; g.add(tw);
    for (let k = 0; k < 3; k++) { const st = placeProp(g, 'star', -1 + k * 3.7, 0, 1.5 + k * .3, .5, k); st.rotation.x = -Math.PI / 2; st.position.y = .02; st.traverse(o => { if (o.isMesh) o.material = stdM('#ff8a3d', null, .6); }); } }
  if (type === 'room' || type === 'kitchen') {
    const kit = type === 'kitchen';
    swapMat(o => { const geo = o.geometry.parameters || {}; if (o.geometry.type === 'PlaneGeometry' && geo.width === 30 && geo.height === 20) return stdM(null, parquetT(kit ? '#d8c4a0' : '#b8784a'), .7);
      if (o.geometry.type === 'PlaneGeometry' && geo.height === 6) return stdM(null, kit ? tilesT('#f3efe6', 8) : wallpaperT((spec.opts && spec.opts.wall) || '#f2dcb8'), .9); return null; });
    if (!kit) { furnitureHQ(g, false); const lamp = new THREE.Group(); lamp.position.set(6.8, 0, -2.6); g.add(lamp); const pole = new THREE.Mesh(G.cyl(.025, .025, 1.7, 10), stdM('#3a3a3a', null, .3)); pole.position.y = .85; lamp.add(pole); const base = new THREE.Mesh(G.cyl(.22, .25, .05, 20), stdM('#3a3a3a', null, .3)); lamp.add(base);
        const shade = new THREE.Mesh(new THREE.CylinderGeometry(.18, .32, .36, 24, 1, true), new THREE.MeshStandardMaterial({ color: '#fff0d0', emissive: '#ffd890', emissiveIntensity: night || time === 'evening' ? 1.2 : .25, side: THREE.DoubleSide })); shade.position.y = 1.8; lamp.add(shade);
        if (night || time === 'evening') { const pl = new THREE.PointLight(0xffd8a0, 4, 7, 1.5); pl.position.y = 1.7; lamp.add(pl); }
      for (const [x, y, c] of [[-1.8, 2.6, '#ff8a3d'], [-.6, 2.3, '#3d8fe0'], [4.6, 2.7, '#5fbf4a']]) { const fr = new THREE.Mesh(new THREE.BoxGeometry(.7, .55, .05), stdM('#8a5a3a', null, .5)); fr.position.set(x, y, -3.55); g.add(fr); const pic = new THREE.Mesh(new THREE.PlaneGeometry(.58, .43), stdM(null, ctex('pic' + c, 128, 96, (q) => { q.fillStyle = '#cfeaff'; q.fillRect(0, 0, 128, 96); q.fillStyle = '#7cc06a'; q.beginPath(); q.ellipse(64, 96, 90, 34, 0, 0, 7); q.fill(); q.fillStyle = c; q.beginPath(); q.arc(96, 26, 13, 0, 7); q.fill(); q.fillStyle = '#3f8a3e'; q.beginPath(); q.arc(36, 56, 16, 0, 7); q.fill(); }))); pic.position.set(x, y, -3.52); g.add(pic); }
      placeProp(g, 'teddy', 5.6, .55, -2.6, 1.3, -.3); placeProp(g, 'car', -2.5, 0, 1.6, 1.4, .8, { color: '#e8344e' }); placeProp(g, 'ball', 2.2, 0, 1.9, 1.1, 0); placeProp(g, 'book', -3.6, 0, 2.2, 1.4, .5, { color: '#ffd23f' });
      g.traverse(o => { if (o.isMesh && o.geometry.type === 'CylinderGeometry' && (o.geometry.parameters.radiusTop === 2.2)) o.material = stdM(null, rugT('#4e7fc9', '#ffd23f'), .95); }); }
    else { furnitureHQ(g, true); for (const [x, z] of [[2.8, -1.4], [5.2, -1.4]]) { if (global.MKSculpt) { const w = '#c88a55', pr = [rb(0, .48, 0, .25, .035, .25, .02, w), rb(0, .78, .22, .25, .27, .03, .025, w, .02)]; for (const [lx, lz] of [[-.2, -.2], [.2, -.2], [-.2, .2], [.2, .2]]) pr.push(cy(lx, .23, lz, .022, .028, .46, .01, w, .02)); const m = sculptStatic(pr, 56, .3); if (m) { m.position.set(x, 0, z + .9); g.add(m); } continue; } const ch = new THREE.Group(); ch.position.set(x, 0, z + .9); g.add(ch); const seat = new THREE.Mesh(new THREE.BoxGeometry(.5, .06, .5), stdM(null, grainTex('#c88a55'))); seat.position.y = .48; ch.add(seat); const bk = new THREE.Mesh(new THREE.BoxGeometry(.5, .5, .06), stdM(null, grainTex('#c88a55'))); bk.position.set(0, .75, .22); ch.add(bk); for (const [lx, lz] of [[-.2, -.2], [.2, -.2], [-.2, .2], [.2, .2]]) { const lg = new THREE.Mesh(G.cyl(.025, .025, .48, 8), stdM('#8a5a3a')); lg.position.set(lx, .24, lz); ch.add(lg); } ch.traverse(o => { if (o.isMesh) o.castShadow = true; }); }
      const cloth = new THREE.Mesh(G.cyl(.95, .98, .06, 32), stdM(null, plaidT('#e8344e'), .9)); cloth.position.set(4, .8, -1.4); g.add(cloth); placeProp(g, 'basket', 4, .83, -1.4, 1.1, 0); placeProp(g, 'cup', 4.5, .83, -1.1, 1, .5); placeProp(g, 'pie', 3.4, .83, -1.2, .8, 0);
      for (let k = 0; k < 5; k++) { const hd = new THREE.Mesh(G.box(.2, .03, .03), stdM('#c8c8c8', null, .2)); hd.material.metalness = .8; hd.position.set(-5.8 + k * 1, .75, -2.63); g.add(hd); }
      const stove = new THREE.Group(); stove.position.set(-1.2, .99, -3.1); g.add(stove); for (const [x, z] of [[-.25, -.15], [.25, -.15], [-.25, .2], [.25, .2]]) { const bn = new THREE.Mesh(G.cyl(.14, .14, .02, 20), stdM('#2a2a2a', null, .4)); bn.position.set(x, .02, z); stove.add(bn); }
      const pot = placeProp(stove, 'bucket', -.25, .03, -.15, 1, 0, { color: '#c8c8c8' }); pot.traverse(o => { if (o.isMesh) { o.material = stdM('#d8d8de', null, .25); o.material.metalness = .9; } });
      const mg = [['#e8344e', 5.1, 1.6], ['#ffd23f', 5.4, 1.3], ['#3d8fe0', 5.2, 1.0]]; for (const [c, x, y] of mg) { const m = new THREE.Mesh(G.sph(.05, 10, 8), stdM(c, null, .4)); m.position.set(x, y, -2.53); g.add(m); }
      const fh = new THREE.Mesh(G.box(.04, .6, .05), stdM('#c8c8c8', null, .2)); fh.position.set(4.85, 1.35, -2.52); g.add(fh); } }
  if (type === 'winter') { swapMat(o => { const geo = o.geometry.parameters || {}; if (o.geometry.type === 'PlaneGeometry' && geo.width === 120) return new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: snowT(), roughness: .7, sheen: 1, sheenColor: new THREE.Color('#dfefff') }); return null; });
    for (let k = 0; k < 9; k++) { const d = new THREE.Mesh(G.sph(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: snowT(), roughness: .7, sheen: 1, sheenColor: new THREE.Color('#dfefff') })); const x = (r() - .5) * 22; if (Math.abs(x) < 4) continue; d.position.set(x, -.05, -2.5 - r() * 6); d.scale.set(1 + r() * 1.5, .25 + r() * .3, .8 + r()); d.receiveShadow = true; g.add(d); }
    const sled = new THREE.Group(); sled.position.set(-4.5, 0, .8); sled.rotation.y = .6; g.add(sled); for (const z of [-.18, .18]) { const run = new THREE.Mesh(new THREE.TorusGeometry(.1, .015, 6, 16, Math.PI / 2), stdM('#c8c8c8', null, .3)); run.position.set(.45, .1, z); run.rotation.z = -Math.PI / 2; sled.add(run); const rl = new THREE.Mesh(G.box(.9, .02, .03), stdM('#c8c8c8', null, .3)); rl.position.set(0, .01, z); sled.add(rl); } for (let k = 0; k < 5; k++) { const sl = new THREE.Mesh(G.box(.14, .03, .46), stdM('#e8344e', null, .6)); sl.position.set(-.36 + k * .18, .14, 0); sled.add(sl); } }
  if (type === 'space') { swapMat(o => { const geo = o.geometry.parameters || {}; if (o.geometry.type === 'PlaneGeometry' && geo.width === 120) return stdM(null, moonGroundT(), .95); if (o.geometry.type === 'CylinderGeometry' && o.position.y < .1 && o.position.y > 0) return stdM('#8e8e9a', null, .95); return null; });
    const earth = new THREE.Mesh(G.sph(3, 40, 30), new THREE.MeshBasicMaterial({ map: ctex('earth', 256, 128, (q) => { q.fillStyle = '#2f6fd0'; q.fillRect(0, 0, 256, 128); const rr = rng(3); q.fillStyle = '#4fae45'; for (let k = 0; k < 9; k++) { q.beginPath(); q.ellipse(rr() * 256, 20 + rr() * 88, 14 + rr() * 30, 8 + rr() * 18, rr() * 3, 0, 7); q.fill(); } q.fillStyle = 'rgba(255,255,255,.7)'; for (let k = 0; k < 14; k++) { q.beginPath(); q.ellipse(rr() * 256, rr() * 128, 10 + rr() * 26, 3 + rr() * 5, 0, 0, 7); q.fill(); } }) }));
    earth.position.set(-6, 24, -75); earth.material.toneMapped = false; g.add(earth); g.traverse(o => { if (o.isMesh && o.geometry.type === 'SphereGeometry' && o.geometry.parameters.radius === 2 && o.position.z === -55) o.visible = false; }); const fl = new THREE.Group(); fl.position.set(3.2, 0, -2.4); g.add(fl); const pole = new THREE.Mesh(G.cyl(.02, .02, 1.6, 8), stdM('#d8d8d8', null, .3)); pole.position.y = .8; fl.add(pole); const fg = new THREE.Mesh(new THREE.PlaneGeometry(.6, .4), stdM('#e8344e', null, .7)); fg.material.side = THREE.DoubleSide; fg.position.set(.31, 1.38, 0); fl.add(fg); }
  g.traverse(o => { if (o.isMesh && o.castShadow === undefined) o.castShadow = true; });
}
// ================= места «как в кино» (луг, двор, площадка, зима, пляж, улица, космос, комната, кухня) =================
// Как лес: небо — живой купол (облака, солнце, луна, звёзды), воздух — дымка, в которой тает дальний план (холмы, рощи, дома),
// у каждого места свой свет (тёплое солнце + холодное небо + контровой), свой цвет кадра и отражения от своего неба.
const CINE_TYPES = new Set(['meadow', 'yard', 'playground', 'winter', 'beach', 'street', 'space', 'room', 'kitchen']);
const isCine = (spec) => !!(MK3D.hq && CINE_BUILD[spec.type || 'meadow']);
function skyP(type, time) { const night = time === 'night', eve = time === 'evening';
  if (type === 'space') return { zen: '#020208', mid: '#07061a', hor: '#140f33', gnd: '#060610', midY: .3, sun: [.62, .3, -.72], sunC: '#fff3e0', sunR: .02, haze: .25, cloud: 0, night: 1, stars: 1.7, milky: 1.2, nebula: 1, fog: ['#140f33', .004] };
  let p;
  if (night) p = { zen: '#030820', mid: '#0b1840', hor: '#22366a', gnd: '#0b1328', midY: .32, sun: [-.5, .2, -.84], sunC: '#e8eeff', sunR: .022, moon: 1, haze: .6, cloud: .2, cloudL: '#34467a', cloudD: '#121a38', night: 1, stars: 1.4, milky: .6, fog: ['#1a2a56', .011] };
  else if (eve) p = { zen: '#4a4c9c', mid: '#e8907a', hor: '#ffc88a', gnd: '#6a5450', midY: .3, sun: [.26, .1, -.96], sunC: '#ffb860', sunR: .038, haze: 1.5, cloud: .36, cloudL: '#ffd8b0', cloudD: '#8a5a80', night: 0, fog: ['#e2b8a4', .0052] };
  else p = { zen: '#2a78d8', mid: '#74b2ec', hor: '#d0e6f4', gnd: '#a8b8a0', midY: .28, sun: [.4, .62, -.68], sunC: '#fff2d6', sunR: .022, haze: .85, cloud: .44, cloudL: '#ffffff', cloudD: '#a4b8d0', night: 0, fog: ['#c6def0', .0072] };
  if (type === 'winter' && !night && !eve) Object.assign(p, { zen: '#4f8fd8', mid: '#a6c8ec', hor: '#eef4f8', cloud: .3, fog: ['#e2ecf6', .0095], sun: [.55, .32, -.77], sunC: '#fff0d8' });
  if (type === 'winter' && eve) Object.assign(p, { mid: '#d88aa8', hor: '#ffc89a', fog: ['#f0c0b0', .0095] });
  if (type === 'beach' && !night && !eve) Object.assign(p, { zen: '#1f74d8', mid: '#5fb0f0', hor: '#cdeefa', cloud: .34, fog: ['#c4e6f6', .0055] });
  if (type === 'beach' && eve) Object.assign(p, { sun: [-.42, .07, -.9], sunR: .045, fog: ['#f0b090', .006] });
  return p; }
const SKY_FS = `uniform vec3 uZen, uMid, uHor, uGnd, uSun, uSunC, uCloudL, uCloudD; uniform float uMidY, uSunR, uHaze, uCloud, uNight, uStars, uMilky, uNebula, uMoon, uT; varying vec3 vDir;
float sh2(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float svn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(sh2(i), sh2(i + vec2(1., 0.)), f.x), mix(sh2(i + vec2(0., 1.)), sh2(i + vec2(1., 1.)), f.x), f.y); }
float sfbm(vec2 p){ float s = 0., a = .5; for (int i = 0; i < 5; i++) { s += a * svn(p); p = mat2(1.6, 1.2, -1.2, 1.6) * p + vec2(3.1, 1.7); a *= .5; } return s; }
float sh3(vec3 p){ return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }
void main(){
  vec3 d = normalize(vDir); float y = d.y;
  vec3 c = mix(mix(uHor, uMid, smoothstep(0., uMidY, y)), uZen, smoothstep(uMidY, 1., y));
  c = mix(c, uGnd, smoothstep(0., -.1, y));
  float mu = dot(d, uSun), mup = max(mu, 0.);
  c += uSunC * (pow(mup, 7.) * .3 * uHaze + pow(mup, 60.) * .45 * uHaze + exp(-abs(y) * 9.) * pow(mup, 3.) * .25 * uHaze);
  float cov = 0.;
  if (uCloud > 0. && y > 0.) {
    vec2 uv = d.xz / (y + .1) * .5 + vec2(uT * .008, uT * .003);
    vec2 w = vec2(sfbm(uv * .8 + 3.1), sfbm(uv * .8 + 7.7));
    float n = sfbm(uv * 1.1 + w * 1.3);
    float n2 = sfbm(uv * 1.1 + w * 1.3 + uSun.xz * .1 + vec2(0., .04));
    cov = smoothstep(1. - uCloud, 1.2 - uCloud, n) * smoothstep(0., .14, y);
    float lit = clamp(.5 + (n - n2) * 4.5, 0., 1.);
    vec3 cc = mix(uCloudD, uCloudL, lit) * (1. + .25 * smoothstep(.0, .5, n - (1. - uCloud)));
    cc += uSunC * pow(mup, 5.) * .55 * (1. - smoothstep(.0, .25, n - (1. - uCloud)));
    c = mix(c, cc, cov * .94);
  }
  float disk = smoothstep(cos(uSunR), cos(uSunR * .82), mu);
  if (uMoon > 0.) { vec3 tt = normalize(cross(uSun, vec3(0., 1., 0.))), bb = cross(tt, uSun); vec2 q = vec2(dot(d, tt), dot(d, bb)) / uSunR;
    float cr = .82 + .18 * svn(q * 3.5 + 2.) - .12 * smoothstep(.3, .8, svn(q * 1.6 + 7.)); c += uSunC * disk * 1.6 * cr * (1. - cov * .8) + uSunC * pow(mup, 400.) * .5 + uSunC * pow(mup, 25.) * .07; }
  else c += uSunC * disk * 7. * (1. - cov * .92);
  if (uNight > 0.) {
    float band = exp(-pow(dot(d, normalize(vec3(.35, .5, .79))), 2.) * 9.);
    float mw = band * (.55 + .45 * sfbm(d.xy * 7. + d.z * 3.)) * uMilky * smoothstep(-.02, .2, y);
    c += vec3(.16, .12, .28) * mw * .55 + vec3(.05, .1, .2) * mw * sfbm(d.zx * 13.) * .6;
    if (uNebula > 0.) { float nb = sfbm(d.xy * 3. + vec2(d.z * 2., 1.3)); c += vec3(.35, .08, .4) * smoothstep(.45, .85, nb) * .25 * uNebula * smoothstep(0., .3, y) + vec3(.05, .25, .35) * smoothstep(.5, .9, sfbm(d.zy * 2.6 + 4.)) * .18 * uNebula * smoothstep(0., .3, y); }
    vec3 sp = d * 260.; vec3 cl = floor(sp); float hs = sh3(cl); vec3 f = fract(sp) - .5;
    float thr = .982 - band * .02 * uMilky;
    float tw = .7 + .3 * sin(uT * (2. + hs * 5.) + hs * 40.);
    float st = step(thr, hs) * smoothstep(.32, .04, length(f)) * (.5 + 2.2 * pow(fract(hs * 91.7), 5.)) * tw;
    c += mix(vec3(.75, .85, 1.), vec3(1., .9, .75), fract(hs * 33.1)) * st * uStars * (1. - cov) * smoothstep(-.02, .08, y) * 1.8;
  }
  gl_FragColor = vec4(c, 1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
function skyDome(p) { const V = (a) => new THREE.Vector3(...a).normalize();
  const u = { uZen: { value: col(p.zen) }, uMid: { value: col(p.mid) }, uHor: { value: col(p.hor) }, uGnd: { value: col(p.gnd) }, uSun: { value: V(p.sun) }, uSunC: { value: col(p.sunC) }, uCloudL: { value: col(p.cloudL || '#ffffff') }, uCloudD: { value: col(p.cloudD || '#999999') },
    uMidY: { value: p.midY }, uSunR: { value: p.sunR }, uHaze: { value: p.haze }, uCloud: { value: p.cloud || 0 }, uNight: { value: p.night || 0 }, uStars: { value: p.stars || 1 }, uMilky: { value: p.milky || 0 }, uNebula: { value: p.nebula || 0 }, uMoon: { value: p.moon || 0 }, uT: windU };
  const m = new THREE.ShaderMaterial({ uniforms: u, vertexShader: 'varying vec3 vDir; void main(){ vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }', fragmentShader: SKY_FS, side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false });
  const s = new THREE.Mesh(new THREE.SphereGeometry(165, 64, 32), m); s.renderOrder = -1000; s.frustumCulled = false; s.castShadow = false; s.receiveShadow = false; s.userData.keep = true; s.userData.sky = true; return s; }
function cineEnv(key, p, ground) { const k = 'cenv' + key; if (envC[k]) return envC[k];
  const cv = canvasTex(512, 256, (g) => { g.scale(2, 2); const gr = g.createLinearGradient(0, 0, 0, 64); gr.addColorStop(0, p.zen); gr.addColorStop(.55, p.mid); gr.addColorStop(1, p.hor); g.fillStyle = gr; g.fillRect(0, 0, 256, 64);
    const g2 = g.createLinearGradient(0, 64, 0, 128); g2.addColorStop(0, p.hor); g2.addColorStop(.12, ground); g2.addColorStop(1, shadeC(ground, .55)); g.fillStyle = g2; g.fillRect(0, 64, 256, 64);
    const s = new THREE.Vector3(...p.sun).normalize(), u = (Math.atan2(s.z, s.x) / (2 * Math.PI) + .5) * 256, v = (.5 - Math.asin(s.y) / Math.PI) * 128;
    if (!p.noSpot) { const sp = g.createRadialGradient(u, v, 1, u, v, p.night ? 10 : 26); sp.addColorStop(0, p.sunC); sp.addColorStop(1, 'rgba(255,255,255,0)'); g.globalAlpha = p.night ? .5 : .9; g.fillStyle = sp; g.fillRect(0, 0, 256, 128); g.globalAlpha = 1; } });
  cv.mapping = THREE.EquirectangularReflectionMapping; const pm = new THREE.PMREMGenerator(R); const t = pm.fromEquirectangular(cv).texture; pm.dispose(); cv.dispose(); return (envC[k] = t); }
// свет места: hs/hg — небо и земля рассеянного, sc/si/sp — солнце (ключевой), rc/ri — контровой, ei — сила отражений неба
function lightCine(L) { hemi.color.set(L.hs); hemi.groundColor.set(L.hg); hemi.intensity = L.hi; sun.color.set(L.sc); sun.intensity = L.si; sun.position.set(...L.sp);
  if (rim) { rim.visible = true; rim.color.set(L.rc); rim.intensity = L.ri; } const sc = sun.shadow.camera; Object.assign(sc, L.box || { left: -12, right: 12, top: 10, bottom: -7 }); sc.updateProjectionMatrix(); scene.environmentIntensity = L.ei != null ? L.ei : .45; }
function outdoorLight(type, time) { const night = time === 'night', eve = time === 'evening';
  if (type === 'space') return { hs: '#c8ccff', hg: '#6a6278', hi: .5, sc: '#fff8f0', si: 3.4, sp: [7, 6, 5], rc: '#9fb4ff', ri: 2.2, ei: .35 };
  if (night) return { hs: '#9db4ff', hg: '#2c3a58', hi: .62, sc: '#c4d4ff', si: 2.3, sp: [-4, 9, 6], rc: '#9fc0ff', ri: 2.3, rp: [-5, 4, -6], ei: .5 };
  if (eve) return { hs: '#8c94e0', hg: '#6a5a50', hi: .5, sc: '#ffd2a0', si: 4.0, sp: [8, 3.4, 2.5], rc: '#ffc080', ri: 2.8, rp: [3, 2.5, -7], ei: .3 };
  if (type === 'winter') return { hs: '#cfe2ff', hg: '#c8d6e8', hi: .62, sc: '#fff0dc', si: 2.9, sp: [6, 6, 6], rc: '#fff2e0', ri: 1.5, ei: .55 };
  if (type === 'beach') return { hs: '#cfeaff', hg: '#e8d4a8', hi: .55, sc: '#fff4e0', si: 3.2, sp: [4, 9, 6], rc: '#fff8ec', ri: 1.4, ei: .5 };
  return { hs: '#c8e2ff', hg: '#5f7a40', hi: .46, sc: '#fff0d2', si: 3.6, sp: [5, 8.5, 6], rc: '#fff4e6', ri: 1.4, ei: .45 }; }
// небо и воздух места
function cineSky(g, type, time, ground) { const p = skyP(type, time), rain = g.userData.weather0 === 'rain' && type !== 'space';
  if (rain) Object.assign(p, time === 'night' ? { cloud: .9, cloudL: '#2a3450', cloudD: '#141a2c', stars: 0, milky: 0, moon: 0, sunC: '#000000', haze: 0, fog: ['#1a2236', p.fog[1] * 1.8] } : { zen: '#6a7686', mid: '#8a94a2', hor: '#b4bcc4', cloud: .92, cloudL: '#c8ccd4', cloudD: '#6a707c', haze: .1, sunC: '#d8dce0', sunR: .0001, fog: ['#a2acb6', p.fog[1] * 2.2] }); if (type !== 'room' && type !== 'kitchen') { const dm = skyDome(p); g.add(dm); if (g.userData.wxRain && !rain) { g.userData.skyU = dm.material.uniforms; g.userData.rainP = time === 'night' ? { cloud: .9, cloudL: '#2a3450', cloudD: '#141a2c', stars: 0, moon: 0, sunC: '#000000', haze: 0, fog: '#1a2236' } : { zen: '#6a7686', mid: '#8a94a2', hor: '#b4bcc4', cloud: .92, cloudL: '#c8ccd4', cloudD: '#6a707c', haze: .1, sunC: '#d8dce0', sunR: .0001, fog: '#a2acb6' }; } }   // дождь пойдёт посреди сцены — небо затянет постепенно
  const fog = p.fog.length > 2 ? new THREE.Fog(col(p.fog[0]), p.fog[1], p.fog[2]) : new THREE.FogExp2(col(p.fog[0]), p.fog[1]); const env = cineEnv(type + time, p, ground || '#7a8a5a');
  const s = new THREE.Vector3(...p.sun).normalize();
  const lt = outdoorLight(type, time);
  g.userData.cine = { p, fog, bg: col(p.hor), env, sunDir: s, light: lt, rain, grade: time === 'night' ? 'night' : time === 'evening' ? 'evening' : 'day', rays: time === 'night' ? 0 : .3, rayCol: time === 'evening' ? new THREE.Vector3(1, .74, .5) : new THREE.Vector3(1, .95, .84) };
  return g.userData.cine; }
// ---------- земля: рельеф (плоско там, где стоят герои) с цветом по вершинам и мелким рисунком ----------
function detailTex(seed, a, b) { const k = 'det' + seed + a + b; if (envC[k]) return envC[k]; const r = rng(seed); const t = canvasTex(512, 512, (g) => { g.fillStyle = '#c8c8c8'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 2600; i++) { const x = r() * 512, y = r() * 512, rr = 2 + r() * 14, ry = rr * (.4 + r() * .6), rot = r() * 3; g.fillStyle = r() < .5 ? `rgba(0,0,0,${a})` : `rgba(255,255,255,${b})`; // бесшовно: пятно у края рисуется и с другой стороны
    for (const ox of [0, -512, 512]) for (const oy of [0, -512, 512]) { if ((ox && Math.abs(x + ox - 256) > 256 + rr) || (oy && Math.abs(y + oy - 256) > 256 + rr)) continue; g.beginPath(); g.ellipse(x + ox, y + oy, rr, ry, rot, 0, 7); g.fill(); } }
  for (let i = 0; i < 9000; i++) { g.fillStyle = r() < .5 ? 'rgba(0,0,0,.12)' : 'rgba(255,255,255,.12)'; g.fillRect(r() * 512, r() * 512, 1 + r() * 2, 1 + r() * 2); } });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(40, 40); t.anisotropy = 8; return (envC[k] = t); }
function terrain(g, o) { // o: {w, d, cx, cz, sx, sz, h(x,z), c(x,z,y,out:Color), map, rough, sheen}
  const geo = new THREE.PlaneGeometry(o.w, o.d, o.sx, o.sz); geo.rotateX(-Math.PI / 2); const p = geo.attributes.position, C = new Float32Array(p.count * 3), cc = new THREE.Color();
  for (let i = 0; i < p.count; i++) { const x = p.getX(i) + (o.cx || 0), z = p.getZ(i) + (o.cz || 0), y = o.h(x, z); p.setXYZ(i, x, y, z); o.c(x, z, y, cc); C[i * 3] = cc.r; C[i * 3 + 1] = cc.g; C[i * 3 + 2] = cc.b; }
  geo.setAttribute('color', new THREE.BufferAttribute(C, 3)); geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, o.mat || new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, map: o.map || null, roughness: o.rough || .95, metalness: 0 })); m.receiveShadow = true; m.castShadow = false; m.userData.keep = true; g.add(m); return m; }
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const fbm2 = (x, z, n) => { let s = 0, a = .5, f = 1; for (let i = 0; i < (n || 4); i++) { s += a * noise3(x * f, 0.37 * i, z * f); a *= .5; f *= 2.03; } return s; };
// ---------- дальний план: деревья-«облачка» (ствол + 4–6 пушистых шапок), ёлки, всё одной пачкой ----------
function blobTreeGeo(kind) { const k = 'btg' + kind; if (envC[k]) return envC[k]; const parts = [], r = rng(kind === 'fir' ? 31 : 17);
  const addG = (geo, colTop, colBot, ao) => { geo.computeVertexNormals(); const p = geo.attributes.position, C = new Float32Array(p.count * 3), a = new THREE.Color(colTop), b = new THREE.Color(colBot); geo.computeBoundingBox(); const y0 = geo.boundingBox.min.y, y1 = geo.boundingBox.max.y;
    for (let i = 0; i < p.count; i++) { const t = (p.getY(i) - y0) / Math.max(1e-3, y1 - y0), q = b.clone().lerp(a, Math.pow(t, ao || 1)); C[i * 3] = q.r; C[i * 3 + 1] = q.g; C[i * 3 + 2] = q.b; } geo.setAttribute('color', new THREE.BufferAttribute(C, 3)); parts.push(geo); };
  const lump = (x, y, z, R) => { const s = new THREE.SphereGeometry(R, 14, 9), p = s.attributes.position, v = new THREE.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const n = noise3(v.x / R * 2.2 + x * 3, v.y / R * 2.2, v.z / R * 2.2) * .28 + noise3(v.x / R * 6 + 1, v.y / R * 6, v.z / R * 6) * .1; v.multiplyScalar(.86 + n); if (v.y < -R * .45) v.y = -R * .45 + (v.y + R * .45) * .4; p.setXYZ(i, v.x + x, v.y + y, v.z + z); } return s; };
  if (kind === 'fir') { const tr = new THREE.CylinderGeometry(.07, .12, 1, 6); tr.translate(0, .5, 0); addG(tr, '#5a3f2a', '#3a2818');
    for (let i = 0; i < 5; i++) { const R = .95 - i * .17, y = .55 + i * .55; const c = new THREE.ConeGeometry(R, 1.05, 10, 2); const p = c.attributes.position, v = new THREE.Vector3(); for (let j = 0; j < p.count; j++) { v.fromBufferAttribute(p, j); const a = Math.atan2(v.z, v.x); const k = v.y < -.4 ? 1 + .14 * Math.sin(a * 7 + i) : 1; p.setXYZ(j, v.x * k, v.y + y + .52, v.z * k); } addG(c, '#ffffff', '#6a7a6a', 1.6); } }
  else { const tr = new THREE.CylinderGeometry(.09, .16, 1.5, 6); tr.translate(0, .75, 0); addG(tr, '#5a4030', '#3a2a1c');
    const L = [[0, 2.05, 0, .95], [-.6, 1.75, .15, .72], [.62, 1.8, -.1, .74], [.1, 2.6, .05, .7], [-.2, 1.9, -.5, .6], [.25, 1.85, .5, .62]]; for (const [x, y, z, R] of L) addG(lump(x, y, z, R), '#ffffff', '#5d6a58', 1.3); }
  return (envC[k] = mergeGeos(parts)); }
function mergeGeos(list) { const L = list.map(g0 => g0.index ? g0.toNonIndexed() : g0); let n = 0; for (const g of L) n += g.attributes.position.count; const P = new Float32Array(n * 3), N = new Float32Array(n * 3), C = new Float32Array(n * 3); let o = 0;
  for (const g of L) { P.set(g.attributes.position.array, o * 3); N.set(g.attributes.normal.array, o * 3); if (g.attributes.color) C.set(g.attributes.color.array, o * 3); else C.fill(1, o * 3, (o + g.attributes.position.count) * 3); o += g.attributes.position.count; }
  const m = new THREE.BufferGeometry(); m.setAttribute('position', new THREE.BufferAttribute(P, 3)); m.setAttribute('normal', new THREE.BufferAttribute(N, 3)); m.setAttribute('color', new THREE.BufferAttribute(C, 3)); return m; }
// pts: [x, y, z, scale, colorHex, rotY]
function blobTrees(g, pts, kind, rough) { if (!pts.length) return null; const im = new THREE.InstancedMesh(blobTreeGeo(kind), new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, roughness: rough || .9, metalness: 0, envMapIntensity: .35 }), pts.length);
  pts.forEach(([x, y, z, s, c, ry], i) => { _q.setFromEuler(new THREE.Euler(0, ry || 0, 0)); _v.set(x, y, z); _s.set(s, s * (kind === 'fir' ? 1.15 : 1), s); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(c)); });
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = true; im.receiveShadow = true; im.userData.keep = true; g.add(im); return im; }
// ---------- полевые цветы сугробами: ромашки, лютики, клевер, васильки, маки ----------
function flowerGeos() { if (envC.fgeo) return envC.fgeo; const star = (n, inner, pw) => { const sh = new THREE.Shape(); for (let i = 0; i <= 96; i++) { const a = i / 96 * Math.PI * 2, rr = inner + (1 - inner) * Math.pow(Math.abs(Math.cos(a * n / 2)), pw); const x = Math.cos(a) * rr, y = Math.sin(a) * rr; i ? sh.lineTo(x, y) : sh.moveTo(x, y); }
    const g = new THREE.ShapeGeometry(sh, 1); g.rotateX(-Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const d = Math.hypot(p.getX(i), p.getZ(i)); p.setY(i, d * d * .22 - d * .05); } g.computeVertexNormals(); return g; };
  const cup = new THREE.SphereGeometry(1, 12, 6, 0, Math.PI * 2, Math.PI * .45, Math.PI * .55); cup.scale(1, .8, 1); cup.translate(0, .8, 0);
  const ball = new THREE.SphereGeometry(1, 7, 5); { const p = ball.attributes.position, v = new THREE.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); v.multiplyScalar(1 + noise3(v.x * 5, v.y * 5, v.z * 5) * .25); p.setXYZ(i, v.x, v.y * 1.15, v.z); } ball.computeVertexNormals(); }
  // лютик: пять круглых лепестков чашечкой (было — гладкая полусфера, сверху как жёлтая монетка)
  const butter = (() => { const sh = new THREE.Shape(); for (let i = 0; i <= 150; i++) { const a = i / 150 * Math.PI * 2, c = Math.abs(Math.cos(a * 2.5)), rr = .16 + .84 * Math.pow(c, .55); const x = Math.cos(a) * rr, y = Math.sin(a) * rr; i ? sh.lineTo(x, y) : sh.moveTo(x, y); }
    const g = new THREE.ShapeGeometry(sh, 2); g.rotateX(-Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const d = Math.hypot(p.getX(i), p.getZ(i)); p.setY(i, d * d * .55); } g.computeVertexNormals(); return g; })();
  // клевер: шарик из узких лепестков-трубочек, к кончикам светлее (было — бугристый шарик-«ягода»)
  const clover = (() => { const P = [], C = [], I = []; const N = 46, up = new THREE.Vector3(0, 1, 0), d = new THREE.Vector3(), t1 = new THREE.Vector3(), t2 = new THREE.Vector3();
    for (let k = 0; k < N; k++) { const yy = 1 - (k + .5) / N * 1.55, rr = Math.sqrt(Math.max(0, 1 - yy * yy)), a = k * 2.39996; d.set(Math.cos(a) * rr, yy, Math.sin(a) * rr).normalize();
      t1.crossVectors(d, Math.abs(d.y) > .9 ? new THREE.Vector3(1, 0, 0) : up).normalize(); t2.crossVectors(d, t1).normalize(); const L = .95 + .1 * Math.sin(k * 7.3), w = .16, b = P.length / 3;
      const base = d.clone().multiplyScalar(.15), tip = d.clone().multiplyScalar(L);
      for (const [v, sh] of [[base.clone().addScaledVector(t1, -w * .5), .45], [base.clone().addScaledVector(t1, w * .5), .45], [tip.clone().addScaledVector(t1, w * .35).addScaledVector(t2, .05), 1], [tip.clone().addScaledVector(t1, -w * .35).addScaledVector(t2, .05), 1]]) { P.push(v.x, v.y * .9 + .25, v.z); C.push(sh, sh, sh); }
      I.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeVertexNormals(); return g; })();
  return (envC.fgeo = { daisy: star(16, .12, 3), corn: star(9, .3, .6), poppy: star(4, .55, 1.4), cup, ball, butter, clover, eye: new THREE.SphereGeometry(1, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2) }); }
function wildflowers(g, r, o) { // o: {x0,x1,z0,z1,n, skip, h(x,z), mix:{daisy, butter, clover, corn, poppy}}
  const FG = flowerGeos(), types = [['daisy', '#ffffff', FG.daisy, .05], ['butter', '#ffd21a', FG.butter, .034], ['clover', '#d06ac8', FG.clover, .026], ['corn', '#5a86ff', FG.corn, .04], ['poppy', '#ff3a2a', FG.poppy, .05]];
  const per = {}; types.forEach(t => per[t[0]] = []); const stems = [];
  const w = o.mix || { daisy: 1, butter: .8, clover: .5, corn: .35, poppy: .12 }, tot = Object.values(w).reduce((a, b) => a + b, 0);
  for (let i = 0; i < o.n; i++) { const x = lerp(o.x0, o.x1, r()), z = lerp(o.z0, o.z1, r()); if (o.skip && o.skip(x, z)) continue;
    let pick = r() * tot, ty = 'daisy'; for (const k in w) { pick -= w[k]; if (pick <= 0) { ty = k; break; } }
    const drift = noise3(x * .22 + (ty.length * 3.1), ty.length, z * .22); if (drift < .42 + (ty === 'poppy' ? .1 : 0)) continue; // сугробами, а не ровным ковром
    const y = o.h ? o.h(x, z) : 0, hh = (ty === 'clover' ? .06 : .12) + r() * .1; per[ty].push([x, y, z, hh]); stems.push([x, y, z, hh]); }
  const stem = new THREE.InstancedMesh(new THREE.CylinderGeometry(.5, .5, 1, 4).translate(0, .5, 0), new THREE.MeshStandardMaterial({ color: '#4f8a34', roughness: .8 }), stems.length);
  stems.forEach(([x, y, z, h], i) => { _q.setFromEuler(new THREE.Euler((r() - .5) * .25, 0, (r() - .5) * .25)); _v.set(x, y, z); _s.set(.005, h, .005); _m4.compose(_v, _q, _s); stem.setMatrixAt(i, _m4); });
  stem.instanceMatrix.needsUpdate = true; stem.castShadow = false; stem.receiveShadow = true; stem.frustumCulled = false; stem.userData.keep = true; g.add(stem);
  for (const [ty, c, geo, sz] of types) { const L = per[ty]; if (!L.length) continue; const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ color: 0xffffff, side: THREE.DoubleSide, roughness: ty === 'butter' ? .3 : .6, vertexColors: !!geo.attributes.color, emissive: new THREE.Color(c).multiplyScalar(.08) }), L.length);
    const ctr = (ty === 'daisy' || ty === 'corn' || ty === 'poppy' || ty === 'butter') ? new THREE.InstancedMesh(FG.eye, new THREE.MeshStandardMaterial({ color: ty === 'poppy' ? '#1a1a1a' : ty === 'corn' ? '#2a2a6a' : ty === 'butter' ? '#b8a40e' : '#ffbe12', roughness: .6 }), L.length) : null;
    L.forEach(([x, y, z, h], i) => { const s = sz * (.75 + r() * .5); _v.set(x, y + h, z); _q.setFromEuler(new THREE.Euler(.3 + (r() - .5) * .5, r() * 6.28, (r() - .5) * .3)); _s.set(s, s, s); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4);
      im.setColorAt(i, _c.set(c).offsetHSL((r() - .5) * .03, 0, (r() - .5) * .08)); if (ctr) { _s.set(s * .26, s * .2, s * .26); _v.y += .004; _m4.compose(_v, _q, _s); ctr.setMatrixAt(i, _m4); } });
    for (const q of [im, ctr]) { if (!q) continue; q.instanceMatrix.needsUpdate = true; if (q.instanceColor) q.instanceColor.needsUpdate = true; q.castShadow = false; q.receiveShadow = true; q.frustumCulled = false; q.userData.keep = true; g.add(q); } } }
// ---------- светлячки / искры: светящиеся точки, мерцают ----------
function glowPoints(g, pts, c, size, mode) { const P = new Float32Array(pts.length * 3), S = new Float32Array(pts.length); pts.forEach((p, i) => { P[i * 3] = p[0]; P[i * 3 + 1] = p[1]; P[i * 3 + 2] = p[2]; S[i] = Math.random() * 100; });
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('aS', new THREE.BufferAttribute(S, 1));
  const m = new THREE.ShaderMaterial({ uniforms: { uT: windU, uC: { value: col(c) }, uSize: { value: size }, uMode: { value: mode || 0 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false,
    vertexShader: `uniform float uT, uSize, uMode; attribute float aS; varying float vA; void main(){ vec3 p = position; float sz = uSize; if (uMode < .5) { p += vec3(sin(uT * .6 + aS) * .35, sin(uT * .9 + aS * 1.7) * .18, cos(uT * .5 + aS * 2.3) * .3); vA = pow(.5 + .5 * sin(uT * 2.2 + aS * 3.1), 3.); }
      else if (uMode < 1.5) vA = pow(.5 + .5 * sin(uT * 3. + aS * 5.), 4.); else { float k = fract(uT * .12 + aS * .013); p += vec3(k * 1.6 + sin(uT * .5 + aS) * .2, k * 4., 0.); sz *= .6 + k * 1.8; vA = smoothstep(0., .15, k) * (1. - k); }
      vec4 mv = modelViewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * mv; gl_PointSize = sz * 300. / -mv.z; }`,
    fragmentShader: `uniform vec3 uC; uniform float uMode; varying float vA; void main(){ vec2 q = gl_PointCoord - .5; float d = length(q); float a = smoothstep(.5, .0, d); if (uMode > 1.5) { gl_FragColor = vec4(uC, a * vA * .45); return; } a = a * a; gl_FragColor = vec4(uC * (a * 2.5 + smoothstep(.12, .0, d) * 4.) * vA, 1.); }` });
  if (mode > 1.5) m.blending = THREE.NormalBlending;
  const pts3 = new THREE.Points(geo, m); pts3.frustumCulled = false; pts3.userData.keep = true; g.add(pts3); return pts3; }
// ---------- порхающие бабочки ----------
function wingTex(cl) { const k = 'wing' + cl; if (envC[k]) return envC[k];   // узор крыла: тёмный корень, цвет, жилки, тёмная кайма с белыми точками — читается с любой стороны
  const dk = new THREE.Color(cl).multiplyScalar(.55).getStyle(); return (envC[k] = canvasTex(128, 128, (x) => {
    const gr = x.createRadialGradient(4, 64, 4, 4, 64, 124); gr.addColorStop(0, dk); gr.addColorStop(.3, cl); gr.addColorStop(.78, cl); gr.addColorStop(.86, '#24180f'); gr.addColorStop(1, '#1a120c'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
    x.strokeStyle = 'rgba(36,24,15,.55)'; x.lineWidth = 2.2; for (let q = 0; q < 7; q++) { const a = -1.15 + q * .38; x.beginPath(); x.moveTo(4, 64); x.quadraticCurveTo(4 + Math.cos(a) * 60, 64 + Math.sin(a) * 52, 4 + Math.cos(a) * 128, 64 + Math.sin(a) * 128); x.stroke(); }
    x.fillStyle = '#fffaf0'; for (let q = 0; q < 10; q++) { const a = -1.25 + q * .27; x.beginPath(); x.arc(4 + Math.cos(a) * 112, 64 + Math.sin(a) * 112, 3.4, 0, 6.283); x.fill(); }
    x.fillStyle = 'rgba(255,250,235,.85)'; x.beginPath(); x.arc(70, 48, 7, 0, 6.283); x.fill(); })); }
function butterflies(g, r, n, area, cols) { const fl = []; const wingG = (() => { const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.bezierCurveTo(.25, .35, .55, .3, .5, .02); sh.bezierCurveTo(.48, -.18, .2, -.25, 0, 0); const wg = new THREE.ShapeGeometry(sh, 6);
    const p = wg.attributes.position, uv = wg.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / .56, (p.getY(i) + .28) / .64); uv.needsUpdate = true; return wg; })();
  for (let i = 0; i < n; i++) { const b = new THREE.Group(), cl = cols[i % cols.length]; const mt = new THREE.MeshStandardMaterial({ color: 0xffffff, map: wingTex(cl), side: THREE.DoubleSide, roughness: .5, emissive: new THREE.Color(cl).multiplyScalar(.12) });
    const L = new THREE.Mesh(wingG, mt), Rw = new THREE.Mesh(wingG, mt); Rw.scale.x = -1; const wl = new THREE.Group(), wr = new THREE.Group(); wl.add(L); wr.add(Rw); wl.rotation.x = -Math.PI / 2; wr.rotation.x = -Math.PI / 2;
    const body = new THREE.Mesh(G.cap(.012, .06, 4, 6), stdM('#3a2a20')); body.rotation.x = Math.PI / 2; b.add(wl, wr, body); b.scale.setScalar(.26); g.add(b);
    fl.push({ b, wl, wr, x: lerp(area[0], area[1], r()), z: lerp(area[2], area[3], r()), ph: r() * 10, sp: .5 + r() * .5 }); }
  g.userData.flyers = (g.userData.flyers || []).concat(fl); }
function animFlyers(g, T) { const F = g.userData.flyers; if (!F) return; for (const f of F) { const t = T * f.sp + f.ph; let x = f.x + Math.sin(t * .7) * 1.6 + Math.sin(t * 1.9) * .3, z = f.z + Math.cos(t * .5) * 1.1, y = .55 + Math.sin(t * 1.3) * .25 + Math.abs(Math.sin(t * 11)) * .04;
  const st = smooth(3.8, 2.6, Math.abs(x)) * smooth(-2.6, -1.4, z);   // на «сцене» с героями — выше голов и чуть дальше, не перед мордочкой
  y += st * 1.35; z -= st * .9; f.b.position.set(x, y, z);
  f.b.rotation.y = Math.atan2(Math.cos(t * .7) * 1.12, -Math.sin(t * .5) * .55); const a = Math.sin(T * 22 + f.ph * 7) * .75 + .35; f.wl.rotation.z = a; f.wr.rotation.z = -a; } }
// ---------- изгородь из жердей (старая, серо-коричневая) ----------
function railFence(g, pts, r, cl) { const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, map: grainTex(cl || '#8f7a62'), roughness: .9 }); const out = new THREE.Group(); g.add(out);
  for (let i = 0; i < pts.length; i++) { const [x, y, z] = pts[i]; const post = new THREE.Mesh(new THREE.CylinderGeometry(.06, .075, 1.15, 7), mat); post.position.set(x, y + .5, z); post.rotation.set((r() - .5) * .08, r() * 3, (r() - .5) * .08); post.castShadow = post.receiveShadow = true; out.add(post);
    if (i) { const [x0, y0, z0] = pts[i - 1]; const dx = x - x0, dz = z - z0, L = Math.hypot(dx, dz); for (const hy of [.42, .82]) { const rail = new THREE.Mesh(new THREE.CylinderGeometry(.04, .045, L + .1, 6), mat); rail.position.set((x + x0) / 2, (y + y0) / 2 + hy + (r() - .5) * .05, (z + z0) / 2); rail.rotation.set(0, -Math.atan2(dz, dx), Math.PI / 2); rail.rotateX((r() - .5) * .3); rail.castShadow = rail.receiveShadow = true; out.add(rail); } } }
  return out; }
// ---------- большое дерево-«герой»: толстый ствол с корнями, ветви, пышная крона из листьев ----------
function crownD(t, cx, cy, cz, R, cols, r, dens, size) { // крона: тёмная серединка + листья по поверхности (плотность dens на м², размер листа size)
  const inner = new THREE.Mesh(G.sph(R * .9, 20, 14), matte(new THREE.Color(cols[0]).multiplyScalar(.5).getStyle())); inner.position.set(cx, cy, cz); inner.castShadow = true; inner.receiveShadow = true; t.add(inner);
  const n = Math.round(4 * Math.PI * R * R * dens), pts = [];
  for (let i = 0; i < n; i++) { const u = r() * 2 - 1, a = r() * Math.PI * 2, s2 = Math.sqrt(1 - u * u); const d = new THREE.Vector3(s2 * Math.cos(a), u, s2 * Math.sin(a)); const p = new THREE.Vector3(cx, cy, cz).addScaledVector(d, R * (.86 + r() * .16));
    const dir = d.clone().add(new THREE.Vector3((r() - .5) * .6, -.35, (r() - .5) * .6)).normalize(); pts.push([p, dir]); }
  return leafCloud(t, pts, cols, size, false); }
function bigTree(g, x, y, z, s, cols, r, opt) { opt = opt || {}; const t = new THREE.Group(); t.position.set(x, y, z); g.add(t);
  const bark = new THREE.MeshStandardMaterial({ color: opt.bark || 0xffffff, map: barkTex(), roughness: .95 }); const H = (opt.h || 2.4) * s, R0 = .26 * s;
  const geo = new THREE.CylinderGeometry(R0 * .62, R0, H, 20, 12); geo.translate(0, H / 2, 0); const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) { const yy = p.getY(i) / s, a = Math.atan2(p.getZ(i), p.getX(i)), k = 1 + .9 * Math.exp(-yy / .35) * (.6 + .4 * Math.sin(a * 5)) + .05 * Math.sin(a * 7 + yy * 3); p.setX(i, p.getX(i) * k + Math.sin(yy * 1.3) * .05 * s); p.setZ(i, p.getZ(i) * k); uv.setXY(i, uv.getX(i) * 3, uv.getY(i) * H / 1.6); }
  geo.computeVertexNormals(); const tr = new THREE.Mesh(geo, bark); tr.castShadow = tr.receiveShadow = true; t.add(tr);
  const crowns = (opt.crowns || [[0, 3.1, 0, 1.15], [-.95, 2.75, .2, .9], [.95, 2.8, -.15, .95], [-.3, 3.85, -.1, .85], [.55, 3.65, .35, .8], [-.6, 3.3, -.55, .75], [.35, 2.9, -.75, .7]]).map(([a, b, c, d]) => [a * s, b * s, c * s, d * s]);
  for (const [cx, cy, cz] of crowns) { const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(0, H * .78, 0), new THREE.Vector3(cx * .45, H * .95 + (cy - H) * .3, cz * .45), new THREE.Vector3(cx * .85, cy - .25 * s, cz * .85)]); const br = new THREE.Mesh(new THREE.TubeGeometry(cv, 10, .075 * s, 7), bark); br.castShadow = true; t.add(br); }
  for (const [cx, cy, cz, R] of crowns) crownD(t, cx, cy, cz, R, cols, r, opt.dens || 210, opt.leaf || .18);
  return t; }
// ---------- трава вдали: реже и крупнее, по рельефу ----------
function grassFar(g, r, green, H, skip, z0, z1, dens) { const items = []; for (let z = z0; z < z1; z += .3) { const half = 3 + (5.5 - z) * .8; const n = Math.round(dens * .3 * half * 2); for (let i = 0; i < n; i++) { const x = (r() - .5) * 2 * half, zz = z + r() * .3; if (skip && skip(x, zz)) continue; items.push([x, zz]); } }
  const base = new THREE.Color(green), dark = base.clone().multiplyScalar(.72), light = base.clone().lerp(new THREE.Color('#d8e86a'), .22);
  const mat = wind(new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, side: THREE.DoubleSide, roughness: .85, metalness: 0, envMapIntensity: .5 }), .28, 'blade');
  const im = new THREE.InstancedMesh(bladeGeo(), mat, items.length); im.castShadow = false; im.receiveShadow = true; im.frustumCulled = false; im.userData.keep = true;
  items.forEach(([x, z], i) => { const h = .07 + r() * .07; _q.setFromEuler(new THREE.Euler((r() - .5) * .35, r() * Math.PI * 2, (r() - .5) * .35)); _v.set(x, H ? H(x, z) - .01 : 0, z); _s.set(.02 + r() * .012, h, h); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4);
    _c.copy(r() < .5 ? dark : base).lerp(light, r() * .6); im.setColorAt(i, _c); });
  im.instanceMatrix.needsUpdate = true; if (im.instanceColor) im.instanceColor.needsUpdate = true; g.add(im); return im; }
// ---------- домик с двускатной крышей (для дальнего плана и соседей) ----------
function gableHouse(o) { const h = new THREE.Group(), W = o.w || 4, D = o.d || 3, Hh = o.h || 2.4, RH = o.rh || 1.5, ov = o.ov == null ? .3 : o.ov;
  const wallM = o.wallMap ? stdM(null, o.wallMap, .9) : stdM(o.wall || '#f2e6d0', null, .9); const wall = new THREE.Mesh(new THREE.BoxGeometry(W, Hh, D), wallM); wall.position.y = Hh / 2; h.add(wall);
  const gsh = new THREE.Shape(); gsh.moveTo(-W / 2, 0); gsh.lineTo(W / 2, 0); gsh.lineTo(0, RH); gsh.lineTo(-W / 2, 0); const gab = new THREE.Mesh(new THREE.ExtrudeGeometry(gsh, { depth: D, bevelEnabled: false }), wallM); gab.position.set(0, Hh, -D / 2); h.add(gab);
  const sl = Math.hypot(W / 2 + ov, RH + ov * RH / (W / 2)), ang = Math.atan2(RH, W / 2); const roofM = o.roofMap ? stdM(null, o.roofMap, .85) : stdM(o.roof || '#c8423a', null, .8);
  for (const sd of [-1, 1]) { const rf = new THREE.Mesh(new THREE.BoxGeometry(sl, .1, D + ov * 2), roofM); rf.position.set(sd * (W / 4 - ov / 2 + .02), Hh + RH / 2 - ov * RH / W + .05, 0); rf.rotation.z = -sd * ang; h.add(rf); }
  if (o.chimney !== false) { const ch = new THREE.Mesh(new THREE.BoxGeometry(.4, 1.2, .4), stdM(o.chim || '#9a5a48')); ch.position.set(W * .22, Hh + RH * .75, -D * .15); h.add(ch); }
  const glass = o.lit ? new THREE.MeshBasicMaterial({ color: new THREE.Color(o.lit).multiplyScalar(2.2), fog: true }) : new THREE.MeshStandardMaterial({ color: '#3a5a78', roughness: .15, metalness: .2 });
  const nW = o.windows === false ? 0 : Math.max(1, Math.round(W / 1.6)); for (let i = 0; i < nW; i++) { const x = -W / 2 + (i + .5) * W / nW; if (o.door !== false && i === Math.floor(nW / 2)) { const dr = new THREE.Mesh(new THREE.BoxGeometry(.7, 1.35, .06), stdM(o.doorC || '#6a4430')); dr.position.set(x, .68, D / 2 + .02); h.add(dr); continue; }
    const fr = new THREE.Mesh(new THREE.BoxGeometry(.72, .82, .05), stdM('#ffffff', null, .6)); fr.position.set(x, Hh * .55, D / 2 + .01); h.add(fr); const gl = new THREE.Mesh(new THREE.PlaneGeometry(.58, .68), glass); gl.position.set(x, Hh * .55, D / 2 + .04); h.add(gl); }
  h.traverse(q => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); return h; }
// ================= ЛУГ: холмистый простор, дорожка вдаль, старый дуб-«кулиса», жердевая изгородь, цветы сугробами, рощи и ферма в дымке =================
function meadowHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening';
  const C = cineSky(g, 'meadow', time, '#5f7f3a');
  const H = (x, z) => smooth(-7, -42, z) * (1.6 + 3.4 * fbm2(x * .022 + 3, z * .028, 3) + 1.2 * Math.sin(x * .05 + 1.3)) + smooth(-50, -105, z) * (5 + 10 * fbm2(x * .011, 7.1, 3));
  const PX = z => .9 + z * .22 + Math.sin(z * .16 + .6) * 1.1; // дорожка: от камеры наискосок влево вдаль
  const onPath = (x, z) => { if (z > 7 || z < -46) return 1; return Math.abs(x - PX(z)) - (.62 + Math.max(0, -z) * .006); };
  const gA = new THREE.Color(night ? '#2c4a34' : eve ? '#6d8a3a' : '#5d9235'), gB = new THREE.Color(night ? '#3a5a3a' : eve ? '#9a9a48' : '#8fb24a'), gD = new THREE.Color(night ? '#1d3326' : '#3f6a28'), dirt = new THREE.Color(night ? '#5a5a58' : '#a88e60');
  terrain(g, { w: 320, d: 240, cx: 0, cz: -100, sx: 200, sz: 150, h: H, map: detailTex(5, .1, .08), c: (x, z, y, out) => { const n = fbm2(x * .08, z * .08, 3), m = fbm2(x * .02 + 9, z * .02, 2); out.copy(gA).lerp(gB, smooth(.45, .7, m) * .8).lerp(gD, smooth(.55, .35, n) * .5);
    const pd = onPath(x, z); if (pd < .35) out.lerp(dirt, smooth(.35, -.15, pd)); out.multiplyScalar(1.12); } });
  const skip = (x, z) => onPath(x, z) < .05 + (global.MK.hash32(x.toFixed(2) + z.toFixed(2)) % 100) / 900;
  grassField(g, r, night ? '#2f5a3a' : eve ? '#62803a' : '#55893a', skip);
  // дуб справа — большая «кулиса» кадра; слева роща поменьше
  const lc = night ? ['#22422e', '#2a4a34', '#1c3a28'] : eve ? ['#5a7a2a', '#6a8a30', '#4a6a24', '#7a8a34'] : ['#4e8a3a', '#5a9a40', '#3f7a32', '#6aa848'];
  bigTree(g, 7.6, 0, -7.4, 1.75, lc, r); bigTree(g, -9.2, 0, -10.5, 1.2, lc, r, { h: 2.1 });
  for (const [x, z, s] of [[-6.4, -6.2, 1], [5.2, -4.6, .8], [-11.5, -5, 1.3], [10.6, -3.2, 1.1]]) bushHQ(g, x, z, s, lc[0]);
  // старая изгородь из жердей вдоль дорожки
  const fp = []; for (let z = -2.5; z > -26; z -= 2.6) { const x = PX(z) - 2.2 - Math.max(0, -z) * .02; fp.push([x, H(x, z), z]); } railFence(g, fp, r, night ? '#6a6460' : '#8f7a62');
  // камни в траве
  rocksHQ(g, r, 12);
  // цветы сугробами
  wildflowers(g, r, { x0: -16, x1: 16, z0: -18, z1: 5, n: night ? 2600 : 5200, h: H, skip: (x, z) => skip(x, z) || (Math.abs(z) < .45 && Math.abs(x) < 6) });
  // трава подальше (крупнее и реже) — нет «голой» земли за ближней травой
  grassFar(g, r, night ? '#2f5a3a' : eve ? '#62803a' : '#55893a', H, skip, -24, -6.8, 70);
  // средний план: отдельные деревья и кусты на склонах
  for (const [x, z, s2] of [[-15, -20, 1.1], [13, -22, 1.25], [-4.5, -30, .9], [24, -30, 1.3], [-24, -27, 1.2], [6, -36, 1]]) bigTree(g, x, H(x, z) - .1, z, s2, lc, r, { dens: 75, leaf: .27 });
  for (let i = 0; i < 16; i++) { const x = (r() - .5) * 50, z = -12 - r() * 18; if (Math.abs(x - PX(z)) < 3) continue; bushLite(g, x, H(x, z), z, .9 + r() * .7, lc[(r() * lc.length) | 0], r); }
  // дальний план: рощи на холмах, ёлочки, хутор в дымке
  const fT = [], fF = []; const tc = night ? ['#1c3428', '#203a2c', '#183024'] : eve ? ['#6a7a3a', '#7a8640', '#5a6a34'] : ['#3f7a34', '#4a8a3a', '#5a9440', '#356a2e'];
  for (let i = 0; i < 900; i++) { const x = (r() - .5) * 300, z = -40 - Math.pow(r(), .7) * 105; const band = fbm2(x * .025, z * .035 + 5, 3); if (band < .47 && r() > .08) continue;
    const s2 = 1.1 + r() * 1.1, y = H(x, z) - .15; (r() < .25 ? fF : fT).push([x, y, z, s2, tc[(r() * tc.length) | 0], r() * 6]); }
  blobTrees(g, fT, 'round'); blobTrees(g, fF, 'fir');
  { const fx = 24, fz = -74, farm = new THREE.Group(); farm.position.set(fx, H(fx, fz) - .1, fz); farm.rotation.y = -.45; g.add(farm); const lit = night ? '#ffc870' : null;
    const a = gableHouse({ w: 4.2, d: 3.2, h: 2.4, rh: 1.6, wall: '#f4ead8', roof: '#c8483a', lit }); farm.add(a);
    const b = gableHouse({ w: 3.6, d: 4.6, h: 3.2, rh: 1.9, wall: '#b8463a', roof: '#6a5a50', chimney: false, lit: null }); b.position.set(6, 0, -1.5); b.rotation.y = Math.PI / 2; farm.add(b); }
  // живое: бабочки днём, светлячки ночью
  if (!night) butterflies(g, r, eve ? 2 : 5, [-6, 6, -4, 2], ['#ffd23f', '#ff7ab8', '#ff8a3d', '#5aa8ff']);
  else { const fl = []; for (let i = 0; i < 70; i++) fl.push([(r() - .5) * 18, .25 + r() * 1.6, -9 + r() * 11]); glowPoints(g, fl, '#d8ff7a', .2, 0); }
  C.rays = night ? 0 : eve ? .6 : .28; C.grade = night ? 'night' : eve ? 'sunset' : 'meadow';
}
// ---------- облегчённый куст для среднего плана (листья крупнее и реже) ----------
function bushLite(g, x, y, z, s, cl, r) { const t = new THREE.Group(); t.position.set(x, y, z); g.add(t); const cols = [cl || '#3c8f37', '#4a9e42', '#357f33'];
  for (const [a, b, c, R] of [[0, .32, 0, .5], [-.35, .24, .1, .36], [.38, .26, -.05, .38]]) crownD(t, a * s, b * s, c * s, R * s, cols, r, 130, .21); return t; }
// ---------- склейка неподвижных деталей в несколько больших кусков (меньше вызовов видеокарты — быстрее на телефоне) ----------
function mergeStatic(root) { root.updateWorldMatrix(true, true); const inv = new THREE.Matrix4().copy(root.matrixWorld).invert(), groups = new Map();
  root.traverse(o => { if (!o.isMesh || o.isInstancedMesh || o.userData.noMerge || Array.isArray(o.material) || o.material.transparent || o.material.isShaderMaterial) return; const m = o.material, g0 = o.geometry; if (!g0.attributes.normal) return;
    const key = [m.type, m.color ? m.color.getHex() : '', m.map ? m.map.uuid : '', m.roughness, m.metalness, m.emissive ? m.emissive.getHex() : '', m.emissiveIntensity, m.side, m.clearcoat || 0, m.vertexColors, m.envMapIntensity, o.castShadow, o.receiveShadow, !!g0.attributes.uv, !!g0.attributes.color].join('|');
    if (!groups.has(key)) groups.set(key, []); groups.get(key).push(o); });
  const rel = new THREE.Matrix4(), nm = new THREE.Matrix3();
  for (const list of groups.values()) { if (list.length < 2) continue; const geos = list.map(o => { const q = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(); rel.multiplyMatrices(inv, o.matrixWorld); q.applyMatrix4(rel); return q; });
    let n = 0; for (const q of geos) n += q.attributes.position.count; const hasUv = !!geos[0].attributes.uv, hasC = !!geos[0].attributes.color; const P = new Float32Array(n * 3), N = new Float32Array(n * 3), U = hasUv ? new Float32Array(n * 2) : null, C = hasC ? new Float32Array(n * 3) : null; let k = 0;
    for (const q of geos) { P.set(q.attributes.position.array, k * 3); N.set(q.attributes.normal.array, k * 3); if (U) U.set(q.attributes.uv.array, k * 2); if (C) C.set(q.attributes.color.array, k * 3); k += q.attributes.position.count; q.dispose(); }
    const mg = new THREE.BufferGeometry(); mg.setAttribute('position', new THREE.BufferAttribute(P, 3)); mg.setAttribute('normal', new THREE.BufferAttribute(N, 3)); if (U) mg.setAttribute('uv', new THREE.BufferAttribute(U, 2)); if (C) mg.setAttribute('color', new THREE.BufferAttribute(C, 3));
    const mm = new THREE.Mesh(mg, list[0].material); mm.castShadow = list[0].castShadow; mm.receiveShadow = list[0].receiveShadow; root.add(mm); for (const o of list) { o.parent.remove(o); o.geometry.dispose(); } }
  return root; }
// ---------- общие мелочи для дворов и парков ----------
function picketLine(g, x0, z0, x1, z1, cl, gaps, H) { const L = Math.hypot(x1 - x0, z1 - z0), n = Math.floor(L / .22), ang = Math.atan2(z1 - z0, x1 - x0); const w = .12, h = .85;
  if (!envC.picket2) { const sh = new THREE.Shape(); sh.moveTo(-w / 2, 0); sh.lineTo(-w / 2, h - w * .55); sh.lineTo(0, h); sh.lineTo(w / 2, h - w * .55); sh.lineTo(w / 2, 0); sh.lineTo(-w / 2, 0); envC.picket2 = new THREE.ExtrudeGeometry(sh, { depth: .03, bevelEnabled: true, bevelThickness: .005, bevelSize: .006, bevelSegments: 2, curveSegments: 2 }); }
  const pts = []; for (let i = 0; i <= n; i++) { const t = i / n, x = lerp(x0, x1, t), z = lerp(z0, z1, t); if (gaps && gaps.some(([gx, gz, gr]) => Math.hypot(x - gx, z - gz) < gr)) continue; pts.push([x, z]); }
  const mat = new THREE.MeshStandardMaterial({ color: 0xffffff, map: grainTex(cl), roughness: .75 }); const im = new THREE.InstancedMesh(envC.picket2, mat, pts.length); const r = rng(global.MK.hash32('pk' + x0 + z0));
  pts.forEach(([x, z], i) => { _v.set(x, (H ? H(x, z) : 0) - .02, z); _q.setFromEuler(new THREE.Euler((r() - .5) * .03, -ang, (r() - .5) * .04)); _s.set(1, .95 + r() * .1, 1); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(0xffffff).multiplyScalar(.9 + r() * .1)); });
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = im.receiveShadow = true; im.userData.keep = true; g.add(im);
  for (const y of [.25, .6]) { const rail = new THREE.Mesh(new THREE.BoxGeometry(L, .07, .03), mat); rail.position.set((x0 + x1) / 2, y, (z0 + z1) / 2); rail.rotation.y = -ang; rail.translateZ(-.03); rail.castShadow = rail.receiveShadow = true; g.add(rail); } }
function flagstones(g, pts, c, r) { const geo = new THREE.CylinderGeometry(1, 1, 1, 9); { const p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)), k = 1 + .14 * Math.sin(a * 3 + 1) + .08 * Math.sin(a * 5); if (Math.hypot(p.getX(i), p.getZ(i)) > .5) { p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); } } geo.computeVertexNormals(); }
  const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ color: 0xffffff, map: detailTex(11, .12, .1), roughness: .9 }), pts.length);
  pts.forEach(([x, z, s], i) => { _v.set(x, .012, z); _q.setFromEuler(new THREE.Euler(0, r() * 6, 0)); _s.set(s * (.9 + r() * .3), .05, s * (.75 + r() * .3)); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(c).offsetHSL(0, (r() - .5) * .05, (r() - .5) * .1)); });
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.receiveShadow = true; im.castShadow = false; im.userData.keep = true; g.add(im); return im; }
function flowerBush(g, x, z, s, leafC, cols, r) { bushHQ(g, x, z, s, leafC); const n = Math.round(40 * s * s), im = new THREE.InstancedMesh(G.sph(1, 10, 8), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .5 }), n);
  for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, u = r() * .9 + .1, R = .5 * s; _v.set(x + Math.cos(a) * R * Math.sqrt(1 - u * u) * 1.05, .3 * s + u * R * .8, z + Math.sin(a) * R * Math.sqrt(1 - u * u) * 1.05); _q.identity(); const k = .045 * (.8 + r() * .5); _s.set(k, k * .8, k); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(cols[(r() * cols.length) | 0])); }
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = false; im.receiveShadow = true; g.add(im); }
function stoneT(c) { return ctex('stn' + c, 256, 256, (g) => { g.fillStyle = shadeC(c, .6); g.fillRect(0, 0, 256, 256); const r = rng(21); for (let y = 0; y < 256; y += 30) for (let x = -20 + (y / 30 % 2) * 22; x < 256; x += 44) { g.fillStyle = shadeC(c, .82 + r() * .3); g.beginPath(); g.ellipse(x + 20 + r() * 4, y + 15, 19 + r() * 3, 12 + r() * 2, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,.08)'; g.beginPath(); g.ellipse(x + 17, y + 11, 12, 5, 0, 0, 7); g.fill(); } }, [3, 1]); }
function shutterT(c) { return ctex('sht' + c, 64, 128, (g) => { g.fillStyle = c; g.fillRect(0, 0, 64, 128); g.fillStyle = 'rgba(0,0,0,.18)'; for (let y = 8; y < 120; y += 9) g.fillRect(6, y, 52, 3); g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = 4; g.strokeRect(3, 3, 58, 122); }); }
function winGlass(lit) { return lit ? new THREE.MeshBasicMaterial({ color: new THREE.Color(lit).multiplyScalar(1.9) }) : new THREE.MeshPhysicalMaterial({ color: '#4f6f8a', roughness: .06, metalness: .1, clearcoat: 1, envMapIntensity: 1.6 }); }
// окно: рама, стекло, переплёт, подоконник; o: {w,h,lit,frame,shut,box:[цвета цветов]}
function windowHQ(par, x, y, z, o, r) { const w = o.w || 1, h = o.h || 1.15, fm = stdM(o.frame || '#fbfaf6', null, .5), win = new THREE.Group(); win.position.set(x, y, z); if (o.ry) win.rotation.y = o.ry; par.add(win);
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(w - .08, h - .08), winGlass(o.lit)); gl.position.z = -.02; win.add(gl);
  if (o.lit) { const cur = new THREE.Mesh(new THREE.PlaneGeometry(w * .3, h - .1), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd9a0').multiplyScalar(1.2) })); cur.position.set(-w * .32, 0, -.015); win.add(cur); const c2 = cur.clone(); c2.position.x = w * .32; win.add(c2); }
  for (const [bw, bh, bx, by] of [[w + .1, .09, 0, h / 2], [w + .1, .09, 0, -h / 2], [.09, h, -w / 2, 0], [.09, h, w / 2, 0], [.05, h, 0, 0], [w, .05, 0, h * .08]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, .07), fm); b.position.set(bx, by, .015); b.castShadow = true; win.add(b); }
  const sill = new THREE.Mesh(new THREE.BoxGeometry(w + .24, .06, .2), fm); sill.position.set(0, -h / 2 - .06, .08); sill.castShadow = true; win.add(sill);
  if (o.shut) for (const sd of [-1, 1]) { const sh = new THREE.Mesh(new THREE.BoxGeometry(w * .48, h + .04, .04), stdM(null, shutterT(o.shut), .7)); sh.position.set(sd * (w * .74 + .02), 0, .02); sh.castShadow = true; win.add(sh); }
  if (o.box) { const bx = new THREE.Mesh(new THREE.BoxGeometry(w + .1, .2, .22), stdM(null, grainTex('#8a5a3a'), .8)); bx.position.set(0, -h / 2 - .2, .16); bx.castShadow = true; win.add(bx);
    const n = 26, im = new THREE.InstancedMesh(G.sph(1, 10, 8), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .55 }), n * 2); for (let i = 0; i < n * 2; i++) { const leaf = i >= n; _v.set((r() - .5) * (w + .05), -h / 2 - .08 + r() * .1 + (leaf ? -.02 : .03), .16 + (r() - .5) * .16); _q.identity(); const k = leaf ? .05 : .04; _s.set(k, k * .8, k); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(leaf ? '#3f8a34' : o.box[(r() * o.box.length) | 0])); }
    im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; win.add(im); }
  return win; }
// склон и дальний план для двора/площадки: холмы, рощи, соседские крыши
function suburbBack(g, r, H, o) { const night = o.night, eve = o.eve; const tc = night ? ['#1c3428', '#203a2c', '#183024'] : eve ? ['#6a7a3a', '#7a8640', '#5a6a34'] : ['#3f7a34', '#4a8a3a', '#5a9440', '#356a2e'];
  const fT = [], fF = []; for (let i = 0; i < 700; i++) { const x = (r() - .5) * 280, z = (o.z0 || -30) - Math.pow(r(), .7) * 110; if (fbm2(x * .03, z * .035 + 2, 3) < .44 && r() > .1) continue; const s2 = 1.1 + r() * 1.1; (r() < .2 ? fF : fT).push([x, H(x, z) - .15, z, s2, tc[(r() * tc.length) | 0], r() * 6]); }
  blobTrees(g, fT, 'round'); blobTrees(g, fF, 'fir');
  const roofs = ['#c8483a', '#5a6a8a', '#b86a3a', '#7a4a3a', '#4a6a5a'], walls = ['#f4ead8', '#f2d6b0', '#e8eef2', '#f6e0d0', '#dde8d0'];
  for (const [x, z, ry] of o.houses || []) { const hs = gableHouse({ w: 4 + r() * 1.5, d: 3.4, h: 2.5 + r() * .6, rh: 1.6, wall: walls[(r() * 5) | 0], roof: roofs[(r() * 5) | 0], lit: night ? '#ffc870' : null }); hs.position.set(x, H(x, z) - .05, z); hs.rotation.y = ry || 0; g.add(hs); } }
// ================= ДВОР: уютный домик с крыльцом, клумбы, дорожка из плит, дерево с качелями-шиной, будка, штакетник =================
function cozyHouse(g, x, z, o, r) { const h = new THREE.Group(); h.position.set(x, 0, z); g.add(h); const W = 5.4, D = 4.4, F = .38, Hh = 2.75, RH = 2.1, ov = .42, lit = o.lit;
  const wallM = stdM(null, sidingTex(o.wall || '#f3dcae'), .85), trimM = stdM('#fbfaf6', null, .55);
  const fnd = new THREE.Mesh(new THREE.BoxGeometry(W + .14, F, D + .14), stdM(null, stoneT('#a89a8a'), .95)); fnd.position.y = F / 2; h.add(fnd);
  const wall = new THREE.Mesh(new THREE.BoxGeometry(W, Hh, D), wallM); wall.position.y = F + Hh / 2; h.add(wall);
  const gsh = new THREE.Shape(); gsh.moveTo(-W / 2, 0); gsh.lineTo(W / 2, 0); gsh.lineTo(0, RH); gsh.lineTo(-W / 2, 0); const gab = new THREE.Mesh(new THREE.ExtrudeGeometry(gsh, { depth: D, bevelEnabled: false }), wallM); gab.position.set(0, F + Hh, -D / 2); h.add(gab);
  const ang = Math.atan2(RH, W / 2), sl = Math.hypot(W / 2, RH) + ov * 1.25, roofM = stdM(null, (() => { const t = shingleTex(o.roof || '#c4553f').clone(); t.needsUpdate = true; t.repeat.set(4, 3); return t; })(), .8);
  for (const sd of [-1, 1]) { const rf = new THREE.Mesh(new THREE.BoxGeometry(sl, .13, D + ov * 2), roofM); rf.position.set(sd * (W / 4 + .02 - ov * .25 * Math.cos(ang)), F + Hh + RH / 2 + .1 - ov * .25 * Math.sin(ang), 0); rf.rotation.z = -sd * ang; h.add(rf);
    const fas = new THREE.Mesh(new THREE.BoxGeometry(sl, .2, .06), trimM); fas.position.copy(rf.position); fas.position.z = D / 2 + ov + .02; fas.position.y -= .08; fas.rotation.z = -sd * ang; h.add(fas); }
  const ridge = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, D + ov * 2, 10), stdM(shadeC(o.roof || '#c4553f', .7), null, .7)); ridge.rotation.x = Math.PI / 2; ridge.position.set(0, F + Hh + RH + .14, 0); h.add(ridge);
  for (const sd of [-1, 1]) { const cb = new THREE.Mesh(new THREE.BoxGeometry(.14, Hh, .14), trimM); cb.position.set(sd * W / 2, F + Hh / 2, D / 2); h.add(cb); }
  const ch = new THREE.Mesh(new THREE.BoxGeometry(.55, 1.6, .55), stdM(null, brickT('#b0563f'), .9)); ch.position.set(W * .24, F + Hh + RH * .62, -D * .18); h.add(ch); const cc = new THREE.Mesh(new THREE.BoxGeometry(.68, .12, .68), stdM('#8a8a88')); cc.position.set(W * .24, F + Hh + RH * .62 + .82, -D * .18); h.add(cc);
  // дверь с крылечком
  const dz = D / 2; const dr = new THREE.Mesh(new THREE.BoxGeometry(.95, 1.95, .07), stdM(null, grainTex(o.door || '#4a74b0'), .6)); dr.position.set(0, F + .98, dz + .02); h.add(dr);
  for (const [bw, bh, bx, by] of [[1.2, .12, 0, F + 2.0], [.12, 2.05, -.54, F + 1.0], [.12, 2.05, .54, F + 1.0]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, .1), trimM); b.position.set(bx, by, dz + .04); h.add(b); }
  const pw = new THREE.Mesh(new THREE.CircleGeometry(.16, 24), winGlass(lit)); pw.position.set(0, F + 1.52, dz + .065); h.add(pw); const kn = new THREE.Mesh(G.sph(.04, 12, 8), new THREE.MeshStandardMaterial({ color: '#d8a83a', metalness: .9, roughness: .25 })); kn.position.set(.34, F + .95, dz + .08); h.add(kn);
  const deck = new THREE.Mesh(new THREE.BoxGeometry(2.6, .12, 1.3), stdM(null, grainTex('#a8763f'), .8)); deck.position.set(0, F - .04, dz + .65); h.add(deck);
  for (let k = 0; k < 2; k++) { const st = new THREE.Mesh(new THREE.BoxGeometry(1.5, .14, .32), stdM(null, grainTex('#a8763f'), .8)); st.position.set(0, F - .14 - k * .13, dz + 1.45 + k * .3); h.add(st); }
  for (const sd of [-1, 1]) { const ps = new THREE.Mesh(new THREE.BoxGeometry(.12, 2.15, .12), trimM); ps.position.set(sd * 1.18, F + 1.05, dz + 1.22); h.add(ps); }
  { const pr = new THREE.Group(); pr.position.set(0, F + 2.15, dz + .7); h.add(pr); const pa = Math.atan2(.55, 1.45); for (const sd of [-1, 1]) { const s2 = new THREE.Mesh(new THREE.BoxGeometry(1.62, .09, 1.45), roofM); s2.position.set(sd * .7, .27, 0); s2.rotation.z = -sd * pa; pr.add(s2); } const tri = new THREE.Shape(); tri.moveTo(-1.3, 0); tri.lineTo(1.3, 0); tri.lineTo(0, .5); tri.lineTo(-1.3, 0); const tg = new THREE.Mesh(new THREE.ExtrudeGeometry(tri, { depth: .06, bevelEnabled: false }), trimM); tg.position.z = .62; pr.add(tg); }
  // фонарь у двери
  const lamp = new THREE.Mesh(new THREE.CylinderGeometry(.08, .1, .24, 8), lit ? new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd890').multiplyScalar(2.5) }) : stdM('#f6f0d8', null, .3)); lamp.position.set(.82, F + 1.75, dz + .1); h.add(lamp);
  if (lit) { const pl = new THREE.PointLight(0xffc880, 3, 6, 1.6); pl.position.set(.82, F + 1.6, dz + .6); h.add(pl); }
  // окна: по бокам двери, на фронтоне круглое, сбоку
  for (const sd of [-1, 1]) windowHQ(h, sd * 1.75, F + 1.5, dz + .02, { w: 1.05, h: 1.2, lit, shut: o.shut || '#4f8a6a', box: ['#ff4d6d', '#ffd23f', '#ff8fb1', '#ffffff'] }, r);
  { const rw = new THREE.Mesh(new THREE.CircleGeometry(.36, 32), winGlass(lit)); rw.position.set(0, F + Hh + .78, dz + .02); h.add(rw); const rf = new THREE.Mesh(new THREE.TorusGeometry(.38, .06, 10, 32), trimM); rf.position.copy(rw.position); rf.position.z += .02; h.add(rf);
    for (const a of [0, Math.PI / 2]) { const m = new THREE.Mesh(new THREE.BoxGeometry(.72, .04, .04), trimM); m.position.copy(rf.position); m.rotation.z = a; h.add(m); } }
  windowHQ(h, W / 2 + .02, F + 1.5, -.4, { w: 1.05, h: 1.2, lit, shut: o.shut || '#4f8a6a', ry: Math.PI / 2 }, r);
  h.traverse(q => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); return mergeStatic(h); }
function yardHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening', lit = night || eve ? '#ffc070' : null, garden = spec.variant === 'garden';   // сад: свой маленький домик, яблони и грядки; во дворе — дом, будка и шина
  const C = cineSky(g, 'yard', time, '#5f7f3a');
  const H = (x, z) => smooth(-16, -48, z) * (2 + 3 * fbm2(x * .025 + 1, z * .03, 3)) + smooth(-55, -110, z) * (5 + 9 * fbm2(x * .012, 3.3, 3));
  const HX = -3.4, HZ = -8; const pathZ0 = HZ + 2.2 + 2.1;
  const onPath = (x, z) => z < pathZ0 + .2 && z > -40 ? 9 : Math.abs(x - HX) - .55;
  const inHouse = garden ? (x, z) => x > HX - 1.7 && x < HX + 1.7 && z > HZ - .6 && z < HZ + 3.1 : (x, z) => x > HX - 3.1 && x < HX + 3.1 && z > HZ - 2.6 && z < HZ + 4.3;
  const inVeg = (x, z) => garden && ((x > 5.2 && x < 9.6 && z > -4.1 && z < -1.1) || (x > -9.8 && x < -5.6 && z > -7.6 && z < -5.2));
  const bedZ = HZ + 2.2 + .55, inBed = (x, z) => Math.abs(z - bedZ) < .5 && Math.abs(x - HX) > 1.4 && Math.abs(x - HX) < 3;
  const gA = new THREE.Color(night ? '#2c4a34' : '#4f8a32'), gB = new THREE.Color(night ? '#3a5a3a' : '#7aa840'), soil = new THREE.Color('#4a3424');
  terrain(g, { w: 320, d: 240, cx: 0, cz: -100, sx: 180, sz: 140, h: H, map: detailTex(5, .1, .08), c: (x, z, y, out) => { out.copy(gA).lerp(gB, smooth(.45, .7, fbm2(x * .05, z * .05, 3)) * .6); if (inBed(x, z)) out.copy(soil); out.multiplyScalar(1.12); } });
  const skip = (x, z) => onPath(x, z) < .1 || inHouse(x, z) || inBed(x, z) || inVeg(x, z);
  grassField(g, r, night ? '#2f5a3a' : '#4f8a34', skip); grassFar(g, r, night ? '#2f5a3a' : '#4f8a34', H, skip, -22, -6.8, 70);
  if (!garden) cozyHouse(g, HX, HZ, { lit, wall: '#f4dfae', roof: '#c4553f', shut: '#4f8a6a', door: '#3f6fb0' }, r);
  else { const ph = gableHouse({ w: 2.7, d: 2.3, h: 1.8, rh: 1.2, ov: .2, wall: '#bfe0ec', roof: '#5f9a58', doorC: '#8a5a3a', door: true, windows: true, chimney: false, lit }); ph.position.set(HX, 0, HZ + 1.6); g.add(ph); ph.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); }
  // дорожка из плит от крыльца
  const fs = []; for (let z = pathZ0 + .2; z < 7; z += .62) fs.push([HX + (r() - .5) * .16, z, .34]); flagstones(g, fs, '#b8ac98', r);
  // клумбы у дома
  const lc = night ? ['#22422e', '#2a4a34', '#1c3a28'] : ['#3f7a32', '#4e8a3a', '#5a9a40'];
  for (const sd of [-1, 1]) for (let k = 0; k < 3; k++) flowerBush(g, HX + sd * (1.6 + k * .55), bedZ + (r() - .5) * .2, .55 + r() * .15, lc[k % 3], ['#ff4d6d', '#ffd23f', '#ff8fb1', '#ffffff', '#c86aff'], r);
  if (garden) { // яблони с яблоками и грядки с капустой
    for (const [x, z, s2] of [[6.6, -6.4, 1.25], [-8.2, -9.2, 1]]) { bigTree(g, x, 0, z, s2, lc.concat(['#6aa848']), r, { dens: 190 }); const n = 46, im = new THREE.InstancedMesh(G.sph(1, 12, 10), new THREE.MeshStandardMaterial({ color: '#d42a36', roughness: .35 }), n);
      const cr = [[0, 3.1, 0, 1.15], [-.95, 2.75, .2, .9], [.95, 2.8, -.15, .95], [-.3, 3.85, -.1, .85], [.55, 3.65, .35, .8]]; for (let i = 0; i < n; i++) { const [a, b, c, R0] = cr[i % cr.length]; const u = r() * 1.1 - .7, ang = r() * 6.28, s3 = Math.sqrt(1 - u * u); _v.set(x + (a + s3 * Math.cos(ang) * R0) * s2, (b + u * R0) * s2, z + (c + s3 * Math.sin(ang) * R0) * s2); _q.identity(); _s.setScalar(.085 * s2); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); }
      im.instanceMatrix.needsUpdate = true; im.castShadow = true; g.add(im); }
    for (const [x0, x1, z0, z1] of [[5.4, 9.4, -3.9, -1.3], [-9.6, -5.8, -7.4, -5.4]]) { const bed = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, .16, z1 - z0), stdM('#5a3c28', null, .95)); bed.position.set((x0 + x1) / 2, .06, (z0 + z1) / 2); bed.receiveShadow = true; g.add(bed);
      const cab = []; for (let x = x0 + .35; x < x1 - .2; x += .55) for (let z = z0 + .35; z < z1 - .2; z += .6) cab.push([x + (r() - .5) * .08, z + (r() - .5) * .08]);
      const im = new THREE.InstancedMesh(G.sph(1, 14, 10), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .6 }), cab.length); cab.forEach(([x, z], i) => { const k = .16 + r() * .05; _v.set(x, .14 + k * .5, z); _q.setFromEuler(new THREE.Euler(0, r() * 6, 0)); _s.set(k, k * .75, k); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(r() < .5 ? '#86c45e' : '#9bd070')); });
      im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = im.receiveShadow = true; g.add(im); } }
  // дерево с качелями-шиной
  const T = garden ? null : bigTree(g, 6.6, 0, -6.4, 1.6, lc.concat(['#6aa848']), r);
  if (!garden) { const bx = 6.6 - 1.7, by = 4.3, bz = -6.2; const br = new THREE.Mesh(new THREE.CylinderGeometry(.07, .12, 2.1, 8), new THREE.MeshStandardMaterial({ map: barkTex(), roughness: .95 })); br.position.set(6.6 - .9, by, bz); br.rotation.z = Math.PI / 2 - .12; br.castShadow = true; g.add(br);
    const rope = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, by - .95, 6), stdM('#c8b088', null, .9)); rope.position.set(bx, (by + .95) / 2, bz); rope.castShadow = true; g.add(rope);
    const tire = new THREE.Mesh(new THREE.TorusGeometry(.34, .13, 14, 28), new THREE.MeshStandardMaterial({ color: '#2a2a2e', roughness: .6 })); tire.position.set(bx, .75, bz); tire.castShadow = true; g.add(tire); g.userData.anims = [(t) => { const a = Math.sin(t * 1.1) * .06; rope.rotation.z = a; tire.position.x = bx - Math.sin(a) * (by - .75) * .5; }]; }
  // будка — сбоку, а не за спинами героев (иначе красная крыша «садится» им на голову)
  if (!garden) { const dh = gableHouse({ w: 1.15, d: 1.3, h: .75, rh: .55, ov: .12, wall: '#e8c48a', roof: '#c8483a', chimney: false, door: false, windows: false }); dh.position.set(8.3, 0, -3.3); dh.rotation.y = -1.0; g.add(dh);
    const hole = new THREE.Mesh(new THREE.CircleGeometry(.24, 24, 0, Math.PI), new THREE.MeshBasicMaterial({ color: '#1a120c' })); hole.position.set(0, .3, .66); dh.add(hole); const hb = new THREE.Mesh(new THREE.PlaneGeometry(.48, .3), hole.material); hb.position.set(0, .15, .66); dh.add(hb);
    const bowl = new THREE.Mesh(new THREE.CylinderGeometry(.13, .1, .07, 20), stdM('#d8344e', null, .4)); bowl.position.set(7.5, .035, -2.5); bowl.castShadow = true; g.add(bowl); }
  // почтовый ящик у дорожки, лавочка
  if (!garden) { const mb = new THREE.Group(); mb.position.set(HX - 1.1, 0, 3.4); g.add(mb); const post = new THREE.Mesh(new THREE.BoxGeometry(.08, 1, .08), stdM(null, grainTex('#8a5a3a'))); post.position.y = .5; mb.add(post);
    const box = new THREE.Mesh(new THREE.CylinderGeometry(.14, .14, .44, 16, 1, false, 0, Math.PI), stdM('#3f6fb0', null, .35)); box.rotation.z = Math.PI / 2; box.rotation.y = Math.PI / 2; box.position.y = 1.02; mb.add(box); const bb = new THREE.Mesh(new THREE.BoxGeometry(.28, .14, .44), box.material); bb.position.y = .95; mb.add(bb);
    const fl = new THREE.Mesh(new THREE.BoxGeometry(.03, .18, .08), stdM('#e8344e', null, .4)); fl.position.set(.16, 1.08, -.05); mb.add(fl); mb.traverse(q => { if (q.isMesh) q.castShadow = true; }); }
  { const bench = new THREE.Group(); bench.position.set(-8.6, 0, -3.6); bench.rotation.y = .5; g.add(bench); const wm = stdM(null, grainTex('#a8673a'), .75); for (let k = 0; k < 3; k++) { const sl2 = new THREE.Mesh(new THREE.BoxGeometry(1.6, .05, .12), wm); sl2.position.set(0, .45, -.15 + k * .14); bench.add(sl2); } for (let k = 0; k < 2; k++) { const bk = new THREE.Mesh(new THREE.BoxGeometry(1.6, .1, .04), wm); bk.position.set(0, .66 + k * .16, -.25); bk.rotation.x = -.15; bench.add(bk); }
    for (const sx of [-.7, .7]) { const lg = new THREE.Mesh(new THREE.BoxGeometry(.06, .45, .45), stdM('#3a3f4a', null, .4)); lg.position.set(sx, .22, 0); bench.add(lg); } bench.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); }
  // белый штакетник: по бокам и сзади
  picketLine(g, -10.5, 2.5, -10.5, -14, '#f4f1ea'); picketLine(g, 10.5, 2.5, 10.5, -14, '#f4f1ea'); picketLine(g, -10.5, -14, 10.5, -14, '#f4f1ea');
  for (const [x, z, s2] of [[-9.6, -11, 1.1], [-7.4, -12.6, .9], [9.4, -12.2, 1.2], [8.6, -2, .8], [-9.6, 1.2, .9]]) bushHQ(g, x, z, s2, lc[0]);
  rocksHQ(g, r, 6);
  wildflowers(g, r, { x0: -10, x1: 10, z0: -13, z1: 4, n: 1600, skip: (x, z) => skip(x, z) || (Math.abs(z) < .5 && Math.abs(x) < 6), mix: { daisy: 1, butter: .8, clover: .4 } });
  suburbBack(g, r, H, { night, eve, z0: -30, houses: [[-15, -30, .3], [9, -36, -.2], [22, -31, -.5], [-28, -38, .5]] });
  for (const [x, z, s2] of [[-14, -19, 1.2], [15, -18, 1.3], [1.5, -22, 1.1], [7, -27, 1], [-6, -26, 1.1]]) bigTree(g, x, H(x, z) - .1, z, s2, lc, r, { dens: 75, leaf: .27 });
  if (!night) butterflies(g, r, 3, [-6, 6, -4, 2], ['#ffd23f', '#ff7ab8', '#5aa8ff']); else { const fl = []; for (let i = 0; i < 40; i++) fl.push([(r() - .5) * 16, .3 + r() * 1.4, -9 + r() * 10]); glowPoints(g, fl, '#d8ff7a', .2, 0); }
  C.rays = night ? 0 : eve ? .55 : .28; C.grade = night ? 'night' : eve ? 'sunset' : 'meadow'; }
// ================= ДЕТСКАЯ ПЛОЩАДКА: качели, горка с башенкой, песочница, качалка, лавочки, парк и дома в дымке =================
function slideGeo(curve, w, wall, n) { const P = [], I = [], prof = []; const k = 9; for (let i = 0; i <= k; i++) { const a = i / k * Math.PI; prof.push([-Math.cos(a) * w / 2, (1 - Math.sin(a)) * wall]); } // U-образный жёлоб
  for (let i = 0; i <= n; i++) { const t = i / n, p = curve.getPointAt(t), tg = curve.getTangentAt(t), side = new THREE.Vector3(-tg.z, 0, tg.x).normalize(), up = new THREE.Vector3().crossVectors(side, tg).normalize().negate(); if (up.y < 0) up.negate();
    for (const [sx, sy] of prof) { const q = p.clone().addScaledVector(side, sx).addScaledVector(up, sy); P.push(q.x, q.y, q.z); } }
  const m = prof.length; for (let i = 0; i < n; i++) for (let j = 0; j < m - 1; j++) { const a = i * m + j, b = a + m; I.push(a, b, a + 1, a + 1, b, b + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g; }
function aptBlock(w, floors, c, lit, r) { const b = new THREE.Group(), H = floors * 2.8 + .6, D = 9; const wall = new THREE.Mesh(new THREE.BoxGeometry(w, H, D), stdM(null, plasterT(c), .9)); wall.position.y = H / 2; b.add(wall);
  const top = new THREE.Mesh(new THREE.BoxGeometry(w + .3, .35, D + .3), stdM(shadeC(c, .8))); top.position.y = H + .17; b.add(top);
  const n = Math.max(2, Math.round(w / 2.4)), wins = []; for (let f = 0; f < floors; f++) for (let i = 0; i < n; i++) wins.push([-w / 2 + (i + .5) * w / n, 1.6 + f * 2.8]);
  const gm = new THREE.InstancedMesh(new THREE.PlaneGeometry(1.1, 1.3), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .2, metalness: .1, emissive: 0xffffff, emissiveIntensity: 0 }), wins.length);
  wins.forEach(([x, y], i) => { _v.set(x, y, D / 2 + .02); _q.identity(); _s.set(1, 1, 1); _m4.compose(_v, _q, _s); gm.setMatrixAt(i, _m4); gm.setColorAt(i, _c.set(lit && r() < .55 ? '#ffd08a' : '#5a7088')); });
  if (lit) { gm.material.emissiveIntensity = 0; gm.material = new THREE.MeshBasicMaterial({ color: 0xffffff }); }
  gm.instanceMatrix.needsUpdate = true; gm.instanceColor.needsUpdate = true; b.add(gm);
  const bal = new THREE.InstancedMesh(new THREE.BoxGeometry(1.5, .9, .7), stdM(lightC(c, .4), null, .8), wins.length); let bi = 0; wins.forEach(([x, y], i) => { if (i % 3 !== 1 || y < 2) return; _v.set(x, y - .85, D / 2 + .35); _q.identity(); _s.set(1, 1, 1); _m4.compose(_v, _q, _s); bal.setMatrixAt(bi++, _m4); }); bal.count = bi; bal.instanceMatrix.needsUpdate = true; b.add(bal);
  b.traverse(q => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); return b; }
function rubberT(a) { return ctex('rub' + a, 512, 512, (g) => { g.fillStyle = a; g.fillRect(0, 0, 512, 512); const r = rng(33); for (let i = 0; i < 26000; i++) { g.fillStyle = r() < .5 ? shadeC(a, .78) : lightC(a, .25); g.fillRect(r() * 512, r() * 512, 1.5 + r() * 1.5, 1.5 + r() * 1.5); } }, [10, 10]); }
function playgroundHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening', lit = night || eve;
  const C = cineSky(g, 'playground', time, '#5f7f3a');
  const H = (x, z) => smooth(-14, -40, z) * (1.2 + 2 * fbm2(x * .03, z * .03, 3)) + smooth(-60, -110, z) * (4 + 8 * fbm2(x * .012, 1.7, 3));
  const PADX = 7.6, PZ0 = -7.4, PZ1 = 2.2, onPad = (x, z) => Math.abs(x) < PADX && z > PZ0 && z < PZ1;
  C.floor = (x, z) => onPad(x, z) ? .062 : 0;   // герои и вещи стоят НА мягком покрытии (оно на 6 см выше земли), а не проваливаются в него
  const gA = new THREE.Color(night ? '#2c4a34' : '#4f8a32'), gB = new THREE.Color(night ? '#3a5a3a' : '#7aa840');
  terrain(g, { w: 320, d: 240, cx: 0, cz: -100, sx: 180, sz: 140, h: H, map: detailTex(5, .1, .08), c: (x, z, y, out) => { out.copy(gA).lerp(gB, smooth(.45, .7, fbm2(x * .05, z * .05, 3)) * .6); out.multiplyScalar(1.12); } });
  // мягкое покрытие с бордюром
  { const pad = new THREE.Mesh(new THREE.BoxGeometry(PADX * 2, .06, PZ1 - PZ0), stdM(null, rubberT(night ? '#7a4a40' : '#c8644a'), .95)); pad.position.set(0, .03, (PZ0 + PZ1) / 2); pad.receiveShadow = true; g.add(pad);
    const zone = new THREE.Mesh(new THREE.CircleGeometry(2.4, 48), stdM(null, rubberT(night ? '#3a6a5a' : '#4fae8a'), .95)); zone.rotation.x = -Math.PI / 2; zone.position.set(3.8, .062, -3.6); zone.receiveShadow = true; g.add(zone);
    const z2 = new THREE.Mesh(new THREE.CircleGeometry(2.1, 48), stdM(null, rubberT(night ? '#3a4a7a' : '#4a7fd0'), .95)); z2.rotation.x = -Math.PI / 2; z2.position.set(-3.8, .062, -3.3); z2.receiveShadow = true; g.add(z2);
    const cm = stdM('#c8c4bc', null, .9); for (const [w, d, x, z] of [[PADX * 2 + .3, .15, 0, PZ1], [PADX * 2 + .3, .15, 0, PZ0], [.15, PZ1 - PZ0, -PADX, (PZ0 + PZ1) / 2], [.15, PZ1 - PZ0, PADX, (PZ0 + PZ1) / 2]]) { const c = new THREE.Mesh(new THREE.BoxGeometry(w, .12, d), cm); c.position.set(x, .06, z); c.castShadow = c.receiveShadow = true; g.add(c); } }
  const skip = (x, z) => Math.abs(x) < PADX + .1 && z > PZ0 - .1 && z < PZ1 + .1;
  grassField(g, r, night ? '#2f5a3a' : '#4f8a34', skip); grassFar(g, r, night ? '#2f5a3a' : '#4f8a34', H, skip, -24, -6.8, 65);
  const metal = (c) => new THREE.MeshStandardMaterial({ color: c, roughness: .35, metalness: .3 });
  // качели
  { const sw = new THREE.Group(); sw.position.set(-3.8, 0, -3.3); g.add(sw); const fm = metal(night ? '#2a4a8a' : '#3d7fd8'), H2 = 2.35, span = 3.3;
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const leg = new THREE.Mesh(new THREE.CylinderGeometry(.055, .06, Math.hypot(H2, .75), 12), fm); leg.position.set(sx * span / 2, H2 / 2, sz * .375); leg.rotation.x = sz * Math.atan2(.75, H2); sw.add(leg); }
    const beam = new THREE.Mesh(new THREE.CylinderGeometry(.065, .065, span + .3, 14), fm); beam.rotation.z = Math.PI / 2; beam.position.y = H2; sw.add(beam);
    for (const sx of [-1, 1]) { const cap = new THREE.Mesh(G.sph(.09, 14, 10), metal('#ffd23f')); cap.position.set(sx * (span / 2 + .15), H2, 0); sw.add(cap); }
    const seats = []; for (const sx of [-.75, .75]) { const s2 = new THREE.Group(); s2.position.set(sx, H2, 0); sw.add(s2); for (const cz of [-.17, .17]) { const ch = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, H2 - .55, 6), metal('#9a9aa2')); ch.position.set(0, -(H2 - .55) / 2, cz); s2.add(ch); }
      const seat = new THREE.Mesh(new THREE.BoxGeometry(.5, .05, .22), new THREE.MeshStandardMaterial({ color: sx < 0 ? '#ffb020' : '#e8344e', roughness: .5 })); seat.position.y = -(H2 - .52); s2.add(seat); seats.push(s2); }
    (g.userData.anims = g.userData.anims || []).push(t => { seats[0].rotation.x = Math.sin(t * 1.6) * .1; seats[1].rotation.x = Math.sin(t * 1.6 + 1.3) * .06; }); sw.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); }
  // башенка с горкой
  { const tw = new THREE.Group(); tw.position.set(3.6, 0, -4.2); g.add(tw); const pc = metal(night ? '#2a6a4a' : '#45b26b'), PH = 1.35, S = .7, wood = stdM(null, grainTex('#c88a55'), .7);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const p = new THREE.Mesh(new THREE.CylinderGeometry(.06, .06, 2.7, 12), pc); p.position.set(sx * S, 1.35, sz * S); tw.add(p); }
    const pl = new THREE.Mesh(new THREE.BoxGeometry(S * 2 + .1, .08, S * 2 + .1), wood); pl.position.y = PH; tw.add(pl);
    const roof = new THREE.Mesh(new THREE.ConeGeometry(1.22, .75, 4, 1), new THREE.MeshStandardMaterial({ color: night ? '#8a2a2a' : '#e8443a', roughness: .45 })); roof.position.y = 3.05; roof.rotation.y = Math.PI / 4; tw.add(roof);
    for (const sx of [-1, 1]) { const pan = new THREE.Mesh(new THREE.BoxGeometry(.05, .7, S * 2), new THREE.MeshStandardMaterial({ color: '#ffd23f', roughness: .45 })); pan.position.set(sx * S, PH + .4, 0); tw.add(pan); const hole = new THREE.Mesh(new THREE.CircleGeometry(.18, 24), stdM('#2a2a2a')); hole.position.set(sx * (S + .03), PH + .42, 0); hole.rotation.y = sx * Math.PI / 2; tw.add(hole); }
    const back = new THREE.Mesh(new THREE.BoxGeometry(S * 2, .7, .05), new THREE.MeshStandardMaterial({ color: '#3d8fe0', roughness: .45 })); back.position.set(0, PH + .4, -S); tw.add(back);
    for (let k = 0; k < 5; k++) { const rung = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .7, 8), metal('#c8c8d0')); rung.rotation.z = Math.PI / 2; rung.position.set(-S - .45, .25 + k * .26, .1); tw.add(rung); } for (const zz of [-.25, .45]) { const rail = new THREE.Mesh(new THREE.CylinderGeometry(.035, .035, 1.6, 8), pc); rail.position.set(-S - .45 - .05, .75, zz - .07); rail.rotation.z = .12; tw.add(rail); }
    const cv = new THREE.CatmullRomCurve3([new THREE.Vector3(S * .1, PH + .05, S), new THREE.Vector3(.15, PH - .25, S + .7), new THREE.Vector3(.45, .55, S + 1.75), new THREE.Vector3(.7, .2, S + 2.45), new THREE.Vector3(.75, .18, S + 2.75)]);
    const sl = new THREE.Mesh(slideGeo(cv, .6, .2, 40), new THREE.MeshPhysicalMaterial({ color: night ? '#a86a10' : '#ffb21a', roughness: .25, clearcoat: .6, side: THREE.DoubleSide })); tw.add(sl);
    tw.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); }
  // песочница с игрушками
  { const sb = new THREE.Group(); sb.position.set(-.3, 0, -6.1); g.add(sb); const wood = stdM(null, grainTex('#d8a060'), .75);
    for (const [w, d, x, z] of [[2.6, .14, 0, 1.2], [2.6, .14, 0, -1.2], [.14, 2.54, -1.23, 0], [.14, 2.54, 1.23, 0]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(w, .26, d), wood); b.position.set(x, .13, z); sb.add(b); }
    const sand = new THREE.Mesh(new THREE.PlaneGeometry(2.36, 2.26, 24, 24), stdM(null, sandT(), .95)); sand.rotation.x = -Math.PI / 2; { const p = sand.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, .17 + noise3(p.getX(i) * 2, 1, p.getY(i) * 2) * .07); sand.geometry.computeVertexNormals(); } sand.position.y = 0; sb.add(sand);
    sb.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; });
    placeProp(g, 'bucket', -.7, .2, -5.8, .9, .3, { color: '#3d8fe0' }); placeProp(g, 'shovel', -.35, .2, -5.6, .9, -.8, { color: '#ffd23f' }); placeProp(g, 'castle', .35, .2, -6.4, .3, .2, { color: '#e8c88a' }); }
  // качалка-балансир
  { const ss = new THREE.Group(); ss.position.set(-6.9, 0, -5.6); ss.rotation.y = .35; g.add(ss); const piv = new THREE.Mesh(new THREE.CylinderGeometry(.12, .2, .45, 12), metal('#e8443a')); piv.position.y = .22; ss.add(piv);
    const bm = new THREE.Group(); bm.position.y = .45; ss.add(bm); const plank = new THREE.Mesh(new THREE.BoxGeometry(3, .07, .3), new THREE.MeshStandardMaterial({ color: '#ffd23f', roughness: .45 })); bm.add(plank);
    for (const sx of [-1, 1]) { const hd = new THREE.Mesh(new THREE.TorusGeometry(.12, .025, 8, 16, Math.PI), metal('#3d8fe0')); hd.position.set(sx * 1.2, .14, 0); hd.rotation.y = Math.PI / 2; bm.add(hd); }
    (g.userData.anims = g.userData.anims || []).push(t => { bm.rotation.z = Math.sin(t * .9) * .18; }); ss.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); }
  // лавочки, фонари, урна
  for (const [x, z, ry] of [[-5.2, -8.4, 0], [5.4, -8.4, 0]]) { const bench = new THREE.Group(); bench.position.set(x, 0, z); bench.rotation.y = ry; g.add(bench); const wm = stdM(null, grainTex('#a8673a'), .75); for (let k = 0; k < 3; k++) { const s2 = new THREE.Mesh(new THREE.BoxGeometry(1.7, .05, .12), wm); s2.position.set(0, .45, -.15 + k * .14); bench.add(s2); } for (let k = 0; k < 2; k++) { const bk = new THREE.Mesh(new THREE.BoxGeometry(1.7, .1, .04), wm); bk.position.set(0, .66 + k * .16, -.25); bk.rotation.x = -.15; bench.add(bk); }
    for (const sx of [-.75, .75]) { const lg = new THREE.Mesh(new THREE.BoxGeometry(.06, .45, .45), stdM('#2f3440', null, .4)); lg.position.set(sx, .22, 0); bench.add(lg); } bench.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); }
  for (const x of [-9, 9]) streetLamp(g, x, -7.8, lit, 'park');
  { const hp = ctex('hops', 256, 512, (q) => { q.clearRect(0, 0, 256, 512); q.strokeStyle = 'rgba(255,255,255,.9)'; q.lineWidth = 7; const cells = [[96, 448], [96, 384], [32, 320], [160, 320], [96, 256], [32, 192], [160, 192], [96, 128]]; cells.forEach(([x, y]) => q.strokeRect(x, y, 64, 64)); q.beginPath(); q.arc(128, 70, 46, Math.PI, 0); q.stroke();
      q.fillStyle = 'rgba(255,240,120,.95)'; q.font = 'bold 40px sans-serif'; q.textAlign = 'center'; q.textBaseline = 'middle'; cells.forEach(([x, y], i) => q.fillText(String(i + 1), x + 32, y + 34)); });
    const hm = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 3.6), new THREE.MeshStandardMaterial({ map: hp, transparent: true, roughness: .9, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 })); hm.rotation.x = -Math.PI / 2; hm.rotation.z = .25; hm.position.set(-5.6, .066, -.4); hm.receiveShadow = true; g.add(hm); }
  // деревья парка, кусты, дома за парком
  const lc = night ? ['#22422e', '#2a4a34', '#1c3a28'] : ['#3f7a32', '#4e8a3a', '#5a9a40', '#6aa848'];
  bigTree(g, -10.8, 0, -9.5, 1.5, lc, r); bigTree(g, 11, 0, -9, 1.6, lc, r); bigTree(g, -1.5, 0, -15, 1.3, lc, r, { dens: 130, leaf: .21 }); bigTree(g, 7, 0, -16, 1.2, lc, r, { dens: 130, leaf: .21 });
  for (let i = 0; i < 14; i++) { const x = -11 + i * 1.7 + (r() - .5) * .6; if (Math.abs(x) < 1.6) continue; bushLite(g, x, 0, -10.2 + (r() - .5) * .5, .8 + r() * .3, lc[i % 3], r); }
  const ac = ['#f2d6b0', '#e8eef2', '#f6e0d0', '#dde8d0', '#f0c8b8'];
  for (const [x, z, w, f] of [[-34, -78, 18, 7], [-8, -88, 16, 9], [16, -80, 20, 7], [42, -92, 18, 10], [-60, -95, 20, 9]]) { const b = aptBlock(w, f, ac[(r() * ac.length) | 0], night, r); b.position.set(x, H(x, z) - .1, z); b.rotation.y = (r() - .5) * .2; g.add(b); }
  wildflowers(g, r, { x0: -14, x1: 14, z0: 2.5, z1: 7, n: 1500, skip, mix: { daisy: 1, butter: .9, clover: .6 } });
  suburbBack(g, r, H, { night, eve, z0: -22 });
  if (night) { const fl = []; for (let i = 0; i < 30; i++) fl.push([(r() - .5) * 18, .4 + r() * 1.4, -10 + r() * 6]); glowPoints(g, fl, '#d8ff7a', .18, 0); } else butterflies(g, r, 2, [-6, 6, -6, -1], ['#ffd23f', '#ff8a3d']);
  C.rays = night ? 0 : eve ? .5 : .25; C.grade = night ? 'night' : eve ? 'sunset' : 'meadow'; }
// фонарь: классический (улица) или парковый; ночью горит
function streetLamp(g, x, z, lit, kind, noLight) { const lp = new THREE.Group(); lp.position.set(x, 0, z); g.add(lp); const dm = new THREE.MeshStandardMaterial({ color: '#23282e', roughness: .4, metalness: .5 });
  const base = new THREE.Mesh(new THREE.CylinderGeometry(.13, .17, .4, 12), dm); base.position.y = .2; lp.add(base); const pole = new THREE.Mesh(new THREE.CylinderGeometry(.045, .06, 3.3, 10), dm); pole.position.y = 1.85; lp.add(pole);
  const cap = new THREE.Mesh(new THREE.ConeGeometry(.24, .22, 6), dm); cap.position.y = 3.95; lp.add(cap); const tip = new THREE.Mesh(G.sph(.04, 8, 6), dm); tip.position.y = 4.08; lp.add(tip);
  const glass = new THREE.Mesh(new THREE.CylinderGeometry(.19, .12, .4, 6), lit ? new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd890').multiplyScalar(2.6) }) : new THREE.MeshPhysicalMaterial({ color: '#f4f0e0', roughness: .1, transmission: 0, clearcoat: 1, emissive: '#3a3020', emissiveIntensity: .3 })); glass.position.y = 3.65; lp.add(glass);
  const ring = new THREE.Mesh(new THREE.CylinderGeometry(.14, .14, .05, 6), dm); ring.position.y = 3.43; lp.add(ring);
  if (lit && !noLight) { const pl = new THREE.PointLight(0xffc88a, 9, 9, 1.7); pl.position.y = 3.5; lp.add(pl); }
  lp.traverse(q => { if (q.isMesh) { q.castShadow = !q.material.isMeshBasicMaterial; q.receiveShadow = true; } }); return lp; }
// ================= ЗИМА: поляна в снегу, ели под снежными шапками, замёрзший пруд, снеговик и санки, избушка с тёплым окном =================
function snowMat(map) { return new THREE.MeshPhysicalMaterial({ color: 0xffffff, map: map || snowT(), roughness: .62, sheen: 1, sheenRoughness: .4, sheenColor: new THREE.Color('#e4f0ff'), envMapIntensity: .7 }); }
function snowCapGeo() { if (envC.scap) return envC.scap; const g = new THREE.ConeGeometry(1, .5, 28, 3, true); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = Math.atan2(z, x); if (y < -.2) { const k = 1 + .06 * Math.sin(a * 9); p.setXYZ(i, x * k, y - .1 * Math.max(0, Math.sin(a * 9)) - .04, z * k); } }
  g.computeVertexNormals(); return (envC.scap = g); }
function snowFir(g, x, y, z, s, r, night) { const t = new THREE.Group(); t.position.set(x, y, z); t.scale.setScalar(s); g.add(t); const bark = new THREE.MeshStandardMaterial({ map: barkTex(), roughness: .95 });
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(.09, .17, 1.4, 10), bark); tr.position.y = .7; tr.castShadow = true; t.add(tr); const cols = night ? ['#1d3a32', '#234438'] : ['#2a5a46', '#346a52', '#24503e'];
  const sm = snowMat(); for (let i = 0; i < 5; i++) { const R = 1.12 - i * .2, Hh = 1.0, yy = .75 + i * .52;
    const ic = new THREE.Mesh(G.cone(R * .82, Hh * .92, 16), matte(new THREE.Color(cols[0]).multiplyScalar(.6).getStyle())); ic.position.y = yy + Hh / 2; ic.castShadow = true; t.add(ic);
    const n = Math.round(Math.PI * R * Math.hypot(R, Hh) * 520), pts = []; for (let k = 0; k < n; k++) { const tt = Math.sqrt(r()), a = r() * Math.PI * 2, rad = R * tt; const p = new THREE.Vector3(Math.cos(a) * rad, yy + Hh - tt * Hh, Math.sin(a) * rad); pts.push([p, new THREE.Vector3(Math.cos(a), -.55 + (r() - .5) * .3, Math.sin(a)).normalize()]); }
    leafCloud(t, pts, cols, .17, true);
    const cap = new THREE.Mesh(snowCapGeo(), sm); cap.scale.set(R * .86, Hh * .9, R * .86); cap.position.y = yy + Hh * .62; cap.castShadow = true; cap.receiveShadow = true; t.add(cap); }
  return t; }
function snowFirBlobGeo() { if (envC.sfb) return envC.sfb; const parts = []; const col3 = (geo, c) => { geo.computeVertexNormals(); const p = geo.attributes.position, C = new Float32Array(p.count * 3), q = new THREE.Color(c); for (let i = 0; i < p.count; i++) { C[i * 3] = q.r; C[i * 3 + 1] = q.g; C[i * 3 + 2] = q.b; } geo.setAttribute('color', new THREE.BufferAttribute(C, 3)); parts.push(geo); };
  const tr = new THREE.CylinderGeometry(.07, .12, 1, 6); tr.translate(0, .5, 0); col3(tr, '#4a3424');
  for (let i = 0; i < 5; i++) { const R = .95 - i * .17, y = .55 + i * .55; const c = new THREE.ConeGeometry(R, 1.05, 10, 1); c.translate(0, y + .52, 0); col3(c, '#5a7a70'); const sc = new THREE.ConeGeometry(R * .82, .55, 10, 1, true); sc.translate(0, y + .82, 0); col3(sc, '#ffffff'); }
  return (envC.sfb = mergeGeos(parts)); }
function winterHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening';
  const C = cineSky(g, 'winter', time, '#d8e2ee');
  const PDX = 5.4, PDZ = -4.6, pd = (x, z) => Math.sqrt(((x - PDX) / 3.3) ** 2 + ((z - PDZ) / 1.6) ** 2), inPond = (x, z) => pd(x, z) < 1;
  const H = (x, z) => smooth(1, 1.9, pd(x, z)) * (.35 * smooth(-3, -9, z) * fbm2(x * .2, z * .2, 2) + smooth(-9, -40, z) * (1.5 + 3.5 * fbm2(x * .025 + 4, z * .03, 3)) + .25 * smooth(4, 12, Math.abs(x)) * fbm2(x * .3, z * .3, 2)) + smooth(-50, -110, z) * (6 + 12 * fbm2(x * .012, 2.2, 3));
  const sn = new THREE.Color(night ? '#7a8ab8' : eve ? '#e2dce4' : '#eef2f8'), sb = new THREE.Color(night ? '#5a6a9a' : eve ? '#b8b4d0' : '#c8d6ea');
  const tm = terrain(g, { w: 320, d: 240, cx: 0, cz: -100, sx: 320, sz: 240, h: (x, z) => inPond(x, z) ? -.06 : H(x, z), c: (x, z, y, out) => { out.copy(sn).lerp(sb, smooth(.4, .7, fbm2(x * .15, z * .15, 2)) * .5); }, mat: snowMat(snowT()) });
  tm.material.vertexColors = true;
  const hill = spec.variant === 'hill', Hh = (x, z) => H(x, z) + (hill ? hillH(x, z) : 0);   // 25.11.2026: зимняя горка — снежный холм позади компании (слева), с него съезжают на санках (действие ride)
  if (hill) { const shC = new THREE.Color(night ? '#45507a' : eve ? '#9a90b8' : '#a9bcd8'), sdx = -.55, sdz = .35;   // склон в тени — голубее (белое на белом иначе не читается)
    terrain(g, { w: 12.6, d: 12.4, cx: -5.2, cz: -6.4, sx: 101, sz: 99, h: (x, z) => H(x, z) + hillH(x, z) - .012, c: (x, z, y, out) => { out.copy(sn).lerp(sb, smooth(.4, .7, fbm2(x * .15, z * .15, 2)) * .5); const e = .15, gx = (hillH(x + e, z) - hillH(x - e, z)) / (2 * e), gz = (hillH(x, z + e) - hillH(x, z - e)) / (2 * e), gl = Math.hypot(gx, gz); if (gl > .02) { const f = clamp(.5 + .5 * (gx * sdx + gz * sdz) / gl, 0, 1); out.lerp(shC, smooth(.1, .8, gl) * (.18 + .5 * f)); } }, mat: tm.material });   // своя мелкая сетка (12 см): основная земля — шагом 1 м, по ней санки то тонули, то висели
    C.floor = (x, z) => { const hh = hillH(x, z); return hh > .015 ? H(x, z) + hh - .012 : 0; }; }
  // пруд — гладкий лёд с отражением неба
  { const iceT = ctex('ice', 512, 256, (q) => { const gr = q.createRadialGradient(256, 128, 10, 256, 128, 270); gr.addColorStop(0, '#2f6aa8'); gr.addColorStop(.7, '#5a9ad0'); gr.addColorStop(1, '#cfe6f6'); q.fillStyle = gr; q.fillRect(0, 0, 512, 256); const rr = rng(3); q.strokeStyle = 'rgba(255,255,255,.55)'; for (let i = 0; i < 26; i++) { q.lineWidth = .8 + rr() * 1.5; q.beginPath(); let x = rr() * 512, y = rr() * 256; q.moveTo(x, y); for (let k = 0; k < 5; k++) { x += (rr() - .5) * 90; y += (rr() - .5) * 50; q.lineTo(x, y); } q.stroke(); }
      q.fillStyle = 'rgba(255,255,255,.35)'; for (let i = 0; i < 40; i++) { q.beginPath(); q.ellipse(rr() * 512, rr() * 256, 6 + rr() * 30, 3 + rr() * 8, rr() * 3, 0, 7); q.fill(); } });
    const ice = new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshPhysicalMaterial({ color: night ? '#8aa8d8' : '#ffffff', map: iceT, roughness: eve ? .6 : .25, metalness: 0, clearcoat: eve ? .25 : .7, clearcoatRoughness: eve ? .55 : .1, envMapIntensity: .45 }));   /* 25.11: вечером низкое солнце давало на льду пруда белое пятно-блик (39-я 3:08) — лёд матовее */ ice.rotation.x = -Math.PI / 2; ice.scale.set(3.25, 1.58, 1); ice.position.set(PDX, .015, PDZ); ice.receiveShadow = true; g.add(ice);
    { const rim = new THREE.Mesh(new THREE.RingGeometry(.97, 1.08, 64), snowMat()); rim.rotation.x = -Math.PI / 2; rim.scale.set(3.3, 1.6, 1); rim.position.set(PDX, .03, PDZ); g.add(rim); } }  // ели в снегу: ближние — подробные, дальние — пачкой
  for (const [x, z, s] of [hill ? [-10.4, -6.2, 1.5] : [-8.6, -4.6, 1.5], [10.4, -8.8, 1.7], [-11.4, -9, 1.9], [10.8, -11, 2], [3.4, -13, 1.6], [-2.4, -15.5, 1.8], [14, -6, 1.6], [-14, -3.5, 1.4]]) snowFir(g, x, Hh(x, z), z, s, r, night);
  const pts = []; for (let i = 0; i < 1100; i++) { const x = (r() - .5) * 300, z = -18 - Math.pow(r(), .75) * 120; if (fbm2(x * .03, z * .035 + 6, 3) < .42 && r() > .1) continue; const s2 = 1.4 + r() * 1.4; pts.push([x, H(x, z) - .1, z, s2, night ? '#8a9ac8' : (r() < .5 ? '#ffffff' : '#e8eef4'), r() * 6]); }
  { const im = new THREE.InstancedMesh(snowFirBlobGeo(), new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, roughness: .85 }), pts.length); pts.forEach(([x, y, z, s2, c, ry], i) => { _q.setFromEuler(new THREE.Euler(0, ry, 0)); _v.set(x, y, z); _s.set(s2, s2 * 1.2, s2); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(c)); }); im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = true; im.receiveShadow = true; g.add(im); }
  // сугробы-кочки
  for (let k = 0; k < 14; k++) { const x = (r() - .5) * 24; if (Math.abs(x) < 4.5) continue; const z = -1 - r() * 7; if (hill && hillH(x, z) > .02) continue;   /* на склоне горки кочка торчала полкой */ const d = new THREE.Mesh(G.sph(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), snowMat()); d.position.set(x, Hh(x, z) - .05, z); d.scale.set(.7 + r() * 1.2, .22 + r() * .25, .6 + r() * .8); d.receiveShadow = true; d.castShadow = true; g.add(d); }
  // снеговик, санки, снежки
  if (!spec.noSnowman) { const sm = hill ? placeProp(g, 'snowman', 1.9, 0, -4.5, 1.7, .2) : placeProp(g, 'snowman', -3.3, 0, -4.4, 1.7, .4);   /* на горке — снеговик сбоку, не на пути санок */ sm.traverse(o => { if (o.isMesh && o.material && o.material.map && o.material.color && o.material.color.r > .9 && o.material.color.g > .9) o.material = snowMat(); }); }
  if (!hill) placeProp(g, 'sled', -4.4, 0, .4, 1.5, .7);   /* на горке у каждого героя свои санки */ for (let k = 0; k < 7; k++) { const b = new THREE.Mesh(G.sph(.1 + r() * .04, 14, 10), snowMat()); b.position.set((hill ? -7.2 : -5.4) + (r() - .5) * .5, .09, (hill ? -.4 : -1.2) + (r() - .5) * .4 - (k > 4 ? 0 : 0));   /* на горке снежки не на пути санок */ if (k > 4) b.position.y = .26; b.castShadow = true; g.add(b); }
  // избушка с тёплым окном и дымком
  if (spec.icicles) {   // 11.12.2026 (серия 59 «Почему сосульки растут вниз?!»): домик ближе, за спинами компании, длинной стороной к камере — по краю крыши ряд сосулек разной длины, на кончиках капельки
    const cx = Number(MK3D.iciX != null ? MK3D.iciX : -.8), cz = Number(MK3D.iciZ != null ? MK3D.iciZ : -10.5), hs = gableHouse({ w: 3.4, d: 3.6, h: 2.1, rh: 1.5, wallMap: grainTex('#8a5a3a'), roof: '#f2f6fc', lit: '#ffc070', chimney: false }); hs.position.set(cx, H(cx, cz) - .05, cz); hs.rotation.y = Math.PI / 2 - .32; g.add(hs);
    hs.traverse(o => { if (o.isMesh && o.material.color && o.material.color.getHex() === new THREE.Color('#f2f6fc').getHex()) o.material = snowMat(); });
    const ir = rng(59), im = icicleMat(), dm = MK3D.hq ? new THREE.MeshPhysicalMaterial({ color: '#cfeeff', roughness: .03, clearcoat: 1, transparent: true, opacity: .85 }) : toon('#cfeeff');
    for (const sd of [-1, 1]) { const n = 13; for (let k = 0; k < n; k++) { const z = -2.05 + (k + .5) * 4.1 / n + (ir() - .5) * .12, len = (.3 + ir() * .62) * (k % 3 === 1 ? 1.25 : 1), rad = .055 + ir() * .04;
        const ic = new THREE.Mesh(icicleGeo(len, rad, ir() * 9), im); ic.position.set(sd * 1.78, 1.86 - len, z); ic.castShadow = true; hs.add(ic);
        if (ir() < .45) { const d = new THREE.Mesh(G.sph(.022, 10, 8), dm); d.scale.set(1, 1.5, 1); d.position.set(sd * 1.78, 1.86 - len - .028, z); hs.add(d); } } }
    const lt = new THREE.PointLight(0xffb070, 3, 6, 1.6); lt.position.set(cx + 2.2, H(cx, cz) + 1.3, cz + .6); g.add(lt); }
  else { const cx = 11.5, cz = -19, hs = gableHouse({ w: 3.4, d: 3, h: 2.1, rh: 1.5, wallMap: grainTex('#8a5a3a'), roof: '#f2f6fc', lit: '#ffc070', chim: '#7a5a48' }); hs.position.set(cx, H(cx, cz) - .05, cz); hs.rotation.y = -.35; g.add(hs);
    hs.traverse(o => { if (o.isMesh && o.material.color && o.material.color.getHex() === new THREE.Color('#f2f6fc').getHex()) o.material = snowMat(); });
    const lt = new THREE.PointLight(0xffb070, 4, 7, 1.6); lt.position.set(cx - .3, H(cx, cz) + 1.3, cz + 2.4); g.add(lt);
    const sp = []; for (let k = 0; k < 14; k++) sp.push([cx + .55, H(cx, cz) + 3.9, cz - .3]); glowPoints(g, sp, night ? '#4a5470' : '#dde2ea', 1.1, 2); }
  // искорки на снегу
  { const sp = []; for (let i = 0; i < 260; i++) { const x = (r() - .5) * 18, z = -7 + r() * 10; sp.push([x, Hh(x, z) + .02, z]); } glowPoints(g, sp, night ? '#a8c0ff' : '#ffffff', .05, 1); }
  C.rays = night ? 0 : eve ? .55 : .3; C.grade = night ? 'night' : eve ? 'sunset' : 'winter';
  C.light = night ? { hs: '#9db4ff', hg: '#4a5a88', hi: .7, sc: '#c4d4ff', si: 2.2, sp: [-4, 9, 6], rc: '#9fc0ff', ri: 2.2, rp: [-5, 4, -6], ei: .55 } : eve ? { hs: '#9a9ae0', hg: '#b8a0b8', hi: .42, sc: '#ffc89a', si: 2.5, sp: [8, 3.4, 2.5], rc: '#ffb080', ri: 1.9, rp: [3, 2.5, -7], ei: .28 } : C.light; }
// ================= ПЛЯЖ: живое море (волны, блики солнца, пена у берега, мокрый песок), пальмы, зонтик и полотенце, остров и парусник вдали =================
const SEA_VS = `uniform float uT; varying vec3 vW; varying float vFog;
void main(){ vec3 p = position; vec4 w = modelMatrix * vec4(p, 1.); float d = max(0., -w.z - 4.);
  w.y += (sin(w.x * .35 + uT * 1.2) * .06 + sin(w.z * .5 - uT * 1.6 + w.x * .1) * .08 + sin(w.z * 1.3 - uT * 2.1) * .025) * smoothstep(0., 6., d);
  vW = w.xyz; vec4 mv = viewMatrix * w; vFog = -mv.z; gl_Position = projectionMatrix * mv; }`;
const SEA_FS = `uniform float uT, uFogD; uniform vec3 uDeep, uShal, uSkyH, uSkyZ, uSun, uSunC, uFogC, uFoam; uniform float uShore; varying vec3 vW; varying float vFog;
float wh(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float wn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(wh(i), wh(i + vec2(1, 0)), f.x), mix(wh(i + vec2(0, 1)), wh(i + vec2(1, 1)), f.x), f.y); }
float hgt(vec2 p){ return wn(p * 1.1 + vec2(uT * .25, uT * .4)) * .55 + wn(p * 2.7 - vec2(uT * .5, uT * .2)) * .3 + wn(p * 6.3 + vec2(uT * .9, -uT * .6)) * .15; }
void main(){ vec3 V = normalize(cameraPosition - vW); vec2 q = vW.xz; float e = .06;
  float dd = max(0., -vW.z + uShore); float sc = mix(1.6, .35, smoothstep(0., 60., dd));
  vec3 N = normalize(vec3((hgt(q * sc - vec2(e, 0.)) - hgt(q * sc + vec2(e, 0.))) * mix(.9, .45, smoothstep(5., 80., dd)), 1., (hgt(q * sc - vec2(0., e)) - hgt(q * sc + vec2(0., e))) * mix(.9, .45, smoothstep(5., 80., dd))));
  float fr = .03 + .97 * pow(1. - max(dot(N, V), 0.), 5.); vec3 R = reflect(-V, N); vec3 sky = mix(uSkyH, uSkyZ, smoothstep(0., .5, R.y));
  vec3 base = mix(uShal, uDeep, smoothstep(0., 22., dd)); base *= .85 + .3 * hgt(q * .3);
  vec3 c = mix(base, sky, fr * .9);
  float sp = pow(max(dot(R, uSun), 0.), 380.) * 26. + pow(max(dot(R, uSun), 0.), 40.) * .6; c += uSunC * sp;
  float fl = smoothstep(.0, .9, 1. - dd / 1.1) * (.55 + .45 * sin(uT * 1.3 + vW.x * .7)) + smoothstep(.62, .78, hgt(q * 1.3 + vec2(0., uT * .3))) * (1. - smoothstep(.5, 3.5, dd)) * .7;
  c = mix(c, uFoam, clamp(fl, 0., 1.) * .85);
  float f = 1. - exp(-pow(vFog * uFogD, 2.)); c = mix(c, uFogC, f);
  gl_FragColor = vec4(c, 1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;
function seaHQ(g, p, shoreZ, night, eve) { const fogC = col(p.fog[0]); const u = { uT: windU, uFogD: { value: p.fog[1] }, uFogC: { value: fogC }, uDeep: { value: col(night ? '#0a1a3a' : eve ? '#1c3a6a' : '#0e5a9a') }, uShal: { value: col(night ? '#1a3a5a' : eve ? '#3a7a8a' : '#2ab8c0') },
    uSkyH: { value: col(p.hor) }, uSkyZ: { value: col(p.mid) }, uSun: { value: new THREE.Vector3(...p.sun).normalize() }, uSunC: { value: col(p.sunC) }, uFoam: { value: col(night ? '#8a9ab8' : '#ffffff') }, uShore: { value: shoreZ } };
  const m = new THREE.ShaderMaterial({ uniforms: u, vertexShader: SEA_VS, fragmentShader: SEA_FS }); const geo = new THREE.PlaneGeometry(420, 200, 200, 80); geo.rotateX(-Math.PI / 2); geo.translate(0, 0, shoreZ - 100);
  const sea = new THREE.Mesh(geo, m); sea.position.y = -.1; sea.frustumCulled = false; sea.userData.keep = true; g.add(sea); return sea; }
function palmHQ(g, x, z, Hh, lean, r, night) { const t = new THREE.Group(); t.position.set(x, 0, z); g.add(t); const tm = new THREE.MeshStandardMaterial({ color: night ? '#5a4a3a' : '#9a7a54', roughness: .9 }), n = 14;
  const cv = new THREE.QuadraticBezierCurve3(new THREE.Vector3(0, 0, 0), new THREE.Vector3(lean * .2, Hh * .55, 0), new THREE.Vector3(lean, Hh, lean * .15));
  for (let i = 0; i < n; i++) { const a = cv.getPoint(i / n), b = cv.getPoint((i + 1) / n), d = b.clone().sub(a), L = d.length(); const s = new THREE.Mesh(new THREE.CylinderGeometry(.13 - i * .004, .16 - i * .004, L * 1.05, 12), tm); s.position.copy(a).add(b).multiplyScalar(.5); s.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); s.castShadow = true; t.add(s);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(.15 - i * .004, .02, 6, 14), tm); ring.position.copy(a); ring.quaternion.copy(s.quaternion); ring.rotateX(Math.PI / 2); t.add(ring); }
  const top = cv.getPoint(1), pts = []; for (let k = 0; k < 9; k++) { const a = k / 9 * Math.PI * 2 + r() * .3, L = 1.9 + r() * .5, droop = .9 + r() * .4; const fc = new THREE.QuadraticBezierCurve3(top, top.clone().add(new THREE.Vector3(Math.cos(a) * L * .5, .45, Math.sin(a) * L * .5)), top.clone().add(new THREE.Vector3(Math.cos(a) * L, -droop, Math.sin(a) * L)));
    for (let q = 0; q < 36; q++) { const tt = q / 36, p = fc.getPoint(tt), tg = fc.getTangent(tt), sd = new THREE.Vector3(-Math.sin(a), 0, Math.cos(a)); for (const s2 of [-1, 1]) pts.push([p.clone(), sd.clone().multiplyScalar(s2).add(tg.clone().multiplyScalar(.4)).add(new THREE.Vector3(0, -.5, 0)).normalize()]); } }
  leafCloud(t, pts, night ? ['#1f4a2a', '#2a5a30'] : ['#3f9a3a', '#4fae45', '#358a32', '#5ab84a'], .5, true);
  for (let k = 0; k < 4; k++) { const cn = new THREE.Mesh(G.sph(.12, 14, 10), stdM('#6b4a2a', null, .6)); cn.position.copy(top).add(new THREE.Vector3(Math.cos(k * 1.7) * .17, -.18, Math.sin(k * 1.7) * .17)); cn.castShadow = true; t.add(cn); }
  return t; }
function beachUmbrella(g, x, z, cols) { const u = new THREE.Group(); u.position.set(x, 0, z); u.rotation.z = .08; g.add(u); const pole = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, 2.4, 8), stdM('#f4f0e8', null, .4)); pole.position.y = 1.2; u.add(pole);
  const geo = new THREE.ConeGeometry(1.45, .55, 16, 2, true); { const p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)); if (p.getY(i) < 0) p.setY(i, p.getY(i) - .07 * Math.abs(Math.cos(a * 8))); } geo.computeVertexNormals(); }
  const tex = canvasTex(256, 16, (c) => { for (let i = 0; i < 16; i++) { c.fillStyle = cols[i % cols.length]; c.fillRect(i * 16, 0, 17, 16); } }); const top = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, side: THREE.DoubleSide, roughness: .7 })); top.position.y = 2.42; top.castShadow = true; u.add(top);
  const knob = new THREE.Mesh(G.sph(.05, 10, 8), stdM('#f4f0e8')); knob.position.y = 2.72; u.add(knob); return u; }
function beachHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening';
  const C = cineSky(g, 'beach', time, '#e8d4a8'); const SH = -4.6;
  const H = (x, z) => { if (z > -2.4) return .012 * fbm2(x * .6, z * .6, 2) * smooth(-2.4, -1.6, z) + smooth(3, 9, z) * .25; const k = (z + 2.4) / (SH + 2.4); return -.075 * k * k + .012 * fbm2(x * .6, z * .6, 2) * (1 - k) - Math.max(0, SH - z) * .05; };
  const dry = new THREE.Color(night ? '#a8a6b8' : eve ? '#e2ccd0' : '#efe2c6'), wet = new THREE.Color(night ? '#4a4a5a' : eve ? '#9a8088' : '#c2a888');
  const sm = new THREE.MeshPhysicalMaterial({ color: 0xffffff, vertexColors: true, map: sandT(), roughness: .9, clearcoat: 0 });
  terrain(g, { w: 300, d: 60, cx: 0, cz: 14, sx: 260, sz: 90, h: H, mat: sm, c: (x, z, y, out) => { out.copy(dry).multiplyScalar(.94 + .12 * fbm2(x * .3, z * .3, 3)).lerp(wet, smooth(SH + 1.6, SH + .1, z)); } });
  seaHQ(g, C.p, SH, night, eve);
  // остров с пальмами и парусник на горизонте
  { const isl = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 16, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: night ? '#1a3a2a' : '#4a8a4a', roughness: .9 })); isl.scale.set(16, 4.5, 7); isl.position.set(34, -.3, -88); g.add(isl);
    const sandI = new THREE.Mesh(new THREE.CylinderGeometry(17, 17.5, .5, 40), stdM(night ? '#5a5a6a' : '#f0d8a0')); sandI.scale.z = .45; sandI.position.set(34, -.15, -88); g.add(sandI);
    const pt = []; for (let k = 0; k < 26; k++) pt.push([34 + (r() - .5) * 22, 1.2 + r() * 2.2, -88 + (r() - .5) * 5, 1.6 + r() * .8, night ? '#1a3a24' : '#3f7a3a', r() * 6]); blobTrees(g, pt, 'round');
    const boat = new THREE.Group(); boat.position.set(-22, -.05, -70); g.add(boat); const hull = new THREE.Mesh(new THREE.CylinderGeometry(.01, .6, 3.2, 3, 1), stdM('#f4f0e8')); hull.rotation.set(0, 0, Math.PI / 2); hull.scale.set(1, 1, .5); hull.position.y = .25; boat.add(hull);
    const sail = new THREE.Mesh(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, .5, 0), new THREE.Vector3(0, 3.6, 0), new THREE.Vector3(1.5, .6, 0)]), new THREE.MeshStandardMaterial({ color: '#ffffff', side: THREE.DoubleSide, emissive: '#ffffff', emissiveIntensity: .15 })); sail.geometry.computeVertexNormals(); boat.add(sail); const sail2 = sail.clone(); sail2.scale.x = -.7; sail2.material = stdM('#e8344e'); sail2.material.side = THREE.DoubleSide; boat.add(sail2);
    (g.userData.anims = g.userData.anims || []).push(t => { boat.position.y = -.05 + Math.sin(t * 1.1) * .06; boat.rotation.z = Math.sin(t * .9) * .03; }); }
  // пальмы, камни у воды
  palmHQ(g, 6.4, -2.6, 5.2, -1.4, r, night); palmHQ(g, 9.2, -5.2, 6.2, -.8, r, night); palmHQ(g, -9.8, -3.4, 5.6, 1.5, r, night);
  { const rm = new THREE.MeshPhysicalMaterial({ color: night ? '#4a4a58' : '#8a8478', roughness: .7, clearcoat: .3 }); for (const [x, z, s] of [[-9.4, -5.9, .9], [-8.2, -6.6, .55], [-10.8, -7.2, 1.2], [11.5, -5.2, .8], [12.6, -6, .5]]) { const geo = new THREE.SphereGeometry(1, 40, 24), p = geo.attributes.position, v = new THREE.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); v.multiplyScalar(.82 + noise3(v.x * 1.6 + x, v.y * 1.6, v.z * 1.6) * .35); p.setXYZ(i, v.x, v.y * .7, v.z); } geo.computeVertexNormals(); const m = new THREE.Mesh(geo, rm); m.scale.setScalar(s); m.position.set(x, .1 * s, z); m.castShadow = m.receiveShadow = true; g.add(m); } }
  // зонтик, полотенце, ведёрко с лопаткой, мяч, замок из песка, ракушки и звёзды
  beachUmbrella(g, -4.4, -1.9, ['#e8344e', '#ffffff']);
  { const tw = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 2), stdM(null, stripesT(['#3d8fe0', '#ffffff', '#ffd23f', '#ffffff'], true), .9)); tw.rotation.set(-Math.PI / 2, 0, .3); tw.position.set(-4.1, .01, -.9); tw.receiveShadow = true; g.add(tw); }
  placeProp(g, 'bucket', -2.4, 0, -1.6, 1.2, .4, { color: '#ff8a3d' }); placeProp(g, 'shovel', -2.0, 0, -1.4, 1.2, -.6, { color: '#3d8fe0' }); placeProp(g, 'ball', 3.2, 0, -1.8, 1.5, 0);
  { const sc = placeProp(g, 'castle', -6.2, 0, -2.6, .55, .3, { color: '#e8c88a' }); sc.traverse(o => { if (o.isMesh && o.material && o.material.map) o.material = stdM('#e2c584', sandT(), .95); }); }
  for (let k = 0; k < 4; k++) { const st = placeProp(g, 'star', -1 + k * 3.1, 0, 1.5 + k * .3, .45, k); st.rotation.x = -Math.PI / 2; st.position.y = .02; st.traverse(o => { if (o.isMesh) o.material = stdM(k % 2 ? '#ff8a3d' : '#ff6a6a', null, .6); }); }
  { const im = new THREE.InstancedMesh(G.sph(1, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .4 }), 30); for (let i = 0; i < 30; i++) { _v.set((r() - .5) * 16, 0, -3.8 + r() * 7); _q.setFromEuler(new THREE.Euler(0, r() * 6, 0)); const k = .04 + r() * .04; _s.set(k, k * .6, k * 1.3); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(['#ffd8e0', '#ffffff', '#f8e0c0', '#ffc8b0'][i % 4])); } im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = true; g.add(im); }
  // чайки
  { const gl = []; const wg = new THREE.BufferGeometry(); wg.setAttribute('position', new THREE.Float32BufferAttribute([-.5, .1, 0, 0, 0, 0, .5, .1, 0, -.5, .1, 0, 0, 0, 0, 0, -.02, .12, 0, 0, 0, .5, .1, 0, 0, -.02, .12], 3)); wg.computeVertexNormals();
    for (let k = 0; k < (night ? 0 : 4); k++) { const b = new THREE.Mesh(wg, new THREE.MeshStandardMaterial({ color: '#ffffff', side: THREE.DoubleSide, roughness: .6 })); b.scale.setScalar(.7); g.add(b); gl.push({ b, x: -12 + k * 8, y: 6 + r() * 3, z: -14 - r() * 10, ph: r() * 6 }); }
    (g.userData.anims = g.userData.anims || []).push(t => { for (const q of gl) { q.b.position.set(q.x + Math.sin(t * .15 + q.ph) * 6, q.y + Math.sin(t * .7 + q.ph) * .4, q.z); q.b.scale.y = .7 * (1 + Math.sin(t * 5 + q.ph) * .5); } }); }
  C.rays = night ? 0 : eve ? .42 : .2; C.grade = night ? 'night' : eve ? 'sunset' : 'beach'; C.bg = col(C.p.hor); if (eve) C.light = Object.assign({}, C.light, { sp: [-7, 3.4, 3], rp: [-3, 2.5, -7], si: 3.4 }); }
// ================= УЛИЦА: старый уютный город — дома с лавками и маркизами, балконы с цветами, брусчатка, фонари, кафе, деревья в кадках =================
function cobbleT(c) { return ctex('cob' + c, 512, 512, (g) => { g.fillStyle = shadeC(c, .58); g.fillRect(0, 0, 512, 512); const r = rng(55); // камни разного размера рядами, швы, у каждого свой оттенок; бесшовно
  const rr = (x, y, w, h, k) => { g.beginPath(); g.moveTo(x + k, y); g.lineTo(x + w - k, y); g.quadraticCurveTo(x + w, y, x + w, y + k); g.lineTo(x + w, y + h - k); g.quadraticCurveTo(x + w, y + h, x + w - k, y + h); g.lineTo(x + k, y + h); g.quadraticCurveTo(x, y + h, x, y + h - k); g.lineTo(x, y + k); g.quadraticCurveTo(x, y, x + k, y); g.fill(); };
  for (let y = 0; y < 512; y += 32) { let x = -r() * 30; while (x < 512) { const w = 26 + r() * 22, h = 27 + r() * 3, col = shadeC(c, .8 + r() * .28), dx = (r() - .5) * 2;
    for (const ox of [0, 512]) { g.fillStyle = col; rr(x + ox + dx + 1.5, y + 2, w - 3, h - 3, 8); g.fillStyle = 'rgba(255,255,255,.07)'; rr(x + ox + dx + 4, y + 4, w - 9, h * .45, 6); g.fillStyle = 'rgba(0,0,0,.08)'; rr(x + ox + dx + 3, y + h * .62, w - 7, h * .3, 6); }
    x += w; } }
  for (let i = 0; i < 6000; i++) { g.fillStyle = r() < .5 ? 'rgba(0,0,0,.08)' : 'rgba(255,255,255,.07)'; g.fillRect(r() * 512, r() * 512, 1 + r() * 2, 1 + r() * 2); } }, [16, 6]); }
function shopT(kind, lit) { return ctex('shop' + kind + (lit ? 'L' : ''), 256, 192, (g) => { const r = rng(kind * 7 + 3); const gr = g.createLinearGradient(0, 0, 0, 192); gr.addColorStop(0, lit ? '#ffe2b0' : '#8a7a68'); gr.addColorStop(1, lit ? '#e8a868' : '#5a4a3a'); g.fillStyle = gr; g.fillRect(0, 0, 256, 192);
  if (lit) { const lg = g.createRadialGradient(128, 20, 4, 128, 20, 120); lg.addColorStop(0, 'rgba(255,255,230,.9)'); lg.addColorStop(1, 'rgba(255,255,230,0)'); g.fillStyle = lg; g.fillRect(0, 0, 256, 192); }
  const items = [['#c8742a', '#e8a85a', '#f4d8a0'], ['#e8344e', '#ffd23f', '#3d8fe0', '#4fae5a'], ['#f4f0e8', '#ffb8c8', '#c8e8ff']][kind % 3]; g.fillStyle = lit ? '#8a5a3a' : '#3a2a20';
  for (const y of [70, 120, 168]) { g.fillRect(10, y, 236, 6); for (let x = 16; x < 240; x += 14 + r() * 10) { g.fillStyle = shadeC(items[(r() * items.length) | 0], lit ? 1 : .55); const h = 14 + r() * 22, w = 10 + r() * 10; if (kind % 3 === 0) { g.beginPath(); g.ellipse(x + w / 2, y - h * .35, w * .7, h * .38, 0, 0, 7); g.fill(); } else g.fillRect(x, y - h, w, h); g.fillStyle = lit ? '#8a5a3a' : '#3a2a20'; } }
  g.fillStyle = lit ? 'rgba(255,255,255,.25)' : 'rgba(255,255,255,.1)'; g.beginPath(); g.moveTo(20, 0); g.lineTo(70, 0); g.lineTo(20, 120); g.lineTo(0, 120); g.fill(); }); }
function facade(g, x0, w, floors, o, r) { const b = new THREE.Group(); b.position.set(x0 + w / 2, 0, o.z); g.add(b); const GF = 3.2, FH = 2.75, Hh = GF + floors * FH, D = 7, lit = o.lit;
  const wallM = o.brick ? stdM(null, brickT(o.c), .9) : stdM(null, plasterT(o.c), .9), trim = stdM(lightC(o.c, .55), null, .7);
  const wall = new THREE.Mesh(new THREE.BoxGeometry(w - .04, Hh, D), wallM); wall.position.set(0, Hh / 2, -D / 2); b.add(wall);
  const base = new THREE.Mesh(new THREE.BoxGeometry(w - .02, GF, .12), stdM(shadeC(o.c, .78), null, .85)); base.position.set(0, GF / 2, .04); b.add(base);
  for (let f = 0; f <= floors; f++) { const cor = new THREE.Mesh(new THREE.BoxGeometry(w, f === floors ? .32 : .14, f === floors ? .32 : .16), trim); cor.position.set(0, GF + f * FH - (f === floors ? 0 : .02), f === floors ? .1 : .06); b.add(cor); }
  // лавка: витрина, дверь, маркиза, вывеска-значок
  const sk = (o.c.charCodeAt(1) + o.c.charCodeAt(3)) % 3, shop = new THREE.Mesh(new THREE.PlaneGeometry(w * .52, 1.7), lit ? new THREE.MeshBasicMaterial({ map: shopT(sk, true), color: new THREE.Color(1.25, 1.25, 1.25) }) : new THREE.MeshPhysicalMaterial({ map: shopT(sk, false), roughness: .08, clearcoat: 1, envMapIntensity: 1.2 })); shop.position.set(-w * .14, 1.55, .11); b.add(shop);
  for (const [bw, bh, bx, by] of [[w * .52 + .12, .1, -w * .14, 2.43], [w * .52 + .12, .26, -w * .14, .6], [.08, 1.8, -w * .14 - w * .26, 1.55], [.08, 1.8, -w * .14 + w * .26, 1.55], [.05, 1.7, -w * .14, 1.55]]) { const q = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, .1), stdM(o.shopC || '#2f4a5a', null, .5)); q.position.set(bx, by, .14); b.add(q); }
  const dr = new THREE.Mesh(new THREE.BoxGeometry(.95, 2.2, .08), stdM(null, grainTex(o.doorC || '#6a4430'), .6)); dr.position.set(w * .3, 1.1, .12); b.add(dr); const dg = new THREE.Mesh(new THREE.PlaneGeometry(.55, .8), winGlass(lit ? '#ffd49a' : null)); dg.position.set(w * .3, 1.55, .17); b.add(dg);
  const aw = new THREE.Mesh(new THREE.BoxGeometry(w * .62, .03, 1.05), stdM(null, stripesT(o.aw || ['#e8344e', '#ffffff'], true), .8)); aw.position.set(-w * .14, 2.78, .55); aw.rotation.x = .38; b.add(aw); const val = new THREE.Mesh(new THREE.BoxGeometry(w * .62, .22, .02), aw.material); val.position.set(-w * .14, 2.5, 1.02); b.add(val);
  if (o.sign) { const sg = new THREE.Mesh(new THREE.CylinderGeometry(.32, .32, .05, 24), stdM(o.signC || '#2f6a4a', null, .5)); sg.rotation.x = Math.PI / 2; sg.position.set(w * .3, 2.75, .45); b.add(sg); const ic = new THREE.Mesh(o.sign === 'cup' ? new THREE.CylinderGeometry(.11, .08, .14, 16) : o.sign === 'bread' ? new THREE.CapsuleGeometry(.07, .14, 4, 10) : G.sph(.1, 14, 10), stdM('#f6e8c8', null, .5)); if (o.sign === 'bread') ic.rotation.z = Math.PI / 2; ic.position.set(w * .3, 2.75, .5); b.add(ic); }
  // этажи: окна с ставнями, балкончики
  const nW = Math.max(1, Math.round((w - .4) / 1.25)); for (let f = 0; f < floors; f++) for (let i = 0; i < nW; i++) { const x = -w / 2 + (i + .5) * w / nW, y = GF + f * FH + 1.35, on = lit && r() < .5;
    windowHQ(b, x, y, .03, { w: .82, h: 1.35, lit: on ? '#ffc070' : null, frame: '#f6f2ea', shut: o.shut && (i + f) % 2 === 0 ? o.shut : null, box: !o.shut && r() < .35 ? ['#ff4d6d', '#ffd23f', '#ffffff'] : null }, r);
    if (o.balc && f === 0 && i % 2 === 1) { const bl = new THREE.Mesh(new THREE.BoxGeometry(1.3, .08, .55), trim); bl.position.set(x, y - .78, .3); b.add(bl); for (let k = 0; k <= 8; k++) { const rail = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, .5, 5), new THREE.MeshStandardMaterial({ color: '#23282e', roughness: .4, metalness: .5 })); rail.position.set(x - .62 + k * .155, y - .5, .55); b.add(rail); } const top = new THREE.Mesh(new THREE.BoxGeometry(1.3, .03, .03), new THREE.MeshStandardMaterial({ color: '#23282e', metalness: .5, roughness: .4 })); top.position.set(x, y - .25, .56); b.add(top); } }
  // крыша: черепица скатом к улице, трубы
  const roofM = stdM(null, (() => { const t = shingleTex(o.roof || '#b8583a').clone(); t.needsUpdate = true; t.repeat.set(Math.max(1, w / 2), 2); return t; })(), .8); const rf = new THREE.Mesh(new THREE.BoxGeometry(w + .1, .12, 4.2), roofM); rf.position.set(0, Hh + 1.05, -1.6); rf.rotation.x = -.62; b.add(rf);
  if (r() < .7) { const ch = new THREE.Mesh(new THREE.BoxGeometry(.4, 1.2, .4), stdM(null, brickT('#a8563f'), .9)); ch.position.set((r() - .5) * w * .6, Hh + 1.6, -2.2); b.add(ch); }
  if (o.dormer) { const dm = gableHouse({ w: 1.1, d: 1.2, h: .9, rh: .55, ov: .08, wall: o.c, roof: o.roof || '#b8583a', chimney: false, door: false, lit: lit && r() < .5 ? '#ffc070' : null }); dm.position.set(0, Hh + .35, -.9); b.add(dm); }
  b.traverse(q => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); return mergeStatic(b); }
function streetHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening', lit = night || eve;
  const C = cineSky(g, 'street', time, '#9a948a'); const SX = 6.3;
  // мостовая: улочка уходит вдаль, посередине — желобок
  { const st = new THREE.Mesh(new THREE.PlaneGeometry(SX * 2 + 1, 90), stdM(null, (() => { const t = cobbleT(night ? '#8a8a98' : '#c4b8a4').clone(); t.needsUpdate = true; t.repeat.set(3.9, 26); return t; })(), .75)); st.rotation.x = -Math.PI / 2; st.position.set(0, .002, -30); st.receiveShadow = true; g.add(st);
    const gut = new THREE.Mesh(new THREE.PlaneGeometry(.42, 90), stdM(null, (() => { const t = tilesT(night ? '#6a6a78' : '#9a9284', 2).clone(); t.needsUpdate = true; t.repeat.set(1, 200); return t; })(), .5)); gut.rotation.x = -Math.PI / 2; gut.position.set(0, .006, -30); gut.receiveShadow = true; g.add(gut);
    for (const sd of [-1, 1]) { const sw = new THREE.Mesh(new THREE.BoxGeometry(1.3, .1, 90), stdM(null, (() => { const t = tilesT(night ? '#9a9aa8' : '#d8d0c0', 4).clone(); t.needsUpdate = true; t.repeat.set(1.3, 90); return t; })(), .85)); sw.position.set(sd * (SX - .65), .05, -30); sw.receiveShadow = true; g.add(sw); }
    const back = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), stdM('#8a8478')); back.rotation.x = -Math.PI / 2; back.position.set(0, -.02, -60); g.add(back); }
  // дома по обе стороны (фасадом к улице)
  const pal = [['#f2c4a0', '#b8583a'], ['#f6e2a8', '#a85a3a'], ['#c8e0d8', '#5a6a7a'], ['#e8a890', '#7a4a3a'], ['#f4ecde', '#b8583a'], ['#b8d0e8', '#5a5a6a'], ['#f2d0d8', '#9a4a3a'], ['#d8e4b8', '#7a5a4a']];
  const aws = [['#e8344e', '#ffffff'], ['#2f7a5a', '#f4f0e0'], ['#3d6fc0', '#ffffff'], ['#f29e2c', '#ffffff'], ['#7a4ab0', '#f4f0e0']], signs = ['cup', 'bread', 'ball', null];
  let k = 0; for (const sd of [-1, 1]) { const side = new THREE.Group(); side.position.set(sd * SX, 0, 0); side.rotation.y = -sd * Math.PI / 2; g.add(side);
    let x = sd < 0 ? -9 : -48; const end = sd < 0 ? 48 : 9; while (x < end) { const w = 3.6 + r() * 1.6, f = 2 + ((r() * 3) | 0), pc = pal[k % pal.length];
      facade(side, x, w, f, { z: 0, c: pc[0], roof: pc[1], brick: k % 4 === 2, shut: k % 3 === 0 ? '#4f8a6a' : k % 3 === 1 ? '#3d6fa0' : null, balc: k % 2 === 1, aw: aws[k % aws.length], sign: signs[k % 4], signC: ['#2f6a4a', '#8a3a2a', '#2f4a8a'][k % 3], dormer: f === 2 && r() < .6, lit, shopC: ['#2f4a5a', '#5a2f2a', '#2a4a3a'][k % 3] }, r); x += w; k++; } }
  // в конце улицы — площадь, дом напротив и башня с часами
  { const eb = new THREE.Group(); eb.position.set(0, 0, -50); g.add(eb); facade(eb, -9, 6, 3, { z: 0, c: '#f0d8b8', roof: '#a85a3a', shut: '#4f8a6a', balc: true, aw: ['#2f7a5a', '#f4f0e0'], sign: 'cup', lit }, r); facade(eb, -3, 5.5, 2, { z: 0, c: '#d8e4f0', roof: '#5a6a7a', aw: ['#e8344e', '#ffffff'], lit }, r);
    const tw = new THREE.Group(); tw.position.set(6.5, 0, -54); g.add(tw); const body = new THREE.Mesh(new THREE.BoxGeometry(4, 22, 4), stdM(null, plasterT('#f0e2c8'), .9)); body.position.y = 11; tw.add(body); const clk = new THREE.Mesh(new THREE.CircleGeometry(1.2, 32), stdM('#fbf6ea', null, .5)); clk.position.set(0, 18.5, 2.02); tw.add(clk); const rim2 = new THREE.Mesh(new THREE.TorusGeometry(1.25, .1, 8, 32), stdM('#c8a03a', null, .3)); rim2.position.set(0, 18.5, 2.05); tw.add(rim2);
    for (const a of [.3, -1.2]) { const hd = new THREE.Mesh(new THREE.BoxGeometry(.08, .9, .04), stdM('#2a2a2a')); hd.position.set(Math.sin(a) * .4, 18.5 + Math.cos(a) * .4, 2.08); hd.rotation.z = -a; tw.add(hd); }
    const spire = new THREE.Mesh(new THREE.ConeGeometry(3, 6, 4), stdM('#4a7a6a', null, .6)); spire.rotation.y = Math.PI / 4; spire.position.y = 25; tw.add(spire); for (const sx of [-1, 1]) { const bw = new THREE.Mesh(new THREE.PlaneGeometry(.9, 1.6), winGlass(lit ? '#ffc070' : null)); bw.position.set(sx * .9, 14, 2.02); tw.add(bw); }
    tw.traverse(q => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); }
  // фонари вдоль улицы, гирлянды над ней
  for (const z of [-3, -13, -23, -33]) for (const sd of [-1, 1]) streetLamp(g, sd * (SX - .9), z + (sd > 0 ? 5 : 0), lit, 'street', z < -15);
  { const bulbs = [], flags = []; for (const z of [-6, -16, -26, -36]) { const a = new THREE.Vector3(-SX + .2, 5.6, z), b = new THREE.Vector3(SX - .2, 5.8, z - 2), n = 22; for (let i = 0; i <= n; i++) { const t = i / n, p = a.clone().lerp(b, t); p.y -= Math.sin(t * Math.PI) * .9; (i % 2 ? flags : bulbs).push(p); } }
    const wire = []; for (let i = 0; i < bulbs.length; i++) wire.push(bulbs[i]);
    const bm = lit ? new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffd890').multiplyScalar(3) }) : new THREE.MeshStandardMaterial({ color: '#f4f0e0', roughness: .2, emissive: '#3a3020' }); const bi = new THREE.InstancedMesh(G.sph(.07, 10, 8), bm, bulbs.length); bulbs.forEach((p, i) => { _m4.makeTranslation(p.x, p.y, p.z); bi.setMatrixAt(i, _m4); }); bi.instanceMatrix.needsUpdate = true; g.add(bi);
    if (!night) { const tri = new THREE.BufferGeometry(); tri.setAttribute('position', new THREE.Float32BufferAttribute([-.16, 0, 0, .16, 0, 0, 0, -.32, 0], 3)); tri.computeVertexNormals(); const fi = new THREE.InstancedMesh(tri, new THREE.MeshStandardMaterial({ color: 0xffffff, side: THREE.DoubleSide, roughness: .7 }), flags.length); const fc = ['#e8344e', '#ffd23f', '#3d8fe0', '#4fae5a', '#ff8a3d'];
      flags.forEach((p, i) => { _q.setFromEuler(new THREE.Euler(0, .15, 0)); _v.copy(p); _s.set(1, 1, 1); _m4.compose(_v, _q, _s); fi.setMatrixAt(i, _m4); fi.setColorAt(i, _c.set(fc[i % fc.length])); }); fi.instanceMatrix.needsUpdate = true; fi.instanceColor.needsUpdate = true; fi.castShadow = true; g.add(fi); }
    for (const z of [-6, -16, -26, -36]) { const cv = []; for (let i = 0; i <= 24; i++) { const t = i / 24, p = new THREE.Vector3(-SX + .2, 5.6, z).lerp(new THREE.Vector3(SX - .2, 5.8, z - 2), t); p.y -= Math.sin(t * Math.PI) * .9; cv.push(p); } const wm = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(cv), 48, .008, 4), stdM('#2a2a2a')); g.add(wm); } }
  // кафе слева, деревья в кадках, лавочка, велосипед, цветы
  const lc = night ? ['#22422e', '#2a4a34'] : ['#4e8a3a', '#5a9a40', '#3f7a32'];
  { const cf = new THREE.Group(); cf.position.set(-4.3, 0, -7.5); g.add(cf); const lm = new THREE.MeshStandardMaterial({ color: '#23282e', metalness: .5, roughness: .4 });
    for (const tz of [0, -2.1]) { const tb = new THREE.Mesh(new THREE.CylinderGeometry(.34, .34, .03, 20), stdM('#f4f0e8', null, .4)); tb.position.set(0, .72, tz); cf.add(tb); const lg = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, .72, 8), lm); lg.position.set(0, .36, tz); cf.add(lg);
      for (const s of [-1, 1]) { const ch = new THREE.Group(); ch.position.set(0, 0, tz + s * .5); ch.rotation.y = s > 0 ? Math.PI : 0; cf.add(ch); const st = new THREE.Mesh(new THREE.CylinderGeometry(.17, .17, .03, 16), stdM('#2f6a4a', null, .5)); st.position.y = .45; ch.add(st); const bk = new THREE.Mesh(new THREE.TorusGeometry(.16, .015, 6, 16, Math.PI), lm); bk.position.set(0, .62, -.14); ch.add(bk); for (const q of [-.1, .1]) for (const q2 of [-.1, .1]) { const l2 = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, .45, 5), lm); l2.position.set(q, .22, q2); ch.add(l2); } }
      placeProp(cf, 'cup', -.08, .74, tz, .7, 0); const um = beachUmbrella(cf, .0, tz, ['#2f7a5a', '#f4f0e0']); um.scale.setScalar(.75); um.rotation.z = 0; }
    cf.traverse(q => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); }
  for (const [tx, tz] of [[4.8, -9], [-4.9, -17], [4.8, -21]]) { const pot = new THREE.Mesh(new THREE.CylinderGeometry(.45, .38, .6, 20), stdM('#c8a888', null, .8)); pot.position.set(tx, .3, tz); pot.castShadow = pot.receiveShadow = true; g.add(pot); bigTree(g, tx, .58, tz, .55, lc, r, { h: 2.6, dens: 420, leaf: .12 }); }
  { const bench = new THREE.Group(); bench.position.set(5.1, .1, -4.2); bench.rotation.y = -Math.PI / 2; g.add(bench); const wm = stdM(null, grainTex('#a8673a'), .75); for (let k2 = 0; k2 < 3; k2++) { const s2 = new THREE.Mesh(new THREE.BoxGeometry(1.6, .05, .12), wm); s2.position.set(0, .45, -.15 + k2 * .14); bench.add(s2); } for (let k2 = 0; k2 < 2; k2++) { const bk = new THREE.Mesh(new THREE.BoxGeometry(1.6, .1, .04), wm); bk.position.set(0, .66 + k2 * .16, -.25); bk.rotation.x = -.15; bench.add(bk); }
    for (const sx of [-.7, .7]) { const lg = new THREE.Mesh(new THREE.BoxGeometry(.06, .45, .45), new THREE.MeshStandardMaterial({ color: '#23282e', metalness: .5, roughness: .4 })); lg.position.set(sx, .22, 0); bench.add(lg); } bench.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); }
  placeProp(g, 'bike', 5.3, .1, -12.6, 1.6, Math.PI / 2 + .2, { color: '#3d8fe0' });
  for (const [px, pz, c] of [[-5.3, -12, '#ff4d6d'], [5.3, -15.6, '#ffd23f'], [-5.3, -20.5, '#ff8fb1'], [5.3, -27, '#ff4d6d']]) { const pot = new THREE.Mesh(new THREE.CylinderGeometry(.22, .17, .32, 16), stdM('#b86a4a', null, .8)); pot.position.set(px, .26, pz); pot.castShadow = true; g.add(pot); flowerBush(g, px, pz, .45, lc[0], [c, '#ffffff'], r); g.children[g.children.length - 2].position.y += .4; g.children[g.children.length - 1].position.y += .4; }
  C.rays = night ? 0 : eve ? .5 : .25; C.grade = night ? 'night' : eve ? 'sunset' : 'city';
  if (!night && !eve) C.light = { hs: '#d0e4ff', hg: '#8a8278', hi: .5, sc: '#fff0d6', si: 3.4, sp: [6, 9, 3], rc: '#fff4e6', ri: 1.4, ei: .5, box: { left: -14, right: 14, top: 16, bottom: -10 } }; }
// ================= КОСМОС: лунная равнина с кратерами и скалами, светящиеся кристаллы, ракета, планета с кольцами и Земля в звёздном небе =================
function planetTex() { return ctex('planet', 512, 256, (g) => { const r = rng(71); const cols = ['#e8b884', '#d89a64', '#f0d0a0', '#c8805a', '#e0b090', '#f4dcb8', '#b8704a']; for (let y = 0; y < 256; y += 2) { const t = y / 256; g.fillStyle = cols[Math.floor((Math.sin(t * 23) * .5 + .5 + Math.sin(t * 61) * .2) * 6.99) % 7]; g.fillRect(0, y, 512, 2); }
  g.globalAlpha = .25; for (let i = 0; i < 300; i++) { g.fillStyle = r() < .5 ? '#ffffff' : '#8a4a2a'; g.fillRect(r() * 512, r() * 256, 20 + r() * 80, 1 + r() * 2); } g.globalAlpha = 1; g.fillStyle = 'rgba(200,90,60,.55)'; g.beginPath(); g.ellipse(330, 160, 26, 12, 0, 0, 7); g.fill(); }); }
function ringTex() { return ctex('ring', 256, 4, (g) => { for (let x = 0; x < 256; x++) { const t = x / 256, a = (t > .05 ? 1 : 0) * (.35 + .5 * Math.abs(Math.sin(t * 40)) * (t < .55 || t > .62 ? 1 : .1)) * (1 - Math.pow(t, 6)); g.fillStyle = `rgba(${230 - t * 40 | 0},${200 - t * 50 | 0},${170 - t * 40 | 0},${a.toFixed(3)})`; g.fillRect(x, 0, 1, 4); } }); }
function earthTex() { return ctex('earth2', 512, 256, (q) => { q.fillStyle = '#1f5fc8'; q.fillRect(0, 0, 512, 256); const rr = rng(3); q.fillStyle = '#4fae45'; for (let k = 0; k < 14; k++) { q.beginPath(); q.ellipse(rr() * 512, 40 + rr() * 176, 20 + rr() * 60, 12 + rr() * 34, rr() * 3, 0, 7); q.fill(); } q.fillStyle = '#c8b070'; for (let k = 0; k < 6; k++) { q.beginPath(); q.ellipse(rr() * 512, 80 + rr() * 100, 10 + rr() * 30, 6 + rr() * 14, rr() * 3, 0, 7); q.fill(); }
  q.fillStyle = 'rgba(255,255,255,.75)'; for (let k = 0; k < 30; k++) { q.beginPath(); q.ellipse(rr() * 512, rr() * 256, 14 + rr() * 50, 3 + rr() * 8, (rr() - .5) * .4, 0, 7); q.fill(); } q.fillStyle = '#ffffff'; q.fillRect(0, 0, 512, 14); q.fillRect(0, 242, 512, 14); }); }
function rocketHQ(g, x, z, s, night) { const rk = new THREE.Group(); rk.position.set(x, 0, z); rk.scale.setScalar(s); g.add(rk);
  const prof = []; for (let i = 0; i <= 24; i++) { const t = i / 24, y = .5 + t * 3.1, rr = t < .6 ? .55 + Math.sin(t / .6 * Math.PI * .5) * .05 : .6 * Math.cos((t - .6) / .4 * Math.PI * .5) ** .9; prof.push(new THREE.Vector2(Math.max(.001, rr), y)); }
  const body = new THREE.Mesh(new THREE.LatheGeometry(prof, 40), new THREE.MeshPhysicalMaterial({ color: '#f4f2ee', roughness: .3, metalness: .1, clearcoat: .8 })); rk.add(body);
  const nose = new THREE.Mesh(new THREE.LatheGeometry(prof.slice(18), 40), new THREE.MeshPhysicalMaterial({ color: '#e8344e', roughness: .3, clearcoat: .8 })); nose.scale.setScalar(1.004); rk.add(nose);
  for (const y of [1.1, 2.35]) { const band = new THREE.Mesh(new THREE.CylinderGeometry(.6, .6, .14, 40, 1, true), new THREE.MeshPhysicalMaterial({ color: '#e8344e', roughness: .3, clearcoat: .8, side: THREE.DoubleSide })); band.position.y = y; rk.add(band); }
  const win = new THREE.Mesh(G.sph(.22, 24, 16), new THREE.MeshPhysicalMaterial({ color: night ? '#6ad0ff' : '#5ab8e8', roughness: .05, clearcoat: 1, emissive: '#2a7aa8', emissiveIntensity: .6 })); win.position.set(0, 2.85, .5); win.scale.z = .5; rk.add(win); const wr = new THREE.Mesh(new THREE.TorusGeometry(.23, .045, 10, 28), new THREE.MeshStandardMaterial({ color: '#c8ccd4', metalness: .8, roughness: .25 })); wr.position.set(0, 2.85, .56); rk.add(wr);
  const fs = new THREE.Shape(); fs.moveTo(0, 0); fs.lineTo(.75, -.35); fs.lineTo(.8, -.95); fs.lineTo(0, -.55); fs.lineTo(0, 0); const fg = new THREE.ExtrudeGeometry(fs, { depth: .07, bevelEnabled: true, bevelThickness: .02, bevelSize: .02, bevelSegments: 3 });
  for (let i = 0; i < 4; i++) { const f = new THREE.Mesh(fg, new THREE.MeshPhysicalMaterial({ color: i % 2 ? '#3d7fe0' : '#e8344e', roughness: .35, clearcoat: .7 })); const a = i / 4 * Math.PI * 2 + Math.PI / 4; f.position.set(Math.cos(a) * .5, 1.45, Math.sin(a) * .5); f.rotation.y = -a; rk.add(f); }
  const noz = new THREE.Mesh(new THREE.CylinderGeometry(.32, .45, .45, 28, 1, true), new THREE.MeshStandardMaterial({ color: '#7a7e88', metalness: .8, roughness: .3, side: THREE.DoubleSide })); noz.position.y = .35; rk.add(noz);
  for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2; const leg = new THREE.Mesh(new THREE.CylinderGeometry(.04, .05, 1.1, 8), new THREE.MeshStandardMaterial({ color: '#9aa0aa', metalness: .7, roughness: .35 })); leg.position.set(Math.cos(a) * .72, .45, Math.sin(a) * .72); leg.rotation.set(Math.sin(a) * .5, 0, -Math.cos(a) * .5); rk.add(leg); const pad = new THREE.Mesh(new THREE.CylinderGeometry(.14, .16, .05, 16), leg.material); pad.position.set(Math.cos(a) * .98, .03, Math.sin(a) * .98); rk.add(pad); }
  rk.traverse(q => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); return rk; }
function spaceHQ(g, spec, r) { const time = spec.time || 'night';
  const C = cineSky(g, 'space', time, '#3a3848');
  const cr = []; for (let i = 0; i < 46; i++) { const x = (r() - .5) * 120, z = 4 - Math.pow(r(), .8) * 110, R = 1 + Math.pow(r(), 2.2) * 9; if (Math.abs(x) < 6 + R && z > -4 - R && z < 3 + R) continue; cr.push([x, z, R]); } cr.push([-2.5, -7.5, 2.2], [6.5, -9.5, 3.2], [-9, -6.5, 1.6]);
  const H = (x, z) => { let h = .25 * fbm2(x * .2, z * .2, 3) * smooth(2, 6, Math.sqrt(x * x + 1) + Math.sqrt(Math.max(0, -z - 3) ** 2 + .5)); for (const [cx, cz, R] of cr) { const d = Math.hypot(x - cx, z - cz) / R; if (d < 1.6) h += R * .28 * (d < 1 ? (d * d - 1) * .55 + .18 * smooth(.6, 1, d) : .18 * Math.exp(-(d - 1) * 5)); } return h + smooth(-50, -110, z) * (8 + 26 * Math.pow(fbm2(x * .02, 9, 4), 2)); };
  const a = new THREE.Color('#9a96a8'), b = new THREE.Color('#6a6678'), c2 = new THREE.Color('#b8b0c4');
  terrain(g, { w: 300, d: 220, cx: 0, cz: -90, sx: 230, sz: 170, h: H, map: detailTex(8, .14, .12), rough: 1, c: (x, z, y, out) => { out.copy(a).lerp(b, smooth(.3, -.4, y) * .7).lerp(c2, smooth(.5, .75, fbm2(x * .06, z * .06, 3)) * .5); } });
  // скалы и камни
  { const rm = new THREE.MeshStandardMaterial({ color: '#7a7688', roughness: .95 }); for (let i = 0; i < 26; i++) { const x = (r() - .5) * 40, z = 2 - r() * 26; if (Math.abs(x) < 5.6 && z > -4) continue; const s = .2 + Math.pow(r(), 2) * 1.6; const geo = new THREE.IcosahedronGeometry(1, 3), p = geo.attributes.position, v = new THREE.Vector3(); for (let j = 0; j < p.count; j++) { v.fromBufferAttribute(p, j); v.multiplyScalar(.75 + noise3(v.x * 1.4 + i, v.y * 1.4, v.z * 1.4) * .5); p.setXYZ(j, v.x, v.y * .75, v.z); } geo.computeVertexNormals(); const m = new THREE.Mesh(geo, rm); m.scale.setScalar(s); m.position.set(x, H(x, z) + s * .15, z); m.rotation.y = r() * 6; m.castShadow = m.receiveShadow = true; g.add(m); } }
  // кристаллы
  const crystal = (x, z, c, n) => { const grp = new THREE.Group(); grp.position.set(x, H(x, z), z); g.add(grp); const mat = new THREE.MeshPhysicalMaterial({ color: c, roughness: .15, metalness: 0, clearcoat: 1, emissive: c, emissiveIntensity: .9, flatShading: true });
    for (let i = 0; i < n; i++) { const h = .35 + r() * .7, cg = new THREE.CylinderGeometry(0, .09 + r() * .05, h, 6); cg.translate(0, h / 2, 0); const m = new THREE.Mesh(cg, mat); m.position.set((r() - .5) * .3, 0, (r() - .5) * .3); m.rotation.set((r() - .5) * .8, r() * 6, (r() - .5) * .8); m.castShadow = true; grp.add(m); }
    const pl = new THREE.PointLight(c, 1.6, 3.2, 1.8); pl.position.y = .4; grp.add(pl); return grp; };
  crystal(-6.4, -1.4, '#5ae0ff', 7); crystal(7.2, -3.2, '#c86aff', 8); crystal(3.8, -9, '#5ae0ff', 6);
  rocketHQ(g, -4.9, -3.6, .95, true);
  // флаг
  { const fl = new THREE.Group(); fl.position.set(3.2, H(3.2, -2.4), -2.4); g.add(fl); const pole = new THREE.Mesh(G.cyl(.02, .02, 1.7, 8), stdM('#d8d8d8', null, .3)); pole.position.y = .85; fl.add(pole); const fg = new THREE.Mesh(new THREE.PlaneGeometry(.62, .4, 8, 1), stdM('#e8344e', null, .7)); fg.material.side = THREE.DoubleSide; { const p = fg.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin((p.getX(i) + .31) * 7) * .03); fg.geometry.computeVertexNormals(); } fg.position.set(.32, 1.45, 0); fl.add(fg); fl.traverse(q => { if (q.isMesh) q.castShadow = true; }); }
  // планета с кольцами, Земля, маленькая луна
  { const pl = new THREE.Group(); pl.position.set(42, 30, -120); pl.rotation.z = .35; g.add(pl); const sph = new THREE.Mesh(G.sph(15, 64, 40), new THREE.MeshStandardMaterial({ map: planetTex(), roughness: .9, fog: false })); pl.add(sph);
    const ring = new THREE.Mesh(new THREE.RingGeometry(19, 32, 128, 1), new THREE.MeshStandardMaterial({ map: ringTex(), transparent: true, side: THREE.DoubleSide, roughness: .9, fog: false, depthWrite: false, emissive: '#5a4a3a', emissiveMap: ringTex() })); { const p = ring.geometry.attributes.position, uv = ring.geometry.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, (Math.hypot(p.getX(i), p.getY(i)) - 19) / 13, .5); } ring.rotation.x = Math.PI / 2 - .32; pl.add(ring);
    pl.traverse(q => { if (q.isMesh) { q.castShadow = false; q.receiveShadow = false; } });
    const e = new THREE.Mesh(G.sph(5, 48, 32), new THREE.MeshStandardMaterial({ map: earthTex(), roughness: .7, emissive: '#1a3a7a', emissiveIntensity: .25, fog: false })); e.position.set(-34, 22, -110); e.rotation.y = 2; g.add(e);
    const atm = new THREE.Mesh(G.sph(5.5, 48, 32), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, uniforms: {}, vertexShader: 'varying vec3 vN; varying vec3 vV; void main(){ vN = normalize(normalMatrix * normal); vec4 mv = modelViewMatrix * vec4(position, 1.); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }', fragmentShader: 'varying vec3 vN; varying vec3 vV; void main(){ float f = pow(1. - abs(dot(vN, vV)), 3.); gl_FragColor = vec4(vec3(.35, .6, 1.) * f * 1.4, 1.); }' })); atm.position.copy(e.position); g.add(atm);
    const m2 = new THREE.Mesh(G.sph(1.6, 32, 20), new THREE.MeshStandardMaterial({ color: '#c8c4d0', map: detailTex(9, .3, .1), roughness: 1, fog: false })); m2.position.set(18, 40, -130); g.add(m2); }
  // падающие звёзды-искры над горизонтом
  { const sp = []; for (let i = 0; i < 40; i++) sp.push([(r() - .5) * 60, 1 + r() * 3, -12 - r() * 30]); glowPoints(g, sp, '#c8d8ff', .12, 1); }
  C.rays = 0; C.grade = 'space'; C.light = { hs: '#b8b8ff', hg: '#5a5468', hi: .55, sc: '#fff6ec', si: 3.6, sp: [8, 6, 4], rc: '#a8b8ff', ri: 2.4, rp: [-4, 4, -6], ei: .3 }; }
// ================= ИНТЕРЬЕРЫ «как в кино»: комната и кухня =================
// стены с потолком и плинтусами, мягкая тень в углах (запечена в цвет вершин), окно с видом наружу, шторы, лампы
function wallRect(g, o) { // o: {x0,x1,y0,y1, z | x (боковая), side: 'back'|'left'|'right', map, ts (м на плитку текстуры), Hc, SW, color, rough}
  const side = o.side || 'back', w = Math.abs(o.x1 - o.x0), h = o.y1 - o.y0, sx = Math.max(1, Math.round(w / .25)), sy = Math.max(1, Math.round(h / .2));
  const geo = new THREE.PlaneGeometry(w, h, sx, sy), p = geo.attributes.position, uv = geo.attributes.uv, C = new Float32Array(p.count * 3), ts = o.ts || 1, base = new THREE.Color(o.color || '#ffffff');
  for (let i = 0; i < p.count; i++) { const u = (o.x0 + o.x1) / 2 + p.getX(i), y = (o.y0 + o.y1) / 2 + p.getY(i); uv.setXY(i, (side === 'back' ? u : side === 'left' ? -u : u) / ts, y / ts);
    const dF = y, dC = (o.Hc || 3.5) - y, dS = side === 'back' ? (o.SW || 6.6) - Math.abs(u) : Math.abs(u - (o.backZ || -3.6));
    const k = (1 - .32 * Math.exp(-dF / .28)) * (1 - .18 * Math.exp(-dC / .3)) * (1 - .28 * Math.exp(-dS / .45)); C[i * 3] = base.r * k; C[i * 3 + 1] = base.g * k; C[i * 3 + 2] = base.b * k; }
  geo.setAttribute('color', new THREE.BufferAttribute(C, 3));
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, map: o.map || null, roughness: o.rough || .9 }));
  if (side === 'back') m.position.set((o.x0 + o.x1) / 2, (o.y0 + o.y1) / 2, o.z); else { m.rotation.y = side === 'left' ? Math.PI / 2 : -Math.PI / 2; m.position.set(o.x, (o.y0 + o.y1) / 2, (o.x0 + o.x1) / 2); }
  m.receiveShadow = true; m.userData.keep = true; g.add(m); return m; }
function rep1(t) { const c = t.clone(); c.needsUpdate = true; c.repeat.set(1, 1); c.wrapS = c.wrapT = THREE.RepeatWrapping; return c; }
function plankT(c) { return ctex('plk' + c, 512, 512, (g) => { const r = rng(91); g.fillStyle = shadeC(c, .55); g.fillRect(0, 0, 512, 512);
  for (let col = 0; col < 8; col++) { let y = -r() * 300; while (y < 512) { const L = 140 + r() * 220, tone = .82 + r() * .3, x = col * 64; const draw = (yy) => { g.fillStyle = shadeC(c, tone); g.fillRect(x + 1, yy + 1, 62, L - 2); g.globalAlpha = .5;
        for (let k = 0; k < 7; k++) { g.strokeStyle = r() < .6 ? 'rgba(90,50,20,.22)' : 'rgba(255,235,200,.2)'; g.lineWidth = .7 + r(); g.beginPath(); const gx = x + 4 + r() * 56; g.moveTo(gx, yy); g.bezierCurveTo(gx + (r() - .5) * 8, yy + L * .3, gx + (r() - .5) * 8, yy + L * .7, gx + (r() - .5) * 6, yy + L); g.stroke(); }
        g.globalAlpha = 1; g.fillStyle = 'rgba(255,255,255,.06)'; g.fillRect(x + 1, yy + 1, 62, 3); };
      draw(y); if (y + L > 512) draw(y - 512); if (y < 0) draw(y + 512); y += L; } } }); }
function checkT(a, b) { return ctex('chk' + a + b, 512, 512, (g) => { const r = rng(5); g.fillStyle = '#9a9488'; g.fillRect(0, 0, 512, 512); for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) { g.fillStyle = shadeC((i + j) % 2 ? a : b, .93 + r() * .1); g.fillRect(i * 64 + 1.5, j * 64 + 1.5, 61, 61); g.fillStyle = 'rgba(255,255,255,.08)'; g.fillRect(i * 64 + 4, j * 64 + 4, 30, 2); } }); }
function subwayT(c) { return ctex('sbw' + c, 256, 256, (g) => { g.fillStyle = '#c8c4bc'; g.fillRect(0, 0, 256, 256); const r = rng(6); for (let y = 0; y < 256; y += 32) for (let x = -((y / 32) % 2) * 32; x < 256; x += 64) { g.fillStyle = shadeC(c, .95 + r() * .06); g.fillRect(x + 2, y + 2, 60, 28); g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(x + 4, y + 4, 56, 4); g.fillStyle = 'rgba(0,0,0,.06)'; g.fillRect(x + 4, y + 24, 56, 4); } }); }
function wainT(c) { return ctex('wn' + c, 256, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); const s = (x, y, w, h, l, d) => { g.fillStyle = l; g.fillRect(x, y, w, 5); g.fillRect(x, y, 5, h); g.fillStyle = d; g.fillRect(x, y + h - 5, w, 5); g.fillRect(x + w - 5, y, 5, h); };
  s(26, 30, 204, 190, 'rgba(0,0,0,.12)', 'rgba(255,255,255,.4)'); s(40, 44, 176, 162, 'rgba(255,255,255,.35)', 'rgba(0,0,0,.1)'); }); }
function beadT(c) { return ctex('bd' + c, 256, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, 256, 256); for (let x = 0; x < 256; x += 32) { g.fillStyle = 'rgba(0,0,0,.13)'; g.fillRect(x, 0, 3, 256); g.fillStyle = 'rgba(255,255,255,.3)'; g.fillRect(x + 3, 0, 2, 256); } }); }
function outsideT(time, kind, snow) { return ctex('out' + time + kind + (snow ? 'S' : ''), 512, 384, (g) => { const night = time === 'night', eve = time === 'evening', r = rng(13);   /* snow (22.11.2026): зимняя серия — за окном снег */
  const gr = g.createLinearGradient(0, 0, 0, 260); if (night) { gr.addColorStop(0, '#0a1440'); gr.addColorStop(1, '#2a3a78'); } else if (eve) { gr.addColorStop(0, '#5a5aa8'); gr.addColorStop(.6, '#f09a7a'); gr.addColorStop(1, '#ffc888'); } else { gr.addColorStop(0, '#5aa6ea'); gr.addColorStop(1, '#d6ecf8'); } g.fillStyle = gr; g.fillRect(0, 0, 512, 384);
  if (night) { g.fillStyle = '#fff'; for (let i = 0; i < 90; i++) { g.globalAlpha = .4 + r() * .6; g.fillRect(r() * 512, r() * 220, 1.6, 1.6); } g.globalAlpha = 1; g.fillStyle = '#fff6d8'; g.beginPath(); g.arc(380, 70, 26, 0, 7); g.fill(); }
  else { g.fillStyle = eve ? 'rgba(255,220,200,.85)' : 'rgba(255,255,255,.9)'; for (let k = 0; k < 4; k++) { const cx = 60 + k * 130 + r() * 30, cy = 50 + r() * 60; for (let j = 0; j < 6; j++) { g.beginPath(); g.ellipse(cx + (j - 2.5) * 16, cy - Math.sin(j / 5 * Math.PI) * 14, 22, 16, 0, 0, 7); g.fill(); } } if (eve) { g.fillStyle = '#ffe8a0'; g.beginPath(); g.arc(150, 230, 30, 0, 7); g.fill(); } }
  const hill = (y0, c, amp, f) => { g.fillStyle = c; g.beginPath(); g.moveTo(0, 384); for (let x = 0; x <= 512; x += 8) g.lineTo(x, y0 - Math.sin(x * f + y0) * amp - Math.sin(x * f * 2.7) * amp * .3); g.lineTo(512, 384); g.fill(); };
  if (snow) { hill(250, night ? '#5a6a8a' : eve ? '#e8d4e0' : '#eef4fa', 18, .012); hill(285, night ? '#6a7a9a' : eve ? '#f2dce6' : '#f6f9fc', 14, .02);
    for (let i = 0; i < 16; i++) { const x = r() * 512, y = 270 + r() * 30, s = 14 + r() * 18; g.fillStyle = night ? '#1c2c3c' : eve ? '#3a5a4a' : '#2f6a4a'; g.fillRect(x - 2, y, 4, s * .8); for (let k = 0; k < 3; k++) { const yy = y - s * (.1 + k * .32), ww = s * (.62 - k * .17); g.fillStyle = night ? '#1c2c3c' : eve ? '#3a5a4a' : '#2f6a4a'; g.beginPath(); g.moveTo(x - ww, yy); g.lineTo(x + ww, yy); g.lineTo(x, yy - s * .42); g.fill(); g.fillStyle = night ? '#8a9ab8' : '#ffffff'; g.beginPath(); g.moveTo(x - ww * .55, yy - s * .16); g.lineTo(x + ww * .55, yy - s * .16); g.lineTo(x, yy - s * .42); g.fill(); } }
    hill(330, night ? '#7a8aaa' : eve ? '#f6e2ea' : '#ffffff', 6, .03); }
  else { hill(250, night ? '#1a2a48' : eve ? '#9a8a9a' : '#a8c8b0', 18, .012); hill(285, night ? '#14223a' : eve ? '#6a7a5a' : '#6aa860', 14, .02);
  for (let i = 0; i < 16; i++) { const x = r() * 512, y = 270 + r() * 30, s = 14 + r() * 18; g.fillStyle = night ? '#0e1a2c' : eve ? '#4a5a3a' : '#3f7a3a'; g.fillRect(x - 2, y, 4, s * .8); g.beginPath(); g.arc(x, y - s * .3, s * .65, 0, 7); g.fill(); }
  hill(330, night ? '#101c30' : eve ? '#5a6a40' : '#5a9a4a', 6, .03); } if (kind === 'fence') { g.fillStyle = night ? '#4a5060' : '#f4f0e8'; for (let x = 0; x < 512; x += 18) g.fillRect(x, 318, 9, 40); g.fillRect(0, 326, 512, 5); g.fillRect(0, 342, 512, 5); } }); }
function windowIn(g, cx, cy, w, h, z, time, o) { o = o || {}; const fm = stdM('#fbfaf6', null, .5), win = new THREE.Group(); win.position.set(cx, cy, z); g.add(win); const D = .26;
  const view = new THREE.Mesh(new THREE.PlaneGeometry(w * 2.2, h * 2.2), new THREE.MeshBasicMaterial({ map: outsideT(time, o.kind || 'fence', !!o.snow) })); view.position.set(0, 0, -1.4); win.add(view);
  view.material.color.setScalar(time === 'night' ? 1.4 : 1.25);
  for (const [bw, bh, bx, by, bd] of [[w, .05, 0, h / 2, D], [w, .05, 0, -h / 2, D], [.05, h, -w / 2, 0, D], [.05, h, w / 2, 0, D]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(bw + .05, bh, bd), stdM(o.reveal || '#f4efe6', null, .85)); b.position.set(bx, by, -D / 2); b.receiveShadow = true; win.add(b); }
  const fr = (bw, bh, bx, by) => { const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, .06), fm); b.position.set(bx, by, -.12); b.castShadow = true; win.add(b); };
  fr(w, .07, 0, h / 2 - .035); fr(w, .07, 0, -h / 2 + .035); fr(.07, h, -w / 2 + .035, 0); fr(.07, h, w / 2 - .035, 0); fr(.05, h, 0, 0); fr(w, .05, 0, h * .18);
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: .05, transparent: true, opacity: .12, envMapIntensity: 1.5, depthWrite: false })); gl.position.z = -.13; win.add(gl);
  for (const [bw, bh, bx, by, bz, bd] of [[w + .3, .08, 0, h / 2 + .04, .03, .08], [.08, h + .16, -w / 2 - .04, 0, .03, .08], [.08, h + .16, w / 2 + .04, 0, .03, .08]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, bd), fm); b.position.set(bx, by, bz); b.castShadow = true; win.add(b); }
  const sill = new THREE.Mesh(new THREE.BoxGeometry(w + .4, .06, .36), fm); sill.position.set(0, -h / 2 - .03, .05); sill.castShadow = sill.receiveShadow = true; win.add(sill);
  return win; }
function wallHole(g, o) { // задняя стена с проёмами окон: o.holes = [[x0,x1,y0,y1]], нижняя часть до o.split — панели
  const xs = [o.x0]; for (const hl of o.holes) xs.push(hl[0], hl[1]); xs.push(o.x1);
  const seg = (x0, x1, y0, y1) => { if (x1 - x0 < .01 || y1 - y0 < .01) return; if (y0 < o.split) wallRect(g, Object.assign({}, o.lower, { x0, x1, y0, y1: Math.min(y1, o.split), z: o.z, Hc: o.Hc, SW: o.SW })); if (y1 > o.split) wallRect(g, Object.assign({}, o.upper, { x0, x1, y0: Math.max(y0, o.split), y1, z: o.z, Hc: o.Hc, SW: o.SW })); };
  for (let i = 0; i < xs.length - 1; i++) { const hl = i % 2 === 1 ? o.holes[(i - 1) / 2] : null; if (hl) { seg(xs[i], xs[i + 1], 0, hl[2]); seg(xs[i], xs[i + 1], hl[3], o.Hc); } else seg(xs[i], xs[i + 1], 0, o.Hc); } }
function moulding(g, x0, x1, y, z, h, d, c, side) { const m = new THREE.Mesh(new THREE.BoxGeometry(side ? d : Math.abs(x1 - x0), h, side ? Math.abs(x1 - x0) : d), stdM(c || '#fbfaf6', null, .55)); if (side) m.position.set(side, y, (x0 + x1) / 2); else m.position.set((x0 + x1) / 2, y, z + d / 2); m.castShadow = false; m.receiveShadow = true; g.add(m); return m; } // тонкие карнизы тень не бросают — иначе косые полосы через всю стену
function curtain(g, x, y, z, w, h, c, r) { const geo = new THREE.PlaneGeometry(w, h, 48, 12), p = geo.attributes.position; const f = 6 + r() * 2; for (let i = 0; i < p.count; i++) { const xx = p.getX(i), yy = (p.getY(i) + h / 2) / h; p.setZ(i, Math.sin((xx / w) * Math.PI * 2 * f) * (.035 + .02 * (1 - yy))); p.setX(i, xx * (.78 + .22 * yy)); } geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color: c, roughness: .85, sheen: 1, sheenRoughness: .5, sheenColor: new THREE.Color(lightC(c, .5)), side: THREE.DoubleSide })); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; g.add(m); return m; }
function paintingT(kind) { return ctex('pt' + kind, 256, 200, (g) => { const r = rng(kind.length * 7);
  if (kind === 'hills') { const gr = g.createLinearGradient(0, 0, 0, 200); gr.addColorStop(0, '#8ec8f0'); gr.addColorStop(1, '#f6e8c8'); g.fillStyle = gr; g.fillRect(0, 0, 256, 200); g.fillStyle = '#ffd25a'; g.beginPath(); g.arc(190, 52, 22, 0, 7); g.fill(); g.fillStyle = '#7ab86a'; g.beginPath(); g.ellipse(70, 200, 150, 70, 0, 0, 7); g.fill(); g.fillStyle = '#5a9a4a'; g.beginPath(); g.ellipse(220, 210, 140, 60, 0, 0, 7); g.fill(); g.fillStyle = '#e8584a'; g.fillRect(150, 120, 34, 26); g.beginPath(); g.moveTo(144, 122); g.lineTo(167, 104); g.lineTo(190, 122); g.fill(); }
  else if (kind === 'sea') { g.fillStyle = '#bfe2f4'; g.fillRect(0, 0, 256, 120); g.fillStyle = '#3a8ac8'; g.fillRect(0, 120, 256, 80); g.fillStyle = '#ffffff'; g.beginPath(); g.moveTo(120, 118); g.lineTo(120, 50); g.lineTo(160, 112); g.fill(); g.fillStyle = '#e8584a'; g.fillRect(105, 116, 60, 10); for (let i = 0; i < 10; i++) { g.strokeStyle = 'rgba(255,255,255,.6)'; g.beginPath(); g.arc(r() * 256, 140 + r() * 50, 8, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); } }
  else { g.fillStyle = '#f2e6d0'; g.fillRect(0, 0, 256, 200); g.fillStyle = '#5a8ac8'; g.beginPath(); g.moveTo(100, 190); g.lineTo(110, 120); g.lineTo(146, 120); g.lineTo(156, 190); g.fill(); g.strokeStyle = '#4a8a3a'; g.lineWidth = 3; for (let i = 0; i < 7; i++) { g.beginPath(); g.moveTo(128, 122); g.lineTo(70 + i * 20, 50 + (i % 2) * 20); g.stroke(); } for (let i = 0; i < 7; i++) { g.fillStyle = ['#e84a6a', '#ffd23f', '#ff8a3d', '#c86aff'][i % 4]; g.beginPath(); g.arc(70 + i * 20, 48 + (i % 2) * 20, 13, 0, 7); g.fill(); g.fillStyle = '#ffe9a0'; g.beginPath(); g.arc(70 + i * 20, 48 + (i % 2) * 20, 4, 0, 7); g.fill(); } } }); }
function framePic(g, x, y, z, w, h, kind, c) { const f = new THREE.Group(); f.position.set(x, y, z); g.add(f); const fm = stdM(c || '#a8743f', null, .5);
  for (const [bw, bh, bx, by] of [[w + .1, .06, 0, h / 2], [w + .1, .06, 0, -h / 2], [.06, h + .06, -w / 2, 0], [.06, h + .06, w / 2, 0]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, .05), fm); b.position.set(bx, by, .025); b.castShadow = true; f.add(b); }
  const pic = new THREE.Mesh(new THREE.PlaneGeometry(w, h), stdM(null, paintingT(kind), .7)); pic.position.z = .01; f.add(pic); return f; }
function pendant(g, x, y, z, Hc, c, on, k) { const p = new THREE.Group(); p.position.set(x, 0, z); g.add(p); const cord = new THREE.Mesh(new THREE.CylinderGeometry(.008, .008, Hc - y, 6), stdM('#2a2a2a')); cord.position.y = (Hc + y) / 2; p.add(cord);
  const prof = []; for (let i = 0; i <= 12; i++) { const t = i / 12; prof.push(new THREE.Vector2(.04 + Math.sin(t * Math.PI * .5) * .3 * (k || 1), -t * .26)); }
  const sh = new THREE.Mesh(new THREE.LatheGeometry(prof, 32), new THREE.MeshStandardMaterial({ color: c, roughness: .4, side: THREE.DoubleSide, emissive: on ? '#ffcf88' : '#000000', emissiveIntensity: on ? .25 : 0 })); sh.position.y = y + .26; sh.castShadow = true; p.add(sh);
  const bulb = new THREE.Mesh(G.sph(.06, 14, 10), on ? new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffe0a8').multiplyScalar(3) }) : stdM('#f4f0e6', null, .2)); bulb.position.y = y + .02; p.add(bulb);
  if (on) { const pl = new THREE.PointLight(0xffc88a, 6, 7, 1.6); pl.position.y = y - .05; p.add(pl); } return p; }
function floorLamp(g, x, z, on) { const lamp = new THREE.Group(); lamp.position.set(x, 0, z); g.add(lamp); const dm = new THREE.MeshStandardMaterial({ color: '#c8a050', metalness: .8, roughness: .3 });
  const pole = new THREE.Mesh(G.cyl(.02, .02, 1.6, 10), dm); pole.position.y = .8; lamp.add(pole); const base = new THREE.Mesh(G.cyl(.18, .22, .04, 24), dm); base.position.y = .02; lamp.add(base);
  const shade = new THREE.Mesh(new THREE.CylinderGeometry(.2, .32, .38, 32, 1, true), new THREE.MeshStandardMaterial({ color: '#fff0d6', emissive: '#ffd890', emissiveIntensity: on ? 1 : .12, side: THREE.DoubleSide, roughness: .8 })); shade.position.y = 1.72; lamp.add(shade);
  if (on) { const pl = new THREE.PointLight(0xffc880, 5, 6, 1.6); pl.position.y = 1.65; lamp.add(pl); } lamp.traverse(q => { if (q.isMesh) q.castShadow = true; }); return lamp; }
function bookshelf(g, x, z, w, h, d, r) { const wc = '#b07a48', n = 4, hc = (h - .06 * (n + 1)) / n; const pr = [rb(0, h / 2, 0, w / 2, h / 2, d / 2, .02, wc)];
  for (let i = 0; i < n; i++) { const y0 = .06 + i * (hc + .06); pr.push(Object.assign(rb(0, y0 + hc / 2, .04, w / 2 - .05, hc / 2, d / 2, .01, wc), { op: 'sub', k: .006 })); }
  const m = sculptStatic(pr, 84, .4); if (m) { m.position.set(x, 0, z); g.add(m); }
  const cols = ['#c8423a', '#3d6fb0', '#e8b23a', '#4f8a5a', '#8a4ab0', '#f4ecd8', '#2f5a7a', '#d86a3a', '#6a3a2a']; const L = [];
  for (let i = 0; i < n; i++) { const y0 = .06 + i * (hc + .06); let bx = -w / 2 + .07; const stop = w / 2 - .07 - (i === 1 ? .45 : i === 3 ? .35 : 0); while (bx < stop) { const bw = .025 + r() * .035, bh = hc * (.62 + r() * .3); if (bx + bw > stop) break; const tilt = r() < .08 ? .25 : 0; L.push([bx + bw / 2, y0 + bh / 2, bw, bh, .16 + r() * .06, cols[(r() * cols.length) | 0], tilt]); bx += bw + (tilt ? .04 : .002); } }
  const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .6 }), L.length);
  L.forEach(([bx, by, bw, bh, bd, c, tilt], i) => { _q.setFromEuler(new THREE.Euler(0, 0, -tilt)); _v.set(x + bx, by, z + .04); _s.set(bw, bh, bd); _m4.compose(_v, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(c)); });
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = true; im.receiveShadow = true; g.add(im);
  const globe = new THREE.Group(); globe.position.set(x + w / 2 - .26, .06 + 1 * (hc + .06), z + .04); g.add(globe); const gs = new THREE.Mesh(G.sph(.13, 32, 20), new THREE.MeshStandardMaterial({ map: earthTex(), roughness: .5 })); gs.position.y = .19; gs.rotation.z = .4; globe.add(gs); const gst = new THREE.Mesh(G.cyl(.05, .07, .05, 16), stdM('#6a4430', null, .5)); gst.position.y = .025; globe.add(gst); const ring = new THREE.Mesh(new THREE.TorusGeometry(.145, .008, 6, 32, Math.PI), new THREE.MeshStandardMaterial({ color: '#c8a050', metalness: .8, roughness: .3 })); ring.position.y = .19; ring.rotation.set(0, Math.PI / 2, .4); globe.add(ring); globe.traverse(q => { if (q.isMesh) q.castShadow = true; });
  const pot = new THREE.Mesh(G.cyl(.08, .06, .12, 16), stdM('#e8e0d0', null, .5)); pot.position.set(x + w / 2 - .22, .06 + 3 * (hc + .06) + .06, z + .04); g.add(pot); bushHQ(g, pot.position.x, pot.position.z, .28, '#4a8a3a'); g.children[g.children.length - 1].position.y = pot.position.y + .02; }
function houseplant(g, x, z, s, r) { const t = new THREE.Group(); t.position.set(x, 0, z); t.scale.setScalar(s); g.add(t);
  const pot = new THREE.Mesh(new THREE.CylinderGeometry(.22, .16, .4, 24), new THREE.MeshPhysicalMaterial({ color: '#d8784a', roughness: .5, clearcoat: .4 })); pot.position.y = .2; t.add(pot); const soil = new THREE.Mesh(G.cyl(.2, .2, .02, 20), stdM('#3a2a1c')); soil.position.y = .39; t.add(soil);
  const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.bezierCurveTo(.35, .05, .5, .5, .05, 1); sh.lineTo(0, .92); sh.lineTo(-.05, 1); sh.bezierCurveTo(-.5, .5, -.35, .05, 0, 0); const lg = new THREE.ShapeGeometry(sh, 8); { const p = lg.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, -Math.abs(p.getX(i)) * .3 + p.getY(i) * p.getY(i) * .12); lg.computeVertexNormals(); }
  const N = 14, im = new THREE.InstancedMesh(lg, new THREE.MeshStandardMaterial({ color: 0xffffff, side: THREE.DoubleSide, roughness: .45 }), N), stm = new THREE.MeshStandardMaterial({ color: '#4a7a34', roughness: .7 });
  for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2 + r() * .4, hh = .7 + r() * .7, rr = .1 + r() * .25, tip = new THREE.Vector3(Math.cos(a) * rr * 1.6, .4 + hh, Math.sin(a) * rr * 1.6);
    const cv = new THREE.QuadraticBezierCurve3(new THREE.Vector3(0, .4, 0), new THREE.Vector3(Math.cos(a) * rr * .3, .4 + hh * .8, Math.sin(a) * rr * .3), tip); const st = new THREE.Mesh(new THREE.TubeGeometry(cv, 8, .012, 5), stm); t.add(st);
    const dir = new THREE.Vector3(Math.cos(a), .25 + r() * .3, Math.sin(a)).normalize(); _q.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir); _q2.setFromAxisAngle(dir, (r() - .5) * .6 + Math.PI / 2); _q.premultiply(_q2); const k = .28 + r() * .14; _s.set(k, k, k); _m4.compose(tip, _q, _s); im.setMatrixAt(i, _m4); im.setColorAt(i, _c.set(r() < .5 ? '#2f6a2a' : '#3f7a34')); }
  im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.castShadow = true; t.add(im); t.traverse(q => { if (q.isMesh) q.castShadow = true; }); return t; }
function blocksToy(g, x, z, r) { const L = ['●', '★', '▲', '◆'], cols = ['#e8344e', '#3d8fe0', '#ffd23f', '#4fae5a']; for (let i = 0; i < 4; i++) { const t = canvasTex(64, 64, (q) => { q.fillStyle = cols[i]; q.fillRect(0, 0, 64, 64); q.fillStyle = '#ffffff'; q.beginPath(); if (i === 0) q.arc(32, 33, 15, 0, Math.PI * 2); else if (i === 1) { for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + k * Math.PI / 5, rr = k % 2 ? 8 : 19; q.lineTo(32 + rr * Math.cos(a), 34 + rr * Math.sin(a)); } q.closePath(); } else if (i === 2) { q.moveTo(32, 14); q.lineTo(51, 48); q.lineTo(13, 48); q.closePath(); } else { q.moveTo(32, 13); q.lineTo(51, 33); q.lineTo(32, 53); q.lineTo(13, 33); q.closePath(); } q.fill(); q.strokeStyle = 'rgba(0,0,0,.15)'; q.lineWidth = 4; q.strokeRect(2, 2, 60, 60); });
  const b = new THREE.Mesh(new THREE.BoxGeometry(.14, .14, .14), new THREE.MeshStandardMaterial({ map: t, roughness: .6 })); b.position.set(x + (i % 3) * .16 + (i === 3 ? .08 : 0), .07 + (i === 3 ? .14 : 0), z + (r() - .5) * .05); b.rotation.y = (r() - .5) * .6; b.castShadow = b.receiveShadow = true; g.add(b); } }
function interiorC(g, time, kind) { const night = time === 'night', eve = time === 'evening';
  const p = { zen: '#f4ece0', mid: '#efe4d2', hor: night ? '#3a3a58' : eve ? '#ffd0a8' : '#fff6e8', sun: [.2, .5, -.8], sunC: night ? '#ffd8a0' : '#fffaf0', night: 0, noSpot: true };
  const C = { p, fog: null, bg: col('#efe6d8'), env: cineEnv('in' + kind + time, p, '#b8885a'), sunDir: null, grade: night ? 'indoorNight' : eve ? 'indoorEve' : 'indoorDay', rays: 0, rayCol: new THREE.Vector3(1, .95, .84),
    light: night ? { hs: '#ffe2c4', hg: '#8a6a50', hi: .55, sc: '#ffd2a0', si: 1.7, sp: [-5, 7, 7], rc: '#a8c0ff', ri: .8, rp: [1.5, 7, -4], ei: .32, box: { left: -10, right: 10, top: 9, bottom: -6 } }
      : eve ? { hs: '#ffe2cc', hg: '#a87a58', hi: .6, sc: '#ffc890', si: 2.5, sp: [-6, 5, 6], rc: '#ffb070', ri: 1.1, rp: [1.5, 7, -4], ei: .36, box: { left: -10, right: 10, top: 9, bottom: -6 } }
        : { hs: '#fff4e6', hg: '#c09a78', hi: .62, sc: '#fff2dc', si: 2.7, sp: [-5, 7, 7], rc: '#eaf2ff', ri: 1.0, rp: [1.5, 7, -4], ei: .4, box: { left: -10, right: 10, top: 9, bottom: -6 } } };
  g.userData.cine = C; return C; }
// ---------------- КОМНАТА ----------------
function roomHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening', on = night || eve; const C = interiorC(g, time, 'room');
  const Hc = 3.5, SW = 6.6, BZ = -3.6, wallC = (spec.opts && spec.opts.wall) || '#f2dcb8';
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(SW * 2, 16), new THREE.MeshStandardMaterial({ map: (() => { const t = plankT('#c08050').clone(); t.needsUpdate = true; t.repeat.set(SW * 2 / 1.5, 16 / 1.5); return t; })(), roughness: .6, envMapIntensity: .4 })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, BZ + 8); floor.receiveShadow = true; g.add(floor);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(SW * 2, 16), new THREE.MeshStandardMaterial({ color: '#fbf6ee', roughness: .95, emissive: night ? '#3a3026' : '#d8ccb8', emissiveIntensity: .7 })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, Hc, BZ + 8); g.add(ceil); // потолок светлый: на него падает отражённый от пола свет
  const WX = .9, WW = 2.3, WH = 1.75, WY = 1.85; const up = { map: rep1(wallpaperT(wallC)), ts: 1.3 }, lo = { map: rep1(wainT('#f6f0e4')), ts: 1.1, color: '#ffffff' };
  wallHole(g, { x0: -SW, x1: SW, z: BZ, Hc, SW, split: 1.1, holes: [[WX - WW / 2, WX + WW / 2, WY - WH / 2, WY + WH / 2]], upper: up, lower: lo });
  for (const sd of [-1, 1]) { wallRect(g, { side: sd < 0 ? 'left' : 'right', x: sd * SW, x0: BZ, x1: BZ + 14, y0: 1.1, y1: Hc, Hc, map: rep1(wallpaperT(wallC)), ts: 1.3, backZ: BZ }); wallRect(g, { side: sd < 0 ? 'left' : 'right', x: sd * SW, x0: BZ, x1: BZ + 14, y0: 0, y1: 1.1, Hc, map: rep1(wainT('#f6f0e4')), ts: 1.1, backZ: BZ });
    moulding(g, BZ, BZ + 14, .07, 0, .14, .04, '#fbfaf6', sd * (SW - .02)); moulding(g, BZ, BZ + 14, 1.1, 0, .05, .05, '#fbfaf6', sd * (SW - .025)); moulding(g, BZ, BZ + 14, Hc - .06, 0, .12, .1, '#fbfaf6', sd * (SW - .05)); }
  moulding(g, -SW, SW, .07, BZ, .14, .04); moulding(g, -SW, WX - WW / 2 - .15, 1.1, BZ, .05, .05); moulding(g, WX + WW / 2 + .15, SW, 1.1, BZ, .05, .05); moulding(g, -SW, SW, Hc - .06, BZ, .12, .1);
  windowIn(g, WX, WY, WW, WH, BZ, time, { kind: 'fence', snow: !!spec.snowOut }); g.userData.sill = { x: WX, y: WY - WH / 2 + .02, z: BZ + .16, w: WW }; g.userData.win = { x: WX, y: WY, z: BZ - .115, w: WW - .04, h: WH - .04 };   /* 21.11.2026: «цветок на окне» — ставим на подоконник */
  curtain(g, WX - WW / 2 - .32, WY + .05, BZ + .2, .7, 2.5, '#e86a5f', r); curtain(g, WX + WW / 2 + .32, WY + .05, BZ + .2, .7, 2.5, '#e86a5f', r);
  { const rod = new THREE.Mesh(G.cyl(.02, .02, WW + 1.6, 10), new THREE.MeshStandardMaterial({ color: '#c8a050', metalness: .8, roughness: .3 })); rod.rotation.z = Math.PI / 2; rod.position.set(WX, WY + 1.32, BZ + .22); g.add(rod); for (const sd of [-1, 1]) { const fn = new THREE.Mesh(G.sph(.045, 14, 10), rod.material); fn.position.set(WX + sd * (WW / 2 + .8), WY + 1.32, BZ + .22); g.add(fn); } }
  if (!on) { const sp = new THREE.SpotLight(0xfff0d8, 14, 9, .7, 1, 1.4); sp.position.set(WX, WY + .3, BZ - .6); sp.target.position.set(WX - .3, 0, BZ + 2.6); g.add(sp); g.add(sp.target); }
  for (const [px, pz, pr] of [[WX - .65, BZ + .12, .14], [WX + .65, BZ + .12, .12]]) { const pt = new THREE.Mesh(G.cyl(pr * .7, pr * .55, pr * 1.1, 16), stdM(px < WX ? '#f4f0e8' : '#7fb8d8', null, .4)); pt.position.set(px, WY - WH / 2 + pr * .55, pz); pt.castShadow = true; g.add(pt); bushHQ(g, px, pz, pr * 1.8, '#4a8a3a'); g.children[g.children.length - 1].position.y = WY - WH / 2 + pr * 1.05; }
  // диван (из глины) под картинами, торшер, книжная полка, растение, ковёр, игрушки
  const sofa = new THREE.Group(); sofa.position.set(4.6, 0, -2.95); sofa.userData.tag = 'sofa'; g.add(sofa); furnitureHQ(g, false);
  for (const [cx, cy, c] of [[4.25, .78, '#ffd23f'], [5.05, .8, '#f4f0e8']]) { const pl = new THREE.Mesh(new THREE.BoxGeometry(.42, .38, .14), new THREE.MeshPhysicalMaterial({ color: c, roughness: .8, sheen: 1, sheenColor: new THREE.Color('#ffffff') })); pl.geometry = (() => { const q = new THREE.SphereGeometry(.24, 24, 16); q.scale(1, .82, .32); return q; })(); pl.position.set(cx, cy, -3.12); pl.rotation.set(-.2, (cx - 4.6) * -.5, (cx - 4.6) * .3); pl.castShadow = true; g.add(pl); }
  framePic(g, 4.0, 2.25, BZ + .01, .75, .55, 'hills'); framePic(g, 5.25, 2.4, BZ + .01, .5, .65, 'flowers', '#f4f0e8'); framePic(g, -2.2, 2.2, BZ + .01, .6, .45, 'sea', '#3a3a3a');
  floorLamp(g, 6.15, -3.05, on);
  bookshelf(g, -4.4, BZ + .2, 1.6, 2.3, .36, r);
  houseplant(g, -6.0, -2.4, 1.15, r);
  { const rug = new THREE.Mesh(new THREE.CylinderGeometry(2.3, 2.3, .025, 64), [new THREE.MeshPhysicalMaterial({ color: '#d8c0a0', roughness: 1, sheen: 1, sheenColor: new THREE.Color('#ffffff') }), new THREE.MeshPhysicalMaterial({ map: rugT('#4e7fc9', '#ffd23f'), roughness: 1, sheen: 1, sheenRoughness: .6, sheenColor: new THREE.Color('#cfe0ff') }), new THREE.MeshPhysicalMaterial({ color: '#d8c0a0' })]); rug.scale.set(1.25, 1, .8); rug.position.set(0, .013, .1); rug.receiveShadow = true; g.add(rug); }
  placeProp(g, 'teddy', 5.5, .55, -2.75, 1.3, -.3); placeProp(g, 'car', -5.7, 0, 1.2, 1.4, .8, { color: '#e8344e' });   /* 25.11: машинка левее — на средних планах она красным пятном закрывала низ кадра (38-я 4:56, 39-я 4:44) */ placeProp(g, 'ball', 2.5, 0, 1.9, 1.1, 0); placeProp(g, 'book', -3.7, 0, 2.3, 1.4, .5, { color: '#ffd23f' }); blocksToy(g, 3.2, 1.2, r);
  pendant(g, 0, 2.75, -.6, Hc, '#f4ecd8', on, 1);
  // дверь на левой стене
  { const dz = -1.2, dm = stdM(null, grainTex('#f4f0e6'), .6); const dr = new THREE.Mesh(new THREE.BoxGeometry(.06, 2.1, .95), dm); dr.position.set(-SW + .04, 1.05, dz); dr.castShadow = true; g.add(dr); for (const [w, h, y, z] of [[.06, .12, 2.16, dz], [.06, 2.2, 1.1, dz - .53], [.06, 2.2, 1.1, dz + .53]]) moulding(g, z - (w > .1 ? 0 : 0) - (h < .5 ? .6 : .06), z + (h < .5 ? .6 : .06), y, 0, h, .06, '#fbfaf6', -SW + .06);
    const kn = new THREE.Mesh(G.sph(.035, 12, 8), new THREE.MeshStandardMaterial({ color: '#d8a83a', metalness: .9, roughness: .25 })); kn.position.set(-SW + .1, 1.0, dz + .36); g.add(kn); }
  C.grade = night ? 'indoorNight' : eve ? 'indoorEve' : 'indoorDay'; }
// ---------------- КУХНЯ ----------------
function kitchenHQ(g, spec, r) { const time = spec.time || 'day', night = time === 'night', eve = time === 'evening', on = night || eve; const C = interiorC(g, time, 'kitchen');
  const Hc = 3.4, SW = 6.6, BZ = -3.6;
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(SW * 2, 16), new THREE.MeshStandardMaterial({ map: (() => { const t = checkT('#f2ece0', '#8fb8a8').clone(); t.needsUpdate = true; t.repeat.set(SW * 2 / 2.8, 16 / 2.8); return t; })(), roughness: .48, envMapIntensity: .45 })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, BZ + 8); floor.receiveShadow = true; g.add(floor);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(SW * 2, 16), new THREE.MeshStandardMaterial({ color: '#fbf6ee', roughness: .95, emissive: night ? '#3a3026' : '#d8ccb8', emissiveIntensity: .7 })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, Hc, BZ + 8); g.add(ceil);
  const WX = -3.0, WW = 1.5, WH = 1.25, WY = 1.95, CX0 = -6.6, CX1 = -.4, CT = .94;
  // стена: за гарнитуром — плитка «кабанчик», выше — тёплая штукатурка; в остальной части снизу — вагонка
  const plA = { map: rep1(plasterT('#f6e6c8')), ts: 1.4 };
  wallHole(g, { x0: CX0, x1: CX1, z: BZ, Hc, SW, split: 1.6, holes: [[WX - WW / 2, WX + WW / 2, WY - WH / 2, WY + WH / 2]], upper: plA, lower: { map: rep1(subwayT('#fbfaf6')), ts: .5 } });
  wallHole(g, { x0: CX1, x1: SW, z: BZ, Hc, SW, split: 1.05, holes: [], upper: plA, lower: { map: rep1(beadT('#a8ccc0')), ts: .9 } });
  for (const sd of [-1, 1]) { wallRect(g, { side: sd < 0 ? 'left' : 'right', x: sd * SW, x0: BZ, x1: BZ + 14, y0: 1.05, y1: Hc, Hc, map: rep1(plasterT('#f6e6c8')), ts: 1.4, backZ: BZ }); wallRect(g, { side: sd < 0 ? 'left' : 'right', x: sd * SW, x0: BZ, x1: BZ + 14, y0: 0, y1: 1.05, Hc, map: rep1(beadT('#a8ccc0')), ts: .9, backZ: BZ });
    moulding(g, BZ, BZ + 14, .06, 0, .12, .04, '#fbfaf6', sd * (SW - .02)); moulding(g, BZ, BZ + 14, 1.05, 0, .05, .05, '#fbfaf6', sd * (SW - .025)); moulding(g, BZ, BZ + 14, Hc - .05, 0, .1, .08, '#fbfaf6', sd * (SW - .04)); }
  moulding(g, CX1, SW, .06, BZ, .12, .04); moulding(g, CX1, SW, 1.05, BZ, .05, .05); moulding(g, -SW, SW, Hc - .05, BZ, .1, .08);
  windowIn(g, WX, WY, WW, WH, BZ, time, { kind: 'tree', snow: !!spec.snowOut }); g.userData.win = { x: WX, y: WY, z: BZ - .115, w: WW - .04, h: WH - .04 };
  { const cc = curtain(g, WX, WY + WH / 2 - .1, BZ + .14, WW + .3, .34, '#f4f0e8', r); cc.material.color.set('#ffffff'); cc.material.map = plaidT('#e8344e'); cc.material.needsUpdate = true; const rod = new THREE.Mesh(G.cyl(.012, .012, WW + .4, 8), new THREE.MeshStandardMaterial({ color: '#d8d8d8', metalness: .8, roughness: .3 })); rod.rotation.z = Math.PI / 2; rod.position.set(WX, WY + WH / 2 + .07, BZ + .14); g.add(rod); }
  for (const [px, c] of [[WX - .45, '#e8e0d0'], [WX, '#d8784a'], [WX + .45, '#7fb8d8']]) { const pt = new THREE.Mesh(G.cyl(.08, .06, .12, 16), stdM(c, null, .4)); pt.position.set(px, WY - WH / 2 + .06, BZ + .12); pt.castShadow = true; g.add(pt); bushHQ(g, px, BZ + .12, .17, '#4a8a3a'); g.children[g.children.length - 1].position.y = WY - WH / 2 + .1; }
  if (!on) { const sp = new THREE.SpotLight(0xfff0d8, 10, 8, .7, 1, 1.4); sp.position.set(WX, WY + .2, BZ - .5); sp.target.position.set(WX + .4, 0, BZ + 2.4); g.add(sp); g.add(sp.target); }
  // нижние шкафы из глины: дверцы и ящики, духовка, столешница из дерева, мойка, плита
  { const f = '#7fc4a4', W2 = (CX1 - CX0) / 2, cx = (CX0 + CX1) / 2, D = .62; const pr = [rb(0, .44, 0, W2, .4, D / 2, .03, f), rb(0, .06, -.04, W2 - .02, .06, D / 2 - .05, .01, shadeC(f, .7))];
    const n = 9, dw = (CX1 - CX0) / n; for (let i = 0; i < n; i++) { const x = -W2 + (i + .5) * dw; if (Math.abs(cx + x - (-1.35)) < .4) continue; pr.push(Object.assign(rb(x, .62, D / 2, dw / 2 - .02, .1, .02, .01, f), { op: 'sub', k: .006 })); pr.push(Object.assign(rb(x, .32, D / 2, dw / 2 - .02, .17, .02, .01, f), { op: 'sub', k: .006 })); }
    const m = sculptStatic(pr, 140, .5); if (m) { m.position.set(cx, 0, BZ + D / 2); g.add(m); }
    const top = new THREE.Mesh(new THREE.BoxGeometry(CX1 - CX0 + .04, .05, D + .04), stdM(null, grainTex('#c89058'), .4)); top.position.set(cx, CT - .025 + .04, BZ + D / 2); top.castShadow = top.receiveShadow = true; g.add(top);
    const hd = new THREE.InstancedMesh(new THREE.CylinderGeometry(.012, .012, .16, 8), new THREE.MeshStandardMaterial({ color: '#d8d8de', metalness: .9, roughness: .25 }), n * 2); let k = 0; for (let i = 0; i < n; i++) { const x = cx - W2 + (i + .5) * dw; if (Math.abs(x + 1.35) < .4) continue; for (const y of [.62, .45]) { _q.setFromEuler(new THREE.Euler(0, 0, Math.PI / 2)); _v.set(x, y, BZ + D + .03); _s.set(1, 1, 1); _m4.compose(_v, _q, _s); hd.setMatrixAt(k++, _m4); } } hd.count = k; hd.instanceMatrix.needsUpdate = true; hd.castShadow = true; g.add(hd);
    const ov = new THREE.Mesh(new THREE.BoxGeometry(.66, .5, .03), new THREE.MeshPhysicalMaterial({ color: '#1a1c22', roughness: .1, clearcoat: 1 })); ov.position.set(-1.35, .42, BZ + D + .01); g.add(ov); const ovh = new THREE.Mesh(G.cyl(.015, .015, .56, 10), hd.material); ovh.rotation.z = Math.PI / 2; ovh.position.set(-1.35, .74, BZ + D + .06); g.add(ovh);
    if (on) { const ovl = new THREE.Mesh(new THREE.PlaneGeometry(.5, .3), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ff9a40').multiplyScalar(.5) })); ovl.position.set(-1.35, .4, BZ + D + .027); g.add(ovl); }
    for (let i = 0; i < 4; i++) { const kn = new THREE.Mesh(G.cyl(.022, .022, .03, 14), hd.material); kn.rotation.x = Math.PI / 2; kn.position.set(-1.62 + i * .18, .82, BZ + D + .02); g.add(kn); }
    const hob = new THREE.Mesh(new THREE.BoxGeometry(.6, .012, .5), new THREE.MeshPhysicalMaterial({ color: '#15161a', roughness: .15, clearcoat: 1 })); hob.position.set(-1.35, CT + .045, BZ + .32); g.add(hob); for (const [bx, bz, br] of [[-.15, -.12, .09], [.15, -.12, .07], [-.15, .12, .07], [.15, .12, .09]]) { const ring = new THREE.Mesh(new THREE.TorusGeometry(br, .006, 6, 28), new THREE.MeshStandardMaterial({ color: '#5a5a62', roughness: .4 })); ring.rotation.x = Math.PI / 2; ring.position.set(-1.35 + bx, CT + .053, BZ + .32 + bz); g.add(ring); }
    const pot = placeProp(g, 'teapot', -1.5, CT + .05, BZ + .2, 1, .4, { color: '#e8344e' });
    const sink = new THREE.Mesh(new THREE.BoxGeometry(.72, .012, .46), new THREE.MeshStandardMaterial({ color: '#c8ccd2', metalness: .85, roughness: .28 })); sink.position.set(WX, CT + .046, BZ + .33); g.add(sink); const bowl = new THREE.Mesh(new THREE.BoxGeometry(.6, .01, .36), new THREE.MeshStandardMaterial({ color: '#7a7e86', metalness: .8, roughness: .35 })); bowl.position.set(WX, CT + .053, BZ + .33); g.add(bowl);
    const fc = new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, .32, 0), new THREE.Vector3(0, .4, .08), new THREE.Vector3(0, .34, .2), new THREE.Vector3(0, .26, .22)]); const fau = new THREE.Mesh(new THREE.TubeGeometry(fc, 24, .018, 10), hd.material); fau.position.set(WX, CT + .05, BZ + .08); fau.castShadow = true; g.add(fau);
    // вытяжка над плитой
    const hood = new THREE.Mesh(new THREE.CylinderGeometry(.22, .5, .45, 4, 1), new THREE.MeshStandardMaterial({ color: '#d8dce2', metalness: .8, roughness: .3 })); hood.rotation.y = Math.PI / 4; hood.scale.z = .7; hood.position.set(-1.35, 2.05, BZ + .3); hood.castShadow = true; g.add(hood); const duct = new THREE.Mesh(new THREE.BoxGeometry(.3, Hc - 2.27, .26), hood.material); duct.position.set(-1.35, (Hc + 2.27) / 2, BZ + .2); g.add(duct);
    // полки слева: банки, тарелки, кружки
    for (const y of [1.85, 2.45]) { const sh = new THREE.Mesh(new THREE.BoxGeometry(1.7, .04, .28), stdM(null, grainTex('#c89058'), .5)); sh.position.set(-5.4, y, BZ + .14); sh.castShadow = sh.receiveShadow = true; g.add(sh); for (const bx of [-.75, .75]) { const br = new THREE.Mesh(new THREE.BoxGeometry(.03, .14, .22), stdM('#2a2a2a', null, .4)); br.position.set(-5.4 + bx, y - .09, BZ + .12); g.add(br); } }
    const jarM = new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: .05, transmission: 0, transparent: true, opacity: .45, clearcoat: 1 }); for (let i = 0; i < 4; i++) { const x = -6.05 + i * .28, hh = .16 + r() * .08; const fill = new THREE.Mesh(G.cyl(.068, .068, hh * .7, 16), stdM(['#f2c46a', '#c8743a', '#f4f0e6', '#8a5a3a'][i], null, .8)); fill.position.set(x, 1.87 + hh * .35, BZ + .14); g.add(fill); const jar = new THREE.Mesh(G.cyl(.075, .075, hh, 18), jarM); jar.position.set(x, 1.87 + hh / 2, BZ + .14); g.add(jar); const lid = new THREE.Mesh(G.cyl(.078, .078, .03, 18), stdM(['#e8344e', '#3d8fe0', '#ffd23f', '#4fae5a'][i], null, .4)); lid.position.set(x, 1.87 + hh + .015, BZ + .14); g.add(lid); }
    for (let i = 0; i < 5; i++) { const pl = new THREE.Mesh(G.cyl(.15, .1, .02, 28), stdM(i % 2 ? '#f4f0e8' : '#8fb8d8', null, .25)); pl.rotation.x = Math.PI / 2 - .25; pl.position.set(-5.95 + i * .06, 2.62, BZ + .1); pl.castShadow = true; g.add(pl); }
    for (let i = 0; i < 3; i++) placeProp(g, 'cup', -5.0 + i * .26, 2.47, BZ + .14, .8, i * .7, { color: ['#e8344e', '#ffd23f', '#3d8fe0'][i] });
    // рейлинг с половником и сковородкой
    { const rail = new THREE.Mesh(G.cyl(.012, .012, .55, 8), hd.material); rail.rotation.z = Math.PI / 2; rail.position.set(-.7, 1.62, BZ + .06); g.add(rail); for (const [x, len, kind] of [[-.88, .3, 'l'], [-.7, .26, 's'], [-.52, .3, 'l']]) { const st = new THREE.Mesh(G.cyl(.007, .007, len, 6), hd.material); st.position.set(x, 1.6 - len / 2, BZ + .07); g.add(st); const hd2 = new THREE.Mesh(kind === 'l' ? new THREE.SphereGeometry(.05, 14, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2) : new THREE.BoxGeometry(.07, .1, .01), hd.material); hd2.position.set(x, 1.6 - len, BZ + .08); g.add(hd2); } }
    const board = new THREE.Mesh(new THREE.BoxGeometry(.4, .55, .025), stdM(null, grainTex('#d8a868'), .6)); board.position.set(-4.6, CT + .3, BZ + .05); board.rotation.x = -.12; board.castShadow = true; g.add(board); }
  // холодильник в стиле ретро (из глины), с магнитами и детским рисунком
  { const fc = '#9ad4c0', pr = [rb(0, .95, 0, .44, .95, .38, .16, fc), Object.assign(rb(0, 1.3, .38, .45, .012, .03, .005, fc), { op: 'sub', k: .004 })]; const m = sculptStatic(pr, 96, .5); if (m) { m.position.set(5.6, 0, -3.15); g.add(m); }
    const hm = new THREE.MeshStandardMaterial({ color: '#d8d8de', metalness: .9, roughness: .25 }); for (const [y, h] of [[1.55, .3], [.95, .45]]) { const hd = new THREE.Mesh(G.cyl(.018, .018, h, 10), hm); hd.position.set(5.6 - .32, y, -2.73); g.add(hd); }
    for (const [x, y, c] of [[5.75, 1.05, '#e8344e'], [5.9, .82, '#ffd23f'], [5.55, .7, '#3d8fe0']]) { const mg = new THREE.Mesh(G.cyl(.035, .035, .02, 16), stdM(c, null, .4)); mg.rotation.x = Math.PI / 2; mg.position.set(x, y, -2.76); g.add(mg); }
    const dr = new THREE.Mesh(new THREE.PlaneGeometry(.3, .38), stdM(null, ctex('kdraw', 128, 160, (q) => { q.fillStyle = '#fbfaf6'; q.fillRect(0, 0, 128, 160); q.lineWidth = 4; q.strokeStyle = '#ffb21a'; q.beginPath(); q.arc(98, 28, 14, 0, 7); q.stroke(); q.strokeStyle = '#e8344e'; q.strokeRect(26, 76, 60, 50); q.beginPath(); q.moveTo(20, 78); q.lineTo(56, 46); q.lineTo(92, 78); q.stroke(); q.strokeStyle = '#4fae5a'; q.beginPath(); q.moveTo(0, 140); q.lineTo(128, 140); q.stroke(); q.strokeStyle = '#3d8fe0'; q.strokeRect(46, 98, 18, 28); }), .9)); dr.position.set(5.72, 1.0, -2.765); dr.rotation.z = -.06; g.add(dr); }
  // стол со стульями (еду кладут на стол), лампа над столом, часы
  const tb = new THREE.Group(); tb.position.set(4, 0, -1.4); tb.userData.tag = 'table'; g.add(tb); furnitureHQ(g, true); g.userData.obst = [{ x: 4, z: -1.4, r: .95 }];   // круглый стол — героям не стоять в нём (obstZ)
  for (const [x, z] of [[2.8, -1.4], [5.2, -1.4]]) { const w = '#c88a55', pr = [rb(0, .48 * KT_K, 0, .25, .035, .25, .02, w), rb(0, .48 * KT_K + .3, .22, .25, .27, .03, .025, w, .02)]; for (const [lx, lz] of [[-.2, -.2], [.2, -.2], [-.2, .2], [.2, .2]]) pr.push(cy(lx, .23 * KT_K, lz, .022, .028, .46 * KT_K, .01, w, .02)); const m = sculptStatic(pr, 56, .3); if (m) { m.position.set(x, 0, z - .2); m.rotation.y = x < 4 ? -Math.PI / 2 : Math.PI / 2; g.add(m); } }
  const cloth = new THREE.Mesh(G.cyl(.95, .98, .04, 40), stdM(null, plaidT('#e8344e'), .9)); cloth.position.set(4, KT_H - .02, -1.4); cloth.receiveShadow = true; g.add(cloth);
  { const v = new THREE.Mesh(new THREE.LatheGeometry([new THREE.Vector2(.001, 0), new THREE.Vector2(.07, 0), new THREE.Vector2(.09, .08), new THREE.Vector2(.05, .18), new THREE.Vector2(.045, .22)], 24), new THREE.MeshPhysicalMaterial({ color: '#7fb8e8', roughness: .1, clearcoat: 1 })); v.position.set(4.1, KT_H, -1.95); v.castShadow = true; g.add(v); flowerBush(g, 4.1, -1.95, .3, '#4a8a3a', ['#ff4d6d', '#ffd23f', '#ffffff'], r); const fb = g.children[g.children.length - 1], lb = g.children[g.children.length - 2]; fb.position.y += 1.0 - (.83 - KT_H); lb.position.y += 1.0 - (.83 - KT_H); }
  pendant(g, 4, 2.2, -1.4, Hc, '#e8584a', on, 1.1);
  { const ck = new THREE.Group(); ck.position.set(2.2, 2.4, BZ + .03); g.add(ck); const face = new THREE.Mesh(new THREE.CircleGeometry(.26, 40), stdM(null, ctex('clockF', 128, 128, (q) => { q.fillStyle = '#fbf6ea'; q.fillRect(0, 0, 128, 128); q.fillStyle = '#3a2a1c'; q.font = 'bold 14px sans-serif'; q.textAlign = 'center'; q.textBaseline = 'middle'; for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2; q.fillText(String(i), 64 + Math.sin(a) * 48, 64 - Math.cos(a) * 48); } }), .5)); ck.add(face); const rim3 = new THREE.Mesh(new THREE.TorusGeometry(.27, .03, 10, 40), stdM('#e8344e', null, .35)); ck.add(rim3);
    const hh = new THREE.Mesh(new THREE.BoxGeometry(.02, .14, .01), stdM('#2a2a2a')); hh.position.set(.04, .05, .02); hh.rotation.z = -.9; ck.add(hh); const mh = new THREE.Mesh(new THREE.BoxGeometry(.014, .2, .01), stdM('#2a2a2a')); mh.position.set(-.02, .09, .025); mh.rotation.z = .25; ck.add(mh); ck.traverse(q => { if (q.isMesh) q.castShadow = true; }); }
  houseplant(g, 6.1, -1.0, .9, r);
  C.grade = night ? 'indoorNight' : eve ? 'indoorEve' : 'indoorDay'; }
// ---------- погода (дождь/снег) — та же, что была ----------
function addWeather(g, spec, r) { const type = spec.type || 'meadow', weather = spec.weather || (type === 'winter' ? 'snow' : 'none'); g.userData.weather0 = weather;
  if (type === 'room' || type === 'kitchen' || type === 'space') return;
  const need = new Set([weather].concat((spec.wxAt || []).map(e => e.v)));   // «Пошёл дождь» посреди сцены — дождь есть, но виден с этой минуты (wxK)
  const kOf = w => { const K = g.userData.wxK; return K ? K[w] || 0 : 1; };
  if (need.has('rain')) { // косые струи дождя вокруг кадра
    const N = 1600, P = new Float32Array(N * 6), sd = []; for (let i = 0; i < N; i++) sd.push([(r() - .5) * 28, r() * 12, -12 + r() * 18, .8 + r() * .4]);
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); const ln = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ color: spec.time === 'night' ? '#6a7a9a' : '#dfe8f4', transparent: true, opacity: .42, depthWrite: false })); ln.frustumCulled = false; g.add(ln);
    (g.userData.anims = g.userData.anims || []).push(T => { const k = kOf('rain'); ln.visible = k > .01; ln.material.opacity = .42 * k; if (!ln.visible) return; for (let i = 0; i < N; i++) { const q = sd[i], y = 12 - ((q[1] + T * 11 * q[3]) % 12), x = q[0] + (12 - y) * .12, L = .38 * q[3]; P[i * 6] = x; P[i * 6 + 1] = y; P[i * 6 + 2] = q[2]; P[i * 6 + 3] = x - .045 * L; P[i * 6 + 4] = y + L; P[i * 6 + 5] = q[2]; } geo.attributes.position.needsUpdate = true; }); }
  if (need.has('snow')) { // мягкие хлопья: падают и покачиваются
    const N = 1400, P = new Float32Array(N * 3), S = new Float32Array(N), sd = []; for (let i = 0; i < N; i++) { sd.push([(r() - .5) * 26, r() * 10, -12 + r() * 18, .5 + r() * .6]); S[i] = .6 + r() * .8; }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('aS', new THREE.BufferAttribute(S, 1));
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { uC: { value: col(spec.time === 'night' ? '#c8d4ff' : '#ffffff') }, uK: { value: 1 } }, vertexShader: 'attribute float aS; varying float vA; void main(){ vec4 mv = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * mv; gl_PointSize = .055 * aS * 900. / -mv.z; vA = smoothstep(40., 6., -mv.z); }', fragmentShader: 'uniform vec3 uC; uniform float uK; varying float vA; void main(){ float d = length(gl_PointCoord - .5); float a = smoothstep(.5, .15, d); gl_FragColor = vec4(uC, a * .9 * vA * uK); }' });
    const pts = new THREE.Points(geo, m); pts.frustumCulled = false; g.add(pts);
    (g.userData.anims = g.userData.anims || []).push(T => { const k = kOf('snow'); pts.visible = k > .01; m.uniforms.uK.value = k; if (!pts.visible) return; for (let i = 0; i < N; i++) { const q = sd[i]; P[i * 3] = q[0] + Math.sin(T * .8 + i) * .3; P[i * 3 + 1] = 10 - ((q[1] + T * q[3]) % 10); P[i * 3 + 2] = q[2] + Math.cos(T * .6 + i * 1.7) * .2; } geo.attributes.position.needsUpdate = true; }); } }
function wxNow(L, t) { // сколько сейчас дождя/снега (0…1): погода сменилась посреди сцены — плавно за полторы секунды
  if (!L.wxAt || !L.wxAt.length) return null; const K = { rain: 0, snow: 0 }; let cur = L.weather || (L.type === 'winter' ? 'snow' : 'none'), prev = 'none', tc = -99;
  for (const e of L.wxAt) if (e.t <= t) { prev = cur; cur = e.v; tc = e.t; } const f = Math.max(0, Math.min(1, (t - tc) / 1.5));
  if (cur !== 'none') K[cur] = f; if (prev !== 'none' && prev !== cur) K[prev] = Math.max(K[prev], 1 - f); return K; }
const CINE_BUILD = { meadow: meadowHQ, yard: yardHQ, playground: playgroundHQ, winter: winterHQ, beach: beachHQ, street: streetHQ, space: spaceHQ, room: roomHQ, kitchen: kitchenHQ };
function cineLoc(spec) { const g = new THREE.Group(), type = spec.type || 'meadow', time = spec.time || 'day'; const r = rng(global.MK.hash32(String(spec.seed || 1) + type + 'cine')); const t0 = performance.now(); g.userData.wxRain = (spec.wxAt || []).some(e => e.v === 'rain');
  g.userData.type = type; g.userData.time = time; g.userData.weather0 = spec.weather || (type === 'winter' ? 'snow' : 'none'); (CINE_BUILD[type] || meadowHQ)(g, spec, r); addWeather(g, spec, r);
  const C = g.userData.cine; if (C && C.rain) { C.rays = 0; C.grade = time === 'night' ? 'night' : 'rainy'; if (C.light) Object.assign(C.light, { hs: '#c8d4e4', hi: C.light.hi * 1.4, si: C.light.si * .45, ri: C.light.ri * .5 }); }
  MK3D._buildMs = performance.now() - t0; return g; }

function animateLoc(g, T) { windU.value = T; animFlyers(g, T); if (g.userData.anims) for (const f of g.userData.anims) f(T);
  if (g.userData.clouds) g.userData.clouds.forEach((c, i) => c.position.x = -30 + i * 12 + ((T * .4) % 12));
  const w = g.userData.weather; if (w) { const a = w.pm.geometry.attributes.position.array; w.seeds.forEach((s, i) => { const sp = w.rain ? 9 : 1.1; let y = 12 - ((s[1] + T * sp * s[3]) % 12); a[i * 3] = s[0] + (w.rain ? 0 : Math.sin(T + i) * .3); a[i * 3 + 1] = y; a[i * 3 + 2] = s[2]; }); w.pm.geometry.attributes.position.needsUpdate = true; }
  if (g.userData.sea) g.userData.sea.position.y = (MK3D.hq ? .25 : .02) + Math.sin(T * 1.5) * .02;
  if (g.userData.foam) { g.userData.foam.position.z = -4.1 + Math.sin(T * .9) * .25; g.userData.foam.position.y = .28; g.userData.foam.material.opacity = .45 + Math.sin(T * .9 + 1) * .25; }
}
function lightFor(type, time) { if (MK3D.hq) { scene.environmentIntensity = .45; scene.environment = scene.userData.env || null; } lightBase(type, time); if (MK3D.hq) { hemi.intensity *= .35; sun.intensity *= 1.25; if (rim) { rim.intensity = time === 'night' || type === 'space' ? 1.8 : 1.3; rim.color.set(time === 'night' || type === 'space' ? 0xc8d4ff : 0xfff4e6); } } }
function lightBase(type, time) { // свет всегда почти белый: герой выглядит одинаково днём, вечером и ночью; настроение даёт небо
  const night = time === 'night', eve = time === 'evening', indoor = type === 'room' || type === 'kitchen';
  { const big = MK3D.hq && type === 'forest', sc = sun.shadow.camera; Object.assign(sc, big ? { left: -15, right: 15, top: 13, bottom: -11 } : { left: -9, right: 9, top: 7, bottom: -5 }); sc.updateProjectionMatrix(); }
  if (MK3D.hq && type === 'forest' && night) { hemi.color.set(0x9ab4ff); hemi.groundColor.set(0x2a3a4a); hemi.intensity = 1.7; sun.color.set(0xbcd0ff); sun.intensity = 2.0; sun.position.set(-5, 9.5, 2.5); return; }
  if (MK3D.hq && type === 'forest' && !night) { hemi.color.set(eve ? 0xffe8d0 : 0xd6f0ff); hemi.groundColor.set(0x56703a); hemi.intensity = 1.25; sun.color.set(eve ? 0xffd9a8 : 0xfff0d4); sun.intensity = eve ? 2.7 : 2.9; sun.position.set(6, 9.5, 1.5); return; }
  hemi.groundColor.set(0x8a8a80);
  if (type === 'space') { hemi.color.set(0xf0f2ff); hemi.intensity = 1.15; sun.color.set(0xffffff); sun.intensity = 2.2; sun.position.set(6, 9, 5); return; }
  if (indoor) { hemi.color.set(0xfffcf6); hemi.intensity = 1.2; sun.color.set(0xffffff); sun.intensity = night ? 1.7 : 1.9; sun.position.set(2, 7, 6); return; }
  if (night) { hemi.color.set(0xe6ebff); hemi.intensity = 1.05; sun.color.set(0xf0f3ff); sun.intensity = 1.8; sun.position.set(-5, 8, 5); return; }
  if (eve) { hemi.color.set(0xfffaf4); hemi.intensity = 1.1; sun.color.set(0xfff6ec); sun.intensity = 2.0; sun.position.set(-6, 6, 6); return; }
  hemi.color.set(0xf4f8ff); hemi.intensity = 1.15; sun.color.set(0xffffff); sun.intensity = 2.2; sun.position.set(4, 8, 6);
}

// ---------- камера ----------
// трое и больше — не строем на линейке, а полукругом, как компания вокруг дела: середина отступает от зрителя, крайние остаются на месте (никто не вылезает из кадра).
// Чем больше компания, тем глубже полукруг. Всё плавно: входящий «включается» по мере захода в кадр (вес w), без скачков у остальных.
function arcOf(S, lib, hugF) { let n = 0, a = 9, b = -9;
  for (const id in S) { const st = S[id]; if (!st || !st.vis || !lib.characters[id] || (hugF && hugF[id])) continue; const w = clamp(Math.min(st.x + .02, 1.02 - st.x) / .15, 0, 1); if (!(w > 0)) continue;
    n += w; const pen = (1 - w) * .45; a = Math.min(a, st.x + pen); b = Math.max(b, st.x - pen); }
  const kd = MK3D.ARC_DEPTH != null ? MK3D.ARC_DEPTH : 1, k = kd * (n <= 2 ? 0 : n <= 3 ? .55 * (n - 2) : n <= 4 ? .55 + .15 * (n - 3) : n <= 5 ? .7 + .15 * (n - 4) : .85) * clamp((b - a - .2) / .1, 0, 1);   /* трое — 0,55 м, четверо — 0,7, пятеро и больше — 0,85: глубже — середина мельчит */
  return k > 0 ? { mid: (a + b) / 2, half: (b - a) / 2, k } : null; }
/** Герой не встаёт внутрь мебели (25.11: в 38-й на кухне Рон стоял в столе — полукруг отодвинул середину компании на 0,85 м назад, прямо в круглый стол).
    Место кладёт препятствия в g.userData.obst = [{x, z, r}] (круг на полу); героя, попавшего в круг (с запасом на его толщину), ставим перед ним. */
function obstZ(x, z) { const O = curLoc && curLoc.userData.obst; if (!O) return z;
  for (const o of O) if (Math.abs(x - o.x) < o.r + .35 && z < o.z + o.r + .3 && z > o.z - o.r - .6) z = o.z + o.r + .3; return z; }
/** 25.11.2026: зимняя горка (место winter, variant 'hill'; геометрия — MK.HILL в multik-engine.js). Профиль вдоль склона — косинус (наверху и внизу полого), сбоку — мягкий скат. */
function hillH(x, z) { const HL = global.MK.HILL, tx = HL.B[0] - HL.T[0], tz = HL.B[1] - HL.T[1], L = Math.hypot(tx, tz), ux = tx / L, uz = tz / L, dx = x - HL.T[0], dz = z - HL.T[1], s = dx * ux + dz * uz, dl = Math.abs(dx * uz - dz * ux);
  const pr = s >= L ? 0 : s >= 0 ? HL.h * (1 + Math.cos(Math.PI * s / L)) / 2 : s >= -1.2 ? HL.h : HL.h * (1 - smooth(-1.2, -5.5, s)); return pr * (1 - smooth(1.9, 4.4, dl)); }
/** Катание на санках (действие ride; время фаз — MK.ride): бежит назад за компанию и на горку → наверху разворачивается и садится на свои санки → съезжает вдоль склона
    и внизу забирает влево → сидит → встаёт и шагает к друзьям (санки остаются внизу). Камера — общий план с горкой (camFor, c.ride). */
function rideOf(st, id, rx, rz) { const a = st.act, t = a.t || 0, R = global.MK.ride, gT = R.geo(id, st.x, a.trk), g = a.lane != null ? R.geo(id, st.x, a.lane) : gT, T0 = g.T0, B0 = g.B0, E = [rx, rz], G = [rx, rz - 1.9], RUN = g.climb / Math.max(.05, gT.tc);   // 04.12.2026: картинка — по своей дорожке героя (lane), время фаз — как у дорожки trk
  const yawOf = (dx, dz) => Math.atan2(dx, dz), angLerp = (a0, a1, k) => { let d = a1 - a0; d = Math.atan2(Math.sin(d), Math.cos(d)); return a0 + d * k; }, rideYaw = yawOf(g.ux, g.uz);
  // путь вниз: прямо по склону T0→B0, потом короткая дуга (Безье) влево-вперёд к R
  const pts = []; for (let i = 0; i <= 16; i++) { const k = i / 16; pts.push([lerp(T0[0], B0[0], k), lerp(T0[1], B0[1], k)]); }
  { const Q = [B0[0] + g.ux * .9, B0[1] + g.uz * .9]; for (let i = 1; i <= 12; i++) { const k = i / 12, m = 1 - k; pts.push([m * m * B0[0] + 2 * m * k * Q[0] + k * k * g.R[0], m * m * B0[1] + 2 * m * k * Q[1] + k * k * g.R[1]]); } }
  const cum = [0]; for (let i = 1; i < pts.length; i++) cum.push(cum[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); const Lt = cum[cum.length - 1];
  const along = (d) => { d = clamp(d, 0, Lt); let i = 1; while (i < cum.length - 1 && cum[i] < d) i++; const k = (d - cum[i - 1]) / Math.max(1e-6, cum[i] - cum[i - 1]); return { x: lerp(pts[i - 1][0], pts[i][0], k), z: lerp(pts[i - 1][1], pts[i][1], k), yaw: yawOf(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]) }; };
  const t1 = gT.tc, t2 = t1 + R.SIT, t3 = t2 + R.GO, t4 = t3 + R.STOP, t5 = t4 + R.UP, r = { x: rx, z: rz, yaw: 0, sit: 0, seat: 0, tilt: 0, walk: null, stand: 0, sled: { x: T0[0], z: T0[1], yaw: rideYaw }, speed: 0, along, Lt, d: t < t2 ? 0 : t < t3 ? Lt * ((t - t2) / R.GO) ** 2 * (3 - 2 * (t - t2) / R.GO) : Lt };
  if (t < t1) { const d1 = Math.hypot(G[0] - E[0], G[1] - E[1]), d = t * RUN; let yw; if (d < d1) { const k = d / d1; r.x = lerp(E[0], G[0], k); r.z = lerp(E[1], G[1], k); yw = yawOf(G[0] - E[0], G[1] - E[1]); } else { const k = clamp((d - d1) / Math.max(.01, g.climb - d1), 0, 1); r.x = lerp(G[0], T0[0], k); r.z = lerp(G[1], T0[1], k); yw = yawOf(T0[0] - G[0], T0[1] - G[1]); }
    r.yaw = t < .25 ? angLerp(0, yw, t / .25) : yw; r.walk = { on: true, run: true, ph: t * 13 };   // бежит за компанию и наверх
    if (st.rode) { const bk = 1.05, k = clamp(t / .5, 0, 1); r.sled = { x: lerp(g.R[0], r.x - Math.sin(r.yaw) * bk, k), z: lerp(g.R[1], r.z - Math.cos(r.yaw) * bk, k), yaw: r.yaw }; } }   // второй раз — санки снизу тянет за собой
  else if (t < t2) { const k = (t - t1) / R.SIT, cy = yawOf(T0[0] - G[0], T0[1] - G[1]); r.x = T0[0]; r.z = T0[1]; r.yaw = angLerp(cy, rideYaw, ease(clamp(k / .55, 0, 1))); r.sit = ease(clamp((k - .3) / .7, 0, 1)); r.seat = r.tilt = r.sit; r.sled.under = true; if (st.rode) { const sk = ease(clamp(k / .5, 0, 1)), bk = 1.05; r.sled = { x: lerp(T0[0] - Math.sin(cy) * bk, T0[0], sk), z: lerp(T0[1] - Math.cos(cy) * bk, T0[1], sk), yaw: angLerp(cy, rideYaw, sk), under: true }; } }   // разворачивается и садится
  else if (t < t3) { const q = (t - t2) / R.GO, w = along(Lt * q * q * (3 - 2 * q)); r.x = w.x; r.z = w.z; r.yaw = w.yaw; r.sit = r.seat = r.tilt = 1; r.speed = Lt * 6 * q * (1 - q) / R.GO; r.sled = { x: w.x, z: w.z, yaw: w.yaw, under: true }; }   // съезжает
  else { const w = along(Lt); r.sled = { x: w.x, z: w.z, yaw: w.yaw, under: true }; r.yaw = w.yaw; r.x = w.x; r.z = w.z; r.sit = r.seat = r.tilt = 1;
    if (t >= t4) { const k = clamp((t - t4) / R.UP, 0, 1); r.stand = k; r.sit = 1 - ease(k); r.seat = r.tilt = r.sit; const m = ease(clamp((k - .35) / .65, 0, 1)); r.x = lerp(w.x, w.x + .55, m); r.z = lerp(w.z, g.R[1], m); r.yaw = angLerp(w.yaw, Math.PI / 2 * .6, ease(k)); } }   // встаёт и шагает к друзьям
  return r; }
/** Санки героя (свои у каждого): ждут его наверху горки, во время катания — под ним, потом лежат внизу слева. */
const SLED_C = ['#d8213a', '#2a6fc0', '#f0a020', '#3aa05a', '#8a4ac8'];
function sledFor(id) { const c = SLED_C[(global.MK.hash32('sl' + id) >>> 0) % SLED_C.length]; return propMesh({ id: 'ridesled_' + id, type: 'sled', color: c }); }
function placeSled(m, x, z, yaw, floor, s) { const y = floor ? floor(x, z) : 0, fx = Math.sin(yaw), fz = Math.cos(yaw), d = .3, g = floor ? (floor(x + fx * d, z + fz * d) - floor(x - fx * d, z - fz * d)) / (2 * d) : 0;
  const n = new THREE.Vector3(-g * fx, 1, -g * fz).normalize(); ensureIn(m); m.visible = true; m.position.set(x, y, z); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), n).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), yaw - Math.PI / 2)); m.scale.setScalar(s); return n; }
/** Насколько отодвинуть назад большую вещь (ёлку, дерево — big > 1,5): середина компании стоит до 0,85 м в глубине, сам герой ~0,4 м — ветки (полуширина кроны) должны кончаться за ним. */
function decorBack(m, big) { if (m.userData.rad == null) { const s0 = m.scale.x; m.scale.setScalar(1); m.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(m); m.userData.rad = Math.max(b.max.x - b.min.x, b.max.z - b.min.z) / 2; m.scale.setScalar(s0); }
  return Math.max(1.9, 1.45 + m.userData.rad * big); }
function arcDz(A, st) { if (!A || !st) return 0; const u = Math.min(1, Math.abs(st.x - A.mid) / A.half); return -A.k * (1 - u * u); }   /* глубина героя на полукруге, м: 0 у крайних, −k в середине */
// средний план «по промежуткам»: края кадра ставим между героями — сдвигом вбок и расстоянием камеры (0,8…1,24 от обычного), чтобы сосед был либо целиком в кадре,
// либо целиком за ним, а не половиной у края. Решение одно на весь план (по его началу, середине и концу), поэтому камера внутри плана не дёргается.
function mediumFit(c, id, seg, lib, zk, cl) {   /* cl — крупный план (25.11): то же, но камера ближе (6,4 радиуса головы) и сдвиг не больше трети кадра — соседа у края не режем пополам (39-я 0:13: Рон виден на 41 %) */
  const ck = cl ? '_mfc' : '_mf'; if (c[ck] && c[ck].id === id && c[ck].zk === zk) return c[ck];
  const lc = lib.characters[id], rg = lc && rigFor(lc), fit = c[ck] = { id, zk, d: 0, s: 1 }; if (!rg || !rg.headH || !global.MK || !global.MK._sceneState || MK3D.MEDIUM_FIT === false) return fit;
  const cs = seg.cam.filter(q => !q.shake), i = cs.indexOf(c), tA = c.t, tB = i >= 0 && i + 1 < cs.length ? cs[i + 1].t : seg.t1 - seg.t0;
  const times = tB - tA > 1.2 ? [tA + .2, (tA + tB) / 2, tB - .2] : [(tA + tB) / 2];
  const hy = rg.faceH || rg.headH, hr = rg.headR, D0 = cl ? hr * 6.4 / zk : Math.max(hr * 11.5, hy * 1.9) / zk, T = Math.tan(19 * Math.PI / 180), TX = T * 16 / 9, half0 = D0 * TX;
  const sMin = cl ? .74 : Math.max(.8, Math.min(1, Math.max(hy * .4 + hr * 1.75 + .05, hy * .6 + .02) / T / D0)), lk = cl ? .2 : .4, ok = cl ? .7 : 1.2, dMax = cl ? .4 : .5;   // ближе нельзя: герой во весь рост, с ушками и лапами
  const wOf = o => { const l = lib.characters[o], r = l && rigFor(l); return r && r.headR ? r.headR * 1.8 + .04 : .7; };   // полуширина героя с ушами и лапами ≈ 1,8 радиуса головы
  const fr = []; let side = null; for (const t of times.length > 1 ? [times[1], times[0], times[2]] : times) { let S; try { S = global.MK._sceneState({ audio: {} }, seg, t, 0); } catch (e) { return fit; } const st = S[id]; if (!st || !st.vis) continue;
    const A = arcOf(S, lib), zOf = q => obstZ(X(q.x), -(q.z || 0) * 1.5 + arcDz(A, q)), x = X(st.x), z = zOf(st); if (side == null) fit.side = side = st.face < 0 ? -1 : 1;   // с какой стороны камера — по середине плана и на весь план (герой повернул голову — камера не прыгает)
    fr.push({ look: x + side * hr * lk, off: side * hr * ok, hx: x, nb: Object.keys(S).filter(o => o !== id && S[o].vis && lib.characters[o] && !(S[o].walk && S[o].walk.on) && S[o].x > -.05 && S[o].x < 1.05).map(o => ({ o, x: X(S[o].x), dz: z - zOf(S[o]), w: wOf(o), wt: 1 })) }); }
  for (const f of fr.slice(1)) for (const n of f.nb) { const m = fr[0].nb.find(q => q.o === n.o); if (!m || Math.abs(m.x - n.x) > .3) n.wt = .5; }   // кто за время плана перешёл на другое место — в начале и в конце плана считается вполовину (главное — середина)
  if (!fr.some(f => f.nb.length)) return fit;
  const proj = (f, n, d, D) => { const cam = f.look + f.off + d, k = D / Math.max(.3, D + n.dz); return { x: cam + (n.x - cam) * k, w: n.w * k, k }; };   // сосед на плоскости героя, как его видит камера
  const edges = (f, d, D) => { const cam = f.look + f.off + d, tp = -f.off / D; return [cam + D * (tp - TX) / (1 + tp * TX), cam + D * (tp + TX) / (1 - tp * TX)]; };   // края кадра на плоскости героя (камера смотрит чуть сбоку — кадр несимметричен)
  const cost = (d, s) => { const D = D0 * s, half = D * TX; let c = 0;
    for (const f of fr) { const cx = f.look + d, u = Math.abs(f.hx - cx) / half, [L, R] = edges(f, d, D); if (u > .58) return 99; c += .6 * Math.max(0, u - .2) * ((f.hx - cx) * side > 0 ? 1.6 : 1);   // герой не у края кадра, тем более не носом в край: перед взглядом — место
      for (const n of f.nb) { const q = proj(f, n, d, D), vis = Math.min(R, q.x + q.w) - Math.max(L, q.x - q.w); if (vis <= .03 || vis >= 2 * q.w - .03) continue; const v = vis / (2 * q.w); c += n.wt * 4 * v * (1 - v); } }   // 0 — цел или за кадром, 1 — разрезан пополам
    return c / fr.length + .7 * Math.abs(Math.log(s)) + .04 * Math.abs(d) / half0; };
  let best = cost(0, 1); fit.c0 = fit.c = best; if (best < .02) return fit;
  for (const s of cl ? [1, .94, .88, .82, .76, 1.08] : [1, .93, .86, .8, 1.08, 1.16, 1.24]) { if (s < sMin - 1e-6) continue; const D = D0 * s, half = D * TX, ds = [0];
    for (const f of fr) for (const n of f.nb) { const q = proj(f, n, 0, D), [L, R] = edges(f, 0, D); ds.push((q.x + q.w - L + .06) / q.k, (q.x - q.w - L - .06) / q.k, (q.x - q.w - R - .06) / q.k, (q.x + q.w - R + .06) / q.k); }   // сосед слева/справа: убрать за край или взять целиком
    for (const d of ds) { if (Math.abs(d) > half * dMax) continue; const cc = cost(d, s); if (cc < best - 1e-6) { best = cc; fit.d = d; fit.s = s; fit.c = cc; } } }
  return fit; }
/** 26.11.2026: герой лежит (упал, лёг) — крупный и средний план смотрят туда, где он лежит, а не туда, где была бы голова стоя.
 *  37-я 0:05–0:07: Рон поскользнулся на льду, крупный план остался на высоте головы стоя — тело внизу кадра, мордочка со звёздочками у левого края. Теперь крупно — голова в середине кадра, камера чуть сверху;
 *  средний — камера ниже, на лежащего (по горизонтали как стоя: лежащий целиком входит в кадр среднего плана, а сдвиг вбок резал соседа — проба lezh1, 1:24). Переход плавный (как сама поза: 0,35 с упасть, «встаёт» — обратно). MK3D.LIE_CAM = false — как было. */
function lieK(st) { if (!st || MK3D.LIE_CAM === false) return 0; const p = st.persist, a = st.act || {};
  if (p === 'fallen' || p === 'lie') return ease((st.pt || 0) / .35);
  if (a.n === 'stand' && (st.prev === 'fallen' || st.prev === 'lie')) return 1 - ease(a.p || 0); return 0; }
function lieCam(out, st, rg, close, side, hr, hy, zk) { const k = lieK(st); if (k < .01 || !rg || !rg.head || !rg.root) return out;
  const hw = new THREE.Vector3(), rw = new THREE.Vector3(); rg.root.updateMatrixWorld(true); rg.head.getWorldPosition(hw); rg.root.getWorldPosition(rw);
  if (!isFinite(hw.x) || !isFinite(hw.y)) return out;
  const L = close ? { pos: new THREE.Vector3(hw.x + side * hr * .9, hw.y + hr * 1.6, hw.z + hr * 6.4 / zk), look: new THREE.Vector3(hw.x + side * hr * .15, hw.y - hr * .05, hw.z) }
    : (() => { const cy = Math.max(.12, hw.y * .8); return { pos: new THREE.Vector3(out.pos.x, cy + hy * .45, out.pos.z), look: new THREE.Vector3(out.look.x, cy, out.look.z) }; })();   // средний: по горизонтали как стоя (подбор mediumFit не режет соседей), по высоте — на лежащего
  return { pos: out.pos.clone().lerp(L.pos, k), look: out.look.clone().lerp(L.look, k) }; }
const BAL_S = 1.12;   /* 15.12.2026 (серия 69): шарик с гелием в лапе — с голову героя, над ним на ниточке */
function balStr(m, len) { if (!m.userData.str) return; m.userData.str.scale.y = len; m.userData.bal.position.y = len; }
function camFor(c, S, seg, lib) {
  const h = id => { const lc = lib.characters[id]; return lc ? (lc.spec.height || 1) * (lc.spec.kind === 'human' && (lc.spec.age === 'adult' || lc.spec.age === 'old') ? 1.62 : lc.spec.kind === 'human' ? 1.02 : 1) : 1; };
  const ARCc = arcOf(S, lib);   /* камера знает настоящую глубину героя на полукруге: крупный и средний план не «наезжают» и не мельчат */
  const px = id => S[id] ? X(S[id].x) : 0, pz = id => S[id] ? obstZ(X(S[id].x), -(S[id].z || 0) * 1.5 + arcDz(ARCc, S[id])) : 0;
  const ids = Object.keys(seg.C);
  const topOf = id => { const lc = lib.characters[id], rg = lc && rigFor(lc); return rg && rg.headH ? rg.headH + rg.headR * 1.75 : 1.1 * h(id); }; // макушка с ушками — всегда в кадре
  if (c.mode === 'prop') {   // 21.11.2026: вещь на весь кадр (главный предмет серии, «КАМЕРА: крупно компас»): в лапе или лежит; плоскую — чуть сверху, зеркальце — спереди
    const ok = p => p._vis !== false && (!c.prop || p.type === c.prop), hp = (seg.props || []).find(p => c.pid ? p.id === c.pid : ok(p) && p._holder && (!c.on || p._holder === c.on)) || (seg.props || []).find(p => ok(p) && !p._holder && !p.decor) || (seg.props || []).find(p => ok(p) && !p._holder);
    if (hp && hp.type === 'easel' && !hp._holder) { const pm = propMesh(hp); pm.updateMatrixWorld(true); const ps = pm.scale.x || 1, c0 = new THREE.Vector3(0, .64, .02).applyMatrix4(pm.matrixWorld), fw = new THREE.Vector3(0, 0, 1).transformDirection(pm.matrixWorld);   // 12.12.2026: «КАМЕРА: крупно мольберт» — холст спереди, во весь кадр (серия 60: рисунок закрывал Барсик)
      const pts = []; for (const id2 of ids) { const tp = topOf(id2); for (const k of [.82, .55]) pts.push(new THREE.Vector3(px(id2), tp * k, pz(id2))); }   // 12.12.2026 (60b): холст закрывал Рон — из 8 точек съёмки берём ту, где линия камера→холст дальше всего от голов и тел героев
      const side = new THREE.Vector3(-fw.z, 0, fw.x); let best = null, bs = -1e9;
      for (const [yaw, d] of [[0, 1.0], [.35, 1.0], [-.35, 1.0], [.6, .95], [-.6, .95], [0, .62], [.35, .62], [-.35, .62]]) {
        const dir = fw.clone().applyAxisAngle(new THREE.Vector3(0, 1, 0), yaw), pos = c0.clone().addScaledVector(dir, d * ps).add(new THREE.Vector3(0, .08 * ps, 0)); let clr = 9;
        for (const q of pts) for (const off of [-.22, 0, .22]) { const tg = c0.clone().addScaledVector(side, off * ps), ab = tg.clone().sub(pos), tt = Math.max(0, Math.min(1, q.clone().sub(pos).dot(ab) / ab.lengthSq())); clr = Math.min(clr, q.distanceTo(pos.clone().addScaledVector(ab, tt))); }
        const sc = Math.min(clr, .45 * ps) - Math.abs(yaw) * .04 * ps - (1 - d) * .06 * ps; if (sc > bs) { bs = sc; best = pos; } }
      return { pos: best, look: c0 }; }
    const id = (hp && hp._holder) || c.on, lc = id && lib.characters[id], rg = lc && rigFor(lc);
    if (hp && hp.type === 'boat' && hp._tb && !hp._holder) { const bw = (seg.props || []).find(q => q.type === 'bowl' && q._tb && q._vis !== false), q = propMesh(bw || hp).position; return { pos: new THREE.Vector3(q.x - .1, q.y + .5, q.z + .58), look: new THREE.Vector3(q.x, q.y + .07, q.z) }; }   // 15.12.2026: кораблик в миске — крупно, чуть сверху (видно воду)
    if (hp && hp.type === 'balloon' && propMesh(hp).userData.bal) { const bc = new THREE.Vector3(0, .24, 0); const bm = propMesh(hp).userData.bal; bm.updateWorldMatrix(true, false); bc.applyMatrix4(bm.matrixWorld); const yd = hp._holder ? .16 : 0, d = hp._holder ? 2.2 : 1.9; return { pos: new THREE.Vector3(bc.x * .97, bc.y - yd, bc.z + d), look: new THREE.Vector3(bc.x, bc.y - yd, bc.z) }; }   // 15.12.2026: крупно шарик — спереди, под ним лицо того, кто держит
    if (hp && (rg && rg.headH || !hp._holder)) { const pm = propMesh(hp), v = new THREE.Vector3(); pm.updateMatrixWorld(true); pm.getWorldPosition(v); const ps = pm.scale.x || 1; v.y += (pm.userData.topY || 0) * ps;
      const ws = (pm.userData.sz || .17) * ps, hr = rg && rg.headH ? rg.headR || .22 * (rg.scale || 1) : ws * .55, d = Math.max(hr * 1.8, Math.min(hr * 4, ws * 2.5)) * (c.vert ? 1.6 : 1) * (c.lens ? .62 : 1), sd = c.vert ? 0 : id && S[id] && S[id].face < 0 ? -1 : 1, front = hp.type === 'mirror' || hp.type === 'bauble' || hp.type === 'frost' || hp.type === 'snowflake';
      if (!front) { const bb = new THREE.Box3().setFromObject(pm); if (!bb.isEmpty()) { bb.getCenter(v); if (pm.userData.topY) v.y = bb.max.y; } }   // в середину вещи (шишка в лапе торчала из кадра), у плоской — на верх
      const el = front ? .2 : .74; return { pos: new THREE.Vector3(v.x + sd * d * .1, v.y + d * Math.sin(el), v.z + d * Math.cos(el)), look: new THREE.Vector3(v.x, v.y, v.z) }; }
    return camFor(Object.assign({}, c, { mode: id ? 'medium' : 'wide', on: id || null }), S, seg, lib); }
  if (c.mode === 'close' || c.mode === 'medium') { const id = c.on || ids[0], hh = h(id), x = px(id), z = pz(id); const close = c.mode === 'close', side = c.vert ? 0 : S[id] && S[id].face < 0 ? -1 : 1;   /* vert — Shorts 9:16: герой по центру кадра */
    const lc = lib.characters[id], rg = lc && rigFor(lc); if (rg && rg.headH) { const hy = rg.faceH || rg.headH, hr = rg.headR, zk = c.zoom ? c.zoom / (close ? 2.3 : 1.55) : 1; // кадр по голове героя: крупно — лицо и плечи, средний — во весь рост
      const out = close ? (mf => { const up = Math.max(0, 1 - mf.s) * hr * 2.2; return { pos: new THREE.Vector3(x + side * hr * .9 + mf.d, hy - hr * .05 + up, z + hr * 6.4 / zk * mf.s), look: new THREE.Vector3(x + side * hr * .2 + mf.d, hy - hr * .32 + up, z) }; })(c.vert || MK3D.CLOSE_FIT === false ? { d: 0, s: 1 } : mediumFit(c, id, seg, lib, zk, true))
        : (mf => { const sd = mf.side != null ? mf.side : side; return { pos: new THREE.Vector3(x + sd * hr * 1.6 + mf.d, hy * .78, z + Math.max(hr * 11.5, hy * 1.9) / zk * mf.s), look: new THREE.Vector3(x + sd * hr * .4 + mf.d, hy * .6, z) }; })(c.vert ? { d: 0, s: 1 } : mediumFit(c, id, seg, lib, zk));   // средний: края кадра — между героями
      return lieCam(out, S[id], rg, close, side, hr, hy, zk); }
    return { pos: new THREE.Vector3(x + side * (close ? .13 : .3), (close ? .78 : .8) * hh + (close ? .02 : .06), z + (close ? 1.15 : 2.15) * Math.max(.8, hh) / (c.zoom ? c.zoom / (close ? 2.3 : 1.55) : 1)), look: new THREE.Vector3(x + side * (close ? .03 : .08), (close ? .7 : .56) * hh, z) }; }
  // «группа» и «двое»: кадр подбирается с учётом глубины — кто ближе к зрителю, тот на экране шире; плоскость кадра — по средней глубине группы
  const frameFit = (list, pad, dmin, dmax, pts) => { const z0 = list.reduce((a, id) => a + pz(id), 0) / Math.max(1, list.length); let lo = 1e9, hi = -1e9, mid = 0, d = dmax;
    for (const id of list) { const x = px(id), w = .5 * h(id); lo = Math.min(lo, x - w); hi = Math.max(hi, x + w); } for (const q of pts || []) { lo = Math.min(lo, X(q) - .45); hi = Math.max(hi, X(q) + .45); }
    for (let i = 0; i < 4 && lo <= hi; i++) { mid = (lo + hi) / 2; d = clamp((hi - lo + pad) / 2 / .612, dmin, dmax); if (i === 3) break; lo = 1e9; hi = -1e9;
      for (const id of list) { const k = d / Math.max(1, d - (pz(id) - z0)), x = mid + (px(id) - mid) * k, w = .5 * h(id) * k; lo = Math.min(lo, x - w); hi = Math.max(hi, x + w); }
      for (const q of pts || []) { const k = d / Math.max(1, d + z0), x = mid + (X(q) - mid) * k; lo = Math.min(lo, x - .45 * k); hi = Math.max(hi, x + .45 * k); } }
    return { ok: lo <= hi, mid, d, z0 }; };
  // сосед на краю кадра виден наполовину — берём его в кадр целиком
  const edgeIn = (F, list) => { const hw = F.d * .612; let ch = false; for (const id of ids) { if (list.includes(id) || !S[id] || S[id].vis === false) continue; const k = F.d / Math.max(1, F.d - (pz(id) - F.z0)), x = F.mid + (px(id) - F.mid) * k, w = .42 * h(id) * k;
      if (x + w > F.mid - hw && x - w < F.mid + hw && (x - w < F.mid - hw || x + w > F.mid + hw)) { list.push(id); ch = true; } } return ch; };
  if (c.mode === 'group') { const list = (c.ids || ids).filter(id => S[id] && S[id].vis !== false); let F = frameFit(list, .85, 3.3, 8.4, c.px);   /* поля по краям — 0,85 м на двоих: раз кадр подобран точно, герои могут быть крупнее */
    for (let it = 0; it < 2 && F.ok && edgeIn(F, list); it++) F = frameFit(list, .85, 3.3, 8.4, c.px);
    if (F.ok) { const hh = Math.max(.9, ...list.map(h)), d = F.d, tp = Math.max(...list.map(topOf)), ly = Math.max(.52 * hh + d * .035, tp - .28 * d); { const r0 = { pos: new THREE.Vector3(F.mid, ly + .08 * hh + d * .095, F.z0 + d), look: new THREE.Vector3(F.mid, ly, F.z0) }; return list.length >= 4 ? yawCam(r0, seg, 1.08) : r0; } } }
  if (c.mode === 'two') { const pair = Array.isArray(c.on) ? c.on : ids.slice(0, 2); const inc = [pair[0]].concat(pair[1] != null && pair[1] !== pair[0] ? [pair[1]] : []), hh = Math.max(h(pair[0]), h(pair[1] || pair[0]));
    let F = frameFit(inc, .9, 2.9, 7); for (let it = 0; it < 2 && edgeIn(F, inc); it++) F = frameFit(inc, .9, 2.9, 8.4);
    const d = F.d, tp = Math.max(...inc.map(topOf)), ly = Math.max(.55 * hh + d * .03, tp - .28 * d); return { pos: new THREE.Vector3(F.mid, ly + .05 * hh + d * .09, F.z0 + d), look: new THREE.Vector3(F.mid, ly, F.z0) }; }
  if (c.mode === 'sky') { // герой смотрит на луну: камера ниже героя, смотрит вверх — в кадре его голова и луна
    const id = c.on || ids[0], x = px(id), z = pz(id), mp = (seg.props || []).find(q => q.type === 'moon'), mx = mp ? X(mp._x != null ? mp._x : mp.x0) : x + 1.5, cx = x * .62 + mx * .38;
    return { pos: new THREE.Vector3(cx, .55, z + 4.3), look: new THREE.Vector3(cx, 2.2, z - 2) }; }
  if (c.mode === 'pan') { const x = X(c.on != null ? +c.on : .5); return { pos: new THREE.Vector3(x, 1.5, 6 / (c.zoom || 1.3) * 1.3), look: new THREE.Vector3(x, .8, 0) }; }
  if (c.ride === 'go' && S[c.on] && S[c.on].act && S[c.on].act.n === 'ride' && global.MK.ride) {   // 25.11.2026: съезжает — камера на склоне впереди него (чуть сбоку и ниже), он едет прямо на зрителя и тормозит перед камерой
    const st = S[c.on], rd = rideOf(st, c.on, X(st.x), 0), FL = curLoc && curLoc.userData.cine && curLoc.userData.cine.floor, fl = (x, z) => FL ? FL(x, z) : 0, dc = rd.d + 3.3, end = rd.along(rd.Lt);
    const A = dc <= rd.Lt ? rd.along(dc) : { x: end.x + Math.sin(end.yaw) * Math.min(dc - rd.Lt, 2.0), z: end.z + Math.cos(end.yaw) * Math.min(dc - rd.Lt, 2.0), yaw: end.yaw };
    const px = A.x + Math.cos(A.yaw) * 1.15, pz = A.z - Math.sin(A.yaw) * 1.15, ry = fl(rd.x, rd.z) + .55;
    return { pos: new THREE.Vector3(px, Math.max(fl(px, pz) + .95, ry + .25), pz), look: new THREE.Vector3(rd.x, ry, rd.z) }; }
  if (c.ride) return { pos: new THREE.Vector3(.6, 2.15, 8.6), look: new THREE.Vector3(-1.9, .95, -2.3) };   // 25.11.2026: съезжают с горки — общий план чуть левее: горка слева позади и вся компания
  return yawCam({ pos: new THREE.Vector3(0, 1.75, 8.4), look: new THREE.Vector3(0, .85, 0) }, seg, 1.04);
}
/** Общий план не «в лоб» (25.11): камера повёрнута вокруг точки взгляда на MK3D.WIDE_YAW градусов, сторона — от сцены к сцене; ряд героев идёт по диагонали — видна глубина. */
function yawCam(r, seg, dk) { const W = MK3D.WIDE_YAW != null ? MK3D.WIDE_YAW : 14; if (!W || !r) return r; const sd = (Math.floor(((seg && seg.t0) || 0) * 3.7) % 2) ? 1 : -1, a = sd * W * Math.PI / 180;
  const dx = r.pos.x - r.look.x, dz = r.pos.z - r.look.z; r.pos.x = r.look.x + (dx * Math.cos(a) + dz * Math.sin(a)) * (dk || 1); r.pos.z = r.look.z + (-dx * Math.sin(a) + dz * Math.cos(a)) * (dk || 1); return r; }

// ---------- кадр ----------
let curLoc = null;
function showLoc(key, spec) { let g = locCache[key]; if (!g) { g = buildLoc(spec); locCache[key] = g; scene.add(g); } if (curLoc && curLoc !== g) curLoc.visible = false; g.visible = true; curLoc = g; return g; }
function hideAllRigs() { if (curTheme) curTheme.visible = false; for (const k in rigCache) rigCache[k].root.visible = false; for (const k in propCache) propCache[k].visible = false; for (let i = 0; i < spriteUsed; i++) spritePool[i].visible = false; spriteUsed = 0; }
function ensureIn(obj) { if (obj.parent !== scene) scene.add(obj); }

// ---------- «киношная» обработка кадра: свечение, размытый фон на крупных планах, цвет, виньетка ----------
let PP = null;
const PP_VS = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
const PP_BAD = 'bool badc(vec3 c) { return any(equal(floatBitsToUint(c) & uvec3(0x7f800000u), uvec3(0x7f800000u))); }\nbool badc(vec4 c) { return any(equal(floatBitsToUint(c) & uvec4(0x7f800000u), uvec4(0x7f800000u))); }\n';   // NaN/бесконечность по битам: на iPhone isnan() выкидывается оптимизатором, и одна точка разносится свечением в чёрные квадраты
function ppMat(fs, uniforms, final) { return new THREE.ShaderMaterial({ vertexShader: PP_VS, fragmentShader: PP_BAD + fs, uniforms, depthTest: false, depthWrite: false, toneMapped: !!final }); }
function ppInit(w, h) {
  const rt = (ww, hh, depth) => { const r = new THREE.WebGLRenderTarget(Math.max(1, ww | 0), Math.max(1, hh | 0), { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: !!depth, samples: depth ? msaaN() : 0 }); if (depth) r.depthTexture = new THREE.DepthTexture(Math.max(1, ww | 0), Math.max(1, hh | 0)); return r; };
  const P = { w, h, main: rt(w, h, true), h1: rt(w / 2, h / 2), h2: rt(w / 2, h / 2), q1: rt(w / 4, h / 4), q2: rt(w / 4, h / 4), b1: rt(w / 4, h / 4), b2: rt(w / 4, h / 4), e1: rt(w / 8, h / 8), e2: rt(w / 8, h / 8) };
  P.scene = new THREE.Scene(); P.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); P.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); P.quad.frustumCulled = false; P.scene.add(P.quad);
  P.copy = ppMat('uniform sampler2D t; varying vec2 vUv; void main(){ vec4 c = texture2D(t, vUv); gl_FragColor = badc(c) ? vec4(0.0, 0.0, 0.0, 1.0) : min(c, vec4(48.0)); }', { t: { value: null } });
  P.bright = ppMat('uniform sampler2D t; uniform float thr; varying vec2 vUv; void main(){ vec3 c = texture2D(t, vUv).rgb; c = badc(c) ? vec3(0.0) : min(c, vec3(24.0)); float l = max(c.r, max(c.g, c.b)); float k = clamp((l - thr) / (l + 1e-4), 0.0, 1.0); gl_FragColor = vec4(c * k * k, 1.0); }', { t: { value: null }, thr: { value: .92 } });
  P.blur = ppMat('uniform sampler2D t; uniform vec2 d; varying vec2 vUv; void main(){ vec3 c = texture2D(t, vUv).rgb * .2270; c += (texture2D(t, vUv + d * 1.3846).rgb + texture2D(t, vUv - d * 1.3846).rgb) * .3162; c += (texture2D(t, vUv + d * 3.2308).rgb + texture2D(t, vUv - d * 3.2308).rgb) * .0703; gl_FragColor = vec4(c, 1.0); }', { t: { value: null }, d: { value: new THREE.Vector2() } });
  P.r1 = rt(w / 4, h / 4); P.r2 = rt(w / 4, h / 4);
  P.rays = ppMat(`uniform sampler2D tMain, tDepth; uniform vec2 src; varying vec2 vUv;
    void main(){ vec2 uv = vUv, d = (vUv - src) / 56.0; float decay = 1.0; vec3 acc = vec3(0.0);
      for (int i = 0; i < 56; i++) { uv -= d; vec2 u = clamp(uv, 0.001, .999); float sky = step(.99995, texture2D(tDepth, u).x); vec3 c = texture2D(tMain, u).rgb; if (badc(c)) c = vec3(0.0); c = min(c, vec3(24.0)); float l = max(c.r, max(c.g, c.b)); acc += c * sky * smoothstep(.45, 1.0, l) * decay; decay *= .955; }
      gl_FragColor = vec4(acc / 22.0, 1.0); }`, { tMain: { value: null }, tDepth: { value: null }, src: { value: new THREE.Vector2(.7, 1.25) } });
  P.comp = ppMat(`#include <packing>
    uniform sampler2D tMain, tHalf, tQuart, tB1, tB2, tDepth, tRays; uniform float near, far, focus, ap, bloom, sat, con, vig, rays; uniform vec3 tintH, tintS, rayCol; varying vec2 vUv;
    void main(){
      vec3 c = texture2D(tMain, vUv).rgb; c = badc(c) ? vec3(0.0) : min(c, vec3(48.0));
      if (ap > 0.0) { float z = -perspectiveDepthToViewZ(texture2D(tDepth, vUv).x, near, far); float coc = clamp(ap * abs(1.0 - focus / max(z, .01)) * 2.4, 0.0, 1.0);
        vec3 hb = texture2D(tHalf, vUv).rgb, qb = texture2D(tQuart, vUv).rgb; if (badc(hb)) hb = c; if (badc(qb)) qb = hb; c = coc < .5 ? mix(c, hb, coc * 2.0) : mix(hb, qb, (coc - .5) * 2.0); }
      c += texture2D(tB1, vUv).rgb * bloom * .7 + texture2D(tB2, vUv).rgb * bloom;
      if (rays > 0.0) { vec3 r = texture2D(tRays, vUv).rgb; if (!badc(r)) c += r * rayCol * rays * .8; } // лучи света сквозь кроны
      float l = dot(c, vec3(.2126, .7152, .0722)); c = mix(vec3(l), c, sat);
      c *= mix(tintS, tintH, smoothstep(.05, .7, l));
      c = (c - .18) * con + .18; c = max(c, 0.0);
      vec2 q = vUv - .5; c *= 1.0 - vig * smoothstep(.25, .85, dot(q, q) * 2.2);
      gl_FragColor = vec4(c, 1.0);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`, { tMain: { value: null }, tHalf: { value: null }, tQuart: { value: null }, tB1: { value: null }, tB2: { value: null }, tDepth: { value: null }, tRays: { value: null }, rays: { value: 0 }, rayCol: { value: new THREE.Vector3(1, .95, .82) }, near: { value: .1 }, far: { value: 200 }, focus: { value: 5 }, ap: { value: 0 }, bloom: { value: .5 }, sat: { value: 1.06 }, con: { value: 1.05 }, vig: { value: .22 }, tintH: { value: new THREE.Vector3(1, 1, 1) }, tintS: { value: new THREE.Vector3(1, 1, 1) } }, true);
  return P; }
function ppPass(mat, uni, target) { const P = PP; P.quad.material = mat; for (const k in uni) mat.uniforms[k].value = uni[k]; R.setRenderTarget(target); R.render(P.scene, P.cam); }
const GRADE = { rainy: [[1.0, 1.01, 1.02], [.92, .97, 1.06], .86, 1.04], indoorDay: [[1.05, 1.01, .95], [.95, .97, 1.03], 1.08, 1.06], indoorEve: [[1.08, 1.0, .9], [.95, .93, 1.02], 1.08, 1.06], indoorNight: [[1.08, 1.0, .88], [.86, .9, 1.08], 1.05, 1.08], forestNight: [[.98, 1.02, 1.04], [.82, .92, 1.14], 1.04, 1.08], winter: [[1.02, 1.01, 1.0], [.9, .96, 1.08], 1.06, 1.06], beach: [[1.04, 1.02, .96], [.92, .98, 1.06], 1.12, 1.06], city: [[1.05, 1.01, .95], [.93, .96, 1.05], 1.08, 1.06], meadow: [[1.06, 1.02, .93], [.9, .97, 1.08], 1.13, 1.08], sunset: [[1.05, 1.0, .94], [.88, .9, 1.1], 1.08, 1.08], forest: [[1.07, 1.01, .9], [.86, .99, 1.05], 1.1, 1.09], day: [[1.03, 1.01, .97], [.97, .99, 1.04], 1.08, 1.05], evening: [[1.08, .99, .9], [.94, .9, 1.06], 1.08, 1.06], night: [[.96, .99, 1.06], [.84, .9, 1.12], .92, 1.08], indoor: [[1.05, 1.0, .94], [.97, .97, 1.0], 1.05, 1.04], space: [[1, 1, 1.02], [.9, .92, 1.1], 1.05, 1.1] };
// Сглаживание: раньше кадр считался в 4 раза крупнее (3840×2160) — телефон грелся. Теперь кадр 1920×1080 с аппаратным сглаживанием ×4 (MSAA):
// края и волоски такие же гладкие, а работы видеокарте в 3–4 раза меньше. Если телефон не умеет — запасной путь: кадр в 1.5 раза крупнее.
let MSAA = null;
function msaaN() { if (MSAA !== null) return MSAA; MSAA = 0; if (MK3D._noMsaa) return 0; try { const caps = R.capabilities, n = caps.isWebGL2 ? Math.min(4, caps.maxSamples || 0) : 0; if (n < 2) return MSAA;
    const a = new THREE.WebGLRenderTarget(32, 32, { type: THREE.HalfFloatType, depthBuffer: true, samples: n }); a.depthTexture = new THREE.DepthTexture(32, 32);
    const b = new THREE.WebGLRenderTarget(4, 4), ts = new THREE.Scene(), tc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.MeshBasicMaterial({ color: 0xff0000 })); ts.add(q);
    R.setRenderTarget(a); R.render(ts, tc); q.material = new THREE.MeshBasicMaterial({ map: a.texture }); R.setRenderTarget(b); R.render(ts, tc); const px = new Uint8Array(4 * 4 * 4); R.readRenderTargetPixels(b, 0, 0, 4, 4, px); R.setRenderTarget(null);
    if (px[0] > 150 && px[1] < 80) MSAA = n; a.dispose(); b.dispose(); } catch (e) { MSAA = 0; } return MSAA; }
MK3D.ss = () => MK3D._ssOverride || (msaaN() ? 1 : 1.5);
function renderHQ(w, h) {
  if (!PP || PP.w !== w || PP.h !== h) { if (PP) for (const k of ['main', 'h1', 'h2', 'q1', 'q2', 'b1', 'b2', 'e1', 'e2', 'r1', 'r2']) PP[k].dispose(); PP = ppInit(w, h); }
  const P = PP, f = Math.max(.5, w / 3840); R.setRenderTarget(P.main); R.clear(); R.render(scene, cam); // f: размытия задуманы для кадра 3840 — тот же размер на экране
  const ap = MK3D._ap || 0;
  ppPass(P.copy, { t: P.main.texture }, P.h1);
  if (ap > 0) { ppPass(P.blur, { t: P.h1.texture, d: new THREE.Vector2(1.6 * f / P.h1.width, 0) }, P.h2); ppPass(P.blur, { t: P.h2.texture, d: new THREE.Vector2(0, 1.6 * f / P.h1.height) }, P.h1);
    ppPass(P.copy, { t: P.h1.texture }, P.q1); ppPass(P.blur, { t: P.q1.texture, d: new THREE.Vector2(2.2 * f / P.q1.width, 0) }, P.q2); ppPass(P.blur, { t: P.q2.texture, d: new THREE.Vector2(0, 2.2 * f / P.q1.height) }, P.q1); }
  ppPass(P.bright, { t: P.main.texture, thr: .9 }, P.h2); ppPass(P.copy, { t: P.h2.texture }, P.b1); // яркое — сначала в половинном размере, потом мягко вниз (без «квадратиков»)
  for (const r of [1.5, 3]) { ppPass(P.blur, { t: P.b1.texture, d: new THREE.Vector2(r * f / P.b1.width, 0) }, P.b2); ppPass(P.blur, { t: P.b2.texture, d: new THREE.Vector2(0, r * f / P.b1.height) }, P.b1); }
  ppPass(P.copy, { t: P.b1.texture }, P.e1); ppPass(P.blur, { t: P.e1.texture, d: new THREE.Vector2(2 * f / P.e1.width, 0) }, P.e2); ppPass(P.blur, { t: P.e2.texture, d: new THREE.Vector2(0, 2 * f / P.e1.height) }, P.e1);
  const rs = MK3D._rays || 0; if (rs > 0) { ppPass(P.rays, { tMain: P.main.texture, tDepth: P.main.depthTexture, src: MK3D._raySrc || new THREE.Vector2(.7, 1.25) }, P.r1); ppPass(P.blur, { t: P.r1.texture, d: new THREE.Vector2(1.2 * f / P.r1.width, 0) }, P.r2); ppPass(P.blur, { t: P.r2.texture, d: new THREE.Vector2(0, 1.2 * f / P.r1.height) }, P.r1); }
  let gr = GRADE[MK3D._grade || 'day'] || GRADE.day; if (MK3D._wxRain) { const k = MK3D._wxRain, b = GRADE.rainy, m = (x, y) => x + (y - x) * k; gr = [gr[0].map((v, i) => m(v, b[0][i])), gr[1].map((v, i) => m(v, b[1][i])), m(gr[2], b[2]), m(gr[3], b[3])]; }
  ppPass(P.comp, { tRays: P.r1.texture, rays: rs, rayCol: MK3D._rayCol || new THREE.Vector3(1, .95, .82), tMain: P.main.texture, tHalf: P.h1.texture, tQuart: P.q1.texture, tB1: P.b1.texture, tB2: P.e1.texture, tDepth: P.main.depthTexture, near: cam.near, far: cam.far, focus: MK3D._focus || 5, ap, bloom: .55, sat: gr[2], con: gr[3], vig: MK3D._vig != null ? MK3D._vig : .22, tintH: new THREE.Vector3(...gr[0]), tintS: new THREE.Vector3(...gr[1]) }, null);
}
let shN = 0, shT = -9, shLoc = null, shP = null;
function render(ctx) {
  const w = ctx.canvas.width, h = ctx.canvas.height;
  const ss = MK3D.hq ? MK3D.ss() : 1, W = Math.round(w * ss), H = Math.round(h * ss);
  { // тени пересчитываем через кадр (герои за 1/25 с почти не сдвигаются), а при смене места или скачке времени — сразу
    const T = MK3D._T || 0; shN++; if (!shP) shP = new THREE.Vector3(1e9, 0, 0); R.shadowMap.autoUpdate = false; if (shN % 2 === 1 || curLoc !== shLoc || Math.abs(T - shT) > .09 || sun.target.position.distanceTo(shP) > .25) { R.shadowMap.needsUpdate = true; shT = T; shLoc = curLoc; shP.copy(sun.target.position); } }
  if (GL.width !== W || GL.height !== H) { GL.width = W; GL.height = H; R.setSize(W, H, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  if (MK3D.hq) { scene.updateMatrixWorld(true); for (const k in rigCache) { const rg = rigCache[k]; if (rg.root.visible && rg.fur) furFrame(rg, MK3D._T || 0); } renderHQ(W, H); }
  else R.render(scene, cam);
  MK3D._ap = 0; MK3D._vig = null; MK3D._rays = 0;
  if (MK3D._defer) { MK3D._blit = () => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'destination-over'; ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(GL, 0, 0, w, h); ctx.restore(); }; return; }   // сборка: картинку видеокарта рисует, пока телефон сжимает прошлый кадр; подложим её под надписи потом
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(GL, 0, 0, w, h); ctx.restore();
}
MK3D.draw = function (ctx, tl, seg, t, T) {
  hideAllRigs();
  if (seg.kind === 'title' || seg.kind === 'end') return drawCard3D(ctx, tl, seg, t, T);
  for (const p of seg.props || []) if (p.type === 'mirror' || p.type === 'bauble') for (const h of new Set([p.h0].concat(p.ev.map(e => e.holder)).filter(Boolean))) { const lc = tl.lib.characters[h]; if (lc) headTex(lc); }   // лицо для зеркальца — до кадра (своя отрисовка)
  const L = seg.lspec || {}; const g = showLoc(seg.lkey, L); g.userData.wxK = wxNow(L, t); animateLoc(g, T);
  const cineF = MK3D.hq && L.type === 'forest', CF = MK3D.hq ? g.userData.cine : null;
  if (CF) { scene.background = CF.bg; scene.fog = CF.fog; lightFor(L.type, L.time || 'day'); lightCine(CF.light); scene.environment = CF.env; }
  else { scene.background = cineF ? mistTex(L.time || 'day') : skyTex(L.time || 'day', L.type); scene.fog = ['room', 'kitchen', 'space'].includes(L.type) ? null : cineF ? new THREE.Fog(new THREE.Color(L.time === 'night' ? '#1e2e4c' : L.time === 'evening' ? '#cdb79c' : '#a9cbbd'), 4.5, L.time === 'night' ? 26 : 30) : new THREE.Fog(new THREE.Color(SKY[L.time || 'day'][1]), 18, 70);
  lightFor(L.type, L.time || 'day'); }
  { const kr = g.userData.wxK ? g.userData.wxK.rain : 0, k = MK3D._wxRain = kr && L.weather !== 'rain' ? kr : 0;   // пошёл дождь посреди сцены: небо затягивает, солнце прячется
    if (k) { sun.intensity *= 1 - .55 * k; hemi.intensity *= 1 + .35 * k; hemi.color.lerp(col('#c8d4e4'), k); if (rim) rim.intensity *= 1 - .5 * k; }
    const u = g.userData.skyU, b = g.userData.rainP; if (u && b) { if (!g.userData.sky0) { g.userData.sky0 = {}; for (const n in u) if (n !== 'uT') g.userData.sky0[n] = u[n].value && u[n].value.clone ? u[n].value.clone() : u[n].value; }
      const s0 = g.userData.sky0, M = { zen: 'uZen', mid: 'uMid', hor: 'uHor', sunC: 'uSunC', cloudL: 'uCloudL', cloudD: 'uCloudD', cloud: 'uCloud', haze: 'uHaze', sunR: 'uSunR', moon: 'uMoon', stars: 'uStars' };
      for (const kk in M) { const n = M[kk]; if (!(n in s0)) continue; if (b[kk] == null) { if (s0[n] && s0[n].isColor) u[n].value.copy(s0[n]); else u[n].value = s0[n]; continue; } if (s0[n] && s0[n].isColor) u[n].value.copy(s0[n]).lerp(col(b[kk]), k); else u[n].value = s0[n] + (b[kk] - s0[n]) * k; }
      if (CF && CF.fog) { CF._fog0 = CF._fog0 || CF.fog.color.clone(); CF.fog.color.copy(CF._fog0).lerp(col(b.fog), k); } } }
  MK3D._coldAir = L.type === 'winter' || (L.weather === 'snow' && !['room', 'kitchen', 'space'].includes(L.type));   // 03.12.2026: на морозе выдох виден (fxFor → puff)
  const S = global.MK._sceneState(tl, seg, t, T);
  // обнимаются: подходят вплотную по настоящей ширине (щека к щеке, но не друг в друге), лицом к зрителю и чуть друг к другу
  const hugF = {};
  for (const id in S) { const A = S[id], a = A.act; if (!A.vis || !a || a.n !== 'hug' || !a.to || hugF[id]) continue; const B = S[a.to]; if (!B || !B.vis) continue;
    const la = tl.lib.characters[id], lb = tl.lib.characters[a.to]; if (!la || !lb) continue;
    const ra = rigFor(la), rb = rigFor(lb), at = a.t || 0, dur = a.p > .02 ? at / a.p : 2, k = Math.min(ease(clamp(at / .45, 0, 1)), ease(clamp((dur - at) / .45, 0, 1)));
    const xa = X(A.x), xb = X(B.x), sg = xb >= xa ? 1 : -1, D = (ra.halfW || .4) + (rb.halfW || .4), mid = (xa + xb) / 2, lead = !(B.act && B.act.n === 'hug' && B.act.to === id && B.act.t > at);
    hugF[id] = { x: lerp(xa, mid - sg * D / 2, k), dir: sg, k, lead }; hugF[a.to] = { x: lerp(xb, mid + sg * D / 2, k), dir: -sg, k, lead: !lead };
    const z = ((A.z || 0) + (B.z || 0)) / 2; A.z = lerp(A.z || 0, z, k); B.z = lerp(B.z || 0, z, k); }
  // где будет камера в этом кадре — чтобы герой, повернувшись к другу, не стоял к зрителю спиной (камера сбоку от него)
  // трое и больше стоят в ряд — ставим их мягкой дугой к зрителю (крайние чуть ближе), как компания в разговоре, а не строй на линейке
  const ARC = arcOf(S, tl.lib, hugF);
  let camE = null; try { let ci0 = 0; const cs = seg.cam.filter(c => !c.shake); for (let i = 0; i < cs.length; i++) if (cs[i].t <= t) ci0 = i; if (cs.length) { const c1 = camFor(cs[ci0], S, seg, tl.lib), c0 = ci0 > 0 ? camFor(cs[ci0 - 1], S, seg, tl.lib) : c1, k0 = cs[ci0].cut ? 1 : ease((t - cs[ci0].t) / .9); camE = new THREE.Vector3().lerpVectors(c0.pos, c1.pos, k0); const camL = new THREE.Vector3().lerpVectors(c0.look, c1.look, k0); fxCam = fxCam || new THREE.PerspectiveCamera(38, 16 / 9, .1, 200); fxCam.position.copy(camE); fxCam.lookAt(camL); fxCam.updateMatrixWorld(); fxCam.updateProjectionMatrix(); } } catch (e) { camE = null; }
  for (const id in S) {
    const st = S[id], lc = tl.lib.characters[id]; if (!lc || !st.vis) continue;
    const rig = rigFor(lc); ensureIn(rig.root); rig.root.visible = true; const hf = hugF[id]; st._hug = hf || null;
    let rx = hf ? hf.x : X(st.x), rz = hf ? -(st.z || 0) * 1.5 : obstZ(rx, -(st.z || 0) * 1.5 + arcDz(ARC, st)); const FL = CF && CF.floor ? CF.floor : null;
    const ss = 1.25 * (rig.scale || 1), rd = st.act && st.act.n === 'ride' && !hf && global.MK.ride ? rideOf(st, id, rx, rz) : null; rig.root.quaternion.identity();   // 25.11.2026: съезжает с горки на санках
    if (rd) { rx = rd.x; rz = rd.z; const sm = sledFor(id); if (rd.sled) { const n = placeSled(sm, rd.sled.x, rd.sled.z, rd.sled.yaw, FL, ss); if (rd.tilt > 0) rig.root.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, 1, 0).lerp(n, rd.tilt).normalize()); }
      if (rd.speed > 1.2) { const fx = Math.sin(rd.yaw), fz = Math.cos(rd.yaw), sk = clamp((rd.speed - 1.2) / 2.5, 0, 1); for (let i = 0; i < 9; i++) { const ph = (T * 2.6 + i / 9) % 1, sd = Math.sin(i * 2.7) * .22 * ss, bx = rx - fx * (.42 * ss + ph * .55) + fz * sd, bz = rz - fz * (.42 * ss + ph * .55) - fx * sd;
        sprite(haloTex('#ffffff'), bx, (FL ? FL(bx, bz) : 0) + .04 + ph * .22, bz, .1 + ph * .16, .75 * (1 - ph) * sk); } } }   // снежная пыль из-под полозьев
    else if ((st.willRide || st.rode) && global.MK.ride) { const gq = global.MK.ride.geo(id, st.x, st.rode ? (st.rodeLane != null ? st.rodeLane : st.rodeTrk) : (st.willLane != null ? st.willLane : st.willTrk)); if (st.rode) placeSled(sledFor(id), gq.R[0], gq.R[1], Math.PI * .6, FL, ss); else placeSled(sledFor(id), gq.T0[0], gq.T0[1], Math.atan2(gq.ux, gq.uz), FL, ss); }   // санки ждут наверху горки, после катания лежат внизу
    rig.root.position.set(rx, (FL ? FL(rx, rz) : 0) + (rd ? .13 * ss * rd.seat : 0), rz);
    const wkOn = st.walk && st.walk.on && !st.walk.side;   /* шаг в сторону (уступает место) — боком не поворачивается */ let yw = hf ? lerp(st.face * .5, hf.dir * .3, hf.k) : st.face * (wkOn ? 1.35 : .5);   // стоит и смотрит на друга — вполоборота (~30°), лицо к зрителю; боком — только когда идёт
    if (!hf && camE && st.face) { const az = Math.atan2(camE.x - rx, camE.z - rz), lim = wkOn ? 1.45 : .6; let d = yw - az; d = Math.atan2(Math.sin(d), Math.cos(d)); if (Math.abs(d) > lim) yw = az + Math.sign(d) * lim; }   // стоит — не больше ~35° от зрителя, идёт — не спиной
    if (rd) yw = rd.yaw; rig.yaw.rotation.y = yw;
    const held = seg.props.find(p => p._holder === id && p._vis !== false); st.prop = held || null;
    applyPose(rig, rd ? Object.assign({}, st, { act: rd.stand ? { n: 'stand', p: rd.stand, t: rd.stand * .74 } : null, walk: rd.walk || { on: false }, persist: rd.sit > 0 && !rd.stand ? 'sit' : 'none', prev: 'sit', pt: rd.stand ? 9 : (rd.sit < 1 ? rd.sit * .35 : 9) }) : st, T); fxFor(rig, st, T); rig._held = held; rig._needFur = true;
  }
  scene.updateMatrixWorld(true);
  for (const p of seg.props) { const m = propMesh(p); ensureIn(m); const fa = p._fxAge;
    let sc = 1; if (!p._vis) { if (p._fx === 'vanish' && fa < .45) sc = 1 - ease(fa / .45); else if (p._fx === 'quiet' && fa < .3) sc = 1 - ease(fa / .3); else { m.visible = false; poof(p, fa); continue; } } else if (p._fx === 'appear' && fa < .6) sc = ease(fa / .6) * (1 + Math.sin(Math.min(1, fa / .6) * Math.PI) * .25); else if (p._fx === 'quiet' && fa < .35) sc = ease(fa / .35);   // тихо: без звёздочек, просто «вот она»
    if (m.userData.fadeMats) { const k2 = p._vis && p._fx === 'appear' ? Math.min(1, fa / 1.8) : 1; for (const mm of m.userData.fadeMats) mm.opacity = .85 * k2 * k2 * (3 - 2 * k2); if (p._vis) sc = 1; }   // радуга не выпрыгивает, а проступает в воздухе
    if (m.userData.paintC) { const q = Math.round((p._paint || 0) * 48) / 48; if (q !== m.userData.paintQ) { m.userData.paintQ = q; drawPicture(m.userData.paintC, q, p.pic); m.userData.paintTex.needsUpdate = true; } }
    m.visible = sc > .01; const big = p.big || 1;
    if (p.type === 'bauble' && !p._holder && m.userData.glass) { const bt = baubleTex(null, m.userData.col); if (m.userData.glass.material.map !== bt) { m.userData.glass.material.map = bt; m.userData.glass.material.needsUpdate = true; } }
    if (p._holder && S[p._holder] && S[p._holder].vis) { const lc = tl.lib.characters[p._holder]; const rig = rigFor(lc); const v = new THREE.Vector3(); const A = rig.h6 && global.BARSHeroes && BARSHeroes.anchors ? BARSHeroes.anchors(rig) : rig.bars && global.MKBarsik && MKBarsik.anchors ? MKBarsik.anchors(rig) : null; // герой образца: его настоящие лапки, глаза и рот (Барсик — только рот)
      if (A && A.handR) v.copy(A.handR); else rig.hand.getWorldPosition(v); m.position.set(v.x, v.y - .12 * rig.scale, v.z); m.scale.setScalar((m.userData.heldS || .7) * rig.scale * sc);
      if (p.type === 'balloon') { holdBal(p, m, rig, v, sc, T); continue; } if (p._infl < 1) m.scale.multiplyScalar(p._infl);   // надувает — шарик растёт
      if (p.type === 'airball' && (S[p._holder].act || {}).n === 'inflate') { const hr = rig.headR || .2, yw = rig.yaw.rotation.y, my = A && A.mouthY != null ? A.mouthY : (rig.headH || 1) - hr * .45, hx = rig.root.position.x, hz = rig.root.position.z; m.position.set(hx + Math.sin(yw) * hr * 1.12, my - .02, hz + Math.cos(yw) * hr * 1.12); m.rotation.set(0, 0, 0); m.rotateY(yw); m.rotateX(1.25); continue; }   // узелок у рта, шарик растёт вперёд
      if (p.main && m.userData.sz) { const need = (m.userData.mainK || 1.1) * (rig.headR || .22 * rig.scale) / m.userData.sz * sc; if (m.scale.x < need) m.scale.setScalar(need); }   // главный предмет серии в лапах — не меньше половины головы героя
      if (p.type === 'bauble' && m.userData.glass) { const bt = baubleTex(lc, m.userData.col); if (m.userData.glass.material.map !== bt) { m.userData.glass.material.map = bt; m.userData.glass.material.needsUpdate = true; }   // 17.12.2026: держит рядом с мордочкой — видно и героя, и смешное отражение
        if (rig.headH) { const hr = rig.headR || .2, sd = v.x >= rig.root.position.x ? 1 : -1, k = hr * .92 / .13 * sc; m.scale.setScalar(k); m.position.set(rig.root.position.x + sd * hr * 1.75, rig.headH - hr * .75 - .13 * k, rig.root.position.z + hr * .7); } m.rotation.set(0, 0, 0); continue; }
      if (p.type === 'mirror' && m.userData.glass) { const ht = headTexC['hd:' + global.MK.canon(lc.spec)]; if (ht && m.userData.glass.material.map !== ht) m.userData.glass.material = new THREE.MeshBasicMaterial({ map: ht, color: '#e6eef8' });   // в зеркальце — отражение того, кто держит
        if (rig.headH) { const hr = rig.headR || .2, hp = new THREE.Vector3(rig.root.position.x, rig.headH, rig.root.position.z), sd = v.x >= hp.x ? 1 : -1;   // держит у лица, стеклом к зрителю — видно и героя, и отражение
          m.position.set(hp.x + sd * hr * 1.55, hp.y - hr * .45, hp.z + hr * .85); m.scale.setScalar(Math.max(m.scale.x, hr * .9 / .085 * sc)); } } const hr = m.userData.heldRot; m.rotation.set(hr ? hr[0] : 0, hr ? hr[1] : 0, hr ? hr[2] : 0);
      if (m.userData.gripBack && rig.yaw) { const fw = new THREE.Vector3(0, 0, 1).applyQuaternion(rig.yaw.getWorldQuaternion(new THREE.Quaternion())); fw.y = 0; if (fw.lengthSq() > 1e-4) { fw.normalize().multiplyScalar(m.userData.gripBack * m.scale.x); m.position.add(fw); } }   // плоскую вещь держат за край, вещь — перед лапой
      const ha = S[p._holder].act || {}, hk = ha.n === 'read' && READ_FLAT.has(p.type) && rig.handL ? 1 : ha.n === 'peer' && EYE_HELD.has(p.type) ? 2 : 0;
      if (p.type === 'wateringcan') { const w = ha.n === 'water' ? Math.max(0, Math.min(1, (ha.t || 0) / .45, (1 - (ha.p || 0)) / .15)) : 0; m.rotation.set(0, rig.yaw.rotation.y - Math.PI / 2, 0); m.rotateZ(-.1 - w * .7);   // носик туда, куда смотрит герой; поливает — наклоняет, из носика капает
        if (w > .4) { m.updateMatrixWorld(true); const tip = m.localToWorld(m.userData.spout.clone()); for (let i = 0; i < 10; i++) { const ph = (T * 1.7 + i / 10) % 1; sprite(haloTex('#9fd8ff'), tip.x + Math.sin(i * 2.3) * .025, tip.y - ph * .6, tip.z + Math.cos(i * 1.7) * .025, .06, .9 * (1 - ph) * w); } } }
      if (hk) { // читает — карта/письмо в обеих лапах перед грудкой; смотрит в бинокль — бинокль у глаз
        const k = Math.max(0, Math.min(1, (ha.t || 0) / .35, (1 - (ha.p || 0)) / .12)), q1 = new THREE.Quaternion(), p1 = new THREE.Vector3(), boost = hk === 1 ? 1.25 : 1.45;
        if (hk === 1) { const v2 = new THREE.Vector3(); if (A && A.handL) { v2.copy(A.handL); p1.copy(A.handR); } else { rig.handL.getWorldPosition(v2); rig.hand.getWorldPosition(p1); } p1.add(v2).multiplyScalar(.5); const yw = rig.yaw.rotation.y; p1.x += Math.sin(yw) * .05 * rig.scale; p1.z += Math.cos(yw) * .05 * rig.scale; p1.y += .02 * rig.scale; q1.setFromEuler(new THREE.Euler(-.85, yw, 0, 'YXZ')); }
        else if (A && A.eyes.length > 1) { const S2 = m.scale.x * boost; q1.copy(A.headQ); p1.copy(A.eyes[0]).add(A.eyes[1]).multiplyScalar(.5); p1.add(new THREE.Vector3(0, -.06 * S2, A.eR * .9 + .1 * S2).applyQuaternion(q1)); }
        else { const S2 = m.scale.x * boost; rig.head.getWorldQuaternion(q1); if (rig.eyes && rig.eyes.length > 1) { const a = new THREE.Vector3(), b = new THREE.Vector3(); rig.eyes[0].g.getWorldPosition(a); rig.eyes[1].g.getWorldPosition(b); p1.copy(a).add(b).multiplyScalar(.5); } else { rig.head.getWorldPosition(p1); p1.y += rig.P.head * rig.scale * .18; }
          const eR = (rig.eyes && rig.eyes[0] ? rig.eyes[0].eR : .08) * rig.scale; p1.add(new THREE.Vector3(0, -.06 * S2, eR * .9 + .1 * S2).applyQuaternion(q1)); }
        m.position.lerp(p1, k); m.quaternion.slerp(q1, k); m.scale.multiplyScalar(1 + k * (boost - 1)); }
      if (A && A.mouthY != null && hk !== 2 && ha.n !== 'eat' && ha.n !== 'drink' && !m.userData.overHead) { m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), lim = A.mouthY - .02 * A.sc; if (bb.max.y > lim) m.position.y -= bb.max.y - lim; } } // книга, письмо, вещь в лапках — ниже рта, мордочку не закрывают
    else if (p._holder && S[p._holder] && !S[p._holder].vis) { m.visible = false; continue; } // вещь у героя, которого ещё нет в кадре
    else if (p._let) letGo(p, m, sc, S, tl.lib, T);
    else if (p._tb && L.type === 'kitchen') { const bw = p.type !== 'bowl' && /^(pinecone|boat|leaf|feather|acorn|snowball)$/.test(p.type) ? seg.props.find(q => q.type === 'bowl' && q._tb && q._vis !== false) : null;   // в миске с водой — плавает
      if (bw && p.type === 'snowball') { const bm = propMesh(bw); m.position.set(clamp(X(bw._x), 3.35, 4.45), (MK3D.hq ? KT_H : .83) + .02 * (bm.scale.x || 1.15), -.95); m.scale.setScalar(.85 * sc); m.rotation.set(0, 0, 0); }   // 22.11.2026: снежок лежит в пустой миске, верх торчит над краем
      else if (bw) { const bm = propMesh(bw); m.position.set(clamp(X(bw._x), 3.35, 4.45) + .02, (MK3D.hq ? KT_H : .83) + (bm.userData.waterY || .058) * 1.15 - .012, -.95); m.scale.setScalar((p.type === 'boat' ? .26 : 1) * sc); m.rotation.set(0, .6, p.type === 'pinecone' ? Math.PI / 2 - .12 : 0); m.position.y += p.type === 'pinecone' ? .045 : 0;
        if (p.type === 'boat') { const a = p._dip == null ? 99 : p._dip; m.updateMatrixWorld(true); const bc = new THREE.Box3().setFromObject(m).getCenter(new THREE.Vector3()); m.position.x += bm.position.x - bc.x; m.position.z += bm.position.z - bc.z;   /* посередине миски */
          m.position.y += .012 + (a < .7 ? -.06 * ease(a / .7) : a < .9 ? lerp(-.06, .07, ease((a - .7) / .2)) : a < 3 ? .07 * Math.exp(-(a - .9) * 2.4) * Math.cos((a - .9) * 10) : 0) + Math.sin(T * 2.2) * .004; m.rotation.z = Math.sin(T * 1.8) * .05 + (a > .7 && a < 3 ? Math.sin((a - .7) * 11) * .25 * Math.exp(-(a - .7) * 1.8) : 0); } }   // 15.12.2026 (серия 69): кораблик по размеру миски; толкнули — уходит под воду и выскакивает
      else { m.position.set(clamp(X(p._x), 3.35, 4.45), MK3D.hq ? KT_H : .83, -.95); m.scale.setScalar(1.15 * sc); m.rotation.set(0, 0, 0); } }
    else if (p.type === 'frost') { const w = curLoc && curLoc.userData.win; if (!w) { m.visible = false; continue; } m.position.set(w.x, w.y, w.z); m.scale.set(w.w, w.h, 1); m.rotation.set(0, 0, 0); if (m.userData.frost) m.userData.frost.set(p._open || 0); }   // 22.11.2026: иней — на стекле окна комнаты/кухни
    else if (p.onWin && curLoc && curLoc.userData.sill && !p._holder) { const sl = curLoc.userData.sill; m.position.set(sl.x + sl.w * .06, sl.y, sl.z + .06); m.scale.setScalar(2.1 * sc); m.rotation.set(-.38, .25, 0); }   // на подоконнике, листьями к окну
    else if (p.skyMoon) { m.position.set(X(p._x), 0, -7); m.scale.setScalar(sc); m.rotation.set(0, 0, 0); }   // ночная луна — далеко в небе, крупная (размер — в самой луне)
    else { const zz = (p.decor && big > 1.5) || p.type === 'snowman' ? -decorBack(m, big * (p.decor && big < 1.5 ? 1.6 : 1)) : p.decor ? -.5 : .35;   /* снеговик (и слепленный героями) — тоже за компанией: в 36-й Рон стоял внутри снеговика */   /* 25.11.2026: большую вещь (ёлка, дерево) ставим так далеко, чтобы ветки не доставали до героев в полукруге (35-я: иголки ёлки проходили сквозь Барсика и Топу) */   /* 22.11.2026: «наш снеговик» ростом с героя — справа за героями, а не внутри них */ m.position.set(X(p._x), (CF && CF.floor ? CF.floor(X(p._x), zz) : 0) + (p._air || 0) * 1.2 + (m.userData.float ? Math.sin(T * 2 + p._x * 9) * .08 : 0), zz); m.scale.setScalar(big * (p.decor && big < 1.5 ? 1.6 : 1) * sc); m.rotation.set(0, 0, -(p._air || 0) * 3); if (m.userData.str) balStr(m, .6); if (p.type === 'airball') { m.position.y += .17 * m.scale.x; m.rotation.set(0, .35, 1.35 - (p._air || 0) * 3); } }
    if (m.userData.water) m.userData.water.visible = !(seg.props || []).some(q => q.type === 'snowball');   // 22.11.2026: в сцене со снежком миска пустая (снег положат в неё), без снежка — с водой
    if (m.userData.lid) { const ok = p._open || 0; m.userData.lid.rotation.x = -ok * m.userData.lidOpen; if (ok > .05 && ok < .999 && m.visible) for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2 + T, r = .08 + ok * .25; sprite(glyphTex('★', '#ffd23f', '#ffffff'), m.position.x + Math.cos(a) * r * m.scale.x, m.position.y + (.3 + ok * .45) * m.scale.y, m.position.z + Math.sin(a) * r * .5, .09 * m.scale.x, 1 - ok * .7); } }
    if (m.userData.scales) { const ok = p._open == null ? 1 : p._open, a0 = m.userData.scaleA[0], a1 = m.userData.scaleA[1]; if (m.userData._ok !== ok) { m.userData._ok = ok; for (const h of m.userData.scales) h.rotation.z = -(a0 + (a1 - a0) * ok * (.82 + .18 * h.userData.k)); } }   // шишка раскрывается и закрывается
    if (m.userData.leaf) { const ok = p._open || 0; m.userData.leaf.rotation.y = -ok * 1.75; m.userData.doorLight.material.opacity = Math.min(1, ok * 1.6); if (ok > .05 && m.visible) sprite(haloTex('#ffe6a0'), m.position.x, m.position.y + .55 * m.scale.x, m.position.z + .1, 1.6 * m.scale.x * (.6 + ok * .4), .7 * ok); }
    if (m.userData.flames) m.userData.flames.forEach((f, i) => { const s0 = f.userData.s0 || (f.userData.s0 = f.scale.clone()); const k = 1 + Math.sin(T * 13 + i * 2.1) * .08 + Math.sin(T * 7.3 + i) * .06; f.scale.set(s0.x * (2 - k), s0.y * k, s0.z * (2 - k)); });
    const gl = m.userData.alwaysGlow ? 1 : (p._glow || 0); if (m.userData.faceMat) m.userData.faceMat.color.set(gl > 0 ? 0xffc23a : 0x3a1a08);
    if (gl > 0 && m.visible) { const gy = m.userData.glowY != null ? m.userData.glowY : .2, gs = Math.max(p._holder ? .6 : .5, (m.userData.glowS || .7) * m.scale.x), pulse = 1 + Math.sin(T * 3 + p._x * 7) * .08;
      sprite(haloTex(m.userData.glowC || '#ffe27a'), m.position.x, m.position.y + gy * m.scale.x, m.position.z + .12, gs * pulse * (.5 + gl * .5), (p._holder ? .95 : .8) * gl);
      if (!m.userData.alwaysGlow) for (let i = 0; i < 3; i++) { const q = (T * .5 + i / 3) % 1; sprite(glyphTex('✦', '#fff4b0'), m.position.x + Math.sin(i * 2.3 + T) * gs * .45, m.position.y + gy * m.scale.x + (q - .3) * gs * .7, m.position.z + .2, .12 * Math.max(1, m.scale.x * .5), Math.sin(q * Math.PI) * gl); } }
    if (p._fx === 'appear' && fa < 1.1) for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2, r = .2 + fa * 1.1 * Math.max(1, big * .6); sprite(glyphTex('★', '#ffd23f', '#ffffff'), m.position.x + Math.cos(a) * r, m.position.y + .3 * big + Math.sin(a) * r, m.position.z + .3, .16, 1 - fa / 1.1); }
    if (p.type === 'teapot' && m.visible && !MK3D._studio) { const ks = m.scale.x || 1;   // 03.12.2026 (серия 46): горячий чайник — над носиком облачко пара (у самого носика пар невидимый, выше — белый)
      for (let i = 0; i < 5; i++) { const q = (T * .5 + i / 5) % 1; clearSprite(sprite(puffTex(), m.position.x + (.2 + q * .26 + Math.sin(T * 1.7 + i * 2.4) * .05) * ks, m.position.y + (.3 + q * .9) * ks, m.position.z + .06, (.14 + q * .55) * ks, .9 * Math.sin(Math.min(1, q * 1.2) * Math.PI) * (q > .06 ? 1 : 0))); } }
    if (p._fx === 'vanish' && fa < 1.1) poof(p, fa, m);
  }
  // шарик с гелием в лапе: ниточка в лапе, шар — над головой сбоку, покачивается и тянет вверх; сняли с потолка — плавно опускается
  function holdBal(p, m, rig, v, sc, T) { const s = BAL_S * sc, hr = rig.headR || .2, hy = rig.headH || 1, sd = v.x >= rig.root.position.x ? 1 : -1, by = hy + hr * .55 + Math.sin(T * 2.3) * .02, len = Math.max(.35, (by - v.y) / Math.max(.01, s));
    m.scale.setScalar(s); balStr(m, len); m.position.set(v.x, v.y, v.z); m.rotation.set(0, 0, -sd * (.2 + Math.sin(T * 1.4) * .035));
    if (p._pull < .8 && /^(room|kitchen)$/.test(L.type)) { const k = ease(p._pull / .8); m.position.y = lerp((L.type === 'room' ? 3.5 : 3.4) - 1.06 * s, v.y, k); balStr(m, lerp(.6, len, k)); } }
  // 15.12.2026 (серия 69): отпустили шарик. up — с гелием: за ~2 с плавно поднимается, дома остаётся под потолком, на улице улетает за верх кадра; down — надут ртом: медленно падает и лежит на боку
  function letGo(p, m, sc, S, lib, T) { const a = p._letAge, up = p._let === 'up', home = /^(room|kitchen)$/.test(L.type), lc = p._letFrom && lib.characters[p._letFrom], rig = lc && S[p._letFrom] && S[p._letFrom].vis ? rigFor(lc) : null, s = (up ? BAL_S : 1) * sc, x1 = X(p._x), h0 = new THREE.Vector3(x1, .75, .3);
    if (rig) { const A = rig.h6 && global.BARSHeroes && BARSHeroes.anchors ? BARSHeroes.anchors(rig) : rig.bars && global.MKBarsik && MKBarsik.anchors ? MKBarsik.anchors(rig) : null; if (A && A.handR) h0.copy(A.handR); else rig.hand.getWorldPosition(h0); }
    m.scale.setScalar(s); if (up) { const k = Math.max(0, a) / 2.1, H = (L.type === 'room' ? 3.5 : 3.4) - 1.06 * s, q = home ? ease(Math.min(1, k)) : 0, y = home ? lerp(h0.y, H, q) : h0.y + 4.2 * Math.pow(k, 1.7), mv = Math.min(1, k * 1.6);
      m.visible = home || y < 9; m.position.set(lerp(h0.x, x1, ease(mv)) + Math.sin(T * 1.3 + p._x * 9) * .05 * mv, y + (home && k >= 1 ? Math.sin(T * 1.1) * .012 : 0), lerp(h0.z, home ? -.35 : -.2, ease(mv))); m.rotation.set(0, 0, Math.sin(T * 1.7 + p._x * 5) * .07); balStr(m, .6); }
    else { const k = clamp(a / 1.5, 0, 1), y = lerp(h0.y, .17, k * k * (2 - k)); m.position.set(lerp(h0.x, x1, ease(k)) + Math.sin(k * Math.PI * 2) * .1, y, lerp(h0.z, .5, ease(k))); m.rotation.set(0, .35 * k, 1.35 * ease(k)); } }
  function poof(p, fa, m) { if (fa > 1.1 || p._fx !== 'vanish') return; const onT = !m && p.tb0 && L.type === 'kitchen'; const x = m ? m.position.x : onT ? clamp(X(p._x), 3.35, 4.45) : X(p._x), y = m ? m.position.y + .25 * (p.big || 1) : onT ? 1.05 : .3, z = m ? m.position.z + .3 : onT ? -.7 : .4;
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2, r = .15 + fa * .7 * Math.max(1, (p.big || 1) * .6); sprite(haloTex('#ffffff'), x + Math.cos(a) * r, y + Math.sin(a) * r * .7, z, (.35 + fa * .4) * Math.max(1, (p.big || 1) * .5), (1 - fa / 1.1) * .9); } }
  showTheme(seg, T);
  // камера
  let ci = 0; const cams = seg.cam.filter(c => !c.shake); for (let i = 0; i < cams.length; i++) if (cams[i].t <= t) ci = i;
  const cur = camFor(cams[ci], S, seg, tl.lib), prev = ci > 0 ? camFor(cams[ci - 1], S, seg, tl.lib) : cur, k = cams[ci].cut ? 1 : ease((t - cams[ci].t) / .9);
  cam.position.lerpVectors(prev.pos, cur.pos, k); const look = new THREE.Vector3().lerpVectors(prev.look, cur.look, k);
  for (const c of seg.cam) if (c.shake && t >= c.t && t < c.t + c.shake) { const a = (1 - (t - c.t) / c.shake) * .08; cam.position.x += Math.sin(t * 61) * a; cam.position.y += Math.cos(t * 53) * a; }
  cam.fov = 38; cam.updateProjectionMatrix(); cam.lookAt(look);
  { const mode = cams[ci].mode || 'wide', AP = { close: .38, medium: .3, two: .22, group: .14, pan: .12 }, ap0 = AP[mode] || .08, apP = ci > 0 && !cams[ci].cut ? (AP[cams[ci - 1].mode] || .08) : ap0; MK3D._ap = lerp(apP, ap0, k); MK3D._focus = cam.position.distanceTo(look) * .95; // резкость — на лице героя, фон мягко размыт
    MK3D._grade = CF ? CF.grade : ['room', 'kitchen'].includes(L.type) ? 'indoor' : L.type === 'space' ? 'space' : cineF && L.time === 'night' ? 'forestNight' : cineF && L.time !== 'evening' ? 'forest' : (L.time || 'day');
    if (CF) { MK3D._rays = L.weather === 'rain' ? 0 : CF.rays; MK3D._rayCol = CF.rayCol; let src = new THREE.Vector2(.5, 1.28); if (CF.sunDir) { cam.updateMatrixWorld(); const v = cam.position.clone().addScaledVector(CF.sunDir, 120).project(cam); if (v.z < 1) src = new THREE.Vector2(clamp((v.x + 1) / 2, -.6, 1.6), clamp((v.y + 1) / 2, -.6, 1.8)); } MK3D._raySrc = src; }
    else { const tm = L.time || 'day', ty = L.type || 'yard'; MK3D._rays = tm === 'night' || ['space', 'room', 'kitchen'].includes(ty) || L.weather === 'rain' ? 0 : (ty === 'forest' ? .7 : .3) * (tm === 'evening' ? 1.25 : 1); MK3D._rayCol = tm === 'evening' ? new THREE.Vector3(1, .78, .55) : new THREE.Vector3(1, .95, .82); MK3D._raySrc = new THREE.Vector2(.5 + Math.sin((L.seed || 3) * 1.7) * .25, 1.28); } if (g.userData.wxK) MK3D._rays *= 1 - g.userData.wxK.rain; }
  if (MK3D._studio) { if (curLoc) curLoc.visible = false; scene.background = new THREE.Color(MK3D._studio); scene.fog = null; }   // обложка: герои без места, на ровном фоне (вырезка героев)
  sun.target.position.copy(look); sun.position.add(look); MK3D._T = t; if (rim) { rim.target.position.copy(look); const rp = CF && CF.light.rp; if (rp) rim.position.set(look.x + rp[0], rp[1], look.z + rp[2]); else rim.position.set(look.x - 3, 4, look.z - 6); }
  render(ctx);
};
function drawCard3D(ctx, tl, seg, t, T) { MK3D._T = t + 1000;
  const title = seg.kind === 'title';
  if (curLoc) curLoc.visible = false;
  { const ck = title ? 'cardT' : 'cardE'; scene.background = texCache[ck] || (texCache[ck] = canvasTex(4, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, title ? '#ff9a5c' : '#5a6fd8'); gr.addColorStop(1, title ? '#ffd56b' : '#9ad0ff'); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); })); } // один раз, а не новый холст на каждый кадр; scene.fog = null;
  lightFor('meadow', 'day');
  let st0 = locCache['__stage']; if (!st0) { st0 = new THREE.Group(); const p = new THREE.Mesh(G.cyl(3.4, 3.6, .3, 48), toon('#fff4e0')); p.position.y = -.15; p.receiveShadow = true; st0.add(p); scene.add(st0); locCache['__stage'] = st0; } st0.visible = true; curLoc = st0;
  const ids = global.MK._cardCast(tl);
  ids.forEach((id, i) => { const lc = tl.lib.characters[id]; if (!lc) return; const rig = rigFor(lc); ensureIn(rig.root); rig.root.visible = true; const x = (i - (ids.length - 1) / 2) * 1.25, appear = ease((t - .4 - i * .15) / .5);
    rig.root.position.set(x, -(1 - appear) * 3, 0); rig.yaw.rotation.y = 0;
    const sp = global.MK._cardTalk ? global.MK._cardTalk(tl, seg, id, t) : null, said = seg.say && seg.say.who === id;   // говорит «Понравился мультик?…» — стоит и говорит, потом машет
    applyPose(rig, { x: 0, face: 0, emo: 'happy', act: sp ? null : { n: i % 2 || said ? 'wave' : 'jump', p: ((t * .7 + i * .3) % 1), t: t + i }, walk: {}, talk: sp ? sp.talk : 0, vz: sp ? sp.vz : null, persist: 'none' }, T); });
  if (title && global.MK.wordless && global.MK.wordless(tl)) { const mo = global.MK.mainOf(tl.ep, tl.lib); if (mo) {   // заставка без слов (23.11.2026): над героями — главная вещь серии, она и говорит, о чём серия
      const pm = propMesh(Object.assign({ id: 'cardMain', type: mo.type }, mo.kind ? { kind: mo.kind } : {})); ensureIn(pm); pm.visible = true;
      if (!pm.userData._cardS) { pm.position.set(0, 0, 0); pm.scale.setScalar(1); pm.rotation.set(0, 0, 0); pm.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(pm), sz = bb.getSize(new THREE.Vector3()), mx = Math.max(sz.x, sz.y, sz.z) || 1;
        const flat = sz.y < .3 * Math.max(sz.x, sz.z); pm.userData._cardS = { s: (flat ? 1.7 : 1.2) / mx, flat, cy: (bb.min.y + bb.max.y) / 2, y0: bb.min.y }; }
      const cs = pm.userData._cardS, q = clamp((t - .2) / .6, 0, 1), s = cs.s * ease(q) * (1 + Math.sin(q * Math.PI) * .12);
      pm.scale.setScalar(Math.max(s, .001));
      if (cs.flat) { pm.rotation.set(0, 0, 0); pm.position.set(0, .012 - cs.y0 * s, 1.15); }   // плоская (лужа, лист) — лежит на сцене перед героями
      else { pm.rotation.set(0, Math.sin(t * .9) * .45, 0); pm.position.set(0, 2.1 - cs.cy * s + Math.sin(t * 2.2) * .05, -1.4); } } }   // объёмная — парит над героями
  cam.fov = 40; cam.position.set(0, 1.25, 6.2); cam.updateProjectionMatrix(); cam.lookAt(0, 1.55, 0); sun.position.set(4, 8, 6); sun.target.position.set(0, 0, 0);
  render(ctx);
}
/** 17.12.2026: отражение в ёлочном шаре — лицо героя «рыбьим глазом» (середина раздута, края сжаты), красный отлив к краю и блики; без героя — комната с окном. */
const baubleC = {};
function baubleTex(lc, col) { const ht = lc ? headTexC['hd:' + global.MK.canon(lc.spec)] : null, key = (ht ? global.MK.canon(lc.spec) : '-') + col; if (baubleC[key]) return baubleC[key];
  const N = 384, cv = document.createElement('canvas'); cv.width = cv.height = N; const x = cv.getContext('2d'), gr = x.createLinearGradient(0, 0, 0, N); gr.addColorStop(0, '#fff0d2'); gr.addColorStop(.55, '#f3b77a'); gr.addColorStop(1, '#9a5a35'); x.fillStyle = gr; x.fillRect(0, 0, N, N);
  if (ht) { const sc0 = ht.image, sw = sc0.width, sh = sc0.height, t = document.createElement('canvas'); t.width = sw; t.height = sh; const tx = t.getContext('2d'); tx.translate(sw, 0); tx.scale(-1, 1); tx.drawImage(sc0, 0, 0);
    const src = tx.getImageData(0, 0, sw, sh).data, im = x.getImageData(0, 0, N, N), d = im.data, CX = .5, CY = .6;   // нос — чуть ниже середины головы
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const u = (i + .5) / N * 2 - 1, w = (j + .5) / N * 2 - 1, r = Math.hypot(u, w); if (r > 1) continue; const f = .2 + .36 * r * r, X = (CX + u * f) * sw - .5, Y = (CY + w * f - .03) * sh - .5; if (X < 0 || Y < 0 || X >= sw - 1 || Y >= sh - 1) continue;
      const x0 = X | 0, y0 = Y | 0, a = X - x0, b = Y - y0, o = (j * N + i) * 4, p = (y0 * sw + x0) * 4; for (let k = 0; k < 3; k++) d[o + k] = (src[p + k] * (1 - a) + src[p + 4 + k] * a) * (1 - b) + (src[p + sw * 4 + k] * (1 - a) + src[p + sw * 4 + 4 + k] * a) * b; }
    x.putImageData(im, 0, 0); }
  else { x.fillStyle = '#8a4f2c'; x.fillRect(0, N * .66, N, N * .34); x.fillStyle = '#bfe3ff'; x.fillRect(N * .34, N * .3, N * .13, N * .2); x.fillRect(N * .49, N * .3, N * .13, N * .2); x.fillStyle = '#2f8f4a'; x.beginPath(); x.moveTo(N * .74, N * .34); x.lineTo(N * .66, N * .66); x.lineTo(N * .82, N * .66); x.fill(); }
  const c = new THREE.Color(col), rgb = a => 'rgba(' + [c.r, c.g, c.b].map(v => Math.round(Math.pow(v, 1 / 2.2) * 255)).join(',') + ',' + a + ')', rg = x.createRadialGradient(N / 2, N / 2, N * .1, N / 2, N / 2, N * .5); rg.addColorStop(0, rgb(ht ? .1 : .45)); rg.addColorStop(.62, rgb(ht ? .22 : .6)); rg.addColorStop(.86, rgb(.8)); rg.addColorStop(1, rgb(1)); x.fillStyle = rg; x.fillRect(0, 0, N, N);
  const sh2 = x.createRadialGradient(N * .42, N * .38, N * .2, N / 2, N / 2, N * .5); sh2.addColorStop(0, 'rgba(60,0,10,0)'); sh2.addColorStop(.8, 'rgba(60,0,10,.12)'); sh2.addColorStop(1, 'rgba(60,0,10,.55)'); x.fillStyle = sh2; x.fillRect(0, 0, N, N);
  x.save(); x.translate(N * .27, N * .22); x.rotate(-.7); const hl = x.createRadialGradient(0, 0, 0, 0, 0, N * .11); hl.addColorStop(0, 'rgba(255,255,255,.95)'); hl.addColorStop(.5, 'rgba(255,255,255,.7)'); hl.addColorStop(1, 'rgba(255,255,255,0)'); x.scale(1, .5); x.fillStyle = hl; x.beginPath(); x.arc(0, 0, N * .11, 0, 7); x.fill(); x.restore();
  x.strokeStyle = 'rgba(255,255,255,.35)'; x.lineWidth = N * .012; x.beginPath(); x.arc(N / 2, N / 2, N * .44, .5, 1.3); x.stroke();
  const tx2 = new THREE.CanvasTexture(cv); tx2.colorSpace = THREE.SRGBColorSpace; tx2.anisotropy = 4; return (baubleC[key] = tx2); }
/** Голова героя для зеркальца: один раз рисуем её крупно отдельным кадром и отражаем по горизонтали. */
const headTexC = {};
function headTex(lc) { const key = 'hd:' + global.MK.canon(lc.spec); if (key in headTexC) return headTexC[key]; headTexC[key] = null;
  const rig = rigFor(lc); if (!rig || !rig.headH) return null; hideAllRigs(); if (curLoc) curLoc.visible = false;
  scene.background = canvasTex(4, 64, (g) => { const gr = g.createLinearGradient(0, 0, 0, 64); gr.addColorStop(0, '#dcecff'); gr.addColorStop(1, '#b9d4ee'); g.fillStyle = gr; g.fillRect(0, 0, 4, 64); }); scene.fog = null; lightFor('meadow', 'day');
  ensureIn(rig.root); rig.root.visible = true; rig.root.position.set(0, 0, 0); rig.yaw.rotation.y = 0;
  applyPose(rig, { x: 0, face: 0, emo: 'happy', act: null, walk: {}, talk: 0, vz: null, persist: 'none' }, 1.2);
  const hy = rig.headH, hr = rig.headR || .2; cam.fov = 30; cam.position.set(0, hy, hr * 5); cam.updateProjectionMatrix(); cam.lookAt(0, hy, 0); sun.position.set(2, 6, 6); sun.target.position.set(0, 0, 0);
  const cv = document.createElement('canvas'); cv.width = cv.height = 256; const d0 = MK3D._defer; MK3D._defer = false; try { render(cv.getContext('2d')); } catch (e) { console.log('зеркальце:', e && e.message); } finally { MK3D._defer = d0; }
  rig.root.visible = false; const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.wrapS = THREE.RepeatWrapping; tx.repeat.x = -1; tx.offset.x = 1;   // зеркально
  return (headTexC[key] = tx); }
MK3D.portrait = function (canvas, spec, T, opts) {
  if (!MK3D.ready) return false; hideAllRigs();
  if (curLoc) curLoc.visible = false;
  scene.background = canvasTex(4, 64, (g) => { const gr = g.createLinearGradient(0, 0, 0, 64); gr.addColorStop(0, '#cdeeff'); gr.addColorStop(1, '#a8e08a'); g.fillStyle = gr; g.fillRect(0, 0, 4, 64); }); scene.fog = null; lightFor('meadow', 'day');
  const key = 'pt:' + global.MK.canon(spec); let rig = rigCache[key]; if (!rig) { rig = buildRig(spec); rigCache[key] = rig; }
  ensureIn(rig.root); rig.root.visible = true; rig.root.position.set(0, 0, 0); rig.yaw.rotation.y = Math.sin((T || 0) * .4) * .5 + .2;
  applyPose(rig, opts && opts.state || { x: 0, face: 0, emo: 'happy', act: { n: 'wave', p: .3, t: T || 1.2 }, walk: {}, talk: 0, persist: 'none' }, T || 1.2);
  const hh = (spec.height || 1) * (spec.kind === 'human' && spec.age !== 'kid' ? 1.45 : 1.15);
  cam.fov = 30; cam.aspect = canvas.width / canvas.height; cam.position.set(0, hh * .6, hh * 3.4); cam.updateProjectionMatrix(); cam.lookAt(0, hh * .5, 0); sun.position.set(3, 6, 6); sun.target.position.set(0, 0, 0);
  const ctx = canvas.getContext('2d'); render(ctx); rig.root.visible = false; return true;
};
/** Сборка серии: выгрузить места, которые дальше в серии не встретятся (память телефона не копится от сцены к сцене). */
MK3D.keepLocs = function (keys) { for (const k in locCache) { if (k === '__stage' || keys.has(k) || locCache[k] === curLoc) continue; const g = locCache[k]; scene.remove(g);
  g.traverse(o => { if (o.geometry && o.geometry.dispose) o.geometry.dispose(); }); delete locCache[k]; } };
/** Облегчённый режим (если телефону не хватило памяти на сцене): без сглаживания ×4 — меньше видеопамяти. */
MK3D.lowMem = function (on) { on = !!on; if (!!MK3D._noMsaa === on) return; MK3D._noMsaa = on; MK3D._ssOverride = on ? 1 : 0; MSAA = null;
  if (PP) { for (const k of ['main', 'h1', 'h2', 'q1', 'q2', 'b1', 'b2', 'e1', 'e2', 'r1', 'r2']) PP[k].dispose(); PP = null; } };
MK3D.locPreview = function (canvas, spec, T) {
  if (!MK3D.ready) return false; hideAllRigs(); const key = global.MK.canon(spec); const g = showLoc(key, spec); g.userData.wxK = null; animateLoc(g, T || 2);
  const cineF = MK3D.hq && spec.type === 'forest'; // лес «как в кино» — с тем же туманом, что в серии (иначе сверху видны тёмные полосы крон на голом небе)
  const CF = MK3D.hq ? g.userData.cine : null;
  if (CF) { scene.background = CF.bg; scene.fog = CF.fog; lightFor(spec.type, spec.time || 'day'); lightCine(CF.light); scene.environment = CF.env; }
  else { scene.background = cineF ? mistTex(spec.time || 'day') : skyTex(spec.time || 'day', spec.type); scene.fog = cineF ? new THREE.Fog(new THREE.Color(spec.time === 'night' ? '#1e2e4c' : spec.time === 'evening' ? '#cdb79c' : '#a9cbbd'), 4.5, spec.time === 'night' ? 26 : 30) : null; lightFor(spec.type, spec.time || 'day'); }
  cam.fov = 38; cam.position.set(0, cineF ? 1.5 : 2.1, cineF ? 9.5 : 10.5); cam.updateProjectionMatrix(); cam.lookAt(0, .95, 0); sun.target.position.set(0, 0, 0);
  render(canvas.getContext('2d')); return true;
};
MK3D.propSheet = function (canvas, types, cols) { // лист предметов для проверки: каждый в своей клетке
  if (!MK3D.ready) return false; hideAllRigs(); if (curLoc) curLoc.visible = false; scene.fog = null; scene.background = col(MK3D._studio || '#e9eef3'); lightFor('meadow', 'day');   // _studio — ровный фон для вырезки (обложка)
  const ctx = canvas.getContext('2d'), rows = Math.ceil(types.length / cols), tw = canvas.width / cols, th = canvas.height / rows; const tc = document.createElement('canvas'); tc.width = Math.round(tw); tc.height = Math.round(th); const tctx = tc.getContext('2d');
  let st0 = envC.__floor; if (!st0) { st0 = new THREE.Mesh(new THREE.CircleGeometry(3, 48), new THREE.MeshStandardMaterial({ color: '#f4f1ec', roughness: .9 })); st0.rotation.x = -Math.PI / 2; st0.receiveShadow = true; envC.__floor = st0; scene.add(st0); } st0.visible = !MK3D._studio;
  types.forEach((ty0, i) => { const [ty, st] = String(ty0).split(':'), pm = propMesh({ id: 'sheet' + i + (st || ''), type: ty }); if (pm.userData.scales) { const a = pm.userData.scaleA[st === 'closed' ? 0 : 1]; for (const h of pm.userData.scales) h.rotation.z = -a; pm.userData._ok = null; }   /* «pinecone:closed» — шишка закрытая (обложка 33) */ ensureIn(pm); pm.visible = true; pm.position.set(0, 0, 0); pm.scale.setScalar(1); pm.rotation.set(0, -.5, 0); scene.updateMatrixWorld(true);
    const bb = new THREE.Box3().setFromObject(pm), c = bb.getCenter(new THREE.Vector3()), sz = bb.getSize(new THREE.Vector3()), R0 = Math.max(sz.x, sz.y, sz.z) * .5 + .02;
    cam.fov = 30; cam.aspect = tw / th; cam.position.set(c.x + R0 * 1.6, c.y + R0 * 1.5, c.z + R0 * 3.4); cam.updateProjectionMatrix(); cam.lookAt(c); sun.position.set(c.x + 3, c.y + 6, c.z + 5); sun.target.position.copy(c);
    render(tctx); ctx.drawImage(tc, (i % cols) * tw, Math.floor(i / cols) * th, tw, th); if (!MK3D._studio) { ctx.fillStyle = '#333'; ctx.font = '14px sans-serif'; ctx.fillText(ty, (i % cols) * tw + 6, Math.floor(i / cols) * th + 16); } pm.visible = false; });
  st0.visible = false; return true;
};
MK3D.propPreview = function (canvas, types) {
  if (!MK3D.ready) return false; hideAllRigs(); if (curLoc) curLoc.visible = false; scene.fog = null; scene.background = col('#dff3ff'); lightFor('meadow', 'day');
  const grp = new THREE.Group(); scene.add(grp); const n = types.length, cols = Math.ceil(Math.sqrt(n * 1.8));
  types.forEach((ty, i) => { const pm = propMesh({ id: 'pv' + i, type: ty }).clone(); pm.position.set((i % cols - (cols - 1) / 2) * .62, 0, Math.floor(i / cols) * -.7); grp.add(pm); });
  cam.fov = 30; cam.aspect = canvas.width / canvas.height; cam.position.set(0, 2.6, 4.4); cam.updateProjectionMatrix(); cam.lookAt(0, .1, -1); sun.position.set(3, 6, 6);
  render(canvas.getContext('2d')); scene.remove(grp); return true;
};
MK3D._dbg = () => ({ scene, R, cam, THREE });
MK3D.stats = () => R ? { calls: R.info.render.calls, tris: R.info.render.triangles, geos: R.info.memory.geometries, tex: R.info.memory.textures } : null;
global.MK3D = MK3D;
})(typeof window !== 'undefined' ? window : globalThis);
