'use strict';
/* Mud Haul — картинка «по красоте»: текстуры земли, травы, грунтовки, живой грязи и воды рисуются кодом один раз при загрузке (без файлов-картинок).
   Земля Hook Truck приходит одним куском с цветом в вершинах; здесь её режем на траву, дорогу и срез земли и накладываем на каждую свою текстуру.
   Грязь — мокрая: бугры (рельеф), лужицы в колее отражают небо. Вода — рябь и блики. */
(function (root) {
  const LOOK = {};
  let cache = null;

  function rng(seed) { let s = seed >>> 0 || 1; return () => ((s = (s * 16807) % 2147483647) / 2147483647); }
  function lattice(seed, p) { const r = rng(seed), g = new Float32Array(p * p); for (let i = 0; i < g.length; i++) g[i] = r(); return g; }
  function vnoise(g, p, x, y) { // гладкий шум, повторяется через p клеток — текстура без швов
    const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, ux = fx * fx * (3 - 2 * fx), uy = fy * fy * (3 - 2 * fy);
    const x0 = ((xi % p) + p) % p, y0 = ((yi % p) + p) % p, x1 = (x0 + 1) % p, y1 = (y0 + 1) % p;
    const a = g[y0 * p + x0], b = g[y0 * p + x1], c = g[y1 * p + x0], d = g[y1 * p + x1];
    return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy;
  }
  function fbmField(N, seed, base, oct, sx = 1) { // поле N×N: сумма октав шума, 0..1; sx — растяжение вдоль x (полосы)
    const out = new Float32Array(N * N), L = []; let norm = 0;
    for (let o = 0; o < oct; o++) { const p = base << o; L.push({ g: lattice(seed + o * 977, p), p, a: Math.pow(0.5, o) }); norm += Math.pow(0.5, o); }
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      let v = 0; for (const l of L) v += l.a * vnoise(l.g, l.p, (x / N) * l.p / sx, (y / N) * l.p);
      out[y * N + x] = v / norm;
    }
    return out;
  }
  function canvas(N) { const c = document.createElement('canvas'); c.width = c.height = N; return c; }
  function wrapDraw(N, fn) { for (const dx of [-N, 0, N]) for (const dy of [-N, 0, N]) fn(dx, dy); } // рисуем девять раз со сдвигом — мазки у края переходят на другую сторону

  function grassTex(N) { // трава: пятна светлее и темнее, мелкие стебли и кое-где жёлтые сухие травинки
    const f = fbmField(N, 11, 4, 4), c = canvas(N), g = c.getContext('2d'), im = g.createImageData(N, N), d = im.data;
    for (let i = 0; i < N * N; i++) { const v = 0.72 + 0.36 * f[i]; d[i * 4] = Math.min(255, v * 232); d[i * 4 + 1] = Math.min(255, v * 240); d[i * 4 + 2] = Math.min(255, v * 214); d[i * 4 + 3] = 255; }
    g.putImageData(im, 0, 0);
    const r = rng(7); g.lineCap = 'round';
    for (let k = 0; k < N * 9; k++) {
      const x = r() * N, y = r() * N, l = 2 + r() * 5, a = -Math.PI / 2 + (r() - 0.5) * 1.3, t = r();
      g.strokeStyle = t < 0.55 ? `rgba(40,70,20,${0.18 + r() * 0.2})` : t < 0.93 ? `rgba(255,255,230,${0.16 + r() * 0.18})` : `rgba(255,226,140,${0.3 + r() * 0.25})`;
      g.lineWidth = 0.8 + r() * 0.9;
      wrapDraw(N, (dx, dy) => { if (x + dx < -8 || x + dx > N + 8 || y + dy < -8 || y + dy > N + 8) return; g.beginPath(); g.moveTo(x + dx, y + dy); g.lineTo(x + dx + Math.cos(a) * l, y + dy + Math.sin(a) * l); g.stroke(); });
    }
    return c;
  }

  function dirtTex(N) { // грунтовка: укатанная земля, две колеи вдоль дороги, мелкий гравий, тёмные мокрые пятна
    const f = fbmField(N, 23, 4, 4), s = fbmField(N, 29, 8, 3, 3), c = canvas(N), g = c.getContext('2d'), im = g.createImageData(N, N), d = im.data;
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const i = y * N + x, v = y / N, rut = Math.exp(-Math.pow((v - 0.32) / 0.07, 2)) + Math.exp(-Math.pow((v - 0.68) / 0.07, 2)), wet = Math.max(0, f[i] - 0.62) * 2.4;
      let k = 0.8 + 0.26 * f[i] + 0.12 * (s[i] - 0.5) - 0.17 * rut - 0.2 * wet;
      d[i * 4] = Math.min(255, k * 236); d[i * 4 + 1] = Math.min(255, k * 228); d[i * 4 + 2] = Math.min(255, k * 214); d[i * 4 + 3] = 255;
    }
    g.putImageData(im, 0, 0);
    const r = rng(31);
    for (let k = 0; k < N * 2.2; k++) {
      const x = r() * N, y = r() * N, rr = 0.6 + r() * r() * 2.4, lite = r() < 0.6;
      g.fillStyle = lite ? `rgba(255,250,235,${0.25 + r() * 0.3})` : `rgba(40,28,18,${0.25 + r() * 0.3})`;
      wrapDraw(N, (dx, dy) => { const px = x + dx, py = y + dy; if (px < -4 || px > N + 4 || py < -4 || py > N + 4) return; g.beginPath(); g.ellipse(px, py, rr * 1.3, rr, 0, 0, 6.283); g.fill(); });
    }
    return c;
  }

  function earthTex(N) { // срез земли: слои разного цвета с изгибами, камешки и корешки
    const f = fbmField(N, 41, 4, 4), w = fbmField(N, 43, 2, 3), c = canvas(N), g = c.getContext('2d'), im = g.createImageData(N, N), d = im.data;
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const i = y * N + x, band = Math.sin(((y / N) * 6 + (w[i] - 0.5) * 1.6) * Math.PI * 2), k = 0.8 + 0.1 * band + 0.22 * (f[i] - 0.5) + 0.06;
      d[i * 4] = Math.min(255, k * 238); d[i * 4 + 1] = Math.min(255, k * 226); d[i * 4 + 2] = Math.min(255, k * 212); d[i * 4 + 3] = 255;
    }
    g.putImageData(im, 0, 0);
    const r = rng(47);
    for (let k = 0; k < N * 0.5; k++) {
      const x = r() * N, y = r() * N, rx = 1.5 + r() * r() * 7, ry = rx * (0.55 + r() * 0.35), tone = 150 + Math.floor(r() * 90);
      wrapDraw(N, (dx, dy) => { const px = x + dx, py = y + dy; if (px < -12 || px > N + 12 || py < -12 || py > N + 12) return;
        g.fillStyle = `rgba(30,22,16,0.35)`; g.beginPath(); g.ellipse(px + 0.8, py + 1, rx, ry, 0, 0, 6.283); g.fill();
        g.fillStyle = `rgb(${tone},${tone - 4},${tone - 10})`; g.beginPath(); g.ellipse(px, py, rx, ry, 0, 0, 6.283); g.fill(); });
    }
    g.strokeStyle = 'rgba(60,40,24,0.28)'; g.lineCap = 'round';
    for (let k = 0; k < N * 0.08; k++) { const x = r() * N, y = r() * N * 0.5; g.lineWidth = 0.6 + r(); wrapDraw(N, (dx, dy) => { g.beginPath(); g.moveTo(x + dx, y + dy); g.quadraticCurveTo(x + dx + (r() - 0.5) * 18, y + dy + 9, x + dx + (r() - 0.5) * 22, y + dy + 16 + r() * 16); g.stroke(); }); }
    return c;
  }

  function leafTex(N) { // хвоя и листва: мелкие пятна света и тени поверх цвета дерева
    const f = fbmField(N, 91, 8, 3), c = canvas(N), g = c.getContext('2d'), im = g.createImageData(N, N), d = im.data;
    for (let i = 0; i < N * N; i++) { const v = 0.78 + 0.3 * f[i]; d[i * 4] = Math.min(255, v * 236); d[i * 4 + 1] = Math.min(255, v * 244); d[i * 4 + 2] = Math.min(255, v * 226); d[i * 4 + 3] = 255; }
    g.putImageData(im, 0, 0); const r = rng(97);
    for (let k = 0; k < N * 6; k++) { const x = r() * N, y = r() * N, l = 2 + r() * 4, a = Math.PI * (0.15 + r() * 0.7), lite = r() < 0.45; g.strokeStyle = lite ? `rgba(255,255,220,${0.18 + r() * 0.2})` : `rgba(10,40,20,${0.22 + r() * 0.22})`; g.lineWidth = 0.8 + r() * 0.8;
      wrapDraw(N, (dx, dy) => { if (x + dx < -8 || x + dx > N + 8 || y + dy < -8 || y + dy > N + 8) return; g.beginPath(); g.moveTo(x + dx, y + dy); g.lineTo(x + dx + Math.cos(a) * l, y + dy + Math.sin(a) * l); g.stroke(); }); }
    return c;
  }

  function mudTex(N) { // мокрая грязь: бугры и комья (цвет и рельеф), лужицы в низинах; третья текстура — где мокро и блестит
    const big = fbmField(N, 61, 4, 3), sm = fbmField(N, 67, 16, 3), streak = fbmField(N, 71, 6, 3, 4);
    const col = canvas(N), bmp = canvas(N), wet = canvas(N), gc = col.getContext('2d'), gb = bmp.getContext('2d'), gw = wet.getContext('2d');
    const ic = gc.createImageData(N, N), ib = gb.createImageData(N, N), iw = gw.createImageData(N, N);
    for (let i = 0; i < N * N; i++) {
      const h = 0.6 * big[i] + 0.4 * sm[i] + 0.15 * (streak[i] - 0.5), pool = Math.min(1, Math.max(0, (0.44 - h) * 7)), lump = Math.max(0, sm[i] - 0.58) * 2.2;
      const k = 0.78 + 0.34 * h + 0.16 * lump - 0.12 * pool;
      ic.data[i * 4] = Math.min(255, k * 240); ic.data[i * 4 + 1] = Math.min(255, k * 228); ic.data[i * 4 + 2] = Math.min(255, k * 216); ic.data[i * 4 + 3] = 255;
      const hb = Math.round(255 * Math.min(1, Math.max(0, h * (1 - pool * 0.85) + lump * 0.3))); ib.data[i * 4] = ib.data[i * 4 + 1] = ib.data[i * 4 + 2] = hb; ib.data[i * 4 + 3] = 255;
      const wv = Math.round(255 * Math.min(1, 0.06 + pool * 1.0 + Math.max(0, streak[i] - 0.58) * 0.9)); iw.data[i * 4] = iw.data[i * 4 + 1] = iw.data[i * 4 + 2] = wv; iw.data[i * 4 + 3] = 255;
    }
    gc.putImageData(ic, 0, 0); gb.putImageData(ib, 0, 0); gw.putImageData(iw, 0, 0);
    return { col, bmp, wet };
  }

  function waterNormal(N) { // рябь: карта нормалей из шума, повторяется без швов
    const h = fbmField(N, 83, 8, 3, 2.5), c = canvas(N), g = c.getContext('2d'), im = g.createImageData(N, N), d = im.data, s = 2.2;
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const i = y * N + x, dx = (h[y * N + ((x + 1) % N)] - h[y * N + ((x + N - 1) % N)]) * s * N / 16, dy = (h[((y + 1) % N) * N + x] - h[((y + N - 1) % N) * N + x]) * s * N / 16, l = Math.hypot(dx, dy, 1);
      d[i * 4] = 128 + 127 * (-dx / l); d[i * 4 + 1] = 128 + 127 * (-dy / l); d[i * 4 + 2] = 128 + 127 * (1 / l); d[i * 4 + 3] = 255;
    }
    g.putImageData(im, 0, 0); return c;
  }

  function skyEnv() { // что отражает мокрое: небо сверху, светлый горизонт, тёмная земля снизу (развёртка 64×32)
    const c = document.createElement('canvas'); c.width = 64; c.height = 32; const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 32);
    gr.addColorStop(0, '#4a86b8'); gr.addColorStop(0.38, '#93bcd6'); gr.addColorStop(0.5, '#d9dccf'); gr.addColorStop(0.56, '#59603f'); gr.addColorStop(1, '#22190f');
    g.fillStyle = gr; g.fillRect(0, 0, 64, 32); return c;
  }

  LOOK.textures = function (T, aniso) {
    if (cache) return cache;
    const t0 = performance.now(), mob = !!(root.matchMedia && matchMedia('(pointer: coarse)').matches), N = mob ? 256 : 512;
    const mk = (cv, srgb) => { const t = new T.CanvasTexture(cv); t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = aniso || 1; if (srgb) t.encoding = T.sRGBEncoding; return t; };
    const m = mudTex(N);
    const env = new T.CanvasTexture(skyEnv()); env.mapping = T.EquirectangularReflectionMapping; env.encoding = T.sRGBEncoding;
    cache = { grass: mk(grassTex(256), true), leaf: mk(leafTex(128), true), dirt: mk(dirtTex(256), true), earth: mk(earthTex(256), true), mud: mk(m.col, true), mudBump: mk(m.bmp), mudWet: mk(m.wet), water: mk(waterNormal(256)), env, ms: Math.round(performance.now() - t0) };
    cache.water.repeat.set(5, 3);
    return cache;
  };

  // земля одним куском → три куска со своей текстурой: трава сверху, дорога сверху, срезы и стены сбоку
  LOOK.splitGround = function (T, geo, tex, sz) {
    const P = geo.attributes.position.array, Nn = geo.attributes.normal.array, Cc = geo.attributes.color.array, out = { grass: [], dirt: [], side: [] };
    for (let t = 0; t < P.length; t += 9) {
      const ny = (Nn[t + 1] + Nn[t + 4] + Nn[t + 7]) / 3, nx = Math.abs(Nn[t] + Nn[t + 3] + Nn[t + 6]) / 3, r = (Cc[t] + Cc[t + 3] + Cc[t + 6]) / 3, gg = (Cc[t + 1] + Cc[t + 4] + Cc[t + 7]) / 3, b = (Cc[t + 2] + Cc[t + 5] + Cc[t + 8]) / 3;
      const kind = Math.abs(ny) > 0.55 ? (gg > r * 1.08 && gg > b ? 'grass' : 'dirt') : 'side', q = out[kind];
      for (let v = 0; v < 3; v++) { const o = t + v * 3; let u, w; if (kind !== 'side') { u = P[o] / (sz[kind] * (kind === 'dirt' ? 2.5 : 1)); w = P[o + 2] / sz[kind]; } else if (nx > 0.7) { u = P[o + 2] / sz.side; w = P[o + 1] / sz.side; } else { u = P[o] / sz.side; w = P[o + 1] / sz.side; }
        q.push(P[o], P[o + 1], P[o + 2], Nn[o], Nn[o + 1], Nn[o + 2], Cc[o], Cc[o + 1], Cc[o + 2], u, w); }
    }
    const meshes = [];
    for (const k of ['grass', 'dirt', 'side']) {
      const a = out[k]; if (!a.length) continue; const n = a.length / 11, pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3), uv = new Float32Array(n * 2);
      for (let i = 0; i < n; i++) { const o = i * 11; pos.set(a.slice(o, o + 3), i * 3); nor.set(a.slice(o + 3, o + 6), i * 3); col.set(a.slice(o + 6, o + 9), i * 3); uv[i * 2] = a[o + 9]; uv[i * 2 + 1] = a[o + 10]; }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(pos, 3)); g.setAttribute('normal', new T.BufferAttribute(nor, 3)); g.setAttribute('color', new T.BufferAttribute(col, 3)); g.setAttribute('uv', new T.BufferAttribute(uv, 2));
      const mat = new T.MeshLambertMaterial({ vertexColors: true, side: T.DoubleSide, map: k === 'grass' ? tex.grass : k === 'dirt' ? tex.dirt : tex.earth }); mat.color.setScalar(1.12); // текстура в среднем темнее белого — возвращаем яркость
      const m = new T.Mesh(g, mat); m.receiveShadow = true; meshes.push(m);
    }
    geo.dispose(); return meshes;
  };

  LOOK.decoMat = function (T, geo, tex) { // деревья и камни: проекция текстуры по x и высоте, размер пятна ~70 единиц
    const P = geo.attributes.position.array, n = P.length / 3, uv = new Float32Array(n * 2);
    for (let i = 0; i < n; i++) { uv[i * 2] = (P[i * 3] + P[i * 3 + 2] * 0.7) / 70; uv[i * 2 + 1] = P[i * 3 + 1] / 70; }
    geo.setAttribute('uv', new T.BufferAttribute(uv, 2));
    const m = new T.MeshLambertMaterial({ vertexColors: true, map: tex.leaf }); m.color.setScalar(1.1); return m;
  };

  root.MudLook = LOOK;
})(typeof window !== 'undefined' ? window : globalThis);
