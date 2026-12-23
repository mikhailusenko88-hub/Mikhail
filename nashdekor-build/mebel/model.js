/* «Наш декор» — мебель: из настроек клиента собирает модули, 3D-детали и ориентир по цене.
   Правила расстановки — из навыка mebel-pravila (каждый модуль — отдельный корпус; варка не у пенала; фартук 600, низ верхних одной линией;
   угол: глухая часть = глубина соседа + фасад; полки 16 мм не длиннее ~800; штанга ≤ 1900). Клиенту — только размеры и цвета. */
(() => {
"use strict";
const T = 16, F = 18, GAP = 3;
const r10 = v => Math.round(v / 10) * 10, cl = (v, a, b) => Math.max(a, Math.min(b, v));

/* цвета: c — цвет, w — дерево (рисунок), n — название */
const COL = {
  white: { n: "Белый", c: "#F1F0EC" }, milk: { n: "Молочный", c: "#E9E2D4" }, cash: { n: "Кашемир", c: "#CFC4B4" }, lgrey: { n: "Светло-серый", c: "#C3C4C2" },
  sage: { n: "Шалфей", c: "#9BA68F" }, green: { n: "Тёмно-зелёный", c: "#3F5147" }, blue: { n: "Серо-голубой", c: "#7E93A6" }, navy: { n: "Синий", c: "#2F3E52" },
  terra: { n: "Терракота", c: "#A9654A" }, graph: { n: "Графит", c: "#4A4D51" }, black: { n: "Чёрный", c: "#232427" },
  oak: { n: "Дуб натуральный", c: "#B8926A", w: 1 }, oakl: { n: "Дуб светлый", c: "#D2B994", w: .8 }, oakd: { n: "Дуб тёмный", c: "#7A5638", w: 1 }, walnut: { n: "Орех", c: "#735941", w: 1.1 }, ash: { n: "Ясень серый", c: "#A59C90", w: .8 }
};
const TOP = {
  oak: { n: "Под дуб", c: "#B18B62", w: 1 }, white: { n: "Белый камень", c: "#EDEBE6", s: .5 }, marble: { n: "Под мрамор", c: "#E9E6E0", s: .8 },
  grey: { n: "Серый бетон", c: "#A9A7A2", s: .7 }, black: { n: "Чёрный камень", c: "#2E2F31", s: .5 }, walnut: { n: "Под орех", c: "#765B42", w: 1 }
};
const HND = { gola: { n: "Без ручек" }, black: { n: "Чёрные", c: "#222326" }, steel: { n: "Сталь", c: "#C4C5C6" }, gold: { n: "Латунь", c: "#B9975B" } };
const MAT = { ldsp: { n: "ЛДСП", d: "прочно и недорого" }, film: { n: "МДФ в плёнке", d: "мягкий матовый вид" }, enamel: { n: "МДФ в эмали", d: "любой цвет RAL и NCS" } };
const SLAT = { "3-7": { n: "Дуб натуральный", c: "#B98B5B", w: 1 }, "5-10": { n: "Орех", c: "#765A40", w: 1 }, A910: { n: "Белые, под покраску", c: "#EFEDE8" } };
const FILL = { rod: "Штанга и ящики", long: "Длинная штанга", rods: "Две штанги", shelves: "Полки", drawers: "Полки и ящики", shoes: "Обувь" };

const DEF = {
  kitchen: { t: "kitchen", form: "line", l: 3200, b: 2400, hc: 2700, up: "ceil", tall: 1700, fr: 1, col: 0, dw: 1, mat: "film", c1: "sage", c2: "milk", top: "oak", apron: "top", hnd: "gola", mir: 0 },
  wardrobe: { t: "wardrobe", l: 2000, hc: 2600, d: 600, door: "swing", place: "niche", mat: "film", c1: "milk", c2: "oak", hnd: "black", fill: "", mir: 0 },
  closet: { t: "closet", form: "corner", l: 2400, b: 1900, hc: 2600, d: 500, mat: "ldsp", c2: "oak", c1: "oak", hnd: "black", fill: "", mir: 0 },
  wc: { t: "wc", l: 900, hc: 2600, d: 200, mat: "film", c1: "white", c2: "white", hnd: "gola", mir: 0 },
  tv: { t: "tv", l: 3600, hc: 2700, tvs: 65, pen: "one", slat: "3-7", slw: 1700, shelf: 1, mat: "film", c1: "cash", c2: "oak", hnd: "gola", mir: 0 }
};
const LIM = {
  kitchen: { l: [1500, 6000], b: [1700, 4000], hc: [2400, 3300] }, wardrobe: { l: [600, 5000], hc: [1800, 3200], d: [350, 700] },
  closet: { l: [1200, 5000], b: [1300, 4000], hc: [1800, 3200], d: [350, 650] }, wc: { l: [600, 1800], hc: [2100, 3200], d: [150, 400] }, tv: { l: [2200, 6000], hc: [2300, 3300], slw: [580, 3000] }
};

function build(s0, P) {
  const s = Object.assign({}, DEF[s0.t] || DEF.kitchen, s0), lim = LIM[s.t]; for (const k in lim) s[k] = cl(+s[k] || DEF[s.t][k], lim[k][0], lim[k][1]);
  const mats = [], mk = {}, parts = [], groups = [], mods = [], leds = [], notes = [], dims = [];
  const runs = [{ x: 0, z: 0 }, { x: 0, z: 0, side: true }]; let run = 0, seed = 3, W = s.l;
  const M = (key, o) => { if (!(key in mk)) { mk[key] = mats.length; mats.push(o); } return mk[key]; };
  const own = v => typeof v === "string" && /^#[0-9a-f]{6}$/i.test(v);
  const front = (k, ax = 1) => { const c = own(k) ? { c: k } : COL[k] || COL.white; const r = s.mat === "enamel" ? .42 : s.mat === "film" ? .56 : .6; return M("f" + k + ax, { c: c.c, r, t: c.w ? 1 : 0, k: c.w || 1, ax }); };
  const m = {
    body: M("body", { c: "#EFEEEA", r: .6 }), steel: M("steel", { c: "#C9CACB", r: .28, me: 1 }), alu: M("alu", { c: "#8D8F92", r: .4, me: 1 }), dark: M("dark", { c: "#17181A", r: .5 }), glass: M("glass", { c: "#0B0C0E", r: .07 }),
    wall: M("wall", { c: "#DAD5CB", r: .95 }), ceil: M("ceil", { c: "#F3F2EF", r: .95, lift: 3.6 }), floor: M("floor", { c: "#A08060", r: .42, t: 3 }), base: M("base", { c: "#EDEBE6", r: .6 }), led: M("led", { c: "#FFD9A8", t: 6, e: 3.2, day: .75 }), white: M("white", { c: "#F4F4F2", r: .3 }),
    cer: M("cer", { c: "#D9D2C6", r: .5 }), leaf: M("leaf", { c: "#6E7F5A", r: .7 }), rod: M("rod", { c: "#9B9DA0", r: .3, me: 1 }), hnd: s.hnd === "gola" ? 0 : M("hnd", { c: HND[s.hnd].c, r: .34, me: s.hnd === "black" ? .3 : 1 })
  };
  const inner = s.mat === "ldsp" ? null : m.body;      // МДФ в плёнке и эмали: изнутри фасад белый
  const add = (x, y, z, w, h, d, mat, o) => { if (w <= 0 || h <= 0 || d <= 0) return; const p = Object.assign({ x, y, z, w, h, d, m: mat, g: -1, run, off: (seed * 137) % 4000 }, o); parts.push(p); return p; };
  const G = o => (groups.push(Object.assign({ t: 0, to: 0, a: 1.75 }, o)), groups.length - 1);
  const nextSeed = () => seed++;

  /* фасад с внутренней стороной и ручкой. kind: L/R — петли слева/справа, D — ящик, T — откидной вниз, U — подъёмный */
  function leaf(x, y, z, w, h, col, kind, mod, o = {}) {
    nextSeed(); let g = o.g; const wood = COL[col] && COL[col].w; const ax = o.ax == null ? 1 : o.ax, fm = front(col, ax);
    if (g == null) g = kind === "L" ? G({ k: "v", u: x, d: z, a: -1.75 }) : kind === "R" ? G({ k: "v", u: x + w, d: z, a: 1.75 }) : kind === "D" ? G({ k: "z", a: o.out || 380 }) : kind === "T" ? G({ k: "h", y: y, d: z, a: 1.35 }) : kind === "U" ? G({ k: "h", y: y + h, d: z, a: -1.5 }) : -1;
    if (g >= 0 && mod) mod.g.push(g);
    if (inner) { add(x, y, z, w, h, 2, m.body, { g }); add(x, y, z + 2, w, h, F - 2, fm, { g, b: 1.6 }); } else add(x, y, z, w, h, F, fm, { g, b: 1.2 });
    if (s.hnd !== "gola" && kind !== "N") { const zz = z + F; const bar = (bx, by, bw, bh) => { add(bx, by, zz + 22, bw, bh, 9, m.hnd, { g, b: 2.5 }); const v = bh > bw; for (const q of [.1, .9]) add(v ? bx : bx + bw * q - 5, v ? by + bh * q - 5 : by, zz, 9, 9, 23, m.hnd, { g }); };
      if (kind === "L" || kind === "R") { const hh = Math.min(h > 1200 ? 420 : 170, h * .5), hx = kind === "L" ? x + w - 45 : x + 36; bar(hx, o.up ? y + 40 : h > 1200 ? cl(1000 - hh / 2, y + 40, y + h - hh - 40) : y + h - hh - 45, 9, hh); }
      else { const hw = Math.min(w * .55, w > 700 ? 420 : 260); bar(x + w / 2 - hw / 2, kind === "U" ? y + 30 : y + h - 45, hw, 9); } }
    return g;
  }
  function drawerBox(x, y, z, w, h, d, g) { const b = m.body; add(x, y, z, T, h, d, b, { g }); add(x + w - T, y, z, T, h, d, b, { g }); add(x + T, y, z, w - 2 * T, h, T, b, { g }); add(x + T, y + 6, z + T, w - 2 * T, 8, d - T, b, { g }); }
  function carcass(x, y, z, w, h, d, mat, o = {}) { if (o.skin != null) { add(x, y, z, 2, h, d, o.skin); add(x + 2, y, z, T - 2, h, d, mat); add(x + w - T, y, z, T - 2, h, d, mat); add(x + w - 2, y, z, 2, h, d, o.skin); } else { add(x, y, z, T, h, d, mat, { b: .6 }); add(x + w - T, y, z, T, h, d, mat, { b: .6 }); } add(x + T, y, z, w - 2 * T, T, d, mat); if (!o.notop) add(x + T, y + h - T, z, w - 2 * T, T, d, mat); if (!o.noback) add(x + T, y + T, z, w - 2 * T, h - 2 * T, 4, o.back || mat); }
  const mod = (code, name, x, y, z, w, h, d, o) => { const q = Object.assign({ code, name, x, y, z, w, h, d, run, g: [] }, o); mods.push(q); return q; };
  const rodY = (x, y, z, l, r, mat, ax, o) => parts.push(Object.assign({ prof: [[0, 0], [r, 0], [r, l], [0, l]], x, y, z, ax, n: 12, m: mat, g: -1, run, off: 0 }, o));
  const turn = (x, y, z, prof, mat, o) => parts.push(Object.assign({ prof, x, y, z, ax: "y", n: 22, m: mat, g: -1, run, off: 0 }, o));

  /* ---------- цена: ориентир рынка СПб, ₽ с установкой (P.rate — из mebel-ceny.json) ---------- */
  const R = P && P.rate || {}, cost = {}; const pay = (k, v) => { cost[k] = (cost[k] || 0) + v; };
  const kM = (R.mat || {})[s.mat] || 1;

  /* ---------- посуда, вазы, одежда ---------- */
  const vase = (x, y, z, k = 1) => { turn(x, y, z, [[0, 0], [38 * k, 0], [52 * k, 60 * k], [46 * k, 120 * k], [20 * k, 165 * k], [24 * k, 190 * k], [18 * k, 188 * k]], m.cer); for (let i = 0; i < 7; i++) { const a = i * 2.4, q = (.25 + .12 * (i % 3)); rodSeg([x, y + 180 * k, z], [x + Math.cos(a) * 170 * k * q * 2, y + (380 + 60 * (i % 3)) * k, z + Math.sin(a) * 90 * k * q * 2 + 10], 2.2, m.leaf); for (let j = 0; j < 4; j++) { const t = .55 + j * .14; turn(x + Math.cos(a) * 340 * k * q * t, y + 180 * k + (200 + 60 * (i % 3)) * k * t, z + Math.sin(a) * 180 * k * q * t + 10 * t, [[0, -16 * k], [9 * k, -4 * k], [10 * k, 5 * k], [0, 17 * k]], m.leaf, { n: 6 }); } } };
  function rodSeg(a, b, r, mat) { const n = 5; for (let i = 0; i < n; i++) { const t = i / n, h = (b[1] - a[1]) / n; add(a[0] + (b[0] - a[0]) * t - r, a[1] + h * i, a[2] + (b[2] - a[2]) * t - r, 2 * r + (b[0] - a[0]) / n * .9 * Math.sign(b[0] - a[0]) * 0 + 2 * r, h + 2, 2 * r, mat); } }
  const bowls = (x, y, z, r = 80) => { for (let i = 0; i < 3; i++) turn(x, y + i * 13, z, [[r * .45, 0], [r * .8, 18], [r, 46], [r - 5, 46], [r * .75, 22], [0, 10]], m.cer); };
  const CLO = ["#5C6B7A", "#C9BBA6", "#2F3338", "#8A9A86", "#D8D4CC", "#A56B52", "#77808A", "#E6E1D7", "#4B4038", "#93A3B0"];
  const clothes = (x, y, z, w, len) => { let q = x + 40, i = 0; while (q < x + w - 60) { const c = CLO[(seed * 3 + i * 7) % CLO.length], th = 17 + (i * 13 % 14), l = len * (.72 + .28 * ((i * 37 % 10) / 10)), dd = 400 + (i * 29 % 50), cm = M("cl" + c, { c, r: .95, t: 5 }); add(q, y - 62 - l, z - dd / 2, th, l, dd, cm, { b: 7 }); add(q + 2, y - 72, z - dd * .36, th - 4, 26, dd * .72, cm, { b: 6 }); add(q + th / 2 - 1.5, y - 52, z - 2, 3, 52, 3, m.rod); q += th + 13 + (i * 17 % 16); i++; } nextSeed(); };
  /* пальто на плечиках лицом к нам: корпус с плечами, рукава, ворот, планка с пуговицами */
  const coat = (cx, y, z, w, len, i) => { const c = CLO[(seed * 3 + i * 7 + 1) % CLO.length], cm = M("cl" + c, { c, r: .95, t: 5 }), dk = M("clin", { c: "#3A3733", r: .95, t: 5 }), o = { n: 36, sm: 1, se: .8 }, zc = z + 32, q = w / 440, y0 = y - len, S = Math.min(len * .66, 640), k = .27; rodSeg([cx, y - 6, zc], [cx, y + 48, zc], 1.5, m.rod);
    turn(cx, y0, zc, [[0, 0], [158 * q, 0], [160 * q, 6], [150 * q, len * .3], [143 * q, len * .52], [148 * q, len * .72], [160 * q, len - 118], [152 * q, len - 82], [124 * q, len - 52], [84 * q, len - 30], [54 * q, len - 16], [50 * q, len - 4], [0, len - 4]], cm, Object.assign({ sq: k }, o));
    for (const e of [-1, 1]) turn(cx + e * 172 * q, y - 78 - S, zc, [[0, 0], [35 * q, 0], [38 * q, 5], [42 * q, S * .5], [47 * q, S - 90], [45 * q, S - 40], [34 * q, S - 10], [14 * q, S + 8], [0, S + 10]], cm, Object.assign({ sq: .8 }, o));
    turn(cx, y - 30, zc, [[62 * q, 0], [66 * q, 6], [58 * q, 38], [50 * q, 42], [46 * q, 36], [44 * q, 8]], cm, Object.assign({ sq: .5 }, o)); turn(cx, y - 12, zc, [[0, 0], [46 * q, 0], [46 * q, 2], [0, 2]], dk, { sq: .5, n: 24 });
    const zf = zc + 152 * q * k; add(cx - 13, y0 + 4, zf - 8, 26, len - 92, 9.5, cm, { b: 2.5 }); for (let u = 0; u < 4; u++) parts.push({ prof: [[0, 0], [8, 0], [7, 3], [0, 3]], x: cx, y: y - 130 - u * len * .16, z: zf + 1, ax: "z", n: 12, m: dk, g: -1, run, off: 0 });
    for (const e of [-1, 1]) add(cx + e * 82 * q - 46 * q, y0 + len * .36, zf - 9, 92 * q, 12, 7, cm, { b: 2.5 }); };
  const stack = (x, y, z, w, dm = 300) => { const dz = Math.min(300, dm); let q = x + 24, i = seed; while (q + 230 < x + w) { const n = 2 + i % 3; for (let j = 0; j < n; j++) { const c = CLO[(i * 5 + j * 3) % CLO.length]; add(q, y + j * 42, z, 220 + (j * 7 % 12), 40, dz, M("cl" + c, { c, r: .95, t: 5 }), { b: 10 }); } q += 265; i++; } nextSeed(); };
  const boxes = (x, y, z, w, dm = 300) => { let q = x + 20; while (q + 240 < x + w) { add(q, y, z, 250, 150, Math.min(300, dm), M("box", { c: "#CBBBA2", r: .9, t: 5 }), { b: 4 }); q += 280; } };
  const books = (x, y, z, w) => { let q = x, i = seed; while (q < x + w) { const th = 16 + (i * 11 % 20), h = 170 + (i * 23 % 60); add(q, y, z, th, h, 140 + (i * 7 % 30), M("cl" + CLO[i % CLO.length], { c: CLO[i % CLO.length], r: .95, t: 5 }), { b: 1.5 }); q += th + 1; i++; } nextSeed(); };
  const shoes = (x, y, z, w) => { let q = x + 40, i = 0; while (q + 200 < x + w) { const c = ["#2B2A29", "#7A5A40", "#D9D5CD", "#3E4A57"][(i + seed) % 4], cm = M("cl" + c, { c, r: .8, t: 5 }); for (const e of [0, 100]) { add(q + e, y, z + 20, 84, 38, 250, cm, { b: 14 }); add(q + e + 6, y + 30, z + 25, 72, 46, 120, cm, { b: 14 }); } q += 235; i++; } nextSeed(); };

  /* ================= КУХНЯ ================= */
  function kitchen() {
    const hw = s.tall < 1650 ? 820 : s.tall > 1800 ? 920 : 860, PL = 100, WT = 38, BH = hw - WT - PL, D = 560, gola = s.hnd === "gola", corner = s.form === "corner";
    const topM = (() => { const t = TOP[s.top] || TOP.oak; return M("top", { c: t.c, r: t.w ? .5 : .3, t: t.w ? 1 : 2, k: t.w || t.s, ax: 0 }); })();
    const upB = hw + 600, ceil = s.hc; let u1 = 720, u2 = 0;
    if (s.up === "h9") u1 = Math.min(900, ceil - upB - 30); else if (s.up === "ceil") { const a = ceil - upB - 20; if (a > 1000) { u1 = a - 380 >= 900 ? 900 : 720; u2 = a - u1; if (u2 > 600) { u1 = 900; u2 = a - 900; } } else u1 = a; } else u1 = Math.min(720, ceil - upB - 30);
    const has = s.up !== "none"; const upH = has ? u1 + u2 : 0, tallH = has ? upB + upH - PL : Math.min(2140, ceil - 60) - PL;
    let nN = 1, nV = 1, nP = 1;
    const fy0 = PL + 2, fTop = hw - WT - (gola ? 26 : 3), fH = fTop - fy0;
    const plinth = (x, w, d = 505) => add(x, 0, d, w, PL - 2, 14, front(s.c1, 0));

    function base(x, w, kind, o = {}) {
      const code = "Н" + nN++, nm = { sink: "Под мойку", dw: "Посудомоечная машина", oven: "Духовка и варка", hob: "Варка и ящики", drawers: "Ящики", bottle: "Бутылочница", door: "Шкаф с полкой", corner: "Угловой" }[kind];
      const q = mod(code, nm, x, PL, 0, w, BH, D + F, { kind, lvl: "base" });
      const fx = x + GAP / 2, fw = w - GAP;
      if (kind === "dw") { const g = leaf(fx, fy0, D, fw, fH, s.c1, "T", q); add(x + 10, fy0 + 60, D - 26, w - 20, fH - 80, 24, m.steel, { g }); add(x + 4, PL, 20, w - 8, BH - 6, 4, m.steel); add(x + 4, PL, 20, 6, BH - 6, D - 40, m.steel); add(x + w - 10, PL, 20, 6, BH - 6, D - 40, m.steel); add(x + 12, PL + 180, 40, w - 24, 8, D - 90, m.alu); add(x + 12, PL + 450, 40, w - 24, 8, D - 90, m.alu); }
      else {
        carcass(x, PL, 0, w, BH, D, m.body, { notop: true, noback: kind === "sink" }); add(x + T, PL + BH - T, D - 80, w - 2 * T, T, 80, m.body);
        const dr = (hs) => { let y = fy0; hs.forEach((h, i) => { const hh = h - (gola && i < hs.length - 1 && i === 0 && hs.length === 2 ? 24 : 0); const g = leaf(fx, y, D, fw, hh - GAP, s.c1, "D", q, { ax: 1, out: 400 }); drawerBox(x + T + 13, y + 22, 40, w - 2 * T - 26, Math.min(hh - 60, 180), D - 42, g); y += h; }); };
        if (kind === "drawers") { const a = r10(fH * .22), b = (fH + GAP - a) / 2; dr([b, b, a]); }
        else if (kind === "hob") { const b = (fH + GAP) / 2; dr([b, b]); if (gola) add(x + 1, fy0 + b - 28, D - 6, w - 2, 30, 7, m.dark); }
        else if (kind === "bottle") { const g = leaf(fx, fy0, D, fw, fH, s.c1, "D", q, { out: 430 }); for (const yy of [60, 380]) { add(x + T + 8, PL + yy, 50, Math.max(20, w - 2 * T - 16), 5, D - 70, m.rod, { g }); for (let i = 0; i < 4; i++) turn(x + w / 2, PL + yy + 5, 110 + i * 110, [[0, 0], [28, 0], [28, 150], [11, 195], [11, 235], [0, 235]], i % 2 ? m.leaf : m.cer, { g, n: 12 }); } }
        else if (kind === "oven") { const lo = fH - 598; if (lo > 60) { const g = leaf(fx, fy0, D, fw, lo - GAP, s.c1, "D", q, { out: 380 }); drawerBox(x + T + 13, fy0 + 12, 40, w - 2 * T - 26, Math.max(40, lo - 50), D - 42, g); } oven(x, fy0 + Math.max(0, lo), D, w, Math.min(595, fH)); }
        else if (kind === "corner") { const bl = o.blind; const dw = w - bl; add(D + F, fy0, D, bl - 3 - D - F, fH, F, front(s.c1)); leaf(x + bl, fy0, D, dw - GAP / 2, fH, s.c1, "R", q); add(x + T, PL + BH * .48, 4, w - 2 * T, T, D - 60, m.body); bowls(x + bl + dw / 2, PL + T, 300, 95); }
        else { const two = w > 500; if (kind === "door") { add(x + T, PL + BH * .48, 4, w - 2 * T, T, D - 40, m.body); bowls(x + w / 2, PL + BH * .48 + T, 290, 85); } if (two) { leaf(fx, fy0, D, fw / 2 - GAP / 2, fH, s.c1, "L", q); leaf(fx + fw / 2 + GAP / 2, fy0, D, fw / 2 - GAP / 2, fH, s.c1, "R", q); } else leaf(fx, fy0, D, fw, fH, s.c1, o.hinge || "L", q); }
      }
      if (gola) add(x, fTop, D - 19, w, hw - WT - fTop, 20, m.dark);
      const L = w / 1000 * kM; pay("Нижние шкафы", (R.base || 0) * L * (kind === "dw" ? .35 : 1) + (/drawers|hob|bottle/.test(kind) ? R.drawers || 0 : kind === "corner" ? R.corner || 0 : 0));
      return q;
    }
    function oven(x, y, z, w, h) { add(x + 3, y, z - 520, w - 6, h - 4, 520, m.dark); add(x + 3, y, z, w - 6, h - 100, F + 2, m.glass, { b: 2 }); add(x + 3, y + h - 97, z, w - 6, 93, F + 2, m.glass, { b: 2 }); add(x + 60, y + h - 145, z + F + 26, w - 120, 12, 12, m.steel, { b: 4 }); for (const q of [80, w - 92]) add(x + q, y + h - 143, z + F, 10, 8, 28, m.steel); for (const q of [.3, .7]) turnZ(x + w * q, y + h - 50, z + F + 2); add(x + w / 2 - 38, y + h - 62, z + F + 2.4, 76, 22, .8, M("disp", { c: "#7FA6C4", t: 6, e: .5 })); }
    const turnZ = (x, y, z) => parts.push({ prof: [[0, 0], [19, 0], [17, 18], [0, 18]], x, y, z, ax: "z", n: 18, m: m.steel, g: -1, run, off: 0 });
    function hob(x, w) { add(x + (w - Math.min(w - 10, 590)) / 2, hw, 60, Math.min(w - 10, 590), 5, 510, m.glass, { b: 1.5 }); const c = M("ring", { c: "#4B4D50", r: .5 }); for (const [a, b, r] of [[.29, 200, 88], [.71, 200, 72], [.29, 430, 72], [.71, 430, 88]]) { parts.push({ prof: [[r, 0], [r, .7], [r - 2.5, .7], [r - 2.5, 0]], x: x + w * a, y: hw + 5, z: b, ax: "y", n: 36, m: c, g: -1, run, off: 0 }); } }
    function pot(x, z) { const e = M("pot", { c: "#3D4A44", r: .35 }); turn(x, hw + 6, z, [[0, 0], [98, 0], [104, 8], [104, 104], [100, 110], [0, 112]], e, { n: 28 }); turn(x, hw + 116, z, [[104, 0], [98, 10], [20, 24], [14, 26], [14, 40], [22, 48], [0, 52]], e, { n: 28 }); for (const q of [-1, 1]) add(x + q * 118 - 16, hw + 84, z - 26, 32, 10, 52, e, { b: 4 }); }
    function top(x, w, holes = [], z0 = 0) { const d = 600; let q = x; for (const h of holes) { add(q, hw - WT, z0, h.x - q, WT, d - z0, topM, { b: 1.5, off: 0 }); add(h.x, hw - WT, z0, h.w, WT, 90 - z0, topM, { off: 0 }); add(h.x, hw - WT, 90 + h.d, h.w, WT, d - 90 - h.d, topM, { b: 1.5, off: 0 }); q = h.x + h.w; } add(q, hw - WT, z0, x + w - q, WT, d - z0, topM, { b: 1.5, off: 0 }); pay("Столешница", (R.top || 0) * w / 1000 * (TOP[s.top].w ? 1 : R.stone || 1)); }
    function sinkAt(x, w) { const sw = Math.min(520, w - 90), sd = 400, sx = x + (w - sw) / 2, y = hw - WT; const st = s.top === "black" || s.top === "grey" ? M("sinkd", { c: "#2B2C2E", r: .5 }) : m.steel; add(sx - 8, hw, 82, sw + 16, 2.5, 8, st); add(sx - 8, hw, 90 + sd, sw + 16, 2.5, 8, st); add(sx - 8, hw, 90, 8, 2.5, sd, st); add(sx + sw, hw, 90, 8, 2.5, sd, st);
      const b = 190; add(sx, hw - b, 90, sw, 3, sd, st); add(sx - 3, hw - b, 90, 3, b, sd, st); add(sx + sw, hw - b, 90, 3, b, sd, st); add(sx, hw - b, 87, sw, b, 3, st); add(sx, hw - b, 90 + sd, sw, b, 3, st);
      const tm = s.hnd === "black" || s.hnd === "gola" ? m.dark : s.hnd === "gold" ? m.hnd : m.steel, tx = sx + sw / 2; rodY(tx, hw, 58, 14, 26, tm, "y"); rodY(tx, hw, 58, 330, 11, tm, "y"); rodY(tx, hw + 319, 58, 185, 11, tm, "z"); rodY(tx, hw + 262, 232, 62, 11, tm, "y"); rodY(tx + 10, hw + 60, 58, 70, 6, tm, "x"); return { x: sx, w: sw, d: sd }; }

    function upper(x, w, kind, o = {}) {
      const code = "В" + nV++, d = 320, y = upB; const q = mod(code, { dry: "Сушка для посуды", hood: "Вытяжка", open: "Открытая полка", up: "Шкаф с полками", corner: "Угловой" }[kind], x, y, 0, w, upH, d + F, { kind, lvl: "up" });
      const open = kind === "open", cm = open ? front(s.c1 !== s.c2 ? s.c1 : "oak") : m.body; const bl = o.blind || 0;
      const tier = (yy, h, main) => { carcass(x, yy, 0, w, h, open ? d + F : d, cm, { back: cm, skin: open ? null : front(s.c2) }); if (open) { const n = Math.max(1, Math.round(h / 330) - 1); for (let i = 1; i <= n; i++) add(x + T, yy + h * i / (n + 1), 4, w - 2 * T, T, d + F - 6, cm); if (main) { bowls(x + w / 2, yy + T, 170, Math.min(75, w / 2 - 30)); if (n) vase(x + w / 2, yy + h / (n + 1) + T, 160, .62); } return; }
        const ns = main ? Math.max(1, Math.round(h / 320) - 1) : 0; for (let i = 1; i <= ns; i++) if (kind !== "hood" && kind !== "dry") { add(x + T, yy + h * i / (ns + 1), 4, w - 2 * T, T, d - 24, cm); if (w > 260) bowls(x + w / 2, yy + h * i / (ns + 1) + T, 160, 70); }
        if (kind === "dry" && main) for (const k of [.12, .55]) { add(x + T, yy + h * k, 30, w - 2 * T, 6, d - 60, m.rod); for (let i = 0; i < Math.floor((w - 120) / 34); i++) parts.push({ prof: [[0, 0], [108, 0], [108, 5], [0, 5]], x: x + 60 + i * 34, y: yy + h * k + 118, z: 160, ax: "x", n: 20, m: m.white, g: -1, run, off: 0 }); }
        const X = x + bl + GAP / 2, wd = w - bl - GAP; const dn = main ? -16 : 0, hh = h - GAP + (main ? 16 : 0) - 0; if (bl) add(x, yy + dn, d, bl - GAP / 2, hh, F, front(s.c2));
        const up = { up: true }; if (wd > 480) { leaf(X, yy + dn, d, wd / 2 - GAP / 2, hh, s.c2, "L", q, up); leaf(X + wd / 2 + GAP / 2, yy + dn, d, wd / 2 - GAP / 2, hh, s.c2, "R", q, up); } else leaf(X, yy + dn, d, wd, hh, s.c2, o.hinge || "L", q, up); };
      tier(y, u1, true); if (u2) tier(y + u1, u2, false);
      if (kind === "hood") { add(x + 20, y - 6, 24, w - 40, 6, d - 40, m.steel); add(x + 90, y - 8, 70, w - 180, 3, 150, m.dark); }
      else if (!open) { add(x + 20, y - 7, 250, w - 40, 5, 12, m.led); }
      pay("Верхние шкафы", ((R.up || 0) * (u1 / 720) + (u2 ? R.up2 || 0 : 0)) * w / 1000 * kM * (open ? .8 : 1)); if (u2 && s.up === "ceil") pay("Верхние шкафы", 0); return q;
    }
    function tall(x, w, kind, o = {}) { const code = "П" + nP++, q = mod(code, kind === "fr" ? "Встроенный холодильник" : "Духовка и СВЧ", x, PL, 0, w, tallH, D + F, { kind, lvl: "tall" }); carcass(x, PL, 0, w, tallH, D, m.body, { skin: front(s.c1) }); plinth(x, w); const X = x + GAP / 2, wd = w - GAP, y0 = fy0, yT = PL + tallH - GAP; const hn = o.hinge || "L";
      if (kind === "fr") { add(x + 22, PL + 30, 8, w - 44, Math.min(1780, tallH - 60), D - 30, m.white); const a = y0 + 700, b = Math.min(y0 + 1840, yT); leaf(X, y0, D, wd, a - y0 - GAP, s.c1, hn, q); leaf(X, a, D, wd, b - a - GAP, s.c1, hn, q); if (yT - b > 120) { leaf(X, b, D, wd / 2 - 1.5, yT - b, s.c1, "L", q, { up: true }); leaf(X + wd / 2 + 1.5, b, D, wd / 2 - 1.5, yT - b, s.c1, "R", q, { up: true }); } else if (yT - b > 0) add(X, b, D, wd, yT - b, F, front(s.c1)); pay("Пеналы", (R.tallF || 0) * kM * (tallH > 2150 ? 1.12 : 1)); }
      else { const oy = 760; const g1 = (oy - y0) / 2; for (let i = 0; i < 2; i++) { const g = leaf(X, y0 + g1 * i, D, wd, g1 - GAP, s.c1, "D", q, { out: 380 }); drawerBox(x + T + 13, y0 + g1 * i + 20, 40, w - 2 * T - 26, 180, D - 42, g); } oven(x, oy, D, w, 595); const my = oy + 600; add(x + 3, my, D - 380, w - 6, 380, 380, m.dark); add(x + 3, my, D, w - 6, 380, F + 2, m.glass, { b: 2 }); add(x + w - 118, my + 40, D + F + 2.4, 70, 300, .8, M("mwd", { c: "#26282B", r: .3 })); const b = my + 386; if (yT - b > 120) { if (yT - b > 1050) { leaf(X, b, D, wd, 700, s.c1, hn, q); leaf(X, b + 703, D, wd, yT - b - 703, s.c1, hn, q, { up: true }); } else leaf(X, b, D, wd, yT - b, s.c1, hn, q); } pay("Пеналы", (R.tallC || 0) * kM * (tallH > 2150 ? 1.12 : 1)); }
      return q; }
    const split = (x, w, max, fn) => { const n = Math.max(1, Math.ceil(w / max)); let q = x; for (let i = 0; i < n; i++) { const ww = i === n - 1 ? x + w - q : r10(w / n); fn(q, ww, i, n); q += ww; } };
    const apron = (x, w) => { const a = s.apron; if (a === "wall") return; const am = a === "tile" ? M("tile", { c: "#EDEAE4", r: .22, t: 4, k: 150 }) : a === "slab" ? M("slab", { c: "#E6E3DC", r: .25, t: 2, k: .8 }) : topM; add(x, hw, 0, w, 600, 6, am, { off: 0 }); pay("Фартук", (R.apron || 0) * w / 1000 * (a === "tile" ? .9 : a === "slab" ? 1.6 : 1)); };

    if (!corner) {
      let fr = s.fr ? 600 : 0, co = s.col ? 600 : 0, dw = +s.dw ? 600 : 0, sk = 600, ho = 600; const need = () => s.l - fr - co - dw - sk - ho;
      const min = 300 + 150; const drop = (t) => notes.push(t);
      if (need() < min && dw) { dw = 450; if (need() < min) { dw = 0; drop("Посудомойка не помещается в эту длину"); } else drop("Посудомойка — узкая, 45 см"); }
      if (need() < min && co) { co = 0; drop("Колонна с духовкой не помещается — духовка под варкой"); if (s.dw && !dw) { dw = 450; if (need() < min) dw = 0; else notes.splice(notes.indexOf("Посудомойка не помещается в эту длину"), 1); } }
      if (need() < min) { ho = 450; if (need() < min) sk = 500; } if (need() < min && fr) { fr = 0; drop("Встроенный холодильник не помещается — оставили место снаружи"); ho = 600; sk = 600; if (need() < min) { ho = 450; if (need() < min) sk = 500; } }
      let end = cl(r10(need() * .3), 150, 600); if (end > 300 && end < 400) end = 300; let work = need() - end; if (work < 300) { end = need() - 300; work = 300; } if (work > 900 && end < 600) { end = Math.min(600, end + 100); work = need() - end; }
      let x = 0; if (fr) { tall(x, fr, "fr", { hinge: "L" }); x += fr; } if (co) { tall(x, co, "col"); x += co; } const x0 = x, wt = W - x0;
      if (dw) { base(x, dw, "dw"); x += dw; } const sx = x; base(x, sk, "sink", { hinge: "L" }); x += sk; const wx = x; split(x, work, 1000, (q, w) => base(q, w, "drawers")); x += work; const hx = x; base(x, ho, co ? "hob" : "oven"); x += ho; base(x, end, end <= 300 ? "bottle" : "drawers");
      plinth(x0, wt); const hole = sinkAt(sx, sk); top(x0, wt, [hole]); hob(hx, ho); pot(hx + ho * .29, 210); apron(x0, wt);
      if (has) { let q = x0; if (dw) { upper(q, dw, "up", { hinge: "L" }); q += dw; } upper(q, sk, "dry"); q += sk; split(q, work, 900, (a, w) => upper(a, w, "up")); q += work; upper(q, ho, "hood"); q += ho; if (end < 260) upper(q, end, "open"); else upper(q, end, "up", { hinge: "R" }); leds.push({ a: [x0 + 30, upB - 12, 256], b: [W - 30, upB - 12, 256], dy: -1, dx: 0 }); }
      vase(wx + work * .72, hw, 190, .9); board(wx + work * .2, hw, 60); if (end >= 300) bowls(W - end / 2, hw, 300, 90);
      if (fr) add(-2, 0, 0, 2, PL + tallH, D + F, front(s.c1)); add(W, PL, 0, F, BH, D + F, front(s.c1), { b: 1 }); if (has) add(W, upB - 16, 0, F, upH + 16, 320 + F, front(s.c2), { b: 1 });
      dims.push({ t: W, a: [0, 0, D + 180], b: [W, 0, D + 180] });
    } else {
      const LA = W, LB = s.b; let co = s.col ? 600 : 0, fr = s.fr ? 600 : 0, dw = +s.dw ? 600 : 0, ck = 1000, sk = 600; const rest = () => LA - ck - sk - dw - co - fr;
      if (rest() < 0 && dw) { dw = 450; if (rest() < 0) { dw = 0; notes.push("Посудомойка не помещается на этой стене"); } else notes.push("Посудомойка — узкая, 45 см"); }
      if (rest() < 0 && co) { co = 0; notes.push("Колонна не помещается — духовка под варкой"); } if (rest() < 0 && fr) { fr = 0; notes.push("Встроенный холодильник не помещается — оставили место снаружи"); }
      if (rest() < 0) { ck = Math.max(900, LA - sk); sk = LA - ck < 500 ? 500 : LA - ck; W = Math.max(LA, ck + sk); }
      let r = rest(); if (r > 0 && r < 300) { const a = Math.min(r, 150); ck += a; r -= a; if (r > 0) { sk += r; r = 0; } }
      let x = 0; run = 0; base(0, ck, "corner", { blind: 650 }); x = ck; const sx = x; base(x, sk, "sink"); x += sk; if (dw) { base(x, dw, "dw"); x += dw; } const wx = x; if (r > 0) { split(x, r, 1000, (q, w) => base(q, w, "drawers")); x += r; } const wEnd = x; if (co) { tall(x, co, "col"); x += co; } if (fr) { tall(x, fr, "fr", { hinge: "R" }); x += fr; }
      plinth(560, wEnd - 560); const hole = sinkAt(sx, sk); top(0, wEnd, [hole]); apron(0, wEnd);
      const uE = wEnd; if (has) { upper(0, ck, "corner", { blind: 338 }); upper(sx, sk, "dry"); if (dw) upper(sx + sk, dw, "up"); if (r > 0) split(wx, r, 900, (a, w) => upper(a, w, "up")); leds.push({ a: [330, upB - 12, 256], b: [uE - 30, upB - 12, 256], dy: -1, dx: 0 }); }
      if (!fr && !co) { add(uE, PL, 0, F, BH, D + F, front(s.c1)); if (has) add(uE, upB - 16, 0, F, upH + 16, 320 + F, front(s.c2)); }
      if (r >= 300) { vase(wx + r * .5, hw, 190, .85); } else vase(330, hw, 330, .9);
      run = 1; const b0 = 650, ho = 600; let RB = LB - b0 - ho, end = cl(r10(RB * .35), 150, 600); if (end > 300 && end < 400) end = 300; let w1 = RB - end; if (w1 < 300) { w1 = Math.max(300, w1); end = RB - w1; }
      add(D + F, fy0, D, 647 - D - F, fH, F, front(s.c1)); split(b0, w1, 1000, (q, w) => base(q, w, "drawers")); const hx = b0 + w1; base(hx, ho, co ? "hob" : "oven"); if (end >= 150) base(hx + ho, end, end <= 300 ? "bottle" : "drawers"); plinth(560, LB - 560); const st = parts.length; { const d = 600; add(600, hw - WT, 0, LB - 600, WT, d, topM, { b: 1.5, off: 0 }); pay("Столешница", (R.top || 0) * (LB - 600) / 1000 * (TOP[s.top].w ? 1 : R.stone || 1)); }
      hob(hx, ho); pot(hx + ho * .71, 420); apron(0, LB); board(b0 + w1 * .3, hw, 60);
      if (has) { const u0 = 338, ue = hx; split(u0, ue - u0, 900, (a, w, i, n) => upper(a, w, "up")); upper(hx, ho, "hood"); const e = LB - hx - ho; if (e >= 150) { if (e < 260) upper(hx + ho, e, "open"); else upper(hx + ho, e, "up"); } leds.push({ a: [330, upB - 12, 256], b: [LB - 30, upB - 12, 256], dy: -1, dx: 0 }); add(LB, upB - 16, 0, F, upH + 16, 320 + F, front(s.c2)); }
      add(LB, PL, 0, F, BH, D + F, front(s.c1)); dims.push({ t: W, a: [0, 0, D + 180], b: [W, 0, D + 180], back: 1 }); dims.push({ t: LB, a: [0, 0, D + 180], b: [LB, 0, D + 180], run: 1 }); run = 0;
    }
    function board(x, y, z) { const b = M("board", { c: "#9C6F45", r: .55, t: 1, k: 1, ax: 1 }), c = M("board2", { c: "#D3B083", r: .55, t: 1, k: .8, ax: 1 }); add(x, y, z - 40, 230, 360, 18, b, { b: 5 }); add(x + 90, y, z - 18, 190, 270, 16, c, { b: 5 }); }
    dims.push({ t: has ? upB + upH : corner || !s.fr && !s.col ? hw : PL + tallH, v: 1, x: W }); dims.push({ t: hw, v: 1, x: W, in: 1 });
    room(W, corner ? s.b : 0, { niche: 0 }); return { h: has ? upB + upH : Math.max(hw + 700, s.fr || s.col ? PL + tallH : 0), hw, title: corner ? "Угловая кухня" : "Прямая кухня" };
  }

  /* ================= ШКАФ / ГАРДЕРОБНАЯ ================= */
  const seq = { wardrobe: ["rod", "drawers", "rods", "shelves", "rod", "shoes"], closet: ["long", "rod", "shelves", "rods", "drawers", "shoes"] };
  function section(x, w, y, h, d, kind, cm, q, o = {}) {   // наполнение секции; внутренний размер
    const X = x + T, iw = w - 2 * T, z = o.z || 4, dd = d - z - (o.in || 22), top = y + h; const sh = (yy, dq = dd) => add(X, yy, z, iw, T, dq, cm); const dec = !o.bare;
    const draw = (yy, n, hh = 190) => { const inn = o.open ? 0 : 60; for (let i = 0; i < n; i++) { nextSeed(); const g = G({ k: "z", a: 330 }); q.g.push(g); const fm = front(o.open ? s.c1 : s.c2 in COL || own(s.c2) ? s.c2 : "white", 0); const fx = X + (o.open ? 2 : 22), fw = iw - (o.open ? 4 : 44); add(fx, yy + i * hh + 2, z + dd - inn - F, fw, hh - 4, F, fm, { g, b: 1.2 }); drawerBox(fx + 12, yy + i * hh + 16, z + 20, fw - 24, hh - 50, dd - inn - F - 22, g); const hc = s.hnd === "gola" ? m.dark : m.hnd; add(fx + fw / 2 - 70, yy + i * hh + hh / 2, z + dd - inn, 140, 9, 16, hc, { g, b: 2 }); pay("Ящики", R.inner || 0); } sh(yy + n * hh); if (!o.open) { add(X, yy, z + 20, 20, n * hh, dd - 80, cm); add(X + iw - 20, yy, z + 20, 20, n * hh, dd - 80, cm); } };
    const rod = (yy, len) => { pay("Наполнение", R.rod || 0); if (dd < 455) {   // мелкий шкаф: плечики поперёк не входят — выдвижная штанга от стены к двери
        rodY(X + iw / 2, yy, z + 20, dd - 40, 10, m.rod, "z"); if (dec) { const n = Math.max(1, Math.floor((dd - 90) / 95)); for (let i = 0; i < n; i++) coat(X + iw / 2, yy - 48, z + 50 + (dd - 130) * (n > 1 ? i / (n - 1) : .6), Math.min(440, iw - 30), Math.min(len, 1150) * (i === n - 1 ? .86 : .97), i); nextSeed(); } return; }
      rodY(X, yy, z + dd / 2, iw, 12.5, m.rod, "x"); if (dec) clothes(X, yy, z + dd / 2, iw, Math.min(len, 1150)); };
    const shelves = (a, b, step = 330) => { const n = Math.max(1, Math.round((b - a) / step)); for (let i = 1; i < n; i++) { sh(a + (b - a) * i / n); } for (let i = 0; i < n; i++) if (dec) { const yy = a + (b - a) * i / n + (i ? T : 0); (i + seed) % 3 === 0 ? boxes(X, yy, z + Math.min(40, dd * .08), iw, dd - 45) : stack(X, yy, z + Math.min(60, dd * .1), iw, dd - 55); } pay("Наполнение", (R.shelf || 0) * (n - 1)); };
    const y0 = y + T, hi = Math.min(top - 60, 1900); const upShelf = () => { if (top - T - hi > 200) { sh(hi + 60); if (dec && top - hi > 330) boxes(X, hi + 60 + T, z + Math.min(60, dd * .1), iw, dd - 60); } };
    if (kind === "rod") { draw(y0, 2); upShelf(); rod(hi, hi - y0 - 420); }
    else if (kind === "long") { upShelf(); rod(hi, hi - y0 - 260); if (dec) shoes(X, y0, z + Math.min(90, dd - 285), iw); }
    else if (kind === "rods") { upShelf(); rod(hi, 700); const mid = y0 + Math.min(930, (hi - y0) * .52); sh(mid + 60); rod(mid, 640); }
    else if (kind === "shelves") shelves(y0, top - T);
    else if (kind === "drawers") { draw(y0, 3); shelves(y0 + 570 + T, top - T); }
    else if (kind === "shoes") { const n = Math.min(5, Math.floor((hi * .55) / 190)); for (let i = 0; i < n; i++) { if (i) sh(y0 + i * 190); if (dec) shoes(X, y0 + i * 190 + (i ? T : 0), z + Math.min(80, dd - 285), iw); } sh(y0 + n * 190); shelves(y0 + n * 190 + T, top - T); pay("Наполнение", (R.shelf || 0) * n); }
  }
  const secN = (w, dmax) => Math.max(1, Math.ceil((w - 40) / dmax));
  const fills = (n, type, off = 0) => { const u = String(s.fill || "").split("."); return Array.from({ length: n }, (_, i) => FILL[u[i + off]] ? u[i + off] : seq[type][(i + off) % seq[type].length]); };
  function wardrobe() {
    const PL = 80, niche = s.place === "niche", H = s.hc - (niche ? 0 : 0), D = s.d, kupe = s.door === "kupe", open = s.door === "none", cm = front(s.c2); const bodyM = open ? cm : cm; const L = W, side = front(s.c1);
    const fl = niche ? 30 : 0; const x0 = fl, wI = L - 2 * fl, n = secN(wI, kupe ? 900 : 860), fk = fills(n, "wardrobe"); const top2 = H > 2450 && !kupe ? r10(cl(H - 2080, 400, 700)) : 0; const topF = niche ? 40 : 0; const hB = H - PL - topF - top2, bd = kupe ? D - 90 : D - F - 2;
    let x = x0; const ws = []; for (let i = 0; i < n; i++) ws.push(i === n - 1 ? wI - ws.reduce((a, b) => a + b, 0) : r10(wI / n));
    ws.forEach((w, i) => { const q = mod("Ш" + (i + 1), FILL[fk[i]], x, PL, 0, w, hB + top2, D, { kind: fk[i], sec: i, lvl: "sec" }); carcass(x, PL, 0, w, hB, bd, cm); section(x, w, PL, hB, bd, fk[i], cm, q, { open }); if (top2) { carcass(x, PL + hB, 0, w, top2, bd, cm); boxes(x + T, PL + hB + T, Math.min(120, bd * .1), w - 2 * T, bd * .85); }
      if (s.door === "swing") { const f = (yy, h, o) => { const X = x + GAP / 2, wd = w - GAP; if (w > 560) { leaf(X, yy, bd, wd / 2 - 1.5, h, s.c1, "L", q, o); leaf(X + wd / 2 + 1.5, yy, bd, wd / 2 - 1.5, h, s.c1, "R", q, o); } else leaf(X, yy, bd, wd, h, s.c1, i === n - 1 && n > 1 ? "R" : "L", q, o); }; f(PL + 2, hB - GAP - 2, {}); if (top2) f(PL + hB, top2 - GAP, { up: true }); }
      pay("Корпус", (R.wbody || 0) * w / 1000 * (H / 2600) * (.75 + .25 * D / 600)); if (s.door !== "none") pay("Двери", (kupe ? R.wkupe || 0 : R.wdoor || 0) * w / 1000 * (H / 2600) * (R.wmat && R.wmat[s.mat] || 1)); if (top2) pay("Антресоль", (R.wtop || 0) * w / 1000); x += w; });
    if (kupe) { const nd = Math.max(2, Math.ceil(wI / 1000)), dwd = wI / nd + 25, hD = H - topF - 45; add(x0, 0, bd + 4, wI, 12, 82, m.alu); add(x0, H - topF - 44, bd + 4, wI, 44, 84, m.alu); for (let i = 0; i < nd; i++) { nextSeed(); const zz = bd + (i % 2 ? 12 : 52), dx = i === nd - 1 ? x0 + wI - dwd : x0 + i * (wI / nd) - (i ? 12 : 0); const g = G({ k: "x", a: i % 2 ? -(wI / nd) : (i + 1 < nd ? wI / nd : -wI / nd) }); if (i % 2 === 0 && nd > 1) mods[Math.min(mods.length - 1, i)].g.push(g); const fm = front(s.c1), pr = s.hnd === "gola" ? m.alu : m.hnd; add(dx + 22, 14, zz + 6, dwd - 44, hD, 10, i % 3 === 1 && s.mir2 ? m.steel : fm, { g }); for (const e of [0, dwd - 24]) add(dx + e, 12, zz, 24, hD + 4, 28, pr, { g, b: 3 }); add(dx, 12, zz + 2, dwd, 30, 22, pr, { g }); add(dx, hD + 4, zz + 2, dwd, 12, 22, pr, { g }); } }
    else add(x0, 0, bd - 46, wI, PL - 2, 14, side);
    if (niche) { add(0, 0, bd - 10, fl - 1, H, F + 10, side); add(L - fl + 1, 0, bd - 10, fl - 1, H, F + 10, side); add(fl, H - topF, bd - 10, wI, topF, F + 10, side); } else { add(-F, 0, 0, F, H, D - 2, side, { b: 1 }); add(L, 0, 0, F, H, D - 2, side, { b: 1 }); add(-F, H, 0, L + 2 * F, F, D - 2, side, { b: 1 }); }
    if (open) leds.push({ a: [x0 + 30, H - topF - top2 - 30, bd - 20], b: [L - 30, H - topF - top2 - 30, bd - 20], dy: -1, dx: 0 });
    dims.push({ t: L, a: [0, 0, D + 150], b: [L, 0, D + 150] }, { t: H, v: 1, x: L }); room(L, 0, { niche: niche ? D - 6 : 0, h: niche ? H : Math.max(H + 250, 2700) }); return { h: H, title: kupe ? "Шкаф-купе" : niche ? "Встроенный шкаф" : "Распашной шкаф" };
  }
  function closet() {
    const corner = s.form === "corner", H = Math.min(s.hc, 2400), D = s.d, PL = 60, cm = front(s.c2); const go = (r, a, len, code, off) => { run = r; const n = secN(len, 900), fk = fills(n, "closet", off); let x = a; for (let i = 0; i < n; i++) { const w = i === n - 1 ? a + len - x : r10(len / n); const q = mod(code + (i + 1), FILL[fk[i]], x, PL, 0, w, H - PL, D, { kind: fk[i], sec: i + off, lvl: "sec" }); carcass(x, PL, 0, w, H - PL, D, cm); section(x, w, PL, H - PL, D, fk[i], cm, q, { open: true, in: 2 }); pay("Корпус", (R.cbody || 0) * w / 1000 * (H / 2400) * (.75 + .25 * D / 500)); add(x, 0, D - 60, w, PL - 2, 14, cm); add(x + 24, H - T - 7, D - 34, w - 48, 6, 12, m.led); x += w; } leds.push({ a: [a + 30, H - T - 16, D - 28], b: [a + len - 30, H - T - 16, D - 28], dy: -1, dx: -.12 }); return n; };
    let n = 0; if (corner) { const c0 = D + 420; run = 0; n = go(0, 0, W, "А", 0); go(1, D + 4, s.b - D - 4, "Б", n); run = 0; } else n = go(0, 0, W, "А", 0);
    dims.push({ t: W, a: [0, 0, D + 150], b: [W, 0, D + 150], back: corner }); if (corner) dims.push({ t: s.b, a: [0, 0, D + 150], b: [s.b, 0, D + 150], run: 1 }); dims.push({ t: H, v: 1, x: W }); room(W, corner ? s.b : 0, { h: Math.max(H + 200, s.hc) }); return { h: H, title: corner ? "Угловая гардеробная" : "Гардеробная" };
  }
  /* ================= ТВ-ЗОНА ================= */
  function tv() {
    const H = s.hc - 30, pw = 500, two = s.pen === "two", pn = s.pen !== "none", D = 420, xl = two ? pw : 0, xr = pn ? W - pw : W, tw = xr - xl, th = 340, ty = 220; const sl = SLAT[s.slat] || SLAT["3-7"], step = s.slat === "A910" ? 180 : 116, cnt = Math.min(Math.floor(tw / step), Math.max(1, Math.round(s.slw / step))), sw = cnt * step, cx = xl + tw / 2, sx = cx - sw / 2;
    const wood = !!sl.w, sm = M("slat", { c: sl.c, r: .55, t: sl.w ? 1 : 0, k: 1, ax: 1 }), bm = wood ? m.dark : sm; add(sx, 0, 0, sw, s.hc, 4, bm); const per = wood ? s.slat[0] === "5" ? 5 : 3 : 6, ps = step / per; for (let i = 0; i < cnt * per; i++) { nextSeed(); add(sx + i * ps + (wood ? ps * .13 : 1), 0, 4, wood ? ps * .74 : ps - 2, s.hc, wood ? 9 : 7, sm, { b: wood ? 2 : 6 }); }
    const nc = Math.max(2, Math.round(tw / 700)); let x = xl; for (let i = 0; i < nc; i++) { const w = i === nc - 1 ? xr - x : r10(tw / nc); const q = mod("Т" + (i + 1), "Тумба подвесная", x, ty, 0, w, th, D, { kind: "tv", lvl: "base" }); carcass(x, ty, 16, w, th, D - 16 - F, m.body); const g = leaf(x + 1.5, ty + 2, D - F, w - 3, th - 24, s.c1, "D", q, { out: 320 }); drawerBox(x + 30, ty + 30, 50, w - 60, 180, D - 90, g); x += w; } add(xl, ty + th, 14, tw, 20, D - 12, front(s.c2, 0), { b: 1.5 }); add(xl + 60, ty - 8, 60, tw - 120, 6, 12, m.led); leds.push({ a: [xl + 60, ty - 14, 66], b: [xr - 60, ty - 14, 66], dy: -1, dx: .1 }); pay("Тумба", (R.tvb || 0) * tw / 1000 * kM);
    const pen = (px, i) => { const q = mod("П" + i, "Пенал с полками", px, 60, 0, pw, H - 60, D, { kind: "pen", lvl: "tall" }); carcass(px, 60, 0, pw, H - 60, D - F, m.body, { skin: front(s.c1) }); add(px, 0, D - 60, pw, 58, 14, front(s.c1, 0)); for (let k = 1; k < 6; k++) add(px + T, 60 + (H - 60) * k / 6, 4, pw - 2 * T, T, D - F - 30, m.body); const a = 60 + 740, h1 = Math.min(H - a, 1500); leaf(px + 1.5, 62, D - F, pw - 3, 735, s.c1, px ? "R" : "L", q); leaf(px + 1.5, a, D - F, pw - 3, h1 - 3, s.c1, px ? "R" : "L", q); if (H - a - h1 > 60) leaf(px + 1.5, a + h1, D - F, pw - 3, H - a - h1 - 3, s.c1, px ? "R" : "L", q, { up: true }); pay("Пеналы", (R.tvp || 0) * kM); }; let pi = 1; if (two) pen(0, pi++); if (pn) pen(xr, pi++);
    if (s.shelf && tw > 1500) { const q = mod("О1", "Полка", xl, H - 340, 0, tw, 340, 300, { kind: "shelf", lvl: "up" }); const c2 = front(s.c2, 0); add(xl, H - 26, 0, tw, 26, 300, c2, { b: 1 }); add(xl, H - 340, 0, tw, 26, 300, c2, { b: 1 }); const k = Math.max(2, Math.round(tw / 700)); for (let i = 0; i <= k; i++) add(xl + (tw - 18) * i / k, H - 314, 0, 18, 288, 298, front(s.c2, 1)); for (let i = 0; i < k; i++) { const a = xl + (tw - 18) * i / k + 40; i % 2 ? vase(a + tw / k / 2 - 30, H - 314, 150, .55) : books(a, H - 314, 40, Math.min(260, tw / k - 90)); } add(xl + 40, H - 348, 40, tw - 80, 6, 12, m.led); leds.push({ a: [xl + 40, H - 354, 46], b: [xr - 40, H - 354, 46], dy: -1, dx: -.05 }); pay("Полка", (R.tvs || 0) * tw / 1000 * kM); }
    const di = s.tvs * 25.4, vw = di * .8716, vh = di * .4903, vy = Math.max(ty + th + 130, 1110 - vh / 2);   /* середина экрана — на уровне глаз сидящего, 111 см */
     add(cx - vw / 2, vy, 40, vw, vh, 28, m.dark, { b: 3 }); add(cx - vw / 2 + 8, vy + 10, 68, vw - 16, vh - 18, 1.5, m.glass); vase(xl + 260, ty + th + 20, 200, 1); bowls(xr - 300, ty + th + 20, 220, 85);
    const price = P && P.slat && P.slat[s.slat], cntB = Math.ceil(cnt * 1.05); if (price) { cost["Рейки, " + cntB + " панелей"] = cntB * price; }
    dims.push({ t: W, a: [0, 0, D + 150], b: [W, 0, D + 150] }, { t: H, v: 1, x: W }); room(W, 0, {}); return { h: H, title: "ТВ-зона", slats: cntB, slatArt: s.slat };
  }

  /* ================= ШКАФ НАД ИНСТАЛЛЯЦИЕЙ ================= */
  function wc() {
    /* фасад шкафа, плитка короба и плитка стены — в одной плоскости (Михаил 23.12; так же у других: 15–25 см, вровень с коробом) */
    const D = s.d, ih = 1150, H = s.hc - 22, h = H - ih, n = Math.max(1, Math.ceil(W / 900)), tile = M("wtile", { c: "#C6BBAA", r: .32, t: 4, k: 600 }), cer = m.white, blk = M("blk", { c: "#26272A", r: .38, me: .35 }), dec = {}, P0 = parts.length;
    add(0, 0, 0, W, ih, D, tile, { off: 0 });
    let x = 0; for (let i = 0; i < n; i++) { const w = i === n - 1 ? W - x : r10(W / n), y = ih + 4, hh = h - 4, q = mod("С" + (i + 1), "Шкаф с полками", x, y, 0, w, hh, D, { kind: "wc", lvl: "up" }); carcass(x, y, 2, w, hh, D - F - 2, m.body, { skin: front(s.c1) }); const ns = Math.max(1, Math.round(hh / 340) - 1), wd = w - GAP, X = x + GAP / 2, zz = D - F, dp = D - F - 34;
      for (let k = 0; k <= ns; k++) { const yy = y + hh * k / (ns + 1); if (k) add(x + T, yy, 6, w - 2 * T, T, dp + 10, m.body); shelf(x + T + 14, yy + T, w - 2 * T - 28, dp, (k + i) % 4, hh / (ns + 1) - T); }
      const up = { up: true }; if (w > 500) { leaf(X, y, zz, wd / 2 - 1.5, hh - 3, s.c1, "L", q, up); leaf(X + wd / 2 + 1.5, y, zz, wd / 2 - 1.5, hh - 3, s.c1, "R", q, up); } else leaf(X, y, zz, wd, hh - 3, s.c1, "L", q, up); x += w; }
    add(0, H, D - F, W, 22, F, front(s.c1, 0)); const P1 = parts.length;
    /* полки: химия, бумага, корзины, полотенца */
    function shelf(x, y, w, d, kind, hs) { const z = 10, box = M("bskt", { c: "#BBA98C", r: .95, t: 5 }), bt = [M("bt1", { c: "#E9E7E1", r: .35 }), M("bt2", { c: "#8FA0A8", r: .35 }), M("bt3", { c: "#A9B49A", r: .35 }), M("bt4", { c: "#C98F6E", r: .4 })]; let q = 0, i = seed;
      if (kind === 0) while (q + 80 < w) { const k = i++ % 3, c = bt[(i * 5) % 4], r = Math.min(k ? 34 : 44, d * .4), hb = Math.min(hs - 60, k === 0 ? 210 : k === 1 ? 165 : 235); if (k === 0) { add(x + q, y, z + d * .5 - r * .8, r * 2, hb * .8, r * 1.6, c, { b: 12 }); turn(x + q + r * .7, y + hb * .8, z + d * .5, [[0, 0], [17, 0], [17, 34], [0, 34]], bt[(i + 1) % 4], { n: 14 }); } else turn(x + q + r, y, z + d * .5, [[0, 0], [r, 0], [r, hb * .66], [r * .42, hb * .8], [r * .42, hb], [0, hb]], c, { n: 18 }); q += r * 2 + 14 + i % 3 * 9; }
      else if (kind === 1) { const r = Math.min(54, d / 2 - 2); while (q + 2 * r < w) { const t = 1 + (i++ * 7) % 3; for (let u = 0; u < Math.min(t, Math.floor((hs - 20) / 100)); u++) turn(x + q + r, y + u * 99, z + d / 2, [[19, 0], [r, 0], [r, 96], [19, 96]], m.white, { n: 24 }); q += 2 * r + 8; } }
      else if (kind === 2) { const nb = Math.max(1, Math.floor((w + 16) / 270)), bw = (w - (nb - 1) * 16) / nb; for (let u = 0; u < nb; u++) { const bx = x + u * (bw + 16); add(bx, y, z, bw, Math.min(170, hs - 70), d - 4, box, { b: 8 }); add(bx + bw / 2 - 34, y + 104, z + d - 5, 68, 20, 2, blk, { b: 8 }); } }
      else while (q + 190 < w) { const c = ["#D9D2C5", "#A9B3A6", "#8E9AA3"][i++ % 3], tm = M("tw" + c, { c, r: .97, t: 5 }), t = 3 + i % 2; for (let u = 0; u < t; u++) add(x + q, y + u * 39, z, 205 + u % 2 * 6, 37, d - 6, tm, { b: 14 }); q += 232; } nextSeed(); }
    /* кнопка, унитаз */
    const cx = W / 2; add(cx - 122, 948, D, 244, 162, 7, blk, { b: 4 }); for (const [a, b] of [[-106, 128], [30, 76]]) add(cx + a, 964, D + 7, b, 130, 3, M("btn", { c: "#303236", r: .3, me: .4 }), { b: 3 });
    const zc = D + 212, bo = { n: 56, sq: 1.6, se: .86, sm: 1 }; turn(cx, 98, zc, [[0, 0], [92, 0], [118, 12], [140, 44], [160, 110], [174, 200], [181, 300], [181, 314], [176, 319], [0, 319]], cer, bo); turn(cx, 420, zc, [[0, 0], [182, 0], [187, 4], [187, 11], [183, 14], [0, 14]], cer, bo); turn(cx, 436, zc, [[0, 0], [183, 0], [188, 5], [187, 13], [178, 19], [0, 21]], cer, bo);
    /* комната: слева стена санузла, справа — та же плитка, раковина и зеркало */
    const zf = 7000, hc = s.hc, ex = 3600, zt = D + 1500, X2 = W + 470, ft = M("wfl", { c: "#A7A196", r: .4, t: 7 }); run = 0;
    parts.push({ x: -80, y: hc, z: -60, w: W + ex + 80, h: 40, d: zf + 60, m: m.ceil, g: -1, run: 0, off: 0, ns: 1 }, { x: -60, y: -30, z: -60, w: W + ex + 60, h: 30, d: zf + 60, m: ft, g: -1, run: 0, off: 0, floor: 1 }, { x: -60, y: 0, z: -60, w: 60, h: hc, d: zf + 60, m: m.wall, g: -1, run: 0, off: 0 });
    add(0, 0, -60, W, hc, 60, m.wall); add(W, 0, -60, ex, hc, 60 + D - 10, m.wall); add(W, 0, D - 10, ex, ih, 10, tile, { off: 0 }); add(0, 0, D, 10, ih, zf - D, tile, { off: 0 });
    /* держатель бумаги и ёршик */
    add(10, 742, D + 430, 6, 44, 44, blk, { b: 3 }); rodY(14, 764, D + 452, 62, 5, blk, "x"); rodY(70, 764, D + 384, 72, 5, blk, "z"); parts.push({ prof: [[20, 0], [52, 0], [52, 98], [20, 98]], x: 68, y: 742, z: D + 340, ax: "z", n: 26, m: m.white, g: -1, run: 0, off: 0 });
    if (W >= 780) { turn(80, 0, D + 90, [[0, 0], [44, 0], [46, 6], [46, 210], [40, 214], [0, 214]], blk, { n: 22 }); rodY(80, 214, D + 90, 170, 7, blk, "y"); }
    /* раковина, кран, зеркало, полотенце */
    const by = 742, bw = 440, bd = 270; for (const [a, b, c, e] of [[0, 0, bw, 22], [0, bd - 22, bw, 22], [0, 0, 60, bd], [bw - 60, 0, 60, bd]]) add(X2 + a, by, D + b, c, 128, e, cer, { b: 7 }); add(X2 + 12, by, D + 10, bw - 24, 34, bd - 20, cer, { b: 6 }); rodY(X2 + bw / 2, by - 190, D + 118, 190, 17, blk, "y"); rodY(X2 + bw / 2, by - 176, D, 118, 14, blk, "z");
    rodY(X2 + bw / 2, by + 250, D, 132, 11, blk, "z"); rodY(X2 + bw / 2, by + 216, D + 126, 36, 10, blk, "y"); parts.push({ prof: [[0, 0], [24, 0], [24, 14], [0, 14]], x: X2 + bw / 2 + 92, y: by + 250, z: D, ax: "z", n: 24, m: blk, g: -1, run: 0, off: 0 }); add(X2 + bw / 2 + 88, by + 246, D + 12, 8, 60, 14, blk, { b: 3 });
    parts.push({ prof: [[0, 0], [292, 0], [292, 16], [284, 20], [0, 20]], x: X2 + bw / 2, y: 1560, z: D - 10, ax: "z", n: 64, m: blk, g: -1, run: 0, off: 0 }, { prof: [[0, 0], [282, 0], [282, 1.5], [0, 1.5]], x: X2 + bw / 2, y: 1560, z: D + 10.4, ax: "z", n: 64, m: M("mir", { c: "#C9D0D2", r: .06, me: 1 }), g: -1, run: 0, off: 0 });
    rodY(X2 + bw + 90, 1010, D + 46, 330, 7, blk, "x"); for (const q of [96, 408]) rodY(X2 + bw + q, 1010, D, 46, 6, blk, "z"); add(X2 + bw + 150, 540, D + 30, 210, 480, 32, M("towel", { c: "#8E9A8C", r: .97, t: 5 }), { b: 13 });
    parts.forEach((p, i) => { if (i < P0 || i >= P1) p.room = 1; }); parts[P0].room = 1;
    pay("Шкаф", (R.wcb || 0) * W / 1000 * (h / 1400) * (.8 + .2 * D / 250) * (R.wmat && R.wmat[s.mat] || 1)); dims.push({ t: W, a: [0, 0, D + 620], b: [W, 0, D + 620] }, { t: h, v: 1, x: W, y: ih }); return { h: H + 22, title: "Шкаф над инсталляцией" };
  }
  /* комната */
  function room(L, B, o) { run = 0; const h = o.h || s.hc, ex = 3600, zf = Math.max(7000, B + 4500), left = B ? 0 : -ex, bz = o.niche || 0; const w = m.wall; const hc = Math.max(h, bz ? h + 200 : 0); parts.push({ x: left - 80, y: hc, z: -60, w: L + ex - left + 80, h: 40, d: zf + 60, m: m.ceil, g: -1, run: 0, off: 0, ns: 1 });
    parts.push({ x: left - (B ? 60 : 0), y: -30, z: -60, w: L + ex - left + (B ? 60 : 0), h: 30, d: zf + 60, m: m.floor, g: -1, run: 0, off: 0, floor: 1 });
    if (bz) { add(-ex, 0, -60, ex, h + 200, 60 + bz, w); add(L, 0, -60, ex, h + 200, 60 + bz, w); add(0, 0, -60, L, h, 60, w); add(0, h, -60, L, 200, 60 + bz, w); for (const [a, c] of [[-ex, ex], [L, ex]]) add(a, 0, bz, c, 70, 14, m.base, { b: 3 }); }
    else { add(left, 0, -60, L + ex - left, h, 60, w); if (B) { parts.push({ x: -60, y: 0, z: -60, w: 60, h, d: zf + 60, m: w, g: -1, run: 0, off: 0 }); add(-0, 0, B + 30, 14, 70, zf - B - 30, m.base, { b: 3 }); } else add(left, 0, 0, -left - 25, 70, 14, m.base, { b: 3 }); add(L + 25, 0, 0, ex - 25, 70, 14, m.base, { b: 3 }); }
    parts.forEach(p => { if (p.floor) p.run = 0; }); }

  const info = { kitchen, wardrobe, closet, tv, wc }[s.t]();
  /* верх мелочи: помечаем всё, что не мебель (для примерки в комнате) */
  parts.forEach(p => { if ([m.wall, m.floor, m.base, m.ceil].includes(p.m)) p.room = 1; });
  let fixed = 0, sum = 0; const lines = []; for (const k in cost) if (cost[k] > 0) { const f = /^Рейки/.test(k); lines.push([k, Math.round(cost[k] / 500) * 500, f]); if (f) { fixed += cost[k]; lines[lines.length - 1][1] = cost[k]; } else sum += cost[k]; }
  sum += sum > 0 ? (R.work || 0) : 0; if (R.work) lines.push(["Доставка и установка", R.work]);
  const rd = v => Math.round(v / 10000) * 10000, sp = R.spread || .18;
  const lo = rd(sum * (1 - sp) + fixed), hi = Math.max(lo + 10000, rd(sum * (1 + sp) + fixed));
  return { s, scene: { parts, groups, mats, leds, runs, mirror: s.mir ? W : null }, mods, dims, notes, info, W, B: (s.t === "kitchen" || s.t === "closet") && s.form === "corner" ? s.b : 0, price: { lo, hi, lines } };
}
const api = { build, COL, TOP, HND, MAT, SLAT, FILL, DEF, LIM };
if (typeof window !== "undefined") window.NDModel = api; if (typeof module !== "undefined") module.exports = api;
})();
