/* Движок мультиков «Замер 3D»: персонажи по замороженному коду, декорации, действия, камера, звук.
   Всё рисуется кодом, кадр = функция времени → одинаковый результат при каждой сборке. */
'use strict';
(function (global) {
const W = 1920, H = 1080, GROUND = H * 0.86, UNIT = 400; // 1 ед. роста персонажа = 400 px при общем плане
const MK = { W, H, GROUND };

// ---------- утилиты ----------
function hash32(s) { let h = 2166136261 >>> 0; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; } return h >>> 0; }
function canon(o) {
  if (Array.isArray(o)) return '[' + o.map(canon).join(',') + ']';
  if (o && typeof o === 'object') return '{' + Object.keys(o).sort().map(k => JSON.stringify(k) + ':' + canon(o[k])).join(',') + '}';
  return JSON.stringify(o);
}
function rng(seed) { let s = (seed >>> 0) || 0x9e3779b9; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t;
const ease = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
function rgb(h) { h = String(h || '#888').replace('#', ''); if (h.length === 3) h = h.split('').map(c => c + c).join(''); const n = parseInt(h, 16) || 0; return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
function shade(h, a) { const c = rgb(h).map(v => a < 0 ? v * (1 + a) : v + (255 - v) * a); return 'rgb(' + c.map(v => Math.round(clamp(v, 0, 255))).join(',') + ')'; }
function rgba(h, a) { const c = rgb(h); return `rgba(${c[0]},${c[1]},${c[2]},${a})`; }
MK.hash32 = hash32; MK.canon = canon;

// ---------- персонажи ----------
const KIND = {
  cat:    { body: '#f2a65a', belly: '#fff3e0', inner: '#f7b7c3', eyes: '#62b85a', nose: '#ee8a9e', stripe: '#c9692a' },
  dog:    { body: '#c8925c', belly: '#f6e6d0', inner: '#9c6438', eyes: '#4a2e1c', nose: '#2a1a12', stripe: '#9c6438' },
  bear:   { body: '#8f5d3b', belly: '#d9b48a', inner: '#d9b48a', eyes: '#2a1a12', nose: '#2a1a12', stripe: '#6d4329' },
  rabbit: { body: '#f4f1ee', belly: '#ffffff', inner: '#f7b7c3', eyes: '#6a3a2a', nose: '#f08ca0', stripe: '#d8d2cc' },
  mouse:  { body: '#a9a9b8', belly: '#ecebf2', inner: '#f6b2c0', eyes: '#2a2230', nose: '#f08ca0', stripe: '#8d8d9c' },
  fox:    { body: '#ea7a33', belly: '#fff6ea', inner: '#3a2418', eyes: '#7a4a1a', nose: '#2a1a12', stripe: '#3a2418' },
  pig:    { body: '#f7b9c4', belly: '#ffd6dd', inner: '#e58c9c', eyes: '#2a1a12', nose: '#ef97a8', stripe: '#e58c9c' },
  human:  { skin: '#f6c9a6', hair: '#5a3a22', shirt: '#3d8fe0', pants: '#33415c', shoes: '#2d2d2d', eyes: '#5a3a22' },
  hedgehog: { body: '#8a6a4a', belly: '#e8d4b8', inner: '#c9a27a', eyes: '#2a1a12', nose: '#2a1a12', stripe: '#5a3f2a' },
  frog:   { body: '#6cc04a', belly: '#d8f0a8', inner: '#4a9a30', eyes: '#2a1a12', nose: '#2f6a20', stripe: '#4a9a30' },
  owl:    { body: '#8a6a4a', belly: '#f0e0c0', inner: '#6a4a2a', eyes: '#f0b020', nose: '#f0a020', stripe: '#6a4a2a' },
  bird:   { body: '#4a9ae8', belly: '#f0f6ff', inner: '#2a6ab8', eyes: '#2a1a12', nose: '#ffa020', stripe: '#2a6ab8' },
  duck:   { body: '#ffffff', belly: '#ffffff', inner: '#e8e8e8', eyes: '#2a1a12', nose: '#ff9a20', stripe: '#dddddd' },
  chick:  { body: '#ffd84a', belly: '#fff0a0', inner: '#f0c020', eyes: '#2a1a12', nose: '#ff9a20', stripe: '#f0c020' },
  lion:   { body: '#e8b04a', belly: '#fff0c8', inner: '#c88a30', eyes: '#7a4a1a', nose: '#5a3020', stripe: '#a85a20' },
  elephant: { body: '#a8a8b8', belly: '#c8c8d4', inner: '#e8b0c0', eyes: '#2a2230', nose: '#a8a8b8', stripe: '#8a8a9a' },
  squirrel: { body: '#d8682a', belly: '#fff0dc', inner: '#a84a1a', eyes: '#2a1a12', nose: '#3a2418', stripe: '#a84a1a' },
  wolf:   { body: '#8a8a98', belly: '#e8e8ee', inner: '#5a5a68', eyes: '#e0b020', nose: '#2a2a2a', stripe: '#5a5a68' },
  cow:    { body: '#ffffff', belly: '#ffffff', inner: '#f0b0c0', eyes: '#2a1a12', nose: '#f6b6c4', stripe: '#2a2a2a' },
  dragon: { body: '#5ab84a', belly: '#f0e08a', inner: '#3a8a2a', eyes: '#f0c020', nose: '#3a8a2a', stripe: '#e8a020' },
  robot:  { body: '#b8c4d0', belly: '#8a9aaa', inner: '#e8344e', eyes: '#40d0ff', nose: '#8a9aaa', stripe: '#6a7a8a' },
};
const NAME_KIND = { cat: 'кот', dog: 'пёс', bear: 'медведь', rabbit: 'заяц', mouse: 'мышь', fox: 'лиса', pig: 'поросёнок', hedgehog: 'ёжик', frog: 'лягушка', owl: 'сова', bird: 'птичка', duck: 'утка', chick: 'цыплёнок', lion: 'лев', elephant: 'слон', squirrel: 'белка', wolf: 'волк', cow: 'корова', dragon: 'дракон', robot: 'робот', human: 'человек' };
MK.KINDS = Object.keys(KIND);
MK.KIND_NAMES = NAME_KIND;

/** Внешность + голос → строгий код. Имя/описание в код не входят, остальное входит всё. */
function charLook(spec) {
  return { kind: spec.kind, age: spec.age || 'kid', height: spec.height || 1, colors: spec.colors || {},
    pattern: spec.pattern || [], acc: spec.acc || [], hair: spec.hair || null, outfit: spec.outfit || null, voice: spec.voice || {} };
}
MK.charCode = spec => spec.id + '-' + hash32(canon(charLook(spec))).toString(16).toUpperCase().padStart(8, '0').slice(0, 6);
MK.locCode = spec => spec.id + '-' + hash32(canon({ type: spec.type, time: spec.time || 'day', weather: spec.weather || 'none', seed: spec.seed || 1, opts: spec.opts || {} })).toString(16).toUpperCase().padStart(8, '0').slice(0, 6);

function normChar(spec) {
  const c = Object.assign({}, KIND[spec.kind] || KIND.cat, spec.colors || {});
  const human = spec.kind === 'human', adult = spec.age === 'adult' || spec.age === 'old';
  const P = human ? (adult
    ? { headR: .165, headCY: -.84, top: -.69, bot: -.37, tw: .125, hipY: -.37, legW: .075, shY: -.65, shX: .12, L1: .15, L2: .15, armW: .062 }
    : { headR: .235, headCY: -.75, top: -.53, bot: -.25, tw: .135, hipY: -.25, legW: .082, shY: -.5, shX: .115, L1: .1, L2: .1, armW: .066 })
    : (adult
    ? { headR: .25, headCY: -.73, bodyCY: -.34, rx: .17, ry: .2, hipY: -.2, legW: .09, shY: -.47, shX: .13, L1: .1, L2: .1, armW: .072 }
    : { headR: .27, headCY: -.69, bodyCY: -.31, rx: .155, ry: .165, hipY: -.19, legW: .085, shY: -.42, shX: .12, L1: .085, L2: .085, armW: .068 });
  return { spec, id: spec.id, name: spec.name || spec.id, kind: spec.kind || 'cat', human, adult, old: spec.age === 'old', c, P,
    pattern: spec.pattern || [], acc: spec.acc || [], hair: spec.hair || { style: 'short' }, outfit: spec.outfit || {},
    size: (spec.height || 1), seed: hash32(spec.id + (spec.kind || '')), ol: c.outline || '#2b1d16' };
}
MK._cardTalk = function (tl, seg, id, t) { const s = seg && seg.say; if (!s || s.who !== id || t < s.t - .05 || t >= s.t + s.dur + .1) return null; const a = tl.audio && tl.audio[s.key], k = t - s.t; let talk = 0;
  if (k >= 0 && k < s.dur) { if (a && a.env) talk = clamp((a.env[Math.floor(k * 50)] || 0) * 3.2, 0, 1); else talk = (Math.sin(k * 21) * .5 + .5) * (Math.sin(k * 5.3) * .3 + .7) * (k > s.dur - .15 ? 0 : 1); }
  return { talk, vz: MK.viseme(s.text, Math.max(0, k), s.dur) }; };
MK.normChar = normChar; MK._cardCast = (tl) => (tl.ep.cardCast || Object.keys(tl.lib.characters).filter(id => (tl.ep.scenes || []).some(s => (s.cast || []).some(c => c.who === id)))).slice(0, 5);
MK.drawCharPublic = (ctx, spec, st, T) => drawChar(ctx, normChar(spec), st, T);

const LW = .013;
function ell(ctx, x, y, rx, ry, rot) { ctx.beginPath(); ctx.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot || 0, 0, Math.PI * 2); }
function fillStroke(ctx, fill, ol, lw) { ctx.fillStyle = fill; ctx.fill(); if (ol) { ctx.lineWidth = lw || LW; ctx.strokeStyle = ol; ctx.stroke(); } }
function capsule(ctx, x1, y1, x2, y2, w, fill, ol) {
  ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2);
  ctx.strokeStyle = ol; ctx.lineWidth = w + LW * 2; ctx.stroke();
  ctx.strokeStyle = fill; ctx.lineWidth = w; ctx.stroke();
}
function limb(ctx, sx, sy, hx, hy, L1, L2, side, w, fill, ol, fill2) {
  let dx = hx - sx, dy = hy - sy, d = Math.hypot(dx, dy); const mx = (L1 + L2) * .995;
  if (d > mx) { hx = sx + dx / d * mx; hy = sy + dy / d * mx; d = mx; }
  const a = Math.atan2(dy, dx), b = Math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * Math.max(d, 1e-4)), -1, 1));
  const ex = sx + Math.cos(a - side * b) * L1, ey = sy + Math.sin(a - side * b) * L1;
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(ex, ey); ctx.lineTo(hx, hy);
  ctx.strokeStyle = ol; ctx.lineWidth = w + LW * 2; ctx.stroke();
  ctx.strokeStyle = fill; ctx.lineWidth = w; ctx.stroke();
  if (fill2) { ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(ex, ey); ctx.strokeStyle = fill2; ctx.lineWidth = w * 1.08; ctx.stroke(); }
  return [hx, hy];
}

/** Рисует персонажа. st: x,y(px), s(масштаб), face(-1..1), emo, act{n,p,t}, walk{ph,on}, talk, persist, prop, look */
function drawChar(ctx, ch, st, T) {
  const c = ch.c, P = ch.P, ol = ch.ol, S = UNIT * ch.size * (st.s || 1);
  const face = st.face, flip = face < 0 ? -1 : 1, fs = Math.abs(face) * .045; // сдвиг лица к направлению взгляда
  const act = st.act || {}, an = act.n, ap = act.p || 0, at = act.t || 0;
  const emo = st.emo || 'neutral';
  ctx.save();
  ctx.translate(st.x, st.y);
  // тень
  ctx.fillStyle = 'rgba(0,0,0,.18)'; ell(ctx, 0, 0, S * .2 * (1 - (st.lift || 0) * .5), S * .035); ctx.fill();
  ctx.scale(S, S);
  // общее движение тела
  let bob = Math.sin(T * 2.2 + ch.seed) * .006, lift = 0, rot = 0, sx = 1, sy = 1, jit = 0;
  const wk = st.walk || {};
  if (wk.on) { bob = -Math.abs(Math.sin(wk.ph)) * (wk.run ? .045 : .025); rot = (wk.run ? .1 : .045); }
  if (an === 'jump') { lift = Math.sin(ap * Math.PI) * .42; const sq = ap < .15 ? Math.sin(ap / .15 * Math.PI) : ap > .85 ? Math.sin((ap - .85) / .15 * Math.PI) : 0; sy = 1 - sq * .14 + (ap > .15 && ap < .85 ? .05 : 0); sx = 1 + sq * .1; }
  if (an === 'dance') { bob = -Math.abs(Math.sin(at * 7)) * .05; rot = Math.sin(at * 3.5) * .12; }
  if (an === 'laugh') { bob = -Math.abs(Math.sin(at * 16)) * .02; rot = Math.sin(at * 8) * .03; }
  if (an === 'scared' || emo === 'scared') jit = Math.sin(T * 63) * .006;
  if (an === 'spin') sx = Math.cos(ap * Math.PI * 2);
  if (an === 'bow') rot = 0;
  if (an === 'stomp') { bob = -Math.abs(Math.sin(at * 9)) * .05; }
  if (an === 'shout') jit = Math.sin(T * 50) * .005;
  if (an === 'sneeze' && ap > .45 && ap < .6) rot = .25;
  if (wk.on && wk.style === 'sneak') { bob *= .4; rot = .15; }
  if (an === 'somersault') { lift = Math.sin(ap * Math.PI) * .35; }
  let fall = 0, roll = 0;
  if (st.persist === 'fallen' || st.persist === 'lie') fall = ease((st.pt || 0) / .35);
  if (an === 'stand' && (st.prev === 'fallen' || st.prev === 'lie')) fall = 1 - ease(ap);
  if (an === 'roll') { fall = ease(Math.min(ap, 1 - ap) * 8); roll = Math.sin(at * 7) * .5; }
  const crawl = wk.on && wk.style === 'crawl' ? 1 : 0;
  ctx.translate(jit, -lift);
  if (fall) ctx.rotate(-fall * 1.45 * 1);
  if (roll) { ctx.translate(0, -.15); ctx.rotate(roll); ctx.translate(0, .15); }
  if (crawl) { ctx.translate(0, -.02); ctx.rotate((face < 0 ? -1 : 1) * 1.1); ctx.translate(0, .12); }
  if (an === 'somersault') { ctx.translate(0, -.45); ctx.rotate((face < 0 ? -1 : 1) * ap * Math.PI * 2); ctx.translate(0, .45); }
  ctx.rotate(rot * (face === 0 ? 0 : 1) * .5);
  ctx.scale(flip * sx, sy);
  const crouch = st.persist === 'crouch' || st.persist === 'hide' ? ease((st.pt || 0) / .3) : (an === 'stand' && (st.prev === 'crouch' || st.prev === 'hide') ? 1 - ease(ap) : 0);
  const sit = Math.max(crouch * .7, st.persist === 'sit' || st.persist === 'sleep' ? ease((st.pt || 0) / .4) : (an === 'stand' && (st.prev === 'sit' || st.prev === 'sleep') ? 1 - ease(ap) : 0));
  const down = sit * (-P.hipY * .62);
  ctx.translate(0, bob + down);

  // ----- плащ / рюкзак (за телом) -----
  { const O0 = ch.outfit || {}, top = ch.human ? P.top : P.shY - .02, bot = ch.human ? P.bot + .12 : P.hipY + .14;
    if (O0.cape) { const sw = Math.sin(T * 2 + ch.seed) * .02 + (wk.on ? .05 : 0); ctx.beginPath(); ctx.moveTo(-.12, top); ctx.lineTo(.12, top); ctx.lineTo(.2 + sw, bot); ctx.lineTo(-.22 - sw, bot); ctx.closePath(); fillStroke(ctx, O0.cape, ol); }
    if (O0.backpack) { ctx.beginPath(); ctx.rect(-.2, top + .03, .1, .16); fillStroke(ctx, O0.backpack, ol); } }
  // ----- хвост -----
  drawTail(ctx, ch, T, st, emo);
  // ----- ноги -----
  const O = ch.outfit || {};
  const legC = ch.human ? (O.overalls || O.pants || c.pants) : (O.overalls || O.pants || c.body), footC = ch.human ? (ch.outfit.shoes || c.shoes) : (ch.pattern.includes('socks') ? c.belly : shade(c.body, -.05));
  for (let i = 0; i < 2; i++) {
    const side = i ? 1 : -1;
    let lx = side * (ch.human ? .062 : .068), fy = -P.hipY - down, fx = side * (ch.human ? .07 : .078), l = 0;
    if (wk.on) { const ph = wk.ph + i * Math.PI; l = Math.max(0, Math.sin(ph)) * (wk.run ? .1 : .065); fx += Math.cos(ph) * .02 * side; }
    if (an === 'dance') l = Math.max(0, Math.sin(at * 7 + i * Math.PI)) * .06;
    if (an === 'stomp') l = Math.max(0, Math.sin(at * 9 + i * Math.PI)) * .08;
    if (an === 'kick' && side === 1) { const k = Math.sin(clamp((ap - .2) / .5, 0, 1) * Math.PI); l = k * .12; fx += k * .14; }
    if (sit) { fy = -P.hipY * (1 - sit * .62) * 1 - down + sit * .0; fx = side * (.09 + sit * .03); }
    const hy = P.hipY;
    capsule(ctx, lx, hy, fx, hy + (fy - l) - .03, P.legW, legC, ol);
    ctx.save(); ell(ctx, fx + .015 * (face === 0 ? 0 : 1), hy + fy - l - .02, .06, .036); fillStroke(ctx, footC, ol); ctx.restore();
  }
  if (ch.human && ch.outfit.skirt) { ctx.beginPath(); ctx.moveTo(-P.tw * .95, P.bot - .02); ctx.lineTo(P.tw * .95, P.bot - .02); ctx.lineTo(P.tw * 1.4, P.bot + .1); ctx.lineTo(-P.tw * 1.4, P.bot + .1); ctx.closePath(); fillStroke(ctx, ch.outfit.skirt, ol); }

  // ----- тело -----
  if (ch.human) {
    const shirt = ch.outfit.shirt || c.shirt;
    ctx.beginPath(); ctx.moveTo(-P.tw * .82, P.top); ctx.quadraticCurveTo(0, P.top - .03, P.tw * .82, P.top);
    ctx.lineTo(P.tw, P.bot); ctx.quadraticCurveTo(0, P.bot + .025, -P.tw, P.bot); ctx.closePath(); fillStroke(ctx, shirt, ol);
    if (ch.outfit.stripe) { ctx.save(); ctx.clip(); ctx.fillStyle = ch.outfit.stripe; for (let k = 0; k < 4; k++) ctx.fillRect(-.3, P.top + .04 + k * .07, .6, .025); ctx.restore(); }
  } else {
    ctx.beginPath(); ctx.ellipse(0, P.bodyCY, P.rx, P.ry, 0, 0, Math.PI * 2); fillStroke(ctx, c.body, ol);
    ctx.save(); ctx.clip();
    if (ch.pattern.includes('stripes')) { ctx.strokeStyle = c.stripe; ctx.lineWidth = .028; ctx.lineCap = 'round';
      for (let k = 0; k < 3; k++) { const y = P.bodyCY - .1 + k * .07; ctx.beginPath(); ctx.moveTo(-P.rx - .01, y); ctx.quadraticCurveTo(-P.rx + .07, y + .02, -P.rx + .09, y + .045); ctx.stroke(); ctx.beginPath(); ctx.moveTo(P.rx + .01, y); ctx.quadraticCurveTo(P.rx - .07, y + .02, P.rx - .09, y + .045); ctx.stroke(); } }
    if (ch.pattern.includes('spots')) { const r = rng(ch.seed); ctx.fillStyle = c.stripe; for (let k = 0; k < 6; k++) { ell(ctx, (r() - .5) * P.rx * 2, P.bodyCY + (r() - .5) * P.ry * 1.6, .03 + r() * .025, .025 + r() * .02); ctx.fill(); } }
    if (!ch.pattern.includes('nobelly')) { ell(ctx, fs * .3, P.bodyCY + .03, P.rx * .62, P.ry * .7); ctx.fillStyle = c.belly; ctx.fill(); }
    const O1 = ch.outfit || {};
    if (O1.shirt) { ctx.fillStyle = O1.shirt; ctx.fillRect(-.4, P.bodyCY - P.ry - .05, .8, P.ry * 1.05); if (O1.stripe) { ctx.fillStyle = O1.stripe; for (let k = 0; k < 3; k++) ctx.fillRect(-.4, P.bodyCY - P.ry + .03 + k * .06, .8, .022); } }
    if (O1.pants) { ctx.fillStyle = O1.pants; ctx.fillRect(-.4, P.bodyCY + P.ry * .25, .8, .4); }
    ctx.restore();
    if (O1.shirt || O1.pants) { ctx.beginPath(); ctx.ellipse(0, P.bodyCY, P.rx, P.ry, 0, 0, Math.PI * 2); ctx.lineWidth = LW; ctx.strokeStyle = ol; ctx.stroke(); }
  }
  drawOutfitFront(ctx, ch, P, ol, fs);
  // ----- руки -----
  const handC = ch.human ? c.skin : (ch.pattern.includes('socks') ? c.belly : c.body);
  const armC = ch.human ? (ch.outfit.shirt || c.shirt) : c.body;
  const reach = (P.L1 + P.L2) * .97;
  for (let i = 0; i < 2; i++) {
    const side = i ? 1 : -1, front = side === 1; // +x — сторона взгляда
    const sxp = side * P.shX, syp = P.shY;
    let a = .32 + Math.sin(T * 1.7 + i * 2 + ch.seed) * .04, hx, hy, bent = null;
    if (wk.on) a = .3 + Math.sin(wk.ph + (i ? 0 : Math.PI)) * (wk.run ? .55 : .3);
    if (an === 'wave' && front) a = 2.55 + Math.sin(at * 11) * .35;
    if (an === 'point' && front) a = 1.62;
    if (an === 'jump') a = .3 + Math.sin(ap * Math.PI) * 2.1;
    if (an === 'dance') a = (Math.sin(at * 3.5 + i * Math.PI) > 0 ? 2.6 : .8) + Math.sin(at * 7) * .15;
    if (an === 'spin') a = 1.4;
    if (an === 'scared' || emo === 'scared') bent = [side * .07, P.headCY + P.headR * .55];
    if (an === 'think' && front) bent = [fs + .03, P.headCY + P.headR * .78];
    if (an === 'clap') bent = [side * (.015 + Math.max(0, Math.sin(at * 14)) * .07), P.shY + .1];
    if (an === 'laugh') bent = [side * .1, P.bodyCY !== undefined ? P.bodyCY + .02 : P.bot - .06];
    if (an === 'cry' || emo === 'cry') bent = [side * .1, P.headCY + P.headR * .2];
    if (st.prop && front && !bent && an !== 'wave' && an !== 'point') { a = 1.0; }
    if (an === 'give' && front) a = lerp(1.0, 1.55, Math.sin(clamp(ap, 0, 1) * Math.PI));
    if (st.persist === 'sleep') a = .2;
    if (an === 'hug') a = 1.25 + Math.sin(clamp(ap, 0, 1) * Math.PI) * .25;
    if ((an === 'yawn' || an === 'stretch') ) a = 2.75 + Math.sin(at * 2) * .1;
    if (an === 'scratch' && front) bent = [fs + .1 + Math.sin(at * 14) * .02, P.headCY - P.headR * .55];
    if (an === 'eat' && front) bent = [fs + .04, P.headCY + P.headR * (.55 + Math.max(0, Math.sin(at * 6)) * .35)];
    if (an === 'throw' && front) a = ap < .4 ? 2.9 : lerp(2.9, 1.3, ease((ap - .4) / .2));
    if (an === 'shout') a = 1.1;
    if (an === 'sing' && front) a = 1.3 + Math.sin(at * 3) * .2;
    if (crawl) a = 1.7 + Math.sin(wk.ph + (i ? 0 : Math.PI)) * .4;
    if (crouch) bent = [side * .12, P.headCY - P.headR * .3];
    if (roll) a = .9;
    if (bent) { hx = bent[0]; hy = bent[1]; } else { hx = sxp + Math.sin(a) * reach * side; hy = syp + Math.cos(a) * reach; }
    const end = limb(ctx, sxp, syp, hx, hy, P.L1, P.L2, -side, P.armW, armC, ol, ch.human ? null : null);
    if (ch.human) { ell(ctx, end[0], end[1], .034, .034); fillStroke(ctx, handC, ol); }
    else { ell(ctx, end[0], end[1], .04, .036); fillStroke(ctx, handC, ol); }
    if (front) st._hand = end;
  }
  accBody(ctx, ch);
  // ----- голова -----
  ctx.save();
  let hdx = 0, hdy = 0, hrot = 0;
  if (an === 'nod') hdy = Math.max(0, Math.sin(at * 9)) * .03;
  if (an === 'shake') hdx = Math.sin(at * 13) * .03, hrot = Math.sin(at * 13) * .06;
  if (an === 'bow') hdy = Math.sin(clamp(ap, 0, 1) * Math.PI) * .07;
  if (st.persist === 'sleep') hrot = .25 * sit;
  if (an === 'dance') hrot = Math.sin(at * 3.5) * .1;
  if (an === 'sneeze') { hdy = ap > .45 && ap < .62 ? .05 : ap < .45 ? -.02 * ap : 0; }
  if (an === 'yawn') hrot = -.12;
  if (an === 'sing') hrot = Math.sin(at * 3) * .08;
  ctx.translate(hdx, P.headCY + hdy); ctx.rotate(hrot);
  drawHead(ctx, ch, st, T, fs, emo, an, at);
  ctx.restore();
  // предмет в лапе
  if (st.prop && st._hand) drawProp(ctx, st.prop, st._hand[0] + .02, st._hand[1] + .02, .5, T, true);
  ctx.restore();
  // эффекты поверх (без зеркала)
  drawFx(ctx, ch, st, T, S, emo, an, at, P, lift, down, fall, flip, fs);
}

function drawOutfitFront(ctx, ch, P, ol, fs) {
  const O = ch.outfit || {}; if (!Object.keys(O).length) return;
  const top = ch.human ? P.top : P.bodyCY - P.ry * .55, bot = ch.human ? P.bot : P.bodyCY + P.ry * .95, w = ch.human ? P.tw : P.rx * .9;
  if (O.overalls) { const by = top + (bot - top) * .25;
    ctx.save(); if (!ch.human) { ctx.beginPath(); ctx.ellipse(0, P.bodyCY, P.rx + .005, P.ry + .005, 0, 0, Math.PI * 2); ctx.clip(); }
    ctx.beginPath(); ctx.rect(-w * .55 + fs, by, w * 1.1, (bot - by) * .55); ctx.rect(-w * 1.2, by + (bot - by) * .5, w * 2.4, (bot - by) * .7); fillStroke(ctx, O.overalls, ol); ctx.restore();
    ctx.strokeStyle = O.overalls; ctx.lineWidth = .028; ctx.lineCap = 'round'; for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sd * w * .45 + fs, by + .01); ctx.lineTo(sd * w * .75, top - .01); ctx.stroke(); }
    ctx.fillStyle = '#ffd23f'; for (const sd of [-1, 1]) { ell(ctx, sd * w * .38 + fs, by + .02, .014, .014); ctx.fill(); }
    ctx.fillStyle = shade(O.overalls, -.15); ctx.fillRect(-w * .2 + fs, by + .04, w * .4, .04); }
  if (O.apron) { ctx.beginPath(); ctx.moveTo(-w * .5 + fs, top + .02); ctx.lineTo(w * .5 + fs, top + .02); ctx.lineTo(w * .75 + fs, bot + .06); ctx.lineTo(-w * .75 + fs, bot + .06); ctx.closePath(); fillStroke(ctx, O.apron, ol); ctx.fillStyle = shade(O.apron, -.1); ctx.fillRect(-w * .3 + fs, (top + bot) / 2, w * .6, .06); }
  if (O.vest) { for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sd * w * .15 + fs, top); ctx.lineTo(sd * w * .95, top + .02); ctx.lineTo(sd * w * 1.0, bot - .02); ctx.lineTo(sd * w * .1 + fs, bot - .04); ctx.closePath(); fillStroke(ctx, O.vest, ol); } }
  if (O.tie) { ctx.beginPath(); ctx.moveTo(fs - .02, top + .01); ctx.lineTo(fs + .02, top + .01); ctx.lineTo(fs + .03, top + .17); ctx.lineTo(fs, top + .2); ctx.lineTo(fs - .03, top + .17); ctx.closePath(); fillStroke(ctx, O.tie, ol); }
  if (O.bowtie) { for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(fs, top + .02); ctx.lineTo(fs + sd * .06, top - .015); ctx.lineTo(fs + sd * .06, top + .055); ctx.closePath(); fillStroke(ctx, O.bowtie, ol); } }
  if (O.pajamas) { ctx.save(); ctx.globalAlpha = .9; ctx.fillStyle = '#ffffff'; for (let k = 0; k < 5; k++) { ell(ctx, (k - 2) * w * .35 + fs, (top + bot) / 2 + (k % 2) * .05, .015, .015); ctx.fill(); } ctx.restore(); }
}

function drawTail(ctx, ch, T, st, emo) {
  const c = ch.c, ol = ch.ol, P = ch.P, k = ch.kind;
  if (ch.human || k === 'bear') { if (k === 'bear') { ell(ctx, -P.rx * .95, P.bodyCY + .08, .04, .04); fillStroke(ctx, c.body, ol); } return; }
  const happy = emo === 'happy' || emo === 'laugh' || emo === 'love';
  const sw = Math.sin(T * (k === 'dog' && happy ? 14 : 2.3) + ch.seed) * (k === 'dog' ? .5 : .25);
  const bx = -P.rx * .8, by = P.bodyCY + .1;
  ctx.save(); ctx.translate(bx, by); ctx.rotate(sw * .4);
  if (k === 'cat' || k === 'mouse') {
    const w = k === 'cat' ? .05 : .018, col = k === 'mouse' ? c.inner : c.body;
    ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(-.2, .02, -.24, -.18, -.16 + sw * .05, -.3);
    ctx.strokeStyle = ol; ctx.lineWidth = w + LW * 2; ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke();
    if (k === 'cat' && ch.pattern.includes('stripes')) { ctx.setLineDash([.025, .035]); ctx.strokeStyle = c.stripe; ctx.lineWidth = w; ctx.stroke(); ctx.setLineDash([]); }
    if (k === 'cat' && ch.pattern.includes('tailtip')) { ell(ctx, -.16 + sw * .05, -.3, .03, .03); ctx.fillStyle = c.belly; ctx.fill(); }
  } else if (k === 'fox') {
    ctx.rotate(-.5); ell(ctx, -.16, -.06, .17, .075, -.4); fillStroke(ctx, c.body, ol);
    ctx.save(); ell(ctx, -.16, -.06, .17, .075, -.4); ctx.clip(); ell(ctx, -.31, -.12, .07, .07); ctx.fillStyle = c.belly; ctx.fill(); ctx.restore();
  } else if (k === 'dog') { ctx.rotate(-.9); capsule(ctx, 0, 0, -.13, -.05, .045, c.body, ol); }
  else if (k === 'rabbit') { ell(ctx, -.02, -.02, .055, .055); fillStroke(ctx, '#ffffff', ol); }
  else if (k === 'pig') { ctx.strokeStyle = ol; ctx.lineWidth = .014; ctx.beginPath(); for (let a = 0; a < 9; a++) { const r = .015 + a * .004; ctx.lineTo(-.03 - Math.cos(a) * r - a * .006, -Math.sin(a) * r); } ctx.stroke(); }
  ctx.restore();
}

function drawHead(ctx, ch, st, T, fs, emo, an, at) {
  const c = ch.c, ol = ch.ol, P = ch.P, R = P.headR, k = ch.kind;
  const skin = ch.human ? c.skin : c.body;
  // уши/волосы сзади
  if (ch.human) drawHairBack(ctx, ch, R);
  else drawEarsBack(ctx, ch, R, T);
  // голова
  if (ch.human) { ell(ctx, 0, 0, R * .98, R); fillStroke(ctx, skin, ol);
    ell(ctx, -R * .98 + fs * .3, R * .08, R * .13, R * .17); fillStroke(ctx, skin, ol); ell(ctx, R * .98 + fs * .3, R * .08, R * .13, R * .17); fillStroke(ctx, skin, ol);
    ell(ctx, 0, 0, R * .96, R * .98); ctx.fillStyle = skin; ctx.fill();
  } else { ell(ctx, 0, 0, R * 1.08, R * .94); fillStroke(ctx, skin, ol); }
  ctx.save(); ell(ctx, 0, 0, ch.human ? R * .98 : R * 1.08, ch.human ? R : R * .94); ctx.clip();
  if (!ch.human && ch.pattern.includes('stripes')) { ctx.fillStyle = c.stripe; for (let i = -1; i <= 1; i++) { ctx.beginPath(); ctx.moveTo(i * R * .22 - R * .05 + fs, -R * .95); ctx.lineTo(i * R * .22 + R * .05 + fs, -R * .95); ctx.lineTo(i * R * .16 + fs, -R * (.55 + (i === 0 ? -.05 : .08))); ctx.closePath(); ctx.fill(); }
    ctx.strokeStyle = c.stripe; ctx.lineWidth = R * .07; ctx.lineCap = 'round'; for (const s of [-1, 1]) for (let j = 0; j < 2; j++) { ctx.beginPath(); ctx.moveTo(s * R * 1.1, R * (.0 + j * .18)); ctx.lineTo(s * R * .82, R * (.04 + j * .18)); ctx.stroke(); } }
  if (!ch.human && ch.pattern.includes('mask')) { ctx.fillStyle = c.stripe; ell(ctx, -R * .36 + fs, -R * .02, R * .3, R * .22, .3); ctx.fill(); ell(ctx, R * .36 + fs, -R * .02, R * .3, R * .22, -.3); ctx.fill(); }
  if (!ch.human && ch.pattern.includes('patch')) { ctx.fillStyle = c.stripe; ell(ctx, R * .38 + fs, -R * .12, R * .3, R * .26); ctx.fill(); }
  ctx.restore();
  if (k === 'cat' || k === 'fox' || k === 'rabbit' || k === 'mouse') { ell(ctx, fs * 1.2, R * .45, R * .52, R * .34); ctx.fillStyle = k === 'cat' && !ch.pattern.includes('muzzle') ? rgba('#ffffff', 0) : c.belly; ctx.fill(); }
  if (k === 'cat' && ch.pattern.includes('muzzle')) { ell(ctx, fs * 1.2 - R * .17, R * .42, R * .22, R * .18); ctx.fillStyle = c.belly; ctx.fill(); ell(ctx, fs * 1.2 + R * .17, R * .42, R * .22, R * .18); ctx.fill(); }
  if (k === 'dog' || k === 'bear') { ell(ctx, fs * 1.2, R * .42, R * .42, R * .3); fillStroke(ctx, c.belly, ol, LW * .8); }
  if (k === 'pig') { ell(ctx, fs * 1.3, R * .36, R * .3, R * .21); fillStroke(ctx, c.nose, ol); ctx.fillStyle = shade(c.nose, -.45); ell(ctx, fs * 1.3 - R * .1, R * .36, R * .05, R * .08); ctx.fill(); ell(ctx, fs * 1.3 + R * .1, R * .36, R * .05, R * .08); ctx.fill(); }
  if (ch.human) drawHairFront(ctx, ch, R, fs);
  drawFace(ctx, ch, st, T, R, fs, emo, an, at);
  if (!ch.human) drawEarsFront(ctx, ch, R, T);
  drawAccHead(ctx, ch, R, fs);
}

function drawEarsBack(ctx, ch, R, T) {
  const c = ch.c, ol = ch.ol, k = ch.kind, tw = Math.sin(T * 1.3 + ch.seed) * .04;
  for (const s of [-1, 1]) {
    ctx.save();
    if (k === 'cat' || k === 'fox') {
      const big = k === 'fox' ? 1.25 : 1;
      ctx.translate(s * R * .62, -R * .62); ctx.rotate(s * (.32 + (s > 0 ? tw : 0)));
      ctx.beginPath(); ctx.moveTo(-R * .3 * big, R * .15); ctx.quadraticCurveTo(-R * .05, -R * .6 * big, 0, -R * .62 * big); ctx.quadraticCurveTo(R * .05, -R * .6 * big, R * .3 * big, R * .15); ctx.closePath(); fillStroke(ctx, c.body, ol);
      ctx.beginPath(); ctx.moveTo(-R * .16 * big, R * .05); ctx.quadraticCurveTo(0, -R * .42 * big, R * .16 * big, R * .05); ctx.closePath(); ctx.fillStyle = c.inner; ctx.fill();
    } else if (k === 'bear') { ell(ctx, s * R * .72, -R * .7, R * .26, R * .26); fillStroke(ctx, c.body, ol); ell(ctx, s * R * .72, -R * .68, R * .14, R * .14); ctx.fillStyle = c.inner; ctx.fill(); }
    else if (k === 'mouse') { ell(ctx, s * R * .85, -R * .62, R * .42, R * .42); fillStroke(ctx, c.body, ol); ell(ctx, s * R * .85, -R * .6, R * .27, R * .27); ctx.fillStyle = c.inner; ctx.fill(); }
    else if (k === 'rabbit') { ctx.translate(s * R * .33, -R * .7); ctx.rotate(s * (.12 + (s > 0 ? tw * 2 : 0))); ell(ctx, 0, -R * .6, R * .2, R * .66); fillStroke(ctx, c.body, ol); ell(ctx, 0, -R * .58, R * .1, R * .5); ctx.fillStyle = c.inner; ctx.fill(); }
    else if (k === 'pig') { ctx.translate(s * R * .6, -R * .7); ctx.rotate(s * .5); ctx.beginPath(); ctx.moveTo(-R * .22, R * .12); ctx.lineTo(0, -R * .32); ctx.lineTo(R * .22, R * .12); ctx.closePath(); fillStroke(ctx, c.body, ol); }
    ctx.restore();
  }
}
function drawEarsFront(ctx, ch, R, T) {
  if (ch.kind !== 'dog') return;
  const c = ch.c, ol = ch.ol, sw = Math.sin(T * 2 + ch.seed) * .05;
  for (const s of [-1, 1]) { ctx.save(); ctx.translate(s * R * .88, -R * .45); ctx.rotate(s * (.25 + sw)); ell(ctx, 0, R * .4, R * .2, R * .45); fillStroke(ctx, c.inner, ol); ctx.restore(); }
}
function drawHairBack(ctx, ch, R) {
  const h = ch.hair, col = h.color || (ch.old ? '#d9d9d9' : ch.c.hair), ol = ch.ol;
  if (h.style === 'long') { ell(ctx, 0, -R * .1, R * 1.06, R * .98); fillStroke(ctx, col, ol); for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(s * R * .7, -R * .4); ctx.quadraticCurveTo(s * R * 1.3, -R * .1, s * R * 1.15, R * 1.25); ctx.lineTo(s * R * .62, R * 1.2); ctx.quadraticCurveTo(s * R * .8, R * .5, s * R * .7, -R * .4); ctx.closePath(); fillStroke(ctx, col, ol); } }
  if (h.style === 'pigtails') for (const s of [-1, 1]) { ell(ctx, s * R * 1.12, R * .1, R * .3, R * .38, s * .3); fillStroke(ctx, col, ol); }
  if (h.style === 'bun') { ell(ctx, 0, -R * 1.08, R * .32, R * .28); fillStroke(ctx, col, ol); }
}
function drawHairFront(ctx, ch, R, fs) {
  const h = ch.hair, col = h.color || (ch.old ? '#d9d9d9' : ch.c.hair), ol = ch.ol;
  if (h.style === 'bald') { if (ch.old) { for (const s of [-1, 1]) { ell(ctx, s * R * .85, -R * .1, R * .2, R * .28); fillStroke(ctx, col, ol); } } return; }
  ctx.beginPath();
  if (h.style === 'curly') { for (let i = 0; i < 9; i++) { const a = Math.PI + i / 8 * Math.PI; ctx.moveTo(Math.cos(a) * R * .9 + R * .2, Math.sin(a) * R * .9); ctx.arc(Math.cos(a) * R * .9, Math.sin(a) * R * .9 - R * .05, R * .22, 0, Math.PI * 2); } fillStroke(ctx, col, ol); return; }
  ctx.moveTo(-R * 1.02, R * .05); ctx.quadraticCurveTo(-R * 1.08, -R * 1.12, 0, -R * 1.06); ctx.quadraticCurveTo(R * 1.08, -R * 1.12, R * 1.02, R * .05);
  ctx.quadraticCurveTo(R * .9, -R * .45, R * .35 + fs, -R * .52); ctx.quadraticCurveTo(R * .1 + fs, -R * .3, -R * .2 + fs, -R * .55); ctx.quadraticCurveTo(-R * .75, -R * .4, -R * 1.02, R * .05);
  fillStroke(ctx, col, ol);
}
function drawAccHead(ctx, ch, R, fs) {
  const ol = ch.ol;
  for (const a of ch.acc) {
    const t = typeof a === 'string' ? a : a.type, col = (a && a.color) || '#e8344e';
    if (t === 'bow') { ctx.save(); ctx.translate(R * .55, -R * .82); ctx.rotate(.3); for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(s * R * .3, -R * .16); ctx.lineTo(s * R * .3, R * .16); ctx.closePath(); fillStroke(ctx, col, ol); } ell(ctx, 0, 0, R * .07, R * .07); fillStroke(ctx, shade(col, -.15), ol); ctx.restore(); }
    if (t === 'hat') { ctx.beginPath(); ctx.moveTo(-R * .95, -R * .55); ctx.quadraticCurveTo(0, -R * 1.55, R * .95, -R * .55); ctx.closePath(); fillStroke(ctx, col, ol); ell(ctx, R * .55 + fs, -R * .55, R * .6, R * .12, -.08); fillStroke(ctx, shade(col, -.2), ol); }
    if (t === 'crown') { ctx.beginPath(); ctx.moveTo(-R * .45, -R * .8); for (let i = 0; i <= 4; i++) { ctx.lineTo(-R * .45 + i * R * .225, -R * (i % 2 ? 1.05 : 1.3)); } ctx.lineTo(R * .45, -R * .8); ctx.closePath(); fillStroke(ctx, '#ffd23f', ol); }
    if (t === 'glasses') { ctx.strokeStyle = ol; ctx.lineWidth = .014; for (const s of [-1, 1]) { ell(ctx, s * R * .36 + fs, -R * .02, R * .25, R * .22); ctx.stroke(); } ctx.beginPath(); ctx.moveTo(-R * .11 + fs, -R * .04); ctx.lineTo(R * .11 + fs, -R * .04); ctx.stroke(); }
    if (t === 'flower') { ctx.save(); ctx.translate(-R * .6, -R * .75); for (let i = 0; i < 5; i++) { ell(ctx, Math.cos(i * 1.256) * R * .12, Math.sin(i * 1.256) * R * .12, R * .09, R * .09); fillStroke(ctx, col, ol, LW * .6); } ell(ctx, 0, 0, R * .07, R * .07); ctx.fillStyle = '#ffd23f'; ctx.fill(); ctx.restore(); }
  }
}
function accBody(ctx, ch) {
  const ol = ch.ol, P = ch.P;
  for (const a of ch.acc) { const t = typeof a === 'string' ? a : a.type, col = (a && a.color) || '#e8344e';
    if (t === 'scarf') { const y = P.headCY + P.headR * .95; ctx.beginPath(); ell(ctx, 0, y, P.headR * .7, P.headR * .17); fillStroke(ctx, col, ol); capsule(ctx, -P.headR * .3, y, -P.headR * .42, y + .13, .05, col, ol); }
    if (t === 'collar') { const y = P.headCY + P.headR * .92; ell(ctx, 0, y, P.headR * .58, P.headR * .1); fillStroke(ctx, col, ol); ell(ctx, .02, y + P.headR * .14, P.headR * .1, P.headR * .1); fillStroke(ctx, '#ffd23f', ol); }
  }
}

function drawFace(ctx, ch, st, T, R, fs, emo, an, at) {
  const c = ch.c, ol = ch.ol, k = ch.kind, human = ch.human;
  const ex = R * (human ? .36 : .38), ey = human ? R * .02 : -R * .05, erx = R * (human ? .17 : .2), ery = R * (human ? .2 : .25);
  const ox = fs * 2.2; // лицо смещено к направлению
  // моргание
  const bp = 3.1 + (ch.seed % 17) / 10, bt = (T + (ch.seed % 7)) % bp; let blink = bt < .14 ? Math.sin(bt / .14 * Math.PI) : 0;
  let lid = 0, eyeS = 1, pup = 1, closedArc = false, look = st.lookY || 0;
  if (emo === 'sleepy') lid = .55;
  if (st.persist === 'sleep') closedArc = true;
  if (emo === 'laugh' || an === 'laugh') closedArc = true;
  if (an === 'yawn' || (an === 'sneeze' && st.act.p > .3 && st.act.p < .62) || an === 'sing') closedArc = an === 'sing' ? (Math.sin(at * 1.5) > .3) : true;
  if (emo === 'surprised') { eyeS = 1.15; pup = .7; blink = 0; }
  if (emo === 'scared') { eyeS = 1.1; pup = .55; }
  if (emo === 'shy') look = .35;
  if (emo === 'cry') lid = .25;
  if (emo === 'love') closedArc = false;
  const gx = (Math.abs(st.face) > .1 ? .28 : 0) * erx;
  for (const s of [-1, 1]) {
    const x = s * ex + ox, y = ey;
    if (closedArc || blink > .85) { ctx.strokeStyle = ol; ctx.lineWidth = .016; ctx.lineCap = 'round'; ctx.beginPath(); if (emo === 'laugh' || an === 'laugh') ctx.arc(x, y + ery * .3, erx * .8, Math.PI * 1.15, Math.PI * 1.85); else ctx.arc(x, y - ery * .2, erx * .8, Math.PI * .15, Math.PI * .85); ctx.stroke(); continue; }
    ctx.save(); ell(ctx, x, y, erx * eyeS, ery * eyeS * (1 - blink)); fillStroke(ctx, '#ffffff', ol, LW * .9); ctx.clip();
    if (emo === 'love') { drawHeart(ctx, x, y + ery * .1, erx * 1.1, '#e8344e'); }
    else {
      const ir = erx * .78 * pup, px = x + gx, py = y + ery * .12 + look * ery * .5;
      ell(ctx, px, py, ir, ir * 1.08); ctx.fillStyle = c.eyes; ctx.fill();
      ell(ctx, px, py, ir * .55, ir * .6); ctx.fillStyle = '#16100c'; ctx.fill();
      ell(ctx, px - ir * .35, py - ir * .4, ir * .3, ir * .3); ctx.fillStyle = '#fff'; ctx.fill();
      ell(ctx, px + ir * .3, py + ir * .3, ir * .14, ir * .14); ctx.fill();
    }
    if (lid > 0) { ctx.fillStyle = human ? c.skin : c.body; ctx.fillRect(x - erx * 1.3, y - ery * 1.3, erx * 2.6, ery * 2.6 * lid * .9); }
    if (emo === 'angry') { ctx.fillStyle = human ? c.skin : c.body; ctx.beginPath(); ctx.moveTo(x - s * erx * 1.3, y - ery * 1.3); ctx.lineTo(x + s * erx * 1.3, y - ery * 1.3); ctx.lineTo(x + s * erx * 1.3, y - ery * .1); ctx.closePath(); ctx.fill(); }
    if (emo === 'sad' || emo === 'cry') { ctx.fillStyle = human ? c.skin : c.body; ctx.beginPath(); ctx.moveTo(x - s * erx * 1.3, y - ery * 1.3); ctx.lineTo(x + s * erx * 1.3, y - ery * 1.3); ctx.lineTo(x - s * erx * 1.3, y - ery * .25); ctx.closePath(); ctx.fill(); }
    ctx.restore();
    if (lid > 0 || emo === 'angry' || emo === 'sad' || emo === 'cry') { ell(ctx, x, y, erx * eyeS, ery * eyeS); ctx.strokeStyle = ol; ctx.lineWidth = LW * .9; ctx.stroke(); }
  }
  // брови
  ctx.strokeStyle = human ? shade(ch.hair.color || c.hair, -.2) : shade(c.body, -.45); ctx.lineWidth = .017; ctx.lineCap = 'round';
  for (const s of [-1, 1]) {
    const x = s * ex + ox, y = ey - ery * 1.35; let d = 0, up = 0;
    if (emo === 'angry') d = ery * .32; if (emo === 'sad' || emo === 'cry' || emo === 'scared') d = -ery * .3; if (emo === 'surprised') up = ery * .35;
    ctx.beginPath(); ctx.moveTo(x - s * erx * .75, y - up + d); ctx.lineTo(x + s * erx * .75, y - up - d * .3);
    ctx.stroke();
  }
  // щёки
  ctx.fillStyle = emo === 'shy' || emo === 'love' ? 'rgba(240,90,110,.55)' : 'rgba(240,110,130,.28)';
  for (const s of [-1, 1]) { ell(ctx, s * R * .62 + ox * .8, R * .33, R * .14, R * .08); ctx.fill(); }
  // нос
  const ny = human ? R * .3 : R * .28, nx = ox * 1.1;
  if (human) { ctx.strokeStyle = shade(c.skin, -.35); ctx.lineWidth = .012; ctx.beginPath(); ctx.arc(nx, ny, R * .07, .3, Math.PI - .3); ctx.stroke(); }
  else if (k === 'dog' || k === 'bear' || k === 'fox') { ell(ctx, nx, ny + R * .02, R * .13, R * .09); fillStroke(ctx, c.nose, ol, LW * .7); ell(ctx, nx - R * .04, ny - R * .01, R * .04, R * .025); ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.fill(); }
  else if (k !== 'pig') { ctx.beginPath(); ctx.moveTo(nx - R * .085, ny - R * .03); ctx.lineTo(nx + R * .085, ny - R * .03); ctx.quadraticCurveTo(nx + R * .02, ny + R * .08, nx, ny + R * .08); ctx.quadraticCurveTo(nx - R * .02, ny + R * .08, nx - R * .085, ny - R * .03); fillStroke(ctx, c.nose, ol, LW * .7); }
  // усы
  if (k === 'cat' || k === 'mouse' || k === 'rabbit') { ctx.strokeStyle = rgba('#2b1d16', .55); ctx.lineWidth = .008; for (const s of [-1, 1]) for (let j = 0; j < 3; j++) { ctx.beginPath(); ctx.moveTo(nx + s * R * .3, ny + R * .1 + j * R * .07); ctx.lineTo(nx + s * R * (.85 + j * .03), ny + R * (.02 + j * .12)); ctx.stroke(); } }
  // рот
  const my = human ? R * .55 : R * .5, mx = ox * 1.1, talk = clamp(st.talk || 0, 0, 1);
  const smile = emo === 'happy' || emo === 'love' || emo === 'laugh' || emo === 'shy';
  const sad = emo === 'sad' || emo === 'cry' || emo === 'scared';
  ctx.strokeStyle = ol; ctx.lineWidth = .014; ctx.lineCap = 'round';
  let open = talk;
  if (emo === 'laugh' || an === 'laugh' || (an === 'roll' && emo === 'laugh')) open = Math.max(open, .55 + Math.sin(at * 16) * .25);
  if (an === 'yawn') open = Math.max(open, Math.sin(clamp(at / 1.6, 0, 1) * Math.PI) * 1.1);
  if (an === 'shout') open = Math.max(open, .95);
  if (an === 'eat') open = Math.max(open, Math.max(0, Math.sin(at * 12)) * .4);
  if (an === 'sing') open = Math.max(open, .4 + Math.sin(at * 9) * .3);
  if (emo === 'surprised') open = Math.max(open, .45);
  if (open > .06) {
    const w = R * (emo === 'surprised' ? .14 : .22 + (smile ? .06 : 0)), h = R * (.06 + open * .26);
    ctx.beginPath();
    if (smile) { ctx.moveTo(mx - w, my - h * .2); ctx.quadraticCurveTo(mx, my - h * .45, mx + w, my - h * .2); ctx.quadraticCurveTo(mx + w * .6, my + h * 1.1, mx, my + h * 1.05); ctx.quadraticCurveTo(mx - w * .6, my + h * 1.1, mx - w, my - h * .2); }
    else ctx.ellipse(mx, my + h * .3, w * .8, h * .75, 0, 0, Math.PI * 2);
    ctx.fillStyle = '#6b1f24'; ctx.fill(); ctx.save(); ctx.clip(); ell(ctx, mx, my + h * 1.0, w * .55, h * .45); ctx.fillStyle = '#f0788a'; ctx.fill(); ctx.restore(); ctx.stroke();
  } else if (smile) { ctx.beginPath(); ctx.arc(mx, my - R * .1, R * .2, .35, Math.PI - .35); ctx.stroke(); }
  else if (sad) { ctx.beginPath(); ctx.arc(mx, my + R * .16, R * .14, Math.PI + .5, -.5); ctx.stroke(); }
  else if (emo === 'angry') { ctx.beginPath(); ctx.moveTo(mx - R * .12, my + R * .04); ctx.lineTo(mx + R * .12, my + R * .02); ctx.stroke(); }
  else if (k === 'cat' || k === 'mouse' || k === 'rabbit') { ctx.beginPath(); ctx.arc(mx - R * .07, my - R * .04, R * .07, .2, Math.PI - .2); ctx.moveTo(mx + R * .14, my - R * .04); ctx.arc(mx + R * .07, my - R * .04, R * .07, .2, Math.PI - .2); ctx.stroke(); }
  else { ctx.beginPath(); ctx.arc(mx, my - R * .06, R * .12, .5, Math.PI - .5); ctx.stroke(); }
  if (emo === 'cry') { ctx.fillStyle = 'rgba(110,180,255,.85)'; for (const s of [-1, 1]) { const ph = (T * 1.6 + (s > 0 ? .5 : 0)) % 1; drawDrop(ctx, s * ex + ox + s * erx * .4, ey + ery + ph * R * .7, R * .07); } }
}
function drawHeart(ctx, x, y, s, col) { ctx.beginPath(); ctx.moveTo(x, y + s * .55); ctx.bezierCurveTo(x - s * 1.1, y - s * .1, x - s * .55, y - s * .9, x, y - s * .35); ctx.bezierCurveTo(x + s * .55, y - s * .9, x + s * 1.1, y - s * .1, x, y + s * .55); ctx.fillStyle = col; ctx.fill(); }
function drawDrop(ctx, x, y, s) { ctx.beginPath(); ctx.moveTo(x, y - s); ctx.quadraticCurveTo(x + s * .8, y + s * .2, x, y + s * .6); ctx.quadraticCurveTo(x - s * .8, y + s * .2, x, y - s); ctx.fill(); }

function drawFx(ctx, ch, st, T, S, emo, an, at, P, lift, down, fall, flip, fs) {
  const hx = st.x + fs * S * flip, hy = st.y - lift * S + (P.headCY + down) * S, R = P.headR * S;
  ctx.save();
  ctx.font = `900 ${Math.round(R * .55)}px -apple-system, "SF Pro Rounded", "Arial Rounded MT Bold", "DejaVu Sans", sans-serif`; ctx.textAlign = 'center';
  if (st.persist === 'sleep') for (let i = 0; i < 3; i++) { const p = (T * .45 + i / 3) % 1; ctx.globalAlpha = Math.sin(p * Math.PI); ctx.fillStyle = '#ffffff'; ctx.strokeStyle = '#2b3a6a'; ctx.lineWidth = R * .06; const zx = hx + flip * R * (.7 + p * .8), zy = hy - R * (.6 + p * 1.6); ctx.strokeText('Z', zx, zy); ctx.fillText('Z', zx, zy); }
  if (st.persist === 'fallen' && (st.pt || 0) < 3.5) for (let i = 0; i < 4; i++) { const a = T * 4 + i * Math.PI / 2, cx = st.x - flip * S * .62 * fall, cy = st.y - S * .32 * (1 - fall) - S * .2; drawStar(ctx, cx + Math.cos(a) * R * .9, cy + Math.sin(a) * R * .3 - R * .3, R * .16, '#ffd23f'); }
  if (emo === 'love') for (let i = 0; i < 3; i++) { const p = (T * .5 + i / 3) % 1; ctx.globalAlpha = Math.sin(p * Math.PI); drawHeart(ctx, hx + Math.sin(i * 2 + T) * R * .9, hy - R * (1 + p * 1.5), R * .2, '#ff4d6d'); }
  ctx.globalAlpha = 1;
  if (emo === 'scared' || an === 'scared') { ctx.fillStyle = 'rgba(120,190,255,.9)'; drawDrop(ctx, hx + flip * R * 1.05, hy - R * .5, R * .14); }
  if (an === 'surprise' || (emo === 'surprised' && (st.et || 9) < 1.2)) { const k = clamp((st.et || 0) / .2, 0, 1); ctx.fillStyle = '#ffd23f'; ctx.strokeStyle = '#2b1d16'; ctx.lineWidth = R * .08; ctx.font = `900 ${Math.round(R * .9 * k)}px sans-serif`; ctx.strokeText('!', hx + flip * R * .9, hy - R * 1.1); ctx.fillText('!', hx + flip * R * .9, hy - R * 1.1); }
  if (emo === 'angry') { ctx.strokeStyle = '#e8344e'; ctx.lineWidth = R * .08; ctx.lineCap = 'round'; const ax = hx - flip * R * .8, ay = hy - R * .9, s = R * .14 * (1 + Math.sin(T * 9) * .15); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { ctx.beginPath(); ctx.moveTo(ax + a * s * .4, ay + b * s * 1.2); ctx.quadraticCurveTo(ax + a * s * .4, ay + b * s * .4, ax + a * s * 1.2, ay + b * s * .4); ctx.stroke(); } }
  if (an === 'sing') for (let i = 0; i < 3; i++) { const p = (T * .6 + i / 3) % 1; ctx.globalAlpha = Math.sin(p * Math.PI); ctx.fillStyle = ['#ff6fa8', '#3d8fe0', '#ffd23f'][i]; ctx.font = `900 ${Math.round(R * .6)}px sans-serif`; ctx.fillText(i % 2 ? '♫' : '♪', hx + flip * R * (.9 + p * .6), hy - R * (.4 + p * 1.4)); }
  if (an === 'sneeze' && st.act.p > .5 && st.act.p < .8) { ctx.globalAlpha = 1 - (st.act.p - .5) / .3; ctx.fillStyle = 'rgba(200,230,255,.9)'; for (let i = 0; i < 6; i++) { ell(ctx, hx + flip * R * (1 + i * .12), hy + R * (.2 + (i % 3 - 1) * .15), R * .05, R * .05); ctx.fill(); } }
  ctx.globalAlpha = 1;
  if (an === 'think') { const bx = hx + flip * R * 1.5, by = hy - R * 1.5, k = ease(at / .3);
    ctx.globalAlpha = k; ctx.fillStyle = '#fff'; ctx.strokeStyle = '#2b1d16'; ctx.lineWidth = R * .05;
    for (const [dx, dy, r] of [[.55, .9, .1], [.3, .55, .15]]) { ell(ctx, hx + flip * R * (1 + dx * .2), hy - R * dy, R * r, R * r); ctx.fill(); ctx.stroke(); }
    ell(ctx, bx, by, R * .9, R * .55); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#2b1d16'; ctx.font = `800 ${Math.round(R * .38)}px -apple-system, "DejaVu Sans", sans-serif`; ctx.textBaseline = 'middle'; ctx.fillText(st.thinkText || '?', bx, by + R * .02); ctx.globalAlpha = 1; }
  ctx.restore();
}
function drawStar(ctx, x, y, r, col) { ctx.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * .45 : r; ctx.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } ctx.closePath(); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = '#2b1d16'; ctx.lineWidth = r * .15; ctx.stroke(); }

// ---------- предметы ----------
const PROPS = ['wateringcan', 'ball', 'apple', 'fish', 'box', 'gift', 'flower', 'book', 'star', 'cake', 'bone', 'carrot', 'cheese', 'balloon', 'airball', 'key', 'cup', 'pumpkin', 'mushroom', 'umbrella', 'candy', 'icecream', 'lollipop', 'banana', 'pear', 'watermelon', 'honey', 'bucket', 'shovel', 'car', 'teddy', 'drum', 'guitar', 'wand', 'lantern', 'map', 'letter', 'basket', 'chest', 'coin', 'egg', 'pie', 'cookie', 'milk', 'clock', 'candle', 'leaf', 'rock', 'stick', 'phone', 'kite', 'bag',
  'binoculars', 'magnifier', 'compass', 'backpack', 'hat', 'glasses', 'ladder', 'rope', 'rod', 'boat', 'bike', 'scooter', 'telescope', 'rocket', 'crown', 'flag', 'paints', 'pencil', 'pot', 'plate', 'spoon', 'teapot', 'sandwich', 'pizza',
  'strawberry', 'grapes', 'cherry', 'acorn', 'pinecone', 'snowball', 'sled', 'bell', 'mirror', 'jar', 'feather', 'plane', 'pillow', 'butterfly', 'net', 'flute', 'bauble'];
MK.PROPS = PROPS;
function drawProp(ctx, p, x, y, s, T, inHand) {
  const t = p.type || p, col = p.color, ol = '#2b1d16';
  ctx.save(); ctx.translate(x, y); ctx.scale(s * (inHand ? .22 : .42), s * (inHand ? .22 : .42)); ctx.lineWidth = .06; ctx.lineJoin = 'round';
  const F = (c) => { ctx.fillStyle = c; ctx.fill(); ctx.strokeStyle = ol; ctx.stroke(); };
  switch (t) {
    case 'ball': ell(ctx, 0, -.5, .5, .5); F(col || '#e8344e'); ctx.save(); ell(ctx, 0, -.5, .5, .5); ctx.clip(); ctx.fillStyle = '#fff'; ctx.fillRect(-.6, -.62, 1.2, .22); ctx.restore(); ell(ctx, -.18, -.72, .1, .07); ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.fill(); break;
    case 'apple': ell(ctx, 0, -.42, .42, .4); F(col || '#e23b3b'); ctx.beginPath(); ctx.moveTo(0, -.8); ctx.lineTo(.05, -1.0); ctx.strokeStyle = ol; ctx.lineWidth = .08; ctx.stroke(); ell(ctx, .17, -.95, .14, .07, -.5); F('#5fbf4a'); break;
    case 'fish': ell(ctx, 0, -.35, .5, .25); F(col || '#7fb3ff'); ctx.beginPath(); ctx.moveTo(.45, -.35); ctx.lineTo(.8, -.6); ctx.lineTo(.8, -.1); ctx.closePath(); F(col || '#7fb3ff'); ell(ctx, -.28, -.4, .06, .06); ctx.fillStyle = ol; ctx.fill(); break;
    case 'box': ctx.beginPath(); ctx.rect(-.5, -.9, 1, .9); F(col || '#c9944f'); ctx.beginPath(); ctx.moveTo(-.5, -.6); ctx.lineTo(.5, -.6); ctx.stroke(); break;
    case 'gift': ctx.beginPath(); ctx.rect(-.5, -.85, 1, .85); F(col || '#8d5cf6'); ctx.fillStyle = '#ffd23f'; ctx.fillRect(-.09, -.85, .18, .85); ctx.fillRect(-.5, -.55, 1, .16); for (const s2 of [-1, 1]) { ell(ctx, s2 * .18, -.98, .18, .12, s2 * .4); F('#ffd23f'); } break;
    case 'flower': ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -.9); ctx.strokeStyle = '#3f9a3a'; ctx.lineWidth = .1; ctx.stroke(); ctx.lineWidth = .06; for (let i = 0; i < 6; i++) { ell(ctx, Math.cos(i) * .2, -1 + Math.sin(i) * .2, .15, .15); F(col || '#ff7ab8'); } ell(ctx, 0, -1, .12, .12); F('#ffd23f'); break;
    case 'book': ctx.beginPath(); ctx.rect(-.45, -.75, .9, .65); F(col || '#2f7de1'); ctx.fillStyle = '#fff'; ctx.fillRect(-.4, -.18, .8, .07); break;
    case 'star': drawStar(ctx, 0, -.5, .5, col || '#ffd23f'); break;
    case 'cake': ctx.beginPath(); ctx.rect(-.5, -.6, 1, .6); F('#f7d6a8'); ctx.beginPath(); ctx.rect(-.5, -.7, 1, .2); F(col || '#ff8fb1'); ctx.beginPath(); ctx.rect(-.04, -1, .08, .3); F('#7fb3ff'); ell(ctx, 0, -1.08, .06, .1); ctx.fillStyle = '#ffb703'; ctx.fill(); break;
    case 'bone': ctx.beginPath(); ctx.rect(-.4, -.4, .8, .16); F('#fff7e8'); for (const s2 of [-1, 1]) for (const d of [-.1, .1]) { ell(ctx, s2 * .45, -.32 + d, .12, .12); F('#fff7e8'); } break;
    case 'carrot': ctx.beginPath(); ctx.moveTo(-.18, -.9); ctx.lineTo(.18, -.9); ctx.lineTo(0, 0); ctx.closePath(); F(col || '#ff8a1f'); ctx.beginPath(); ctx.moveTo(0, -.9); ctx.lineTo(-.15, -1.2); ctx.moveTo(0, -.9); ctx.lineTo(.15, -1.2); ctx.strokeStyle = '#3f9a3a'; ctx.lineWidth = .1; ctx.stroke(); break;
    case 'cheese': ctx.beginPath(); ctx.moveTo(-.5, 0); ctx.lineTo(.5, 0); ctx.lineTo(.5, -.45); ctx.lineTo(-.5, -.15); ctx.closePath(); F(col || '#ffd23f'); ell(ctx, .2, -.18, .08, .07); ctx.fillStyle = '#e0a800'; ctx.fill(); break;
    case 'airball': case 'balloon': { const sw = Math.sin(T * 1.5) * .1; ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(sw, -1, sw * .5, -1.8); ctx.strokeStyle = ol; ctx.lineWidth = .04; ctx.stroke(); ctx.lineWidth = .06; ell(ctx, sw * .5, -2.3, .42, .52); F(col || '#ff4d6d'); break; }
    case 'key': ell(ctx, -.3, -.4, .2, .2); F(col || '#ffd23f'); ctx.beginPath(); ctx.rect(-.1, -.46, .6, .12); F(col || '#ffd23f'); break;
    case 'cup': ctx.beginPath(); ctx.moveTo(-.35, -.7); ctx.lineTo(.35, -.7); ctx.lineTo(.28, 0); ctx.lineTo(-.28, 0); ctx.closePath(); F(col || '#fff'); ctx.beginPath(); ctx.arc(.4, -.4, .15, -1.4, 1.4); ctx.stroke(); break;
    default: ell(ctx, 0, -.4, .4, .4); F(col || '#ccc');
  }
  ctx.restore();
}

// ---------- декорации ----------
const SKY = { day: ['#5fb2ee', '#cdeeff'], evening: ['#5a4fa8', '#ffb07a'], night: ['#08103a', '#2a3a7a'] };
MK.LOC_TYPES = ['forest', 'meadow', 'yard', 'room', 'kitchen', 'street', 'beach', 'winter', 'space', 'playground'];
MK.LOC_NAMES = { forest: 'лес', meadow: 'луг', yard: 'двор у дома', room: 'комната', kitchen: 'кухня', street: 'улица города', beach: 'пляж', winter: 'зимний лес', space: 'космос', playground: 'детская площадка' };
const X0 = -W * .25, XW = W * 1.5;

function tree(ctx, x, y, s, col, trunk, kind) {
  ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(30,40,20,.35)';
  ctx.fillStyle = trunk; ctx.beginPath(); ctx.moveTo(x - 12 * s, y); ctx.lineTo(x - 7 * s, y - 120 * s); ctx.lineTo(x + 7 * s, y - 120 * s); ctx.lineTo(x + 12 * s, y); ctx.closePath(); ctx.fill();
  if (kind === 'fir') { for (let i = 0; i < 3; i++) { ctx.beginPath(); const yy = y - 70 * s - i * 55 * s, w = (95 - i * 22) * s; ctx.moveTo(x - w, yy); ctx.lineTo(x, yy - 110 * s); ctx.lineTo(x + w, yy); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); ctx.stroke(); } return; }
  const r = 70 * s; ctx.fillStyle = col;
  for (const [dx, dy, k] of [[-.6, -1.7, .8], [.6, -1.75, .8], [0, -2.3, 1], [-.2, -1.6, .9], [.35, -2.0, .85]]) { ell(ctx, x + dx * r, y + dy * r - 40 * s, r * k, r * k * .92); ctx.fill(); }
  ctx.fillStyle = 'rgba(255,255,255,.12)'; ell(ctx, x - .3 * r, y - 2.5 * r - 40 * s, r * .5, r * .35); ctx.fill();
}
function cloud(ctx, x, y, s, col) { ctx.fillStyle = col || 'rgba(255,255,255,.95)'; for (const [dx, dy, r] of [[0, 0, 50], [45, -18, 42], [90, 0, 46], [45, 12, 50], [-40, 8, 34], [130, 10, 30]]) { ell(ctx, x + dx * s, y + dy * s, r * s, r * s * .85); ctx.fill(); } }
function hills(ctx, r, y, amp, col, n) { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(X0, H); ctx.lineTo(X0, y); const ph = r() * 10; for (let i = 0; i <= 60; i++) { const x = X0 + XW * i / 60; ctx.lineTo(x, y - Math.sin(i / 60 * Math.PI * n + ph) * amp - Math.sin(i / 60 * Math.PI * n * 2.3 + ph) * amp * .3); } ctx.lineTo(X0 + XW, H); ctx.closePath(); ctx.fill(); }
function grassGround(ctx, r, top, c1, c2) { const g = ctx.createLinearGradient(0, top, 0, H); g.addColorStop(0, c1); g.addColorStop(1, c2); ctx.fillStyle = g; ctx.fillRect(X0, top, XW, H - top); ctx.strokeStyle = shade(c1, -.15); ctx.lineWidth = 3; for (let i = 0; i < 260; i++) { const x = X0 + r() * XW, y = top + 10 + r() * (H - top); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 4, y - 10 - r() * 8); ctx.moveTo(x, y); ctx.lineTo(x + 4, y - 9 - r() * 8); ctx.stroke(); } }
function flowers(ctx, r, top, n) { const cols = ['#ff6fa8', '#ffd23f', '#ffffff', '#a974ff', '#ff8a3d']; for (let i = 0; i < n; i++) { const x = X0 + r() * XW, y = top + 15 + r() * (H - top - 20), c = cols[(r() * cols.length) | 0], s = 5 + r() * 4; ctx.fillStyle = c; for (let k = 0; k < 5; k++) { ell(ctx, x + Math.cos(k * 1.26) * s, y + Math.sin(k * 1.26) * s, s * .7, s * .7); ctx.fill(); } ctx.fillStyle = '#ffb703'; ell(ctx, x, y, s * .5, s * .5); ctx.fill(); } }
function house(ctx, x, y, s, wall, roof, lit) {
  const w = 420 * s, h = 300 * s; ctx.lineWidth = 6; ctx.strokeStyle = '#3a2a22';
  ctx.fillStyle = wall; ctx.fillRect(x - w / 2, y - h, w, h); ctx.strokeRect(x - w / 2, y - h, w, h);
  ctx.beginPath(); ctx.moveTo(x - w / 2 - 40 * s, y - h); ctx.lineTo(x, y - h - 210 * s); ctx.lineTo(x + w / 2 + 40 * s, y - h); ctx.closePath(); ctx.fillStyle = roof; ctx.fill(); ctx.stroke();
  ctx.fillStyle = shade(roof, -.2); ctx.fillRect(x + 90 * s, y - h - 170 * s, 50 * s, 90 * s); ctx.strokeRect(x + 90 * s, y - h - 170 * s, 50 * s, 90 * s);
  ctx.fillStyle = '#8a5a3a'; ctx.fillRect(x - 45 * s, y - 170 * s, 90 * s, 170 * s); ctx.strokeRect(x - 45 * s, y - 170 * s, 90 * s, 170 * s); ctx.fillStyle = '#ffd23f'; ell(ctx, x + 28 * s, y - 85 * s, 7 * s, 7 * s); ctx.fill();
  for (const dx of [-140, 140]) { ctx.fillStyle = lit ? '#ffe28a' : '#9fd6ff'; ctx.fillRect(x + dx * s - 50 * s, y - 220 * s, 100 * s, 90 * s); ctx.strokeRect(x + dx * s - 50 * s, y - 220 * s, 100 * s, 90 * s); ctx.beginPath(); ctx.moveTo(x + dx * s, y - 220 * s); ctx.lineTo(x + dx * s, y - 130 * s); ctx.moveTo(x + dx * s - 50 * s, y - 175 * s); ctx.lineTo(x + dx * s + 50 * s, y - 175 * s); ctx.stroke(); ctx.fillStyle = '#ff8fa3'; ctx.fillRect(x + dx * s - 56 * s, y - 228 * s, 112 * s, 16 * s); }
  ctx.fillStyle = 'rgba(0,0,0,.08)'; ctx.fillRect(x - w / 2, y - 20 * s, w, 20 * s);
}
function fence(ctx, y, col) { ctx.fillStyle = col; ctx.strokeStyle = shade(col, -.35); ctx.lineWidth = 3; ctx.fillRect(X0, y - 70, XW, 14); ctx.fillRect(X0, y - 30, XW, 14); for (let x = X0; x < X0 + XW; x += 46) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y - 95); ctx.lineTo(x + 15, y - 110); ctx.lineTo(x + 30, y - 95); ctx.lineTo(x + 30, y); ctx.closePath(); ctx.fill(); ctx.stroke(); } }
function bush(ctx, x, y, s, col) { ctx.fillStyle = col; for (const [dx, dy, r] of [[-40, -20, 40], [0, -38, 48], [42, -22, 40]]) { ell(ctx, x + dx * s, y + dy * s, r * s, r * s * .9); ctx.fill(); } ctx.fillStyle = 'rgba(255,255,255,.1)'; ell(ctx, x - 10 * s, y - 60 * s, 22 * s, 12 * s); ctx.fill(); }

/** Описание слоёв декорации: [{p, draw(ctx)}], p — глубина (0 — небо, 1 — земля с персонажами, >1 — передний план) */
function buildLocation(loc) {
  const type = loc.type || 'meadow', time = loc.time || 'day', seed = hash32(String(loc.seed || 1) + type), night = time === 'night', eve = time === 'evening';
  const L = []; const add = (p, fn) => L.push({ p, fn, seed: seed + L.length * 101 });
  const gTop = GROUND - 70;
  const green = night ? '#2f6b45' : eve ? '#6aa84f' : '#79c95a', green2 = night ? '#1f4a33' : eve ? '#4f8f3a' : '#4fa63f';
  if (type === 'forest' || type === 'meadow' || type === 'winter' || type === 'playground') {
    const snow = type === 'winter';
    add(.12, (c, r) => { hills(c, r, H * .55, 60, snow ? '#dfe9f5' : night ? '#24345f' : eve ? '#8a7fb8' : '#a8d4f0', 3); });
    add(.3, (c, r) => { hills(c, r, H * .62, 45, snow ? '#eef4fb' : night ? '#244a3f' : eve ? '#7aa36a' : '#98d07a', 4); if (type !== 'meadow') for (let i = 0; i < 22; i++) tree(c, X0 + r() * XW, H * .66 + r() * 20, .55 + r() * .3, snow ? '#3d7a5a' : night ? '#1f4a33' : '#4e9a4a', '#6b4a32', snow || r() < .3 ? 'fir' : 'round'); });
    if (type === 'forest' || type === 'winter') add(.6, (c, r) => { for (let i = 0; i < 9; i++) { const x = X0 + (i + .2 + r() * .6) * XW / 9; tree(c, x, gTop + 10, .95 + r() * .4, snow ? '#2f6a4c' : night ? '#1c4a30' : '#3f8f3f', '#5d3e2a', snow || r() < .3 ? 'fir' : 'round'); if (snow) { c.fillStyle = '#fff'; for (let k = 0; k < 3; k++) { ell(c, x - 20 + k * 20, gTop - 100 - k * 55, 40 - k * 9, 10); c.fill(); } } } });
    if (type === 'playground') add(.75, (c, r) => { // качели и горка
      c.lineWidth = 10; c.strokeStyle = '#e8344e'; c.lineCap = 'round'; const sx = W * .22, y = gTop + 20; c.beginPath(); c.moveTo(sx - 160, y); c.lineTo(sx - 110, y - 300); c.lineTo(sx + 110, y - 300); c.lineTo(sx + 160, y); c.stroke();
      c.lineWidth = 4; c.strokeStyle = '#555'; for (const d of [-55, 55]) { c.beginPath(); c.moveTo(sx + d - 25, y - 300); c.lineTo(sx + d - 25, y - 90); c.moveTo(sx + d + 25, y - 300); c.lineTo(sx + d + 25, y - 90); c.stroke(); c.fillStyle = '#ffd23f'; c.fillRect(sx + d - 35, y - 95, 70, 14); }
      const gx = W * .8; c.fillStyle = '#3d8fe0'; c.fillRect(gx - 120, y - 260, 120, 18); c.lineWidth = 8; c.strokeStyle = '#2f6fb8'; c.beginPath(); c.moveTo(gx - 120, y); c.lineTo(gx - 120, y - 260); c.moveTo(gx, y); c.lineTo(gx, y - 260); c.stroke(); for (let k = 0; k < 6; k++) { c.beginPath(); c.moveTo(gx - 120, y - 40 - k * 40); c.lineTo(gx - 100, y - 40 - k * 40); c.stroke(); }
      c.fillStyle = '#ff8a1f'; c.beginPath(); c.moveTo(gx, y - 260); c.quadraticCurveTo(gx + 140, y - 200, gx + 230, y); c.lineTo(gx + 190, y); c.quadraticCurveTo(gx + 110, y - 190, gx, y - 225); c.closePath(); c.fill(); c.strokeStyle = '#a5520c'; c.lineWidth = 4; c.stroke();
      c.fillStyle = '#f1d38a'; ell(c, W * .5, y + 40, 220, 40); c.fill(); });
    add(1, (c, r) => { if (snow) { const g = c.createLinearGradient(0, gTop, 0, H); g.addColorStop(0, '#f4f8ff'); g.addColorStop(1, '#d6e4f5'); c.fillStyle = g; c.fillRect(X0, gTop, XW, H - gTop); c.fillStyle = 'rgba(160,190,230,.35)'; for (let i = 0; i < 30; i++) { ell(c, X0 + r() * XW, gTop + 30 + r() * (H - gTop), 40 + r() * 60, 6); c.fill(); } }
      else { grassGround(c, r, gTop, green, green2); if (type === 'forest') { c.fillStyle = night ? '#6b5a3a' : '#d9b77a'; c.beginPath(); c.moveTo(X0, GROUND + 30); c.bezierCurveTo(W * .3, GROUND - 20, W * .7, GROUND + 60, X0 + XW, GROUND); c.lineTo(X0 + XW, GROUND + 60); c.bezierCurveTo(W * .7, GROUND + 120, W * .3, GROUND + 40, X0, GROUND + 90); c.closePath(); c.fill(); }
        flowers(c, r, gTop, type === 'meadow' ? 140 : 50);
        if (type === 'forest') for (let i = 0; i < 6; i++) { const x = X0 + r() * XW, y = gTop + 20 + r() * 60; c.fillStyle = '#f2eadf'; c.fillRect(x - 5, y - 18, 10, 18); c.fillStyle = '#e8344e'; ell(c, x, y - 20, 18, 11); c.fill(); c.fillStyle = '#fff'; ell(c, x - 5, y - 23, 3, 3); c.fill(); } } });
    if (type === 'winter') add(.92, (c) => { const x = W * .78, y = gTop + 30; c.fillStyle = '#fff'; c.strokeStyle = '#9fb7d8'; c.lineWidth = 4; for (const [dy, r] of [[-60, 70], [-170, 52], [-250, 38]]) { ell(c, x, y + dy, r, r); c.fill(); c.stroke(); } c.fillStyle = '#ff8a1f'; c.beginPath(); c.moveTo(x, y - 250); c.lineTo(x + 50, y - 244); c.lineTo(x, y - 238); c.fill(); c.fillStyle = '#222'; ell(c, x - 12, y - 262, 5, 5); c.fill(); ell(c, x + 12, y - 262, 5, 5); c.fill(); });
    add(1.25, (c, r) => { for (let i = 0; i < 5; i++) bush(c, X0 + r() * XW, H + 30, 1.4 + r() * .6, snow ? '#e8f0fa' : night ? '#173a27' : '#3c8f37'); });
  } else if (type === 'yard') {
    add(.25, (c, r) => { hills(c, r, H * .6, 30, night ? '#24345f' : '#a8d4f0', 3); for (let i = 0; i < 14; i++) tree(c, X0 + r() * XW, H * .64, .5 + r() * .2, night ? '#1f4a33' : '#5aa553', '#6b4a32'); });
    add(.7, (c) => { house(c, W * .3, gTop + 20, 1.15, '#f6d7a7', '#d9534f', night); tree(c, W * .78, gTop + 20, 1.2, night ? '#1f4a33' : '#4e9a4a', '#6b4a32'); });
    add(.85, (c) => fence(c, gTop + 40, night ? '#a08868' : '#e8c48a'));
    add(1, (c, r) => { grassGround(c, r, gTop + 30, green, green2); c.fillStyle = '#d8c3a0'; c.beginPath(); c.moveTo(W * .26, gTop + 30); c.lineTo(W * .34, gTop + 30); c.lineTo(W * .5, H); c.lineTo(W * .1, H); c.closePath(); c.fill(); flowers(c, r, gTop + 30, 40); });
    add(1.25, (c, r) => { bush(c, -60, H + 30, 1.8, night ? '#173a27' : '#3c8f37'); bush(c, W + 80, H + 40, 2, night ? '#173a27' : '#3c8f37'); });
  } else if (type === 'room' || type === 'kitchen') {
    const wallTop = GROUND - 120; const kit = type === 'kitchen';
    add(.85, (c, r) => {
      c.fillStyle = kit ? '#f3efe6' : (loc.opts && loc.opts.wall) || '#f7e3c4'; c.fillRect(X0, 0, XW, wallTop);
      if (kit) { c.strokeStyle = 'rgba(120,140,170,.35)'; c.lineWidth = 2; for (let y = wallTop - 360; y < wallTop; y += 40) { c.beginPath(); c.moveTo(X0, y); c.lineTo(X0 + XW, y); c.stroke(); } for (let x = X0; x < X0 + XW; x += 40) { c.beginPath(); c.moveTo(x, wallTop - 360); c.lineTo(x, wallTop); c.stroke(); } }
      else { c.fillStyle = 'rgba(214,150,110,.22)'; for (let y = 20; y < wallTop; y += 70) for (let x = X0 + ((y / 70) % 2) * 35; x < X0 + XW; x += 70) { ell(c, x, y, 9, 9); c.fill(); } }
      // окно
      const wx = W * (kit ? .5 : .62), wy = 160; const sky = SKY[time]; const g = c.createLinearGradient(0, wy, 0, wy + 330); g.addColorStop(0, sky[0]); g.addColorStop(1, sky[1]); c.fillStyle = g; c.fillRect(wx - 170, wy, 340, 330);
      if (night) { c.fillStyle = '#fff6c8'; ell(c, wx + 80, wy + 80, 32, 32); c.fill(); } else cloud(c, wx - 60, wy + 110, .7);
      c.strokeStyle = '#fff'; c.lineWidth = 22; c.strokeRect(wx - 170, wy, 340, 330); c.lineWidth = 12; c.beginPath(); c.moveTo(wx, wy); c.lineTo(wx, wy + 330); c.moveTo(wx - 170, wy + 160); c.lineTo(wx + 170, wy + 160); c.stroke();
      c.fillStyle = kit ? '#9ad0c2' : '#e86a5f'; c.fillRect(wx - 230, wy - 30, 80, 400); c.fillRect(wx + 150, wy - 30, 80, 400); c.fillStyle = shade(kit ? '#9ad0c2' : '#e86a5f', -.25); c.fillRect(wx - 245, wy - 40, 490, 18);
      if (kit) { // шкафы
        c.lineWidth = 5; c.strokeStyle = '#6b4a32'; for (const [x0, x1] of [[X0 + 100, wx - 270], [wx + 270, X0 + XW - 100]]) { c.fillStyle = '#7fc4a4'; c.fillRect(x0, 60, x1 - x0, 230); c.strokeRect(x0, 60, x1 - x0, 230); for (let x = x0; x < x1 - 10; x += 150) { c.strokeRect(x + 10, 72, 130, 206); c.fillStyle = '#e6e6e6'; ell(c, x + 120, 175, 6, 12); c.fill(); } }
        c.fillStyle = '#fafafa'; c.fillRect(W * .86, wallTop - 520, 220, 520); c.strokeRect(W * .86, wallTop - 520, 220, 520); c.beginPath(); c.moveTo(W * .86, wallTop - 330); c.lineTo(W * .86 + 220, wallTop - 330); c.stroke(); c.fillStyle = '#bbb'; c.fillRect(W * .86 + 20, wallTop - 470, 12, 90); c.fillRect(W * .86 + 20, wallTop - 300, 12, 120);
        c.fillStyle = '#7fc4a4'; c.fillRect(X0 + 100, wallTop - 230, W * .7 - X0 - 100 + 120, 230); c.strokeRect(X0 + 100, wallTop - 230, W * .7 - X0 - 100 + 120, 230); c.fillStyle = '#d9c7a8'; c.fillRect(X0 + 90, wallTop - 250, W * .7 - X0 - 100 + 140, 22); c.strokeRect(X0 + 90, wallTop - 250, W * .7 - X0 - 100 + 140, 22);
        c.fillStyle = '#333'; c.fillRect(W * .12, wallTop - 252, 200, 8); c.fillStyle = '#c0c0c0'; ell(c, W * .12 + 100, wallTop - 270, 70, 22); c.fill(); c.stroke();
      } else {
        c.lineWidth = 6; c.strokeStyle = '#6b4a32'; c.fillStyle = '#a8d8ff'; c.fillRect(W * .2, 170, 220, 160); c.strokeRect(W * .2, 170, 220, 160); c.fillStyle = '#79c95a'; c.beginPath(); c.moveTo(W * .2, 330); c.lineTo(W * .2 + 90, 250); c.lineTo(W * .2 + 220, 330); c.fill(); c.fillStyle = '#ffd23f'; ell(c, W * .2 + 170, 215, 22, 22); c.fill();
        c.fillStyle = '#8a5a3a'; c.fillRect(W * .02, 420, 300, 16); for (let i = 0; i < 8; i++) { c.fillStyle = ['#e8344e', '#3d8fe0', '#ffd23f', '#5fbf4a'][i % 4]; c.fillRect(W * .02 + 20 + i * 32, 420 - 70 - (i % 3) * 8, 26, 70 + (i % 3) * 8); }
      }
      c.fillStyle = '#8a5a3a'; c.fillRect(X0, wallTop - 20, XW, 22);
    });
    add(1, (c, r) => { const g = c.createLinearGradient(0, wallTop, 0, H); g.addColorStop(0, kit ? '#d8c4a0' : '#c88a55'); g.addColorStop(1, kit ? '#b9a07a' : '#a8683a'); c.fillStyle = g; c.fillRect(X0, wallTop, XW, H - wallTop);
      c.strokeStyle = 'rgba(70,40,20,.25)'; c.lineWidth = 3; for (let y = wallTop + 25; y < H; y += 32 + (y - wallTop) * .12) { c.beginPath(); c.moveTo(X0, y); c.lineTo(X0 + XW, y); c.stroke(); }
      if (!kit) { c.fillStyle = '#4e7fc9'; ell(c, W * .5, GROUND + 25, 520, 70); c.fill(); c.strokeStyle = '#f2c94c'; c.lineWidth = 8; ell(c, W * .5, GROUND + 25, 470, 55); c.stroke(); } });
    if (!kit) add(.93, (c) => { const x = W * .86, y = GROUND - 40; c.lineWidth = 6; c.strokeStyle = '#3a2a22'; c.fillStyle = '#5f9e8f'; c.beginPath(); c.roundRect ? c.roundRect(x - 230, y - 200, 460, 200, 40) : c.rect(x - 230, y - 200, 460, 200); c.fill(); c.stroke(); c.fillStyle = '#77b8a8'; c.beginPath(); c.roundRect ? c.roundRect(x - 200, y - 120, 400, 90, 26) : c.rect(x - 200, y - 120, 400, 90); c.fill(); c.stroke(); for (const s of [-1, 1]) { c.beginPath(); c.roundRect ? c.roundRect(x + s * 230 - 40, y - 150, 80, 150, 30) : c.rect(x + s * 230 - 40, y - 150, 80, 150); c.fillStyle = '#5f9e8f'; c.fill(); c.stroke(); }
      c.fillStyle = '#c96'; c.fillRect(W * .07, y - 60, 70, 60); c.fillStyle = '#4fa63f'; for (let i = 0; i < 6; i++) { ell(c, W * .07 + 35 + Math.cos(i) * 40, y - 100 + Math.sin(i) * 30, 30, 14, i); c.fill(); } });
    if (kit) add(1.08, (c) => { const x = W * .5, y = H - 40; c.lineWidth = 6; c.strokeStyle = '#3a2a22'; c.fillStyle = '#c88a55'; c.fillRect(x - 380, y - 230, 760, 30); c.strokeRect(x - 380, y - 230, 760, 30); c.fillRect(x - 350, y - 200, 26, 200); c.fillRect(x + 324, y - 200, 26, 200); });
  } else if (type === 'street') {
    add(.25, (c, r) => { for (let i = 0; i < 18; i++) { const w = 120 + r() * 120, h = 250 + r() * 300, x = X0 + i * XW / 18; c.fillStyle = night ? '#28345f' : '#bcd0e6'; c.fillRect(x, H * .66 - h, w, h); } });
    add(.7, (c, r) => { const cols = ['#e86a5f', '#f2c94c', '#7fc4a4', '#8d7ad9', '#f29e4c', '#5fa8e8']; let x = X0; while (x < X0 + XW) { const w = 260 + r() * 140, h = 380 + r() * 260, col = cols[(r() * cols.length) | 0]; c.fillStyle = col; c.fillRect(x, gTop - h, w - 10, h); c.strokeStyle = shade(col, -.35); c.lineWidth = 5; c.strokeRect(x, gTop - h, w - 10, h); for (let yy = gTop - h + 40; yy < gTop - 130; yy += 95) for (let xx = x + 30; xx < x + w - 80; xx += 80) { c.fillStyle = night ? (r() < .6 ? '#ffe28a' : '#2a3050') : '#cfeaff'; c.fillRect(xx, yy, 46, 60); c.strokeRect(xx, yy, 46, 60); } if (r() < .5) { c.fillStyle = '#fff'; c.fillRect(x + 30, gTop - 120, w - 70, 34); c.fillStyle = shade(col, -.4); c.fillRect(x + 40, gTop - 112, (w - 90) * .7, 18); } c.fillStyle = '#5a3a2a'; c.fillRect(x + w / 2 - 35, gTop - 120, 70, 120); x += w; } });
    add(1, (c, r) => { c.fillStyle = '#c9c4bb'; c.fillRect(X0, gTop, XW, H - gTop); c.strokeStyle = 'rgba(0,0,0,.12)'; c.lineWidth = 3; for (let x = X0; x < X0 + XW; x += 110) { c.beginPath(); c.moveTo(x, gTop); c.lineTo(x - 60, H - 90); c.stroke(); } c.fillStyle = '#8f8f8f'; c.fillRect(X0, H - 90, XW, 18); c.fillStyle = '#4a4a50'; c.fillRect(X0, H - 72, XW, 72); c.fillStyle = '#fff'; for (let x = X0; x < X0 + XW; x += 180) c.fillRect(x, H - 38, 90, 10);
      for (let i = 0; i < 4; i++) { const x = X0 + (i + .5) * XW / 4; c.fillStyle = '#3a3f4a'; c.fillRect(x - 6, gTop - 330, 12, 340); c.fillRect(x - 6, gTop - 330, 60, 10); c.fillStyle = night ? '#fff2a8' : '#e8e8e8'; ell(c, x + 52, gTop - 312, 16, 12); c.fill(); } });
  } else if (type === 'beach') {
    add(.4, (c, r) => { c.fillStyle = night ? '#173a6a' : '#2f8fd6'; c.fillRect(X0, H * .5, XW, H * .5); c.fillStyle = night ? '#1f4a7a' : '#62b6ee'; c.fillRect(X0, H * .5, XW, 14); c.fillStyle = night ? '#24345f' : '#7cc06a'; ell(c, W * .8, H * .5, 200, 40); c.fill(); });
    add(1, (c, r) => { const g = c.createLinearGradient(0, gTop - 60, 0, H); g.addColorStop(0, '#f6dc9c'); g.addColorStop(1, '#e8c477'); c.fillStyle = g; c.beginPath(); c.moveTo(X0, gTop - 40); for (let i = 0; i <= 30; i++) c.lineTo(X0 + XW * i / 30, gTop - 40 + Math.sin(i * .7) * 10); c.lineTo(X0 + XW, H); c.lineTo(X0, H); c.fill(); for (let i = 0; i < 14; i++) { c.fillStyle = ['#ff9fb2', '#fff', '#ffd23f'][i % 3]; ell(c, X0 + r() * XW, gTop + r() * (H - gTop), 9, 6); c.fill(); }
      const ux = W * .15, uy = GROUND + 10; c.strokeStyle = '#6b4a32'; c.lineWidth = 8; c.beginPath(); c.moveTo(ux, uy); c.lineTo(ux + 40, uy - 330); c.stroke(); for (let i = 0; i < 6; i++) { c.fillStyle = i % 2 ? '#fff' : '#e8344e'; c.beginPath(); c.moveTo(ux + 40, uy - 330); c.arc(ux + 40, uy - 330, 210, Math.PI + i * Math.PI / 6, Math.PI + (i + 1) * Math.PI / 6); c.fill(); } });
    add(.9, (c) => { const x = W * .82, y = gTop; c.strokeStyle = '#8a5a3a'; c.lineWidth = 26; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 60, y - 200, x + 20, y - 420); c.stroke(); c.fillStyle = '#3f9a3a'; for (let i = 0; i < 6; i++) { c.save(); c.translate(x + 20, y - 420); c.rotate(i * 1.05); ell(c, 120, 0, 130, 26, .3); c.fill(); c.restore(); } });
  } else if (type === 'space') {
    add(.05, (c, r) => { for (let i = 0; i < 260; i++) { c.fillStyle = `rgba(255,255,255,${.3 + r() * .7})`; ell(c, X0 + r() * XW, r() * H, r() * 2.4 + .5, r() * 2.4 + .5); c.fill(); } });
    add(.15, (c) => { const x = W * .75, y = H * .3; const g = c.createRadialGradient(x - 60, y - 60, 20, x, y, 190); g.addColorStop(0, '#ffcf8a'); g.addColorStop(1, '#d9673a'); c.fillStyle = g; ell(c, x, y, 180, 180); c.fill(); c.strokeStyle = 'rgba(255,230,190,.8)'; c.lineWidth = 16; ell(c, x, y, 300, 60, -.3); c.stroke(); c.fillStyle = '#8fd0ff'; ell(c, W * .2, H * .22, 60, 60); c.fill(); });
    add(.85, (c) => { const x = W * .15, y = gTop; c.fillStyle = '#eee'; c.strokeStyle = '#333'; c.lineWidth = 6; c.beginPath(); c.moveTo(x, y - 420); c.quadraticCurveTo(x + 90, y - 300, x + 70, y - 60); c.lineTo(x - 70, y - 60); c.quadraticCurveTo(x - 90, y - 300, x, y - 420); c.fill(); c.stroke(); c.fillStyle = '#7fd0ff'; ell(c, x, y - 260, 34, 34); c.fill(); c.stroke(); c.fillStyle = '#e8344e'; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(x + s * 70, y - 160); c.lineTo(x + s * 130, y); c.lineTo(x + s * 60, y - 60); c.fill(); c.stroke(); } });
    add(1, (c, r) => { c.fillStyle = '#9a9aa8'; c.beginPath(); c.moveTo(X0, gTop); for (let i = 0; i <= 40; i++) c.lineTo(X0 + XW * i / 40, gTop + Math.sin(i * .9) * 12); c.lineTo(X0 + XW, H); c.lineTo(X0, H); c.fill(); for (let i = 0; i < 18; i++) { const x = X0 + r() * XW, y = gTop + 30 + r() * (H - gTop - 40), s = 20 + r() * 50; c.fillStyle = '#7d7d8a'; ell(c, x, y, s, s * .3); c.fill(); c.fillStyle = '#b4b4c0'; ell(c, x, y - s * .06, s * .8, s * .2); c.fill(); } });
  }
  return { loc, layers: L, type, time, weather: loc.weather || (type === 'winter' ? 'snow' : 'none'), night, eve };
}

const layerCache = new Map();
function layerCanvas(locKey, i, layer) {
  const key = locKey + ':' + i; let cv = layerCache.get(key); if (cv) return cv;
  const p = layer.p, ext = p > 1 ? 1.2 : 1;
  cv = (typeof OffscreenCanvas !== 'undefined') ? new OffscreenCanvas(XW * ext | 0, H) : Object.assign(document.createElement('canvas'), { width: XW * ext | 0, height: H });
  const c = cv.getContext('2d'); c.translate(-X0, 0); layer.fn(c, rng(layer.seed));
  cv._x0 = X0; layerCache.set(key, cv); return cv;
}
MK.clearCache = () => layerCache.clear();

function drawSky(ctx, L, T) {
  const s = SKY[L.time] || SKY.day; if (L.type === 'space') { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#05051a'); g.addColorStop(1, '#1b1450'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); return; }
  if (L.type === 'room' || L.type === 'kitchen') { ctx.fillStyle = '#f7e3c4'; ctx.fillRect(0, 0, W, H); return; }
  const g = ctx.createLinearGradient(0, 0, 0, H * .7); g.addColorStop(0, L.weather === 'rain' ? '#7b8796' : s[0]); g.addColorStop(1, L.weather === 'rain' ? '#b9c2cc' : s[1]); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (L.night) { const r = rng(7); for (let i = 0; i < 120; i++) { ctx.fillStyle = `rgba(255,255,255,${.4 + .5 * Math.sin(T * 2 + i)})`; ell(ctx, r() * W, r() * H * .5, 1.8, 1.8); ctx.fill(); } ctx.fillStyle = '#fff6c8'; ell(ctx, W * .82, H * .15, 55, 55); ctx.fill(); ctx.fillStyle = 'rgba(255,246,200,.15)'; ell(ctx, W * .82, H * .15, 100, 100); ctx.fill(); }
  else if (L.weather !== 'rain') { ctx.fillStyle = L.eve ? '#ffcf7a' : '#fff3a0'; ell(ctx, W * .85, H * (L.eve ? .4 : .14), 70, 70); ctx.fill(); ctx.fillStyle = 'rgba(255,240,160,.25)'; ell(ctx, W * .85, H * (L.eve ? .4 : .14), 120, 120); ctx.fill(); }
}
function drawClouds(ctx, L, T, cam) {
  if (L.type === 'space' || L.type === 'room' || L.type === 'kitchen' || L.night) return;
  const r = rng(hash32(L.type + 'cl')); const col = L.weather === 'rain' ? 'rgba(150,160,175,.95)' : L.eve ? 'rgba(255,220,220,.9)' : 'rgba(255,255,255,.95)';
  for (let i = 0; i < 6; i++) { const x = ((r() * W * 1.4 + T * (8 + r() * 10) - cam.cx * .08) % (W * 1.4)) - W * .2, y = 70 + r() * 220; cloud(ctx, x, y, .8 + r() * .7, col); }
}
function drawWeather(ctx, L, T) {
  if (L.weather === 'rain') { ctx.strokeStyle = 'rgba(200,220,255,.55)'; ctx.lineWidth = 3; const r = rng(3); ctx.beginPath(); for (let i = 0; i < 260; i++) { const x = r() * W * 1.2, sp = 1400 + r() * 500, y = ((r() * H + T * sp) % (H + 60)) - 60; ctx.moveTo(x - y * .12, y); ctx.lineTo(x - y * .12 - 8, y + 34); } ctx.stroke(); }
  if (L.weather === 'snow') { ctx.fillStyle = 'rgba(255,255,255,.9)'; const r = rng(5); for (let i = 0; i < 220; i++) { const x = (r() * W + Math.sin(T + i) * 30) % W, sp = 50 + r() * 70, y = ((r() * H + T * sp) % (H + 20)) - 10, s = 2 + r() * 4; ell(ctx, x, y, s, s); ctx.fill(); } }
  if (L.type === 'beach') { /* блики на воде */ }
}

// ---------- сборка таймлайна ----------
const DUR = { water: 2.6, jump: .9, wave: 1.6, dance: 3, spin: .8, nod: .9, shake: 1, clap: 1.6, point: 1.4, think: 2.2, laugh: 1.8, scared: 1.4, fall: 1.0, sit: .6, stand: .6, sleep: .8, wake: .8, take: .6, give: 1.1, drop: .5, turn: .25, look: .25, bow: 1.0, cry: 2, surprise: .8,
  roll: 2.8, somersault: 1.1, lie: .6, hug: 1.8, scratch: 1.6, yawn: 2.0, stretch: 1.8, sneeze: 1.3, eat: 2.2, stomp: 1.3, crouch: .5, hide: .5, sing: 2.6, kick: 1.0, throw: 1.1, shout: 1.4,
  read: 2.4, peer: 2.2, dig: 2.6, knock: 1.4, push: 1.8, pull: 1.8, drink: 1.8, paint: 2.4, write: 2.4, play: 2.8, sniff: 1.6, listen: 2.0, cheer: 1.8, lookaround: 2.4, shrug: 1.2, ride: 7.4, puff: 2.6, release: 2.4, inflate: 2.6 };   /* 03.12.2026: puff — выдох; на морозе изо рта облачко пара (multik-3d.js → fxFor) */   /* 25.11.2026: ride — забирается на горку с санками, садится, съезжает и встаёт (multik-3d.js → rideOf) */
/** 25.11.2026: зимняя горка (место winter, variant 'hill') и катание на санках (действие ride). Метры сцены (x −5…5 — сцена героев, z — к зрителю).
    Горка слева позади компании: вершина T, низ склона B. У каждого героя своя дорожка (сдвиг вбок), его санки ждут наверху, после катания остаются внизу слева (R). */
const HILL = { T: [-6.0, -6.4], B: [-4.9, -1.6], h: 2.0 }, RIDES = new WeakMap();   /* RIDES: сцена (её C) → кто когда по какой дорожке едет */
MK.HILL = HILL;
MK.ride = { RUN: 3.2, SIT: .7, GO: 2.5, STOP: .45, UP: .75, CLEAR: .12,   /* CLEAR — после катания отойти от места остановки хотя бы на столько (доля ширины сцены); 0 — стоять, где остановился (как до 28.11.2026) */
  geo(id, x, trk) { const tx = HILL.B[0] - HILL.T[0], tz = HILL.B[1] - HILL.T[1], L = Math.hypot(tx, tz), ux = tx / L, uz = tz / L, nx = uz, nz = -ux, off = trk != null ? trk : ((MK.hash32('tr' + id) >>> 0) % 3 - 1) * .8;   /* trk — дорожка (сдвиг вбок, м): кто едет одновременно — на разных */
    const T0 = [HILL.T[0] + nx * off, HILL.T[1] + nz * off], B0 = [HILL.B[0] + nx * off, HILL.B[1] + nz * off], R = [B0[0] + ux * .6 - .35, 0], rx = (x - .5) * 10, G = [rx, -1.9];
    const climb = Math.hypot(G[0] - rx, G[1]) + Math.hypot(T0[0] - G[0], T0[1] - G[1]); return { L, ux, uz, T0, B0, R, G, climb, tc: climb / MK.ride.RUN, xe: (R[0] + .55) / 10 + .5 }; },
  dur(id, x, trk) { const g = MK.ride.geo(id, x, trk), r = MK.ride; return g.tc + r.SIT + r.GO + r.STOP + r.UP; } };
// 04.12.2026 (Михаил: «с горки скатывают санки, на санки внутрь заехали»): кто ехал по одному, ехал по одной дорожке и съезжал в санки, лежащие внизу. Теперь у каждого героя своя дорожка картинки (lane): свои санки наверху, свой спуск, свои санки внизу.
// Время катания (trk, MK.ride.dur) — как раньше, поэтому реплики и дубляж не сдвигаются; меняется только картинка.
MK.ride.LANES = [0, .8, -.8, 1.6, -1.6]; MK.ride.lane = id => MK.ride.LANES[(parseInt(String(id).replace(/\D/g, ''), 10) || 0) % 5];
const MOVES = { walk: .2, run: .42, enter: .2, exit: .2, crawl: .1, sneak: .11 };
/** Возгласы голосом персонажа при действиях */
const VOCAL = { cheer: 'Ура-а!', knock: 'Тук-тук!', sniff: 'Хм-м…', shrug: 'Хм.', laugh: 'Ха-ха-ха-ха!', scared: 'Ой-ой!', surprise: 'Ого!', fall: 'Ай!', sneeze: 'Апчхи!', cry: 'Уа-а-а!', yawn: 'А-а-а-ах.', sing: 'Ля-ля-ля-ля!', somersault: 'Хоп!', stomp: 'Хм!' };
MK.VOCAL = VOCAL;
const AUTO_SFX = { jump: 'boing', fall: 'thud', spin: 'whoosh', take: 'pop', give: 'pop', clap: 'clap', surprise: 'ding', somersault: 'whoosh', stomp: 'thud', kick: 'kick', throw: 'whoosh', roll: 'rustle', eat: 'chomp', crouch: 'step', hide: 'step', release: 'whoosh', inflate: 'whoosh' };
const OFF = .14;
MK.ACTIONS = Object.keys(DUR).concat(Object.keys(MOVES), ['say']);

function estSpeech(text) { return .35 + text.length * .062; }

// ---------- голоса персонажей (мультяшная обработка) ----------
// k — во сколько раз ускоряем запись (выше k — выше и «мультяшнее» голос, тембр меняется, а не только высота)
MK.VOICE_FX = {
  natural: { name: 'Обычный', k: 1, tone: 'none', rev: 0 },
  soft:    { name: 'Мягкий', k: 1.12, tone: 'soft', rev: .14 },
  cartoon: { name: 'Мультяшный', k: 1.22, tone: 'warm', rev: .1 },
  fluffy:  { name: 'Пушистый малыш', k: 1.32, tone: 'soft', rev: .1 },
  squeaky: { name: 'Писклявый (мышонок)', k: 1.48, tone: 'bright', rev: .06 },
  deep:    { name: 'Глубокий (медведь)', k: .86, tone: 'warm', rev: .12 },
  fairy:   { name: 'Сказочный (рассказчик)', k: 1.04, tone: 'soft', rev: .3 },
  sly:     { name: 'Хитрый (лис)', k: 1.15, tone: 'warm', rev: .12 },
  princess:{ name: 'Принцесса', k: 1.2, tone: 'soft', rev: .22 },
  baby:    { name: 'Малыш', k: 1.6, tone: 'soft', rev: .05 },
  chipmunk:{ name: 'Бурундук', k: 1.72, tone: 'bright', rev: .04 },
  wizard:  { name: 'Волшебник', k: .92, tone: 'warm', rev: .28, vib: .018, vibHz: 5.5 },
  giant:   { name: 'Великан', k: .76, tone: 'warm', rev: .35 },
  monster: { name: 'Монстр', k: .7, tone: 'warm', rev: .15, dist: .4 },
  dragon:  { name: 'Дракон', k: .8, tone: 'warm', rev: .22, dist: .25 },
  pirate:  { name: 'Пират (хриплый)', k: .9, tone: 'warm', rev: .08, dist: .15 },
  robot:   { name: 'Робот', k: 1.0, tone: 'bright', rev: .05, ring: 55, dist: .15 },
  alien:   { name: 'Инопланетянин', k: 1.28, tone: 'bright', rev: .12, ring: 95, vib: .03, vibHz: 8 },
  ghost:   { name: 'Привидение', k: 1.0, tone: 'soft', rev: .6, vib: .02, vibHz: 5, trem: .45, tremHz: 6 },
  echo:    { name: 'Эхо (пещера)', k: 1.0, tone: 'none', rev: .75 },
};
MK.defaultFx = spec => !spec ? 'fairy' : spec.kind === 'human' ? (spec.age === 'kid' ? 'soft' : 'natural') : ({ mouse: 'squeaky', bear: 'deep', rabbit: 'fluffy', fox: 'sly', chick: 'chipmunk', owl: 'wizard', dragon: 'dragon', robot: 'robot', elephant: 'giant', lion: 'deep', wolf: 'pirate', squirrel: 'chipmunk', frog: 'cartoon' }[spec.kind] || 'cartoon');
/** Голос рассказчика: «Альбина» с сервера (по умолчанию) или голос iPhone. */
MK.NARRATOR_VOICES = { albina: { name: 'Нейроголос в телефоне (Silero)', server: true }, iphone: { name: 'Голос iPhone', server: false } };
/** Нейроголоса Silero v5 (MIT) — считаются прямо в телефоне. */
MK.NEURAL_SPEAKERS = { ru_albina: 'Альбина', ru_zinaida: 'Зинаида', ru_ekaterina: 'Екатерина', ru_vika: 'Вика', ru_karina: 'Карина', ru_oksana: 'Оксана', ru_aigul: 'Айгуль', ru_alexandr: 'Александр', ru_eduard: 'Эдуард', ru_dmitriy: 'Дмитрий', ru_igor: 'Игорь', ru_roman: 'Роман', ru_bogdan: 'Богдан', ru_marat: 'Марат' };
MK.TTS_URL = 'http://89.126.192.214:8095/tts';
/** Нейроголоса героев (считаются в телефоне). xenia — голос Барсика по умолчанию (Silero v5_6_ru, тон ×1,12 и темп ×0,9286 после — как утвердили). */
MK.HERO_NEURAL = { xenia: { name: 'Нейроголос Барсика (xenia)', model: 'xenia', speaker: 'xenia', shift: 1.12, tempo: 0.9286 } };
MK.HERO_NEURAL_DEFAULT = { 'барсик': 'xenia' };
/** Смех героя: 'voice' — своим голосом (Барсик — тем же нейроголосом Ксюши-xenia, что и говорит; герои с голосом iPhone — смех из слогов своего голоса, как было раньше),
    иначе id записи из банка (multik-laugh.js). Выбор в «🎙 Голос» (c.laughId) важнее; Рон по умолчанию — M4 из банка (bank.json → heroes). */
MK.LAUGH_DEFAULT = { 'барсик': 'voice', 'пик': 'voice' };
MK.laughPick = (lib, who) => { const c = lib && lib.characters && lib.characters[who]; if (!c) return ''; if (c.laughId) return c.laughId; return MK.LAUGH_DEFAULT[String((c.spec && c.spec.name) || '').trim().toLowerCase()] || ''; };
const HERO_LAUGH = { full: ['Ха-ха-ха!', 'Ах-ха-ха-ха!', 'Ха-ха-ха-ха!'], short: ['Ха-ха!', 'Ах-ха-ха!', 'Ха-ха!'] };
/** БАРС-озвучка (multik-bars-golos.js): управляемый нейроголос. Барсик и Пик говорят как раньше: у Барсика утверждённый голос (xenia), у Пика — голос iPhone.
    Паспорт голоса героя: c.golos = { speaker, model, P — тон, F — тембр, T — темп, R — живость } (выбирается на пробах) или 'off'.
    lib.settings.bars = { oldLaugh: true } — смеяться по-старому (нейроголос читает «ха-ха-ха» по слогам). c.laughTpl — какой настоящий смех берётся за образец ритма. */
MK.barsOn = () => typeof BARSGolos !== 'undefined' && !!BARSGolos.render;
/** БАРС-речь (multik-bars-rech.js) подключена: «все/всё» и пары «е/ё» для нейроголосов решает грамматика в странице голоса, а не подготовка текста здесь. */
MK.rechOn = () => typeof BARSRech !== 'undefined' && !!BARSRech.rule;
/** Ставит ли автор серии букву «ё» (три и больше на все реплики). Если да — слова через «е» читаются как написаны: «все» — это «все», а не «всё». */
MK.usesYo = lines => { let n = 0; for (const l of lines || []) { const m = String((l && (l.src || l.text)) || '').match(/ё/gi); if (m) n += m.length; if (n >= 3) return true; } return false; };
MK.barsPassport = (lib, who) => { const c = lib && lib.characters && lib.characters[who]; if (!c || !MK.barsOn()) return null; const g = c.golos; return g && g !== 'off' && g.speaker ? g : null; };
MK.barsLaugh = lib => MK.barsOn() && !!(((lib && lib.settings) || {}).bars || {}).laugh;   // новый смех (в ритме настоящего) — только когда Михаил выберет образец: lib.settings.bars.laugh = true. Пока смех прежний.
/** БАРС-актёр: голос играет эмоцию реплики (испуг, радость, крик, «шёпотом» — тихий мягкий голос). Утверждено на слух 10.11.2026, включено; выключить — lib.settings.bars.act = false.
    → имя рисунка из BARSGolos.ACT или null. Подача из ремарки («шёпотом», «кричит») важнее эмоции.
    «(смеясь)» на слух не показывали — реплика со смехом читается как раньше, пока не включён новый смех (bars.laugh). */
MK.barsAct = (lib, step) => { const bs = ((lib && lib.settings) || {}).bars || {}; if (!MK.barsOn() || bs.act === false || !step || !step.say) return null; const n = step.whisper ? 'whisper' : (step.manner || step.emotion); if (n === 'laugh' && !bs.laugh) return null; return n && BARSGolos.ACT[n] ? n : null; };
const actFx = an => { const l = an && BARSGolos.ACT[an].fx && BARSGolos.ACT[an].fx.level; return Object.assign({ id: 'natural' }, MK.VOICE_FX.natural, l ? { level: l } : null); };
MK.heroNeural = (lib, who) => { const c = lib && lib.characters && lib.characters[who]; if (!c) return null; const v = c.neural; if (v === 'off') return null; if (v && MK.HERO_NEURAL[v]) return MK.HERO_NEURAL[v];
  const nm = String((c.spec && c.spec.name) || '').trim().toLowerCase(); const d = MK.HERO_NEURAL_DEFAULT[nm]; return d && (!c.spec.kind || c.spec.kind === 'cat') ? MK.HERO_NEURAL[d] : null; };
/** Настройки рассказчика: голос, темп, тон, мягкость. */
MK.narratorCfg = lib => { const st = (lib && lib.settings) || {}, n = st.narrator || {}; const voice = n.voice || st.narratorVoice || 'albina';
  return { voice, speaker: MK.NEURAL_SPEAKERS[n.speaker] ? n.speaker : 'ru_albina', rate: Math.min(2, Math.max(.5, +n.rate || 1)), pitch: Math.min(1.5, Math.max(.6, +n.pitch || 1)), soft: n.soft !== false }; /* темп и тон — в разумных пределах */ };
MK.narratorVoice = lib => { const c = MK.narratorCfg(lib), v = MK.NARRATOR_VOICES[c.voice] || MK.NARRATOR_VOICES.iphone; return Object.assign({}, v, c.voice === 'albina' ? { speaker: c.speaker, soft: c.soft, rate: c.rate, pitch: c.pitch } : {}); };
MK.fxFor = function (lib, who) {
  const c = lib.characters && lib.characters[who];
  const id = who === 'Р' ? ((lib.narratorFx && lib.narratorFx.preset) || 'fairy') : ((c && c.fx && c.fx.preset) || MK.defaultFx(c && c.spec));
  const p = Object.assign({ id }, MK.VOICE_FX[id] || MK.VOICE_FX.natural);
  const own = who === 'Р' ? lib.narratorFx : c && c.fx;
  if (own && own.k) p.k = own.k; if (own && own.voiceId) p.voiceId = own.voiceId;
  return p;
};
/** Голос для синтеза с учётом эффекта: говорим медленнее и ниже, потом ускоряем — получается мультяшный тембр с нормальной скоростью. */
MK.synthVoice = function (voice, fx, voiceId) {
  const v = Object.assign({}, voice || {}); const k = fx.k || 1;
  v.rate = Math.round(clamp((v.rate || .5) / Math.pow(k, .9), .3, .62) * 1000) / 1000;
  v.pitch = Math.round(clamp((v.pitch || 1) / Math.pow(k, .75), .5, 2) * 1000) / 1000;
  const id = fx.voiceId || voiceId; if (id) v.id = id; return v;
};
/** Обработка записи: ускорение (тембр), мягкость/тепло, лёгкое эхо. → AudioBuffer */
MK.voiceFx = async function (buf, fx) {
  const k = fx.k || 1, sr = buf.sampleRate, tail = fx.rev ? .5 : .05;
  const ac = new OfflineAudioContext(1, Math.ceil((buf.duration / k + tail) * sr), sr);
  const src = ac.createBufferSource(); src.buffer = buf; src.playbackRate.value = k;
  if (fx.vib) { const lfo = ac.createOscillator(), lg = ac.createGain(); lfo.frequency.value = fx.vibHz || 5; lg.gain.value = k * fx.vib; lfo.connect(lg); lg.connect(src.playbackRate); lfo.start(0); }
  let node = src;
  const add = n => { node.connect(n); node = n; };
  const hp = ac.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = k < 1 ? 60 : 110; add(hp);
  if (fx.tone === 'soft') { const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 4200; lp.Q.value = .5; add(lp); const ls = ac.createBiquadFilter(); ls.type = 'lowshelf'; ls.frequency.value = 300; ls.gain.value = 3; add(ls); const pk = ac.createBiquadFilter(); pk.type = 'peaking'; pk.frequency.value = 3000; pk.gain.value = -3; add(pk); }
  if (fx.tone === 'warm') { const ls = ac.createBiquadFilter(); ls.type = 'lowshelf'; ls.frequency.value = 250; ls.gain.value = 4; add(ls); const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 6000; add(lp); const pk = ac.createBiquadFilter(); pk.type = 'peaking'; pk.frequency.value = 2500; pk.gain.value = -2; add(pk); }
  if (fx.tone === 'bright') { const hs = ac.createBiquadFilter(); hs.type = 'highshelf'; hs.frequency.value = 3500; hs.gain.value = 2; add(hs); const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 7000; add(lp); }
  if (fx.dist) { const ws = ac.createWaveShaper(), n = 1024, cv = new Float32Array(n), a = 1 + fx.dist * 18; for (let i = 0; i < n; i++) { const x = i / (n - 1) * 2 - 1; cv[i] = Math.tanh(x * a) / Math.tanh(a); } ws.curve = cv; add(ws); const lp2 = ac.createBiquadFilter(); lp2.type = 'lowpass'; lp2.frequency.value = 5000; add(lp2); }
  if (fx.ring) { const rg = ac.createGain(); rg.gain.value = 0; const osc = ac.createOscillator(); osc.frequency.value = fx.ring; osc.connect(rg.gain); osc.start(0); const dry = ac.createGain(); dry.gain.value = .45; const mix = ac.createGain(); node.connect(rg); node.connect(dry); rg.connect(mix); dry.connect(mix); node = mix; }
  if (fx.trem) { const tg = ac.createGain(); tg.gain.value = 1 - fx.trem / 2; const lfo = ac.createOscillator(), lg = ac.createGain(); lfo.frequency.value = fx.tremHz || 6; lg.gain.value = fx.trem / 2; lfo.connect(lg); lg.connect(tg.gain); lfo.start(0); add(tg); }
  const comp = ac.createDynamicsCompressor(); comp.threshold.value = -20; comp.ratio.value = 3; comp.attack.value = .005; comp.release.value = .15; add(comp);
  node.connect(ac.destination);
  if (fx.rev) { const cv = ac.createConvolver(); cv.buffer = roomIR(ac, .55); const g = ac.createGain(); g.gain.value = fx.rev; node.connect(cv); cv.connect(g); g.connect(ac.destination); }
  src.start(0);
  const out = await ac.startRendering();
  // обрезаем тишину в конце
  const d = out.getChannelData(0); let end = d.length - 1; while (end > 0 && Math.abs(d[end]) < .002) end--;
  const len = Math.min(d.length, end + Math.round(sr * .08));
  { // ровная громкость у всех героев: громкость по звучащим местам (не по паузам), без перегруза
    const w = Math.round(sr * .02); let se = 0, n = 0, pk = 0; for (let i = 0; i + w <= len; i += w) { let e = 0; for (let j = i; j < i + w; j++) e += d[j] * d[j]; e = Math.sqrt(e / w); if (e > .01) { se += e * e; n++; } }
    for (let i = 0; i < len; i++) pk = Math.max(pk, Math.abs(d[i])); if (n > 3 && pk > 0) { const g = Math.min(Math.min(.12 / Math.sqrt(se / n), .95 / pk, 4) * (fx.level || 1), .98 / pk); for (let i = 0; i < len; i++) d[i] *= g; } }   // fx.level — шёпот тише, крик громче обычной реплики (БАРС-актёр)
  const res = new AudioBuffer({ length: Math.max(1, len), numberOfChannels: 1, sampleRate: sr }); res.copyToChannel(d.subarray(0, len), 0); return res;
};
function roomIR(ac, sec) { const n = Math.floor(ac.sampleRate * sec), b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0), r = rng(42); for (let i = 0; i < n; i++) d[i] = (r() * 2 - 1) * Math.pow(1 - i / n, 3) * .6; return b; }
MK.roomIR = roomIR; MK._rng = rng; MK._noise = (ac) => noise(ac); MK._tone = tone; MK._noiseHit = noiseHit; MK._kick = kick; MK._snare = snare; MK._hat = hat;

/** Убирает из реплики всё, что iPhone прочитал бы вслух как мусор («backslash», «звёздочка», латинские обрывки). */
MK.cleanSpeech = function (text) {
  const removed = [];
  let t = String(text || '');
  t = t.replace(/\\[ntr]/g, m => (removed.push(m), ' '));
  t = t.replace(/\+([аеёиоуыэюяАЕЁИОУЫЭЮЯ])/g, '$1\u0301'); // «з+амок» — ударение
  t = t.replace(/[\\\/*_#`~|<>{}\[\]^=+@$%&]/g, m => (removed.push(m), ' '));
  t = t.replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}\u{200D}]/gu, m => (removed.push(m), ''));
  t = t.replace(/(^|[^A-Za-zА-Яа-яЁё])([A-Za-z][A-Za-z']*)(?=$|[^A-Za-zА-Яа-яЁё])/g, (m, a, w) => { if (/^(OK|ok|Ok)$/.test(w)) return a + 'окей'; removed.push(w); return a + ' '; });
  t = t.replace(/\(\s*\)/g, ' ').replace(/\s+([,.!?…])/g, '$1').replace(/([,.!?…]){3,}/g, '$1').replace(/\s{2,}/g, ' ').trim();
  return { text: t, removed };
};
// «Ха-ха!», «Хи-хи», «Ахаха» в начале/конце реплики iPhone читал бы словами — вырезаем и заменяем настоящим смехом
const LAUGH_W = '(?:а?(?:[хx][аиеоэ]-?){2,}[хx]?)(?![а-яё])';
const LAUGH_HEAD = new RegExp('^\\s*(?:' + LAUGH_W + '[!.,…\\s-]*)+', 'i'), LAUGH_TAIL = new RegExp('[\\s,.!…-]*(?:' + LAUGH_W + '[!.,…\\s-]*)+$', 'i');
function laughParts(step) { if (!step.say || !step.who || step.who === 'Р') return { pre: false, post: false, text: step.say };
  let t = String(step.say), pre = step.emotion === 'laugh', post = false;
  if (LAUGH_HEAD.test(t)) { t = t.replace(LAUGH_HEAD, ''); pre = true; } if (LAUGH_TAIL.test(t) && t.replace(LAUGH_TAIL, '').trim()) { t = t.replace(LAUGH_TAIL, '').replace(/[,\s-]+$/, ''); if (!/[.!?…]$/.test(t)) t += '!'; post = !pre; }
  t = t.replace(/^[\s,.!…-]+/, '').trim(); if (t) t = t[0].toUpperCase() + t.slice(1); return { pre, post, text: t }; }
MK.laughParts = laughParts;
/** Что озвучивается в этом шаге: реплика или возглас при действии (смех, «Ой!», «Апчхи!»). */
function stepVoiceText(step) {
  if (step.say) return MK.cleanSpeech(laughParts(step).text).text;
  if (step.voice === false || !step.who || step.who === 'Р') return '';
  if (step.vocal) return MK.cleanSpeech(step.vocal).text;
  if (step.do && VOCAL[step.do]) return VOCAL[step.do];
  if (step.emotion === 'laugh' && (step.do === 'roll' || step.do === 'dance' || step.do === 'jump')) return VOCAL.laugh;
  return '';
}
MK.stepVoiceText = stepVoiceText;
// возгласы, которые не читает робот-диктор, а издаёт сам голос героя (синтез смеха, плача, зевка, чиха, пения)
const VOCAL_SYNTH = { laugh: 'laugh', cry: 'cry', yawn: 'yawn', sneeze: 'sneeze', sing: 'sing' };
function stepVocalKind(step) { if (step.say || step.vocal || step.voice === false || !step.who || step.who === 'Р') return null;
  if (step.do && VOCAL_SYNTH[step.do]) return VOCAL_SYNTH[step.do]; if (step.emotion === 'laugh' && (step.do === 'roll' || step.do === 'dance' || step.do === 'jump')) return 'laugh'; return null; }
MK.stepVocalKind = stepVocalKind;
const PROSODY = { happy: [1.08, 1.05], laugh: [1.1, 1.06], sad: [.91, .88], cry: [.95, .86], angry: [.95, 1.08], surprised: [1.14, 1], scared: [1.1, 1.12], sleepy: [.9, .8], love: [1.04, .92], shy: [1.03, .88] };
// смех героя перед/после реплики и «ЗВУК: смех» — настоящий смех голосом (не синтезатор)
const MYSTERY = { base: 'female', pitch: 1.28, rate: .5 };
function laughLine(ep, lib, who, vi, short, evil) { if (who === '?') { const fx = Object.assign({ id: 'fairy' }, MK.VOICE_FX.fairy), v = MK.synthVoice(MYSTERY, fx); const variant = vi % 3;
    // смех за кадром («ЗВУК: смех за кадром», «Слышен смех»): живой смех из банка (MKLaugh.idFor), жуткое хихиканье — только «ЗВУК: зловещий смех» (evil)
    return { key: hash32(canon(v) + '|fairy|laugh-' + (evil ? 'evil' : 'off2') + variant).toString(36), who: '?', text: evil ? 'Хи-хи-хи!' : 'Ха-ха-ха!', voice: v, fx, synth: 'laugh', age: 'kid', variant, seed: 3, horror: !!evil }; }
  return lineFor(ep, lib, who, VOCAL.laugh, { who, do: 'laugh', short }, vi); }
MK.laughLine = laughLine; MK.lineFor = (...a) => lineFor(...a);
function lineFor(ep, lib, who, text, step, vi) {
  const ch = who === 'Р' ? { voice: (ep.narrator && ep.narrator.voice) || lib.narrator || { base: 'male', pitch: 1, rate: .47 } } : (lib.characters[who] && lib.characters[who].spec);
  if (!ch || !text) return null;
  const fx = MK.fxFor(lib, who); const v = MK.synthVoice(ch.voice, fx, lib.characters[who] && lib.characters[who].voiceId);
  const synth = step ? stepVocalKind(step) : null;
  const pr = step && step.say && PROSODY[step.emotion]; if (pr) { v.pitch = Math.round(clamp(v.pitch * pr[0], .5, 2) * 1000) / 1000; v.rate = Math.round(clamp(v.rate * pr[1], .3, .62) * 1000) / 1000; }
  const lex = lib.lexicon || {}, mode = (lib.settings && lib.settings.stressMode) || 'ipa';
  let say = text; if (!synth && MK.prepSpeech) { const ps = MK.prepSpeech(text, lex, mode); say = ps.text; if (ps.ipa.length) v.ipa = ps.ipa; }
  const age = ch.age || (who === 'Р' ? 'adult' : 'kid');
  const variant = synth ? (vi || 0) % 3 : 0;
  const short = !!(synth && step && step.short);
  const seed = hash32(String(who) + (ch.name || ''));
  const nv = who === 'Р' && !synth ? MK.narratorVoice(lib) : null;
  const hn = who !== 'Р' && !synth ? MK.heroNeural(lib, who) : null;
  // «laugh» в паспорте голоса героя (c.golos.laugh = образец из BARSGolos.LAUGHS) — этот герой смеётся своим нейроголосом, даже когда общий новый смех выключен; смех, выбранный в «🎙 Голос» (c.laughId), важнее
  const ownLaugh = synth === 'laugh' && who !== 'Р' && !(lib.characters[who] || {}).laughId && !!(MK.barsPassport(lib, who) || {}).laugh;
  if (synth === 'laugh' && who !== 'Р' && !(lib.characters[who] || {}).laugh && (ownLaugh || MK.laughPick(lib, who) === 'voice')) { const hl = MK.heroNeural(lib, who); // смех тем же нейроголосом, что и речь
    const bp0 = MK.barsPassport(lib, who);
    if ((hl || bp0) && (ownLaugh || MK.barsLaugh(lib))) { // БАРС-озвучка: тот же голос, но каждый «ха» ложится на ритм и мелодию настоящего смеха
      const V = hl ? { speaker: hl.speaker, model: hl.model, F: hl.shift || 1, P: hl.shift || 1 } : bp0, c0 = lib.characters[who] || {}, big = (V.P || 1) < .9;
      const tpl = c0.laughTpl || V.laugh || BARSGolos.laughFor(ch.name, big ? 'belly' : (V.P || 1) > 1.3 ? 'giggle' : 'laugh', variant), n = BARSGolos.LAUGHS[tpl] ? BARSGolos.LAUGHS[tpl].t.length : 10;
      const bars = { kind: 'laugh', tpl, F: V.F || 1, P: V.P || 1, seed: String(who) + variant }; if (short) bars.short = true; else bars.n = Math.min(12, n); if (V.vow) bars.vow = V.vow; if (big) bars.lift = 2;
      const fb = { key: hash32(canon(v) + '|' + fx.id + fx.k + '|' + say + '|laugh' + age + variant + (short ? 's' : '')).toString(36), text: say, voice: v, fx, synth: 'laugh' };
      return { key: hash32('bl1|' + (V.model || '') + '|' + V.speaker + '|' + JSON.stringify(bars)).toString(36), who, text: 'Ха-ха-ха!', voice: v, fx: Object.assign({ id: 'natural' }, MK.VOICE_FX.natural), synth: null, age, variant, short, seed,
        srv: { text: 'ха-ха-ха', speaker: V.speaker, model: V.model || '', bars, local: true }, fb: { fx }, laughFb: fb, src: 'Ха-ха-ха!' }; }
    if (hl) { const lt = (short ? HERO_LAUGH.short : HERO_LAUGH.full)[variant] || 'Ха-ха-ха!', rate = 1.06, pitch = 1.06;
      const fb = { key: hash32(canon(v) + '|' + fx.id + fx.k + '|' + say + '|laugh' + age + variant + (short ? 's' : '')).toString(36), text: say, voice: v, fx, synth: 'laugh' };
      return { key: hash32('hl1|' + hl.model + '|' + hl.speaker + '|' + hl.shift + '|' + rate + '|' + pitch + '|' + lt).toString(36), who, text: lt, voice: v, fx: Object.assign({ id: 'natural' }, MK.VOICE_FX.natural), synth: null, age, variant, short, seed,
        srv: { text: lt, speaker: hl.speaker, model: hl.model, shift: hl.shift, tempo: hl.tempo, rate, pitch, local: true }, fb: { fx }, laughFb: fb, src: lt }; } }
  if (hn && MK.prepSpeech) { // герой с нейроголосом (Барсик — xenia): считается в телефоне; не вышло — его голос iPhone (fb)
    const marked = MK.prepSpeech(text, lex, 'acute', MK.rechOn()).text.replace(/([аеёиоуыэюяАЕЁИОУЫЭЮЯ])\u0301/g, '+$1');
    const pe = step && step.say && PROSODY[step.emotion], rate = pe ? Math.round(clamp(pe[1], .88, 1.15) * 100) / 100 : 1, pitch = pe ? Math.round(clamp(pe[0], .92, 1.12) * 100) / 100 : 1;
    const bsnd = !!(((lib && lib.settings) || {}).bars || {}).sounds, bstr = MK.barsOn() && /([аеёиоуыэюя])(?:-\1)+/i.test(text);   // протяжное слово: «Ура-а-а!», «Не-е-ет!»
    const an = bstr ? null : MK.barsAct(lib, step);   // протяжное слово звучит ровно как в одобренной пробе («Ура-а-а» — «хорошо получилось»): игра эмоции поверх него поднимала голос ещё на 4–5 полутонов
    const bneed = bstr || (bsnd && MK.barsOn() && BARSGolos.needs(text));   // звуки голосом («Мяу!» — мяуканьем) — только по настройке bars.sounds, пока не утверждены
    if (MK.barsOn() && (an || bneed)) { // «Ура-а-а!» и реплики с игрой эмоции — тем же голосом, но через БАРС-озвучку (обычные реплики идут как раньше)
      const bars = { F: hn.shift || 1, P: hn.shift || 1, T: Math.round((hn.shift || 1) * (hn.tempo || 1) * 1000) / 1000 }, r2 = an || bstr ? 1 : rate, p2 = an || bstr ? 1 : pitch; if (an) bars.emo = an; if (!bsnd) bars.sounds = false;   // с игрой эмоции и с протяжным словом прежний сдвиг «выше-быстрее» не нужен
      return { key: hash32('hb1|' + hn.model + '|' + hn.speaker + '|' + JSON.stringify(bars) + '|' + r2 + '|' + p2 + '|' + marked).toString(36), who, text: say, voice: v, fx: actFx(an), synth: null, age, variant: 0, short: false, seed,
        srv: { text: marked, speaker: hn.speaker, model: hn.model, bars, rate: r2, pitch: p2, local: true }, fb: { fx }, src: text }; }
    return { key: hash32('hn1|' + hn.model + '|' + hn.speaker + '|' + hn.shift + '|' + rate + '|' + pitch + '|' + marked).toString(36), who, text: say, voice: v, fx: Object.assign({ id: 'natural' }, MK.VOICE_FX.natural), synth: null, age, variant: 0, short: false, seed,
      srv: { text: marked, speaker: hn.speaker, model: hn.model, shift: hn.shift, tempo: hn.tempo, rate, pitch, local: true }, fb: { fx }, src: text }; }
  const bp = who !== 'Р' && !synth && !hn ? MK.barsPassport(lib, who) : null;
  if (bp && MK.prepSpeech) { // БАРС-озвучка: герой с паспортом голоса — нейроголос в телефоне (тон и тембр раздельно, живость, эмоции); не вышло — его голос iPhone (fb)
    const marked = MK.prepSpeech(text, lex, 'acute', MK.rechOn()).text.replace(/([аеёиоуыэюяАЕЁИОУЫЭЮЯ])\u0301/g, '+$1');
    const bars = { P: bp.P || 1, F: bp.F || 1, T: bp.T || 1, R: bp.R || 1 }, an = MK.barsAct(lib, step); if (bp.pause) bars.pause = bp.pause; if (bp.gap) bars.gap = bp.gap; if (bp.vend) bars.vend = bp.vend; if (bp.udar) bars.udar = bp.udar; if (bp.udarP != null) bars.udarP = bp.udarP; if (bp.qrise) bars.qrise = bp.qrise;
    if (an) bars.emo = an; else if (step && step.say && step.emotion && BARSGolos.EMO[step.emotion]) { bars.emo = step.emotion; bars.act = false; }   // игра эмоции (если включена) или прежний сдвиг тона и темпа
    return { key: hash32('bg1|' + (bp.model || '') + '|' + bp.speaker + '|' + JSON.stringify(bars) + '|' + marked).toString(36), who, text: say, voice: v, fx: actFx(an), synth: null, age, variant: 0, short: false, seed,
      srv: { text: marked, speaker: bp.speaker, model: bp.model || '', bars, local: true }, fb: { fx }, src: text }; }
  if (nv && nv.server && MK.prepSpeech) { // рассказчик — нейроголос со своего сервера (Альбина); нет связи — голос iPhone (fb)
    const marked = MK.prepSpeech(text, lex, 'acute', MK.rechOn()).text.replace(/([аеёиоуыэюяАЕЁИОУЫЭЮЯ])\u0301/g, '+$1');
    return { key: hash32('nv2|' + nv.speaker + '|' + (nv.soft ? 's' : '') + nv.rate + '|' + nv.pitch + '|' + marked).toString(36), who, text: say, voice: v, fx: Object.assign({ id: 'natural' }, MK.VOICE_FX.natural), synth: null, age, variant: 0, short: false, seed,
      srv: { text: marked, speaker: nv.speaker, soft: nv.soft, rate: nv.rate, pitch: nv.pitch }, fb: { fx }, src: text }; }
  return { key: hash32(canon(v) + '|' + fx.id + fx.k + '|' + say + (synth ? '|' + synth + age + variant + (short ? 's' : '') : '')).toString(36), who, text: say, voice: v, fx, synth, age, variant, short, seed, src: text };
}

/** Список всех реплик эпизода (для озвучки до сборки). */
MK.collectLines = function (ep, lib) {
  const out = [];
  let vi = 0;
  for (const sc of ep.scenes || []) for (const st of sc.steps || []) {
    if (st.sfx === 'laugh' || st.sfx === 'laughEvil') out.push(laughLine(ep, lib, '?', vi++, false, st.sfx === 'laughEvil'));
    const lp = laughParts(st), hasT = !!stepVoiceText(st); if (lp.pre) { const l = laughLine(ep, lib, st.who, vi++, hasT); if (l) out.push(l); }
    const text = stepVoiceText(st); if (text) { const ln = lineFor(ep, lib, st.who || 'Р', text, st, stepVocalKind(st) ? vi++ : 0); if (ln) out.push(ln); }
    if (lp.post) { const l = laughLine(ep, lib, st.who, vi++, true); if (l) out.push(l); }
  }
  const sl = subLine(ep, lib); if (sl) out.push(sl);   // «Понравился мультик? …» на последней заставке
  return out;
};

/** Подписка на канал (Настройки → «Подписка на канал»). У роликов «для детей» YouTube выключает конечные заставки, подсказки, значок канала и колокольчик —
 *  поэтому зовём подписаться в самом мультике: плашка в углу посреди серии (без звука), кнопка на последней заставке и фраза главного героя к ребёнку и родителям. */
MK.SUB_LINE = 'Понравился мультик? Попроси маму или папу поставить лайк и подписаться на канал. До встречи в новой серии!';   // 22.11.2026: Михаил — «нет призыва к лайкам»
MK.SUB_YT = 'https://www.youtube.com/@Cartoon_Friend3'; MK.SUB_RT = 'https://rutube.ru/channel/82826859/';
/** Строка про подписку в конце описания ролика: YouTube — ссылка сразу с окном «Подписаться» (?sub_confirmation=1), Rutube — ссылка на канал. */
MK.subDescLine = function (lib, where) { const s = ((lib && lib.settings) || {}).sub || {}; if (s.on === false || s.desc === false) return '';
  let u = String((where === 'rt' ? s.rt : s.yt) || (where === 'rt' ? MK.SUB_RT : MK.SUB_YT)).trim(); if (!u) return '';
  if (where !== 'rt' && /youtube\.com\//.test(u) && !/sub_confirmation/.test(u)) u = u.replace(/\/+$/, '') + (u.includes('?') ? '&' : '?') + 'sub_confirmation=1';
  return '⭐ Подписывайтесь на канал, чтобы не пропустить новые серии: ' + u; };
MK.subCfg = function (lib, ep) { const s = ((lib && lib.settings) || {}).sub || {}; if (s.on === false || (ep && ep.subscribe === false)) return null;
  return { badge: s.badge !== false, who: s.who || 'hero', line: s.line != null ? String(s.line).trim() : MK.SUB_LINE }; };
function subSpeaker(ep, lib) { // главный герой серии — у кого больше всего реплик; героев нет — рассказчик
  const cast = (ep.cardCast || Object.keys(lib.characters || {}).filter(id => (ep.scenes || []).some(s => (s.cast || []).some(c => c.who === id)))).slice(0, 5), cnt = {};
  for (const sc of ep.scenes || []) for (const st of sc.steps || []) if (st.say && st.who && cast.includes(st.who)) cnt[st.who] = (cnt[st.who] || 0) + 1;
  let best = null; for (const id of cast) if (cnt[id] && (!best || cnt[id] > cnt[best])) best = id; return best || cast[0] || 'Р'; }
function subLine(ep, lib) { const c = MK.subCfg(lib, ep); if (!c || !c.line || c.who === 'off' || ep.endCard === false) return null;
  const who = c.who === 'narrator' ? 'Р' : subSpeaker(ep, lib), ln = lineFor(ep, lib, who, c.line, who === 'Р' ? null : { who, say: c.line, emotion: 'happy' }, 0);
  return ln ? Object.assign(ln, { subText: c.line }) : null; }
MK.subLine = subLine;

/** Проверка сценария против замороженной библиотеки. Возвращает {errors, warnings, newChars, newLocs} */
MK.validate = function (ep, lib) {
  const errors = [], warnings = [], newChars = [], newLocs = [];
  for (const c of ep.characters || []) {
    if (!c.id) { errors.push('У персонажа нет id'); continue; }
    const code = MK.charCode(c), have = lib.characters[c.id];
    if (have && have.code !== code) errors.push(`Персонаж ${c.id} «${have.spec.name}» уже создан с кодом ${have.code}. Его нельзя менять. Новый вид — новый персонаж с новым id.`);
    else if (!have) newChars.push(Object.assign({}, c, { _code: code }));
  }
  for (const l of ep.locations || []) {
    const code = MK.locCode(l), have = lib.locations[l.id];
    if (have && have.code !== code) errors.push(`Локация ${l.id} уже создана с кодом ${have.code}, менять нельзя.`);
    else if (!have) newLocs.push(Object.assign({}, l, { _code: code }));
  }
  const chars = new Set(Object.keys(lib.characters).concat(newChars.map(c => c.id)).concat(['Р']));
  const locs = new Set(Object.keys(lib.locations).concat(newLocs.map(l => l.id)));
  (ep.scenes || []).forEach((sc, i) => {
    const lid = typeof sc.location === 'string' ? sc.location : sc.location && sc.location.id;
    if (!locs.has(lid)) errors.push(`Сцена ${sc.id || i + 1}: нет локации ${lid}`);
    for (const c of sc.cast || []) if (!chars.has(c.who)) errors.push(`Сцена ${sc.id || i + 1}: нет персонажа ${c.who}`);
    for (const st of sc.steps || []) { if (st.who && !chars.has(st.who)) errors.push(`Сцена ${sc.id || i + 1}: нет персонажа ${st.who}`); if (st.do && !MK.ACTIONS.includes(st.do)) warnings.push(`Неизвестное действие «${st.do}» — пропущу`); }
  });
  return { errors, warnings, newChars, newLocs };
};

// Еда на кухне лежит на столе (x стола на сцене)
const FOOD = new Set(['cake', 'pie', 'cup', 'milk', 'cookie', 'apple', 'pear', 'banana', 'cheese', 'candy', 'honey', 'icecream', 'lollipop', 'watermelon', 'carrot', 'fish', 'egg', 'basket', 'sandwich', 'pizza', 'strawberry', 'grapes', 'cherry', 'jar', 'teapot', 'plate', 'pot', 'bowl']);
const FLOAT_IN = new Set(['pinecone', 'boat', 'leaf', 'feather', 'acorn', 'snowball']);   // 21.11.2026: кладут на стол, где миска с водой, — плавает в миске; 22.11: снежок — лежит в пустой миске (серия 36: снег в тепле становится водой)
const TABLE_X = { kitchen: .855 };
const NEAR_ACT = new Set(['read', 'peer', 'write', 'paint', 'play', 'drink', 'sniff', 'puff', 'inflate']), KEY_PROP = new Set(['map', 'letter', 'compass', 'key', 'book', 'magnifier', 'crown', 'gift', 'mirror', 'jar', 'feather', 'flower', 'acorn', 'butterfly', 'bauble']);
const BIGACT = new Set(['fall', 'jump', 'dance', 'spin', 'somersault', 'roll', 'run', 'crawl', 'sneak', 'stomp', 'hug', 'give', 'kick', 'throw', 'take', 'drop']);
/** Режиссёр: по репликам и действиям выбирает планы — общий при входе, группа, «восьмёрка» двоих, средний и крупный на говорящего.
 *  Говорящий всегда в кадре, планы сменяются склейкой, а не плаванием камеры. Ручные «КАМЕРА:» держатся до конца следующей реплики. */
function directScene(beats, C, inits, manual, opt) { opt = opt || {};
  const ids = Object.keys(C).filter(id => inits[id]); const evs = {}; for (const id of ids) evs[id] = C[id].ev.slice().sort((a, b) => a.t - b.t);
  const S = (id, t) => evalChar(inits[id], evs[id], t, {}, 0);
  const vis = t => ids.filter(id => S(id, t).vis), xOf = (id, t) => S(id, t).x;
  const locks = manual.map(m => { const nb = beats.find(b => b.k === 'say' && b.t >= m.t - .1); return [m.t - .05, nb ? nb.t1 + .3 : m.t + 3]; });
  const locked = t => locks.some(([a, b]) => t >= a && t < b);
  const B = beats.slice().sort((a, b) => a.t - b.t), says = B.filter(b => b.k === 'say' && b.who !== 'Р' && C[b.who] && inits[b.who]);
  const out = []; let cur = { mode: 'wide', t: 0 }, prevSay = null, prevT = -9, lastGroup = -99, firstSay = true, n = 0, lastEvt = 0;
  const has = (sh, id) => sh.mode === 'wide' || (sh.mode === 'group' && sh.ids.includes(id)) || sh.on === id || (Array.isArray(sh.on) && sh.on.includes(id));
  const key = sh => sh.mode + ':' + JSON.stringify(sh.on || sh.ids || null);
  const cut = (t, sh) => { if (key(sh) === key(cur)) return; const C0 = !!(out.length && out[0].cold); if (C0 && t < 1.72) t = 1.72;   /* первый план серии держим хотя бы до 1,6 с, смена — сразу после */ if (locked(t)) return;   /* 21.11.2026: сдвинутый план не лезет в ручную «КАМЕРА:» */ sh.t = Math.max(0, t - .12); sh.cut = true; sh.auto = true;
    while (out.length && !(C0 && out.length === 1) && sh.t - out[out.length - 1].t < 1.2) out.pop(); if (C0 && out.length === 1 && key(sh) === key(out[0])) { cur = out[0]; return; } out.push(sh); cur = sh; };
  const group = (t, extra, px) => { const v = vis(t); for (const e of extra || []) if (e && !v.includes(e)) v.push(e); const g = { mode: 'group', ids: v.sort() }; if (px) g.px = px; return g; };
  // вещь в кадре: тот, кто на неё смотрит (или кто ближе к ней), и все, кто стоит между ними
  const local = (t, who, px) => { const v = vis(t); if (px == null || !v.length) return group(t, [who]); let lo = px, hi = px; if (who && v.includes(who)) { lo = Math.min(lo, xOf(who, t)); hi = Math.max(hi, xOf(who, t)); }
    let ids = v.filter(id => xOf(id, t) >= lo - .11 && xOf(id, t) <= hi + .11); if (!ids.length) ids = v.slice().sort((a, b) => Math.abs(xOf(a, t) - px) - Math.abs(xOf(b, t) - px)).slice(0, 2);
    return { mode: 'group', ids: ids.sort(), px: [px] }; };
  // кадр на двоих: если между ними никто не стоит и они недалеко
  const pair = (a, c, t) => { const xa = xOf(a, t), xc = xOf(c, t), lo = Math.min(xa, xc), hi = Math.max(xa, xc);
    const between = vis(t).some(id => id !== a && id !== c && xOf(id, t) > lo + .02 && xOf(id, t) < hi - .02);
    if (!between && hi - lo < .5) return { mode: 'two', on: [a, c].sort((p, q) => xOf(p, t) - xOf(q, t)) };
    return vis(t).length >= 4 ? { mode: 'medium', on: a } : group(t); };
  // «холодный старт» первой сцены серии: с первого кадра — не общий план места, а герои поближе:
  // вещь (главный предмет / важная вещь) и кто рядом с ней, или «двое» — первый говорящий и кто ему ответит, или средний на первого говорящего
  if (opt.cold) { const t0 = .15, v0 = vis(t0); if (v0.length) { let sh; const px = opt.cold.sky ? null : opt.cold.px;
      if (px != null) { const b0 = B.find(b => b.who && v0.includes(b.who) && b.t < 6 && (b.k === 'act' || b.k === 'say' || b.k === 'look')), nr = b0 ? b0.who : v0.slice().sort((a, c) => Math.abs(xOf(a, t0) - px) - Math.abs(xOf(c, t0) - px))[0]; sh = local(t0, nr, px); }   // вещь и тот, кто первым с ней что-то делает / о ней говорит
      else { const s1 = says.find(b => b.t < 12 && v0.includes(b.who)), s2 = s1 && says.find(b => b.t > s1.t && b.t < s1.t + 8 && b.who !== s1.who && v0.includes(b.who));
        sh = s1 ? (s2 ? pair(s1.who, s2.who, t0) : v0.length <= 2 ? group(t0) : { mode: 'medium', on: s1.who }) : v0.length <= 3 ? group(t0) : { mode: 'medium', on: v0[0] }; }
      if (opt.cold.sky === 'moon') { const b0 = B.find(b => b.who && v0.includes(b.who) && b.t < 6 && (b.k === 'act' || b.k === 'say' || b.k === 'look')); sh = { mode: 'sky', on: b0 ? b0.who : v0[0], t: 0, cut: true, auto: true, cold: true }; out.push(sh); cur = sh; firstSay = false; }   // луна: кадр снизу — герой и луна над ним
      else if (opt.cold.sky) { out.push({ mode: 'wide', t: 0, cut: true, auto: true, cold: true }); sh.t = 1.5; sh.cut = true; sh.auto = true; out.push(sh); cur = sh; firstSay = false; }   // радуга высоко в небе: 1,5 с общий план (её видно), потом герои поближе
      else { sh.t = 0; sh.cut = true; sh.auto = true; sh.cold = true; out.push(sh); cur = sh; firstSay = false; } } }
  for (const b of B) {
    if (b.k === 'prop' || (b.k === 'act' && BIGACT.has(b.d)) || (b.k === 'move' && (b.d === 'enter' || b.d === 'exit'))) lastEvt = b.t;
    const quiet = !!opt.tempo && b.t - lastEvt > 45;   // долго одни разговоры — планы меняем чаще, есть крупные и реакция слушающего
    if (locked(b.t)) continue;
    const v = vis(b.t + .2), age = b.t - cur.t;
    if (b.k === 'move') { if (b.d === 'enter' && firstSay) continue; // пока входят — общий план места
      const g = group(b.t1, [b.who]); if (cur.mode === 'group' && g.ids.every(id => cur.ids.includes(id))) continue; cut(b.t, g); continue; }
    if (b.k === 'act' && b.near && v.includes(b.who) && !((cur.mode === 'medium' || cur.mode === 'close') && cur.on === b.who)) { cut(b.t, { mode: 'medium', on: b.who }); continue; } // дело руками или важная вещь — подходим ближе
    if (b.k === 'act') { if (firstSay || (has(cur, b.who) && cur.mode !== 'close' && !(BIGACT.has(b.d) && cur.mode === 'medium'))) continue; cut(b.t, BIGACT.has(b.d) ? group(b.t1, [b.who, b.to && C[b.to] ? b.to : null]) : { mode: 'medium', on: b.who }); continue; }
    if (b.k === 'look' || b.k === 'prop') { if (firstSay && !v.length) continue; cut(b.t, b.big > 1.5 ? group(b.t, [b.who], [b.px]) : local(b.t, b.who, b.px)); continue; }
    if (b.k !== 'say' || b.who === 'Р' || !C[b.who] || !inits[b.who]) continue;
    const who = b.who; if (!v.includes(who)) continue;
    // кто ответит: следующая реплика другого героя вскоре после этой
    const i = says.indexOf(b), nx = says.slice(i + 1).find(x => x.t < b.t1 + 4.5 && x.who !== who && v.includes(x.who));
    const recentPrev = prevSay && prevSay !== who && b.t - prevT < 6 && v.includes(prevSay) ? prevSay : null;
    const partner = nx ? nx.who : recentPrev;
    const strong = /^(scared|surprised|angry|cry|sad|love|shy)$/.test(b.emo || ''), text = b.text || '', early = !!opt.cold && b.t < 20, fast = quiet || early;   // 21.11.2026: первые 20 с серии — планы чаще (не дольше ~3 с), крупно и реакция
    let sh;
    if (firstSay) sh = v.length > 1 ? group(b.t) : { mode: 'medium', on: who };
    else if (v.length >= 3 && /(друзья|ребята|смотрите|давайте|вперёд|вперед|(^|[^а-я])(мы|нам|нас|все|всех)(?![а-я]))/i.test(text) && b.t - lastGroup > 10) sh = group(b.t);
    else if (partner) sh = pair(who, partner, b.t);
    else sh = { mode: 'medium', on: who };
    // выразительный крупный план: сильная эмоция, герой уже в кадре, на него не сразу отвечают
    if (!firstSay && strong && text.length < 50 && n % 2 === 0 && has(cur, who) && age > 2.5 && (!nx || nx.t - b.t1 > 1.2)) sh = { mode: 'close', on: who };
    else if (!firstSay && fast && n % (early ? 2 : 3) === (early ? 1 : 2) && has(cur, who) && age > 2 && text.length < 90) sh = { mode: 'close', on: who };
    firstSay = false; n++;
    const need = partner ? [who, partner] : [who];
    // план держим, пока в нём есть и говорящий, и тот, кто ответит; меняем не чаще, чем раз в 2.5 с
    const fits = cur.mode !== 'wide' && need.every(id => has(cur, id));
    if (fits && sh.mode !== 'close' && age < (fast ? 3 : 5)) { prevSay = who; prevT = b.t; continue; }
    // тот же план слишком долго — меняем ракурс: средний на говорящего или пара
    if (key(cur) === key(sh) && age >= 5) sh = sh.mode === 'medium' ? (partner ? pair(who, partner, b.t) : group(b.t)) : { mode: 'medium', on: who };
    if (!has(cur, who) || cur.mode === 'wide' || age >= 2.5) { cut(b.t, sh); if (sh.mode === 'group') lastGroup = b.t; }
    // долгая реплика в тихом куске — на середине крупно тот, кто слушает (реакция), потом ответит он же
    if (fast && partner && b.t1 - b.t > (early ? 3.4 : 4.5) && (early || n % 2 === 1) && !locked(b.t + (early ? 1.7 : 2.2))) cut(b.t + (early ? 1.8 : 2.3), { mode: 'close', on: partner });
    prevSay = who; prevT = b.t;
  }
  // общий план места в начале сцены — не дольше ~3–4 с (дольше — только пока входит компания), потом герои поближе
  if (opt.capWide && !opt.cold && !manual.some(m => m.t < 6)) { let tc = 3.2; for (const b of B) if (b.k === 'move' && b.d === 'enter' && b.t <= tc + .3) tc = Math.max(tc, b.t1 + .3);
    const f = out[0], v = vis(tc); if ((!f || f.t > tc + .6) && v.length && !locked(tc)) { const sh = v.length > 1 ? group(tc) : { mode: 'medium', on: v[0] }; sh.t = tc; sh.cut = true; sh.auto = true; out.unshift(sh); } }
  return out;
}

/** Заставка серии (настройка «Заставка» в lib.settings.intro): after — после завязки (по умолчанию), overlay — плашкой поверх действия,
 *  start — в начале, как раньше (4,5 с), none — без заставки. Через 30 с остаётся 25–40% детей — начало решает всё. */
MK.INTRO_MODES = { after: 'после завязки', overlay: 'плашкой поверх действия', start: 'в начале (как было)', none: 'без заставки' };
/** Главный предмет серии: строка «ГЛАВНОЕ: радуга» или первое существительное названия, которое движок умеет показать. */
MK.mainOf = function (ep, lib) { if (!ep || ep.main === false) return null; const S2 = global.MKScript;
  if (ep.main) return { type: ep.main, kind: ep.mainKind || null, big: ep.mainBig || (S2 && S2.bigOf ? S2.bigOf(ep.main) : 1) };
  return S2 && S2.mainOf && ep.title ? S2.mainOf(ep.title, lib && lib.lexicon) : null; };
/** «Начало серии»: new — холодный старт первой сцены (входы до первой реплики — уже на местах, первый план поближе, речь не позже 1 с, главный предмет в кадре);
 *  old — как было. Переключатель — если на старом сценарии новое начало выглядит странно. */
MK.openingCfg = lib => (((lib && lib.settings) || {}).opening === 'old' ? 'old' : 'new');
MK.introCfg = function (lib, ep) { if (ep && ep.titleCard === false) return { mode: 'none' }; const m = ((lib && lib.settings) || {}).intro; return { mode: MK.INTRO_MODES[m] ? m : 'after' }; };
// луна и радуга — только снаружи, луна — вечером и ночью (или в космосе): заранее «мелькнуть» в комнате или днём им нельзя
const skyOk = (type, L) => !(type === 'moon' || type === 'rainbow') || (!/^(room|kitchen)$/.test(L.type || '') && (type !== 'moon' || /^(evening|night)$/.test(L.time || 'day') || L.type === 'space'));
const INTRO_DUR = 3, INTRO_MIN = 12, INTRO_MAX = 75, OVERLAY_T = [2, 6.2];
/** 02.12.2026 (Михаил: «напоминание подписаться и лайк — на заставку, где герои прыгают, и быстрее для детей»): на заставке после первой сцены лапка жмёт «лайк» и колокольчик
 *  (без слов и без голоса, ~2 с, со щелчками). [лайк, подписка] — секунды от начала заставки; null — как было. */
MK.INTRO_SUB = [.8, 1.85];
/** Собирает эпизод: audio — {key:{dur, env:Float32Array(50/с)}} */
MK.compile = function (ep, lib, audio) {
  audio = audio || {};
  const segs = []; let t = 0, tl_vi = 0; const sfx = [], speech = [], music = [];
  const IC = MK.introCfg(lib, ep); let intro = IC.mode, titleAt = null;
  const TITLE = intro === 'start' ? 4.5 : 0, END = ep.endCard === false ? 0 : 4, coldOn = MK.openingCfg(lib) === 'new';
  if (TITLE) { segs.push({ kind: 'title', t0: 0, t1: TITLE }); music.push({ t0: 0, t1: TITLE, mood: 'happy' }); sfx.push({ t: .3, n: 'sparkle' }); t = TITLE; }
  const MAIN = MK.mainOf(ep, lib); let lastPropCam = -99, lastPropOpen = null;
  const evts = [];   // события серии (вещь появилась/исчезла, большое действие, вход, звук, погода) — для проверки «Начало серии»
    for (const [si, sc] of (ep.scenes || []).entries()) {
    // «после завязки»: заставка 3 с на первой склейке между сценами после ~12 с действия (первая сцена идёт с нуля)
    if (intro === 'after' && titleAt == null && si > 0 && t >= INTRO_MIN) { if (t <= INTRO_MAX) { const sb0 = MK.subCfg(lib, ep), tq = sb0 && sb0.badge && MK.INTRO_SUB ? MK.INTRO_SUB : null; segs.push(Object.assign({ kind: 'title', t0: t, t1: t + INTRO_DUR, mid: true }, tq ? { likeTap: tq[0], tap: tq[1] } : {})); music.push({ t0: t, t1: t + INTRO_DUR, mood: 'happy' }); sfx.push({ t: t + .25, n: 'sparkle' }); if (tq) { sfx.push({ t: t + tq[0], n: 'pop' }); sfx.push({ t: t + tq[1], n: 'pop' }); } titleAt = t; t += INTRO_DUR; } else intro = 'overlay'; }
    const cold = coldOn && si === 0;
    const lid = typeof sc.location === 'string' ? sc.location : sc.location.id;
    const lspec = Object.assign({}, (lib.locations[lid] || {}).spec || {}, typeof sc.location === 'object' ? sc.location : {}, sc.time ? { time: sc.time } : {}, sc.weather ? { weather: sc.weather } : {});
    const C = {}; // состояние персонажей при сборке
    for (const cs of sc.cast || []) { const lc = lib.characters[cs.who]; if (!lc) continue; C[cs.who] = { x: cs.x != null ? cs.x : .5, z: cs.z || 0, face: cs.face === 'left' ? -1 : cs.face === 'camera' ? 0 : 1, vis: cs.hidden ? false : true, ev: [], prop: cs.prop ? { type: cs.prop } : null }; }
    // герои не должны стоять друг в друге: разводим по ширине
    const GAP = .13, near = (a, b) => Math.abs(a - b) < GAP;
    const BW = { slim: .085, normal: .1, chubby: .125, stocky: .115, tall: .09, round: .11 }; // ширина героя по телосложению (доля ширины сцены)
    const wOf = wid => { const sp = (lib.characters[wid] || {}).spec || {}; const b = sp.build || (global.MKMaker ? global.MKMaker.defaultBuild(sp) : 'normal'); return (sp.kind === 'human' ? .09 : BW[b] || .1) * (sp.height || 1); };
    let PR = [];   // вещи на земле: герой не встаёт прямо на них (зонтик сквозь пса)
    const spaceX = (id, x, fromX, gap) => { gap = gap || GAP; x = clamp(x, .07, .93); const z = C[id] ? C[id].z : 0;
      const free = (xx, zz) => { if (!zz) for (const p of PR) { if (p.holder || !p.vis || p.tb || (p.big || 1) > 1.2) continue; if (Math.abs(p.x - xx) < wOf(id) / 2 + .035 * Math.min(1, p.big || 1)) return false; }
        for (const o in C) { if (o === id || !C[o].vis) continue; const oz = C[o].z || 0, ww = (wOf(id) + wOf(o)) / 2, need = oz === zz ? Math.max(gap, ww + .025) : Math.max(gap * .5, ww * .85);   /* и сзади тоже: не прятаться целиком за спиной соседа — голова из-за его головы */ if (need && Math.abs(C[o].x - xx) < need - 1e-6) return false; } return true; };
      if (free(x, z)) return x; const pref = fromX != null && fromX > x ? 1 : -1;
      for (let k = 1; k < 40; k++) for (const sd of [-pref, pref]) { const xx = x + sd * k * .02; if (xx < .07 || xx > .93) continue; if (free(xx, z)) return xx; }
      if (C[id] && !z) { C[id].z = .6; return spaceX(id, x, fromX, gap); }
      // места нет совсем — встаём туда, где теснее всего меньше (наибольший запас до соседей)
      let best = x, bestS = -9; for (let xx = .07; xx <= .93; xx += .01) { let sl = 9; for (const o in C) { if (o === id || !C[o].vis) continue; const oz = C[o].z || 0, ww = (wOf(id) + wOf(o)) / 2, need = oz === z ? Math.max(gap, ww + .025) : Math.max(gap * .5, ww * .85); if (need) sl = Math.min(sl, Math.abs(C[o].x - xx) - need); } if (sl > bestS) { bestS = sl; best = xx; } }
      return best; };
    // встать рядом с вещью (с той стороны, где свободно); если уже рядом — не идти
    const reachX = (id, px) => { const me = C[id].x; if (Math.abs(me - px) < .09) return null; for (const sd of me < px ? [-1, 1] : [1, -1]) { const x = px + sd * .065; if (x < .04 || x > .96) continue; if (!Object.keys(C).some(o => o !== id && C[o].vis && Math.abs(C[o].x - x) < (wOf(id) + wOf(o)) / 2 + .01)) return x; } return null; };
    for (const id in C) C[id].w = wOf(id); // ширина героя — чтобы на ходу обходить стоящих, а не проходить сквозь
    // встать рядом с тем, кому отдаёт / кого обнимает. С обеих сторон стоят другие — соседи расступаются по цепочке (BESIDE_MV: кого и куда подвинуть), а не герой встаёт в соседа; места нет совсем — остаётся, где стоял (null)
    let BESIDE_MV = [];
    const besideX = (id, to, now) => { BESIDE_MV = []; const tx = C[to].x, me = C[id].x, sides = me < tx ? [-1, 1] : [1, -1], slot = sd => tx + sd * Math.max(.1, (wOf(id) + wOf(to)) / 2 + .01);
      for (const sd of sides) { const x = slot(sd); if (x < .05 || x > .95) continue; if (!Object.keys(C).some(o => o !== id && o !== to && C[o].vis && Math.abs(C[o].x - x) < (wOf(id) + wOf(o)) / 2 + .02)) return x; }
      const still = o => { let p = null; for (const e of C[o].ev) if (e.k === 'persist' && e.t <= (now || 0) + .01 && (!p || e.t >= p.t)) p = e; return !!p && p.v !== 'none' && !(p.v === 'crouch' && (now || 0) - p.t > 4.6); };   // сидит, лежит, спит — его не двигаем
      const offProp = (o, x, sd) => { for (let k = 0; k < 3; k++) for (const p of PR) { if (p.holder || !p.vis || p.tb || (p.big || 1) > 1.2) continue; const need = wOf(o) / 2 + .035 * Math.min(1, p.big || 1); if (Math.abs(p.x - x) < need) x = p.x + sd * (need + .005); } return x; };   // и не на вещь, что лежит на полу
      for (const sd of sides) { const x = slot(sd); if (x < .07 || x > .93) continue;
        const row = Object.keys(C).filter(o => o !== id && o !== to && C[o].vis && (C[o].x - tx) * sd > 0).sort((a, b) => (C[a].x - C[b].x) * sd);
        let px = x, pw = wOf(id), ok = true; const mv = [];
        for (const o of row) { let nx = px + sd * ((pw + wOf(o)) / 2 + .02); if ((C[o].x - nx) * sd >= -1e-6) break; nx = offProp(o, nx, sd); if (still(o) || nx < .07 || nx > .93) { ok = false; break; } mv.push({ o, x: nx }); px = nx; pw = wOf(o); }
        if (ok) { BESIDE_MV = mv; return x; } }
      return null; };
    { const vis = Object.keys(C).filter(id => C[id].vis).sort((a, b) => C[a].x - C[b].x); for (let i = 1; i < vis.length; i++) { const a = C[vis[i - 1]], b = C[vis[i]]; if (a.z === b.z && b.x - a.x < GAP) b.x = a.x + GAP; }
      const over = vis.length ? C[vis[vis.length - 1]].x - .93 : 0; if (over > 0) vis.forEach(id => C[id].x = Math.max(.07, C[id].x - over));
      if (vis.length > 6) vis.forEach((id, i) => { if (i % 2) C[id].z = .6; }); }
    for (const cs of sc.cast || []) if (C[cs.who]) cs._x = C[cs.who].x, cs._z = C[cs.who].z;
    const props = (sc.props || []).map(p => ({ id: p.id, type: p.type, color: p.color, kind: p.kind || null, pic: p.pic || null, phase: p.phase || null, frozen: !!p.frozen, bare: !!p.bare, low: !!p.low, main: !!(coldOn && MAIN && p.type === MAIN.type), skyMoon: !!(coldOn && p.type === 'moon' && /^(evening|night)$/.test(lspec.time || 'day') && !/^(room|kitchen|space)$/.test(lspec.type || '')), x: p.x != null ? p.x : .5, x0: p.x != null ? p.x : .5, holder: p.holder && C[p.holder] ? p.holder : null, h0: p.holder && C[p.holder] ? p.holder : null, decor: !!p.decor, big: p.big || 1, vis0: !p.hidden, glow0: !!p.glow, vis: !p.hidden, open0: p.open0 != null ? !!p.open0 : p.type === 'pinecone', rise0: !!p.rise0, flat: !!p.flat, _put: !!p._put, onWin: !!p.onWin, ev: [] }));   /* шишка по умолчанию раскрыта (сухая) */
    PR = props;
    const TB = TABLE_X[lspec.type]; if (TB != null) { let k = 0; const bowl0 = props.some(q => q.type === 'bowl' && !q.holder); for (const p of props) if (!p.holder && (FOOD.has(p.type) || (bowl0 && FLOAT_IN.has(p.type) && p._put)) && !(p.big > 1)) { p.x = p.x0 = TB + (k++ % 3) * .025; p.tb0 = p.tb = true; } }
    const beats = [];
    const strokes = {}; for (const st of sc.steps || []) if (st.prop && st.state === 'paint') strokes[st.prop] = (strokes[st.prop] || 0) + 1; const strokeN = {};
    const free = p => !p.holder && !p.decor && p.vis;
    const cam = [{ t: 0, mode: sc.camera || 'wide', on: sc.cameraOn || null }];
    // холодный старт: кто «входит» до первой реплики героя — уже стоит на месте с первого кадра; первая речь — не позже 1 с
    const coldSet = new Set(); if (cold) for (const st of sc.steps || []) { if (st.do === 'enter' && st.who && C[st.who]) coldSet.add(st); if (st.say && st.who && st.who !== 'Р') break; }
    let cur = cold ? .25 : .6, prevStart = cur, prevEnter = false, lastSpk = null, firstSpk = false, narrEnd = 0, busyLead = false; const st0 = t;
    // в начале сцены входят трое и больше — входят бодрее и плотнее, чтобы до первой реплики не было долгой тишины
    const chainN = (() => { let n = 0; for (const st of sc.steps || []) { if (st.do === 'enter') n++; else if (st.say || (st.do && st.do !== 'enter')) break; } return n; })(); let enterI = 0;
    // уходят по одному строкой за строкой — уходят компанией: следующий трогается через полшага, все в одну сторону, чуть бодрее;
    // если уходом сцена кончается — не ждём, пока последний дойдёт до края: склейка, когда компания уже пошла
    const XC = new Map(); { const ss = sc.steps || []; for (let i = 0; i < ss.length;) { if (ss[i].do !== 'exit') { i++; continue; } let j = i; const g = { n: 0, side: null, last: 0, trail: false, mem: [] }; while (j < ss.length && (ss[j].do === 'exit' || (ss[j].with && !ss[j].say && !ss[j].do) || ss[j].sfx || ss[j].music || ss[j].camera)) { if (ss[j].do === 'exit') { g.mem.push(ss[j]); XC.set(ss[j], g); } j++; } g.n = new Set(g.mem.map(x => x.who)).size;
        g.trail = !ss.slice(j).some(x => x.say || (x.do && x.do !== 'exit') || x.wait); i = j; } }
    let exitPrev = null, prevAct = null; const arriveAt = {};   // «Барсик танцует. Пик танцует. Рон танцует.» — танцуют вместе, вступая по очереди, а не по три секунды каждый по одному
    const CHORUS = new Set(['dance', 'jump', 'clap', 'wave', 'nod', 'shake', 'spin', 'bow', 'laugh', 'cry', 'scared', 'surprise', 'sit', 'stand', 'sleep', 'wake', 'think']);   // входят компанией — первый, кто дошёл, уже может говорить: не ждём, пока дойдёт последний
    let laughGrp = 0;   // «Все смеются» / «ЗВУК: смех» при героях: смех вразнобой (каждый следующий на 0,22 с позже и тише), а не все разом
    for (const step of sc.steps || []) {
      laughGrp = step.do === 'laugh' && !step.say ? (step.with ? laughGrp + 1 : 0) : step.with ? laughGrp : 0;
      const fastIn = chainN >= 3 && step.do === 'enter' && enterI < chainN; if (step.do === 'enter') enterI++;
      const xg = step.do === 'exit' ? XC.get(step) : null, xGroup = xg && xg.n >= 2;
      let start = step.with ? prevStart + (xGroup ? .2 : 0) : xGroup && exitPrev && exitPrev.g === xg && !step.after ? exitPrev.t + .4 : step.do === 'enter' && prevEnter && !step.after ? prevStart + (fastIn ? .35 : .5) : step.do && CHORUS.has(step.do) && !step.after && !step.say && prevAct && prevAct.d === step.do && prevAct.who !== step.who && prevAct.n < 6 ? prevAct.t + .5 : Math.max(cur + (step.after || 0), step.who && arriveAt[step.who] ? arriveAt[step.who] + .15 : 0); let dur = 0; prevEnter = step.do === 'enter'; let emoEv = null;
      const coldIn = coldSet.has(step); if (coldIn) start = 0;
      if (cold && !firstSpk && !coldIn && !stepVoiceText(step) && ((step.do && step.do !== 'enter') || step.sfx || (step.prop && step.state))) busyLead = true;
      let narrOver = false; if (cold) { const vx = stepVoiceText(step); if (vx) {
          if (narrEnd) start = Math.max(start, narrEnd + .15);   // длинный рассказчик в начале звучит поверх действия; следующая речь — после него
          else if (!firstSpk) { firstSpk = true; if (start > 1 && !busyLead) start = 1;   /* до первой речи только входы и тишина — речь с первой секунды; было действие (бросил камень → «Бульк!») — порядок не ломаем */ const sd0 = (() => { const l0 = (!step.who || step.who === 'Р') && step.say ? lineFor(ep, lib, 'Р', vx, step, 0) : null, a0 = l0 && audio[l0.key]; return a0 ? a0.dur : estSpeech(vx); })(); if ((!step.who || step.who === 'Р') && step.say && sd0 > 6) narrOver = true; } } }
      if (xg) { if (xGroup && !xg.side) { const xs = xg.mem.map(m => C[m.who] && C[m.who].x).filter(v => v != null); xg.side = xs.filter(v => v > .5).length * 2 > xs.length ? 'right' : xs.filter(v => v > .5).length * 2 < xs.length ? 'left' : (C[step.who] && C[step.who].x > .5 ? 'right' : 'left'); }
        if (xGroup && !step.side) step._xside = xg.side; if (xGroup && !(exitPrev && exitPrev.g === xg)) cam.push({ t: start, mode: 'wide', cut: true, exitGroup: true });   // компания уходит — общий план: видно, как уходят все, а не толкучка спин крупно
        exitPrev = { g: xg, t: start }; }
      const who = step.who, ch = who && C[who];
      if (step.camera) { cam.push({ t: start, mode: step.camera, on: step.on || null, zoom: step.zoom, auto: !!step.auto, cut: true, prop: step.camProp || undefined }); }
      if (coldOn && step.say && who && who !== 'Р' && C[who] && /(лун|месяц)/i.test(step.say) && /(смотри|гляди|вот|вон|ого|какая|какой)/i.test(step.say) && props.some(p => p.type === 'moon' && p.vis !== false) && /^(evening|night)$/.test(lspec.time || 'day') && !/^(room|kitchen|space)$/.test(lspec.type || '')) cam.push({ t: start, mode: 'sky', on: who, cut: true, moonLook: true });   // «Смотрите, луна!» — кадр снизу: герой и луна
      if (step.shake) cam.push({ t: start, shake: step.shake === true ? .6 : step.shake });
      if (step.wait) dur = Math.max(dur, +step.wait);
      if (step.sfx === 'laugh' || step.sfx === 'laughEvil') { const ll = laughLine(ep, lib, '?', tl_vi++, false, step.sfx === 'laughEvil'), a = audio[ll.key]; if (a) { speech.push({ t: st0 + start, dur: a.dur, key: ll.key, who: '?', text: ll.text, vocal: true }); if (!step.with) dur = Math.max(dur, a.dur * .85); } else sfx.push({ t: st0 + start, n: 'laugh' }); }
      else if (step.sfx) sfx.push({ t: st0 + start, n: step.sfx });
      if (step.sfx) evts.push({ t: st0 + start, k: 'sfx', n: step.sfx });
      if (step.music) music.push({ t0: st0 + start, mood: step.music });
      if (step.weather) { (lspec.wxAt = lspec.wxAt || []).push({ t: +(start + .3).toFixed(2), v: step.weather }); evts.push({ t: st0 + start, k: 'weather' }); }   // «Пошёл дождь» — дождь начинается посреди сцены
      if (step.prop && step.state) { const p = props.find(p => p.id === step.prop); if (p) {
          if (step.state === 'appear') { p.ev.push({ t: start, vis: true, fx: step.quiet ? 'quiet' : 'appear' }); p.vis = true; }
          if (step.state === 'vanish') { p.ev.push(step.quiet ? { t: start + (step.delay || .35), vis: false, fx: 'quiet' } : { t: start, vis: false, fx: 'vanish', holder: null }); p.vis = false; p.holder = null; }   // quiet — убрал в рюкзак: без «пуфа»
          if (step.state === 'glow') p.ev.push({ t: start + (step.with ? .4 : 0), glow: true });
          if (step.state === 'unglow') p.ev.push({ t: start, glow: false });
          if (step.state === 'paint') { strokeN[p.id] = (strokeN[p.id] || 0) + 1; p.ev.push({ t: start + (step.with ? .6 : .2), paint: strokeN[p.id] / strokes[p.id] }); }
          if (step.state === 'open' || step.state === 'close') { p.ev.push({ t: start + .3, open: step.state === 'open' }); if (step.state === 'open' && p.type !== 'pinecone') sfx.push({ t: st0 + start + .3, n: 'magic' }); }
          if (step.state === 'move' && !p.holder) { let near = null, nd = 9; for (const id in C) if (C[id].vis && Math.abs(C[id].x - p.x) < nd) { nd = Math.abs(C[id].x - p.x); near = C[id].x; } const dir = near == null ? 1 : p.x >= near ? 1 : -1;
            const x1 = clamp(p.x + dir * .09, .05, .95), x2 = clamp(x1 + dir * .07, .05, .95); p.ev.push({ t: start + .1, fly: { x0: p.x, x1, t1: start + .6, h: .28 }, x: x1, tb: false }); p.ev.push({ t: start + .7, fly: { x0: x1, x1: x2, t1: start + 1.1, h: .14 }, x: x2 }); p.x = x2;
            sfx.push({ t: st0 + start + .55, n: 'boing', v: .45 }); sfx.push({ t: st0 + start + 1.05, n: 'boing', v: .3 }); }
          beats.push({ t: start, t1: start + 1.4, k: 'prop', who: step.who && C[step.who] ? step.who : null, px: p.holder && C[p.holder] ? C[p.holder].x : p.x, big: p.big }); if (step.state !== 'paint') evts.push({ t: st0 + start, k: 'prop', type: p.type, state: step.state });
          if (!step.with && step.state !== 'paint') dur = Math.max(dur, .6); if ((step.state === 'vanish' || step.state === 'appear') && !step.quiet) sfx.push({ t: st0 + start, n: step.state === 'vanish' ? 'pop' : 'sparkle' }); } }
      if (step.look && step.solo) { const p = props.find(p => p.id === step.look), c0 = C[step.who]; if (p && c0 && c0.vis) { const lx = p.holder && C[p.holder] ? C[p.holder].x : p.x; if (Math.abs(lx - c0.x) > .03) c0.ev.push({ t: start + .15, k: 'face', v: lx >= c0.x ? 1 : -1 }); } }
      else if (step.look) { const p = props.find(p => p.id === step.look); if (p) { beats.push({ t: start, t1: start + 1.6, k: 'look', who: step.who && C[step.who] ? step.who : null, px: p.holder && C[p.holder] ? C[p.holder].x : p.x }); for (const id in C) { if (!C[id].vis) continue; C[id].ev.push({ t: start + .2, k: 'face', v: p.x >= C[id].x ? 1 : -1 }); } }
        if (step.who && C[step.who]) C[step.who].ev.push({ t: start + .1, k: 'act', n: 'point', t1: start + 1.3 }); }
      if (ch) {
        if (step.emotion) { emoEv = { t: start, k: 'emo', v: step.emotion }; ch.ev.push(emoEv); }
        if (step.face) ch.ev.push({ t: start, k: 'face', v: faceVal(step.face, ch, C) });
        const d = step.do;
        if (d === 'walk' && step.huddle && typeof step.to === 'string' && C[step.to] && C[step.to].vis && Math.abs(C[step.to].x - ch.x) < .26) { ch.ev.push({ t: start, k: 'face', v: C[step.to].x >= ch.x ? 1 : -1 }); dur = Math.max(dur, .3); }   // «прячутся под зонтик», а он и так рядом — не перебегает на другую сторону
        else if (MOVES[d] != null) {
          let x0 = ch.x, x1 = step.to != null ? (typeof step.to === 'string' ? (C[step.to] ? C[step.to].x + (C[step.to].x > ch.x ? -.12 : .12) : ch.x) : +step.to) : ch.x;
          if (d === 'enter') { const from = step.from || (x1 > .5 ? 'right' : 'left'); x0 = from === 'right' ? 1 + OFF : -OFF; ch.ev.push({ t: start, k: 'vis', v: true }); ch.vis = true; if (step.to == null) { const xs = Object.keys(C).filter(o => o !== who && C[o].vis).map(o => C[o].x); x1 = from === 'right' ? (xs.length ? Math.min(.88, Math.max(...xs) + .15) : .6) : (xs.length ? Math.max(.12, Math.min(...xs) - .15) : .4); } }
          if (d === 'exit') { const side = step.side || step._xside || (ch.x > .5 ? 'right' : 'left'); x1 = side === 'right' ? 1 + OFF : -OFF; }
          else x1 = spaceX(who, x1, x0);
          if (coldIn) { ch.ev.push({ t: 0, k: 'move', x0: x1, x1, t1: .01 }); ch.ev.push({ t: -1, k: 'face', v: 0 }); ch.x = x1; dur = 0; }   /* face с t −1: на первом кадре уже повернулся, а не крутится спиной */   // холодный старт: уже стоит на месте, к зрителю
          else {
          const run = d === 'run' || step.run; const sp = (run ? MOVES.run : MOVES[d] || .2) * (lib.characters[who].spec.speed || 1) * (fastIn ? 1.45 : xGroup ? 1.3 : 1);
          dur = Math.max(.3, Math.abs(x1 - x0) / sp);
          ch.ev.push({ t: start, k: 'move', x0, x1, t1: start + dur, run, style: d === 'crawl' || d === 'sneak' ? d : null });
          { const indoor = /^(room|kitchen)$/.test(lspec.type || ''), gap = run ? .2 : d === 'crawl' || d === 'sneak' ? .42 : .3, vol = d === 'sneak' ? .25 : d === 'crawl' ? .3 : run ? .75 : .55;
            for (let tt = start + .05, k = 0; tt < start + dur - .05; tt += gap, k++) sfx.push({ t: st0 + tt, n: indoor ? 'tap' : lspec.type === 'winter' ? 'crunch' : 'step', v: vol * (k % 2 ? .85 : 1) }); }
          ch.ev.push({ t: start, k: 'face', v: x1 >= x0 ? 1 : -1 });
          if (d === 'exit') { ch.ev.push({ t: start + dur, k: 'vis', v: false }); ch.vis = false; }
          ch.x = x1; beats.push({ t: start, t1: start + dur, k: 'move', who, d }); if (d === 'enter' || d === 'exit') evts.push({ t: st0 + start, k: d, who });
          if (step.face) ch.ev.push({ t: start + dur, k: 'face', v: faceVal(step.face, ch, C) });
          else if (d !== 'exit') ch.ev.push({ t: start + dur + .15, k: 'face', v: 0 });   // дошёл — повернулся к зрителю, а не стоит боком (заговорят — повернётся к собеседнику)
          }
        } else if (d && DUR[d] != null) {
          let s0 = start;
          // подойти, если для действия нужно быть рядом (обнять, отдать, пнуть мяч)
          const heldF = props.find(p => p.holder === who && p.vis);
          const tgtX = (d === 'hug' || d === 'give') && step.to && C[step.to] ? besideX(who, step.to, start)
            : d === 'take' ? (() => { const p = props.find(p => p.id === step.prop) || props.filter(free).sort((a, b) => Math.abs(a.x - ch.x) - Math.abs(b.x - ch.x))[0]; return p && !p.holder && p.vis ? reachX(who, p.x) : null; })()
            : d === 'drop' && TB != null && heldF && FOOD.has(heldF.type) ? reachX(who, TB)
            : d === 'paint' ? (() => { const e = props.find(p => p.type === 'easel' && p.vis); return e ? reachX(who, e.x) : null; })()
            : d === 'kick' ? (() => { const p = props.find(p => p.id === step.prop) || props.filter(free).sort((a, b) => Math.abs(a.x - ch.x) - Math.abs(b.x - ch.x))[0]; return p ? p.x - (p.x > ch.x ? .07 : -.07) : null; })() : null;
          if (BESIDE_MV.length) { const ta = s0 + Math.max(0, (tgtX != null ? Math.abs(tgtX - ch.x) / .22 : 0) - .7);   // соседи делают шаг в сторону, когда он подходит (лицом не поворачиваются)
            for (const m of BESIDE_MV) { const o = C[m.o]; let t0 = ta; for (const e of o.ev) if (e.k === 'move' && e.t1 > t0) t0 = e.t1; o.ev.push({ t: t0, k: 'move', x0: o.x, x1: m.x, t1: t0 + Math.max(.4, Math.abs(m.x - o.x) / .22), side: true }); o.x = m.x; } BESIDE_MV = []; }
          if (tgtX != null && Math.abs(tgtX - ch.x) > .04) { const wd = Math.abs(tgtX - ch.x) / .22; { const indoor = /^(room|kitchen)$/.test(lspec.type || ''); for (let tt = s0 + .05, k = 0; tt < s0 + wd - .05; tt += .3, k++) sfx.push({ t: st0 + tt, n: indoor ? 'tap' : lspec.type === 'winter' ? 'crunch' : 'step', v: .5 * (k % 2 ? .85 : 1) }); } ch.ev.push({ t: s0, k: 'move', x0: ch.x, x1: tgtX, t1: s0 + wd }); ch.ev.push({ t: s0, k: 'face', v: tgtX >= ch.x ? 1 : -1 }); ch.x = tgtX; s0 += wd; }
          let trk = null; if (d === 'ride') { if (!RIDES.has(C)) RIDES.set(C, []); const busy = RIDES.get(C).filter(q => q.t1 > s0 && q.t0 < s0 + 12).map(q => q.trk); trk = [0, .8, -.8].find(k => !busy.includes(k)); if (trk == null) trk = 0; }   // 25.11.2026: едут одновременно — каждый по своей дорожке
          dur = (s0 - start) + (step.dur || (d === 'ride' ? MK.ride.dur(who, ch.x, trk) : DUR[d]));
          if (['sit', 'sleep', 'fall', 'lie', 'crouch', 'hide'].includes(d)) ch.ev.push({ t: s0, k: 'persist', v: d === 'fall' ? 'fallen' : d });
          if (d === 'stand' || d === 'wake') { ch.ev.push({ t: start, k: 'act', n: 'stand', t1: start + dur }); ch.ev.push({ t: start + dur, k: 'persist', v: 'none' }); }
          else if (d === 'turn' || d === 'look') ch.ev.push({ t: start, k: 'face', v: faceVal(step.to || step.face || 'camera', ch, C) });
          else if (!['sit', 'sleep', 'fall', 'lie', 'crouch', 'hide'].includes(d) || d === 'fall') ch.ev.push({ t: s0, k: 'act', n: d, t1: start + dur, text: step.text, to: step.to, trk: trk != null ? trk : undefined, lane: d === 'ride' ? MK.ride.lane(who) : undefined });
          if (d === 'hug' && step.to && C[step.to]) { C[step.to].ev.push({ t: s0, k: 'act', n: 'hug', t1: start + dur, to: who }); C[step.to].ev.push({ t: s0, k: 'face', v: C[step.to].x >= ch.x ? -1 : 1 }); ch.ev.push({ t: s0, k: 'face', v: C[step.to].x >= ch.x ? 1 : -1 }); }
          beats.push({ t: s0, t1: start + dur, k: 'act', who, d, to: step.to, ptype: step.prop ? (props.find(p => p.id === step.prop) || {}).type : undefined, near: NEAR_ACT.has(d) || (d === 'take' && (KEY_PROP.has((props.find(p => p.id === step.prop) || {}).type) || !!(coldOn && MAIN && (props.find(p => p.id === step.prop) || {}).type === MAIN.type))) });   // берёт главный предмет — средний план на него if (BIGACT.has(d)) evts.push({ t: st0 + s0, k: 'act', d, who });
          if (d === 'play' && step.sfx !== false) { const ins = (props.find(p => p.holder === who) || {}).type; const sn = ins === 'bell' ? 'bell' : ins === 'drum' ? 'drum' : null;   // звонит в колокольчик, стучит в барабан — их и слышно
            if (sn) sfx.push({ t: st0 + s0 + .25, n: sn, rep: sn === 'drum' ? 6 : 3, gap: sn === 'drum' ? .32 : .6 }); }
          if (d === 'ride') { RIDES.get(C).push({ t0: s0, t1: start + dur, trk }); const rg = MK.ride.geo(who, ch.x, trk), R = MK.ride, tg = s0 + rg.tc + R.SIT; if (step.sfx !== false) { for (let tt = s0 + .1, k = 0; tt < s0 + rg.tc; tt += .3, k++) sfx.push({ t: st0 + tt, n: 'crunch', v: .55 * (k % 2 ? .85 : 1) }); sfx.push({ t: st0 + tg + .1, n: 'whoosh' }); sfx.push({ t: st0 + tg + R.GO * .5, n: 'whoosh', v: .6 }); }   // 25.11.2026: бежит на горку — снег хрустит, съезжает — свист
            { const bt = beats[beats.length - 1]; if (bt && bt.d === 'ride' && bt.who === who) bt.go = tg; }
            const xv = MK.ride.geo(who, ch.x, MK.ride.lane(who)).xe;   /* 04.12.2026: внизу своей дорожки (картинка), для времени — rg.xe как раньше */
            ch.ev.push({ t: start + dur, k: 'move', x0: xv, x1: xv, t1: start + dur + .01 }); ch.ev.push({ t: start + dur, k: 'face', v: 1 }); ch.x = rg.xe;   // после катания стоит внизу горки, лицом к друзьям
            if (MK.ride.CLEAR) { const z0 = ch.z || 0, ok = xx => !Object.keys(C).some(o => o !== who && C[o].vis && (C[o].z || 0) === z0 && Math.abs(C[o].x - xx) < (wOf(who) + wOf(o)) / 2 + .025); let fx = null;   // 28.11.2026 (серия 40): кто съехал по одному, вставал в одну точку R — следующий съезжал в стоящего. Теперь съехал — отходит от горки на свободное место (вправо, к друзьям), место внизу горки свободно для следующего
              for (let xx = rg.xe + MK.ride.CLEAR; xx <= .93 && fx == null; xx += .02) if (ok(xx)) fx = xx;
              if (fx != null) { const wd = Math.abs(fx - rg.xe) / .22, t0 = start + dur + .05; ch.ev.push({ t: t0, k: 'move', x0: xv, x1: fx, t1: t0 + wd }); ch.x = fx; dur += wd + .05; for (let tt = t0 + .05, k = 0; tt < t0 + wd - .05; tt += .3, k++) sfx.push({ t: st0 + tt, n: 'crunch', v: .45 * (k % 2 ? .85 : 1) }); } } if (!MK.ride.CLEAR || xv !== ch.x) { if (ch.x === rg.xe && Math.abs(xv - rg.xe) > 1e-6) ch.ev.push({ t: start + dur + .02, k: 'move', x0: xv, x1: rg.xe, t1: start + dur + .6 }); } }
          if (AUTO_SFX[d] && step.sfx !== false) sfx.push({ t: st0 + s0 + (d === 'fall' ? .3 : d === 'clap' ? 0 : d === 'kick' ? .45 : d === 'throw' ? .45 : .05), n: AUTO_SFX[d], rep: d === 'clap' ? 4 : d === 'stomp' ? 3 : d === 'eat' ? 3 : 1, gap: d === 'stomp' ? .35 : d === 'eat' ? .5 : .22 });
          if (d === 'kick' || d === 'throw') { const p = d === 'throw' ? props.find(p => p.holder === who) : (props.find(p => p.id === step.prop) || props.filter(free).sort((a, b) => Math.abs(a.x - ch.x) - Math.abs(b.x - ch.x))[0]);
            if (p) { const fromX = d === 'throw' ? ch.x : p.x; const to = step.to && C[step.to] ? C[step.to].x : clamp(ch.x + (ch.face >= 0 ? 1 : -1) * (d === 'kick' ? .45 : .35), .05, .95);
              const tf = s0 + .45, fd = .5 + Math.abs(to - fromX) * .8; p.ev.push({ t: tf, holder: null, fly: { x0: fromX, x1: to, t1: tf + fd, h: d === 'kick' ? .9 : 1.2 }, x: to }); p.holder = null; p.x = to;
              if (step.to && C[step.to]) { p.ev.push({ t: tf + fd, holder: step.to }); p.holder = step.to; } } }
          if (d === 'take') { const p = props.find(p => p.id === step.prop) || props.filter(free).sort((a, b) => Math.abs(a.x - ch.x) - Math.abs(b.x - ch.x))[0]; if (p) { for (const q of props) if (q !== p && q.holder === who && q.vis) { q.ev.push({ t: s0 + .3, holder: null, x: ch.x - .05 * (ch.face || 1) }); q.holder = null; q.x = ch.x - .05 * (ch.face || 1); } p.ev.push({ t: s0 + .3, holder: who, tb: false }); p.holder = who; if (!p.vis) { p.ev.push({ t: s0 + .3, vis: true }); p.vis = true; } } }
          if (d === 'drop' && !step.into) { const p = props.find(p => p.holder === who); if (p) { const onT = TB != null && (FOOD.has(p.type) || (FLOAT_IN.has(p.type) && props.some(q => q.type === 'bowl' && !q.holder))); const tall = /^(umbrella|flag|ladder|bike|scooter|telescope|rod|net|sled|boat|guitar|drum|kite|broom|shovel|stick|lantern|teddy|box|basket|bucket|backpack|gift|pumpkin)$/.test(p.type);   // высокую вещь ставит сбоку, а не себе под нос
            const side = sd => { const x = ch.x + sd * (C[who].w / 2 + .045); return x > .06 && x < .94 && !Object.keys(C).some(o => o !== who && C[o].vis && Math.abs(C[o].x - x) < C[o].w / 2 + .03) ? x : null; };
            const xx = onT ? TB : tall ? (side(ch.x > .5 ? -1 : 1) ?? side(ch.x > .5 ? 1 : -1) ?? clamp(ch.x + (ch.x > .5 ? -1 : 1) * (C[who].w / 2 + .045), .05, .95)) : ch.x + .03 * (ch.face || 1); /* к середине кадра, где нет соседа */ p.ev.push({ t: s0 + .3, holder: null, x: xx, tb: onT }); p.holder = null; p.x = xx; } }
          if (d === 'push') { const p = props.find(p => p.type === 'boat' && p.tb && !p.holder && p.vis); if (p) p.ev.push({ t: s0 + .7, dip: true }); }   // 15.12.2026 (серия 69): толкнул кораблик в миске под воду — он выныривает
          if (d === 'release') { const p = props.find(p => p.holder === who && /^(balloon|airball)$/.test(p.type)); if (p) { const x1 = clamp(ch.x + (ch.x > .5 ? -1 : 1) * .05, .06, .94); p.ev.push({ t: s0 + .45, holder: null, x: x1, tb: false, let: p.type === 'balloon' ? 'up' : 'down', from: who }); p.holder = null; p.x = x1; } }   // 15.12.2026 (серия 69): с гелием — вверх, надутый ртом — вниз (multik-3d.js → letGo)
          if (d === 'inflate') { const p = props.find(p => p.holder === who && p.type === 'airball'); if (p) p.ev.push({ t: s0 + .1, infl: dur - (s0 - start) - .3 }); }
          if (d === 'give' && step.to && C[step.to]) { const p = props.find(p => p.holder === who); if (p) { p.ev.push({ t: s0 + .5, holder: step.to, from: who }); p.holder = step.to; } ch.ev.push({ t: s0, k: 'face', v: C[step.to].x >= ch.x ? 1 : -1 }); C[step.to].ev.push({ t: s0, k: 'face', v: C[step.to].x >= ch.x ? -1 : 1 }); }
        }
        if (step.to && step.say && C[step.to]) ch.ev.push({ t: start, k: 'face', v: C[step.to].x >= ch.x ? 1 : -1 });
        else if (step.say && ch && ch.vis && !step.with && who !== 'Р') {   // говорит — смотрит на собеседника (кто говорил перед ним, иначе ближайший), а не в пустоту; к зрителям — в экран
          const busy = ch.ev.some(e => (e.k === 'move' && e.t <= start + .6 && e.t1 >= start) || (e.k === 'act' && e.t <= start + .3 && e.t1 >= start)); let lp = null, lf = null; for (const e of ch.ev) { if (e.t > start + .2) continue; if (e.k === 'persist' && (!lp || e.t >= lp.t)) lp = e; if (e.k === 'face' && (!lf || e.t >= lf.t)) lf = e; }
          const mv = busy ? ch.ev.find(e => e.k === 'move' && e.t <= start + .6 && e.t1 >= start && e.t1 < start + 2.5 && ch.x > .02 && ch.x < .98) : null;   // договаривает на ходу — дошёл и повернулся к собеседнику
          const fT = mv ? mv.t1 + .3 : start;
          if ((!busy || mv) && !(lp && lp.v !== 'none') && !(lf && lf.t > start - .05 && lf.t <= start + .2)) {
            let pt = lastSpk && lastSpk !== who && C[lastSpk] && C[lastSpk].vis ? C[lastSpk] : null; if (!pt) { let nd = 9; for (const id in C) { const o = C[id]; if (id === who || !o.vis) continue; const d0 = Math.abs(o.x - ch.x); if (d0 < nd) { nd = d0; pt = o; } } }
            const v2 = /(^|[^а-яё])(зрител|дети,|ребята, привет|привет, ребята)/i.test(String(step.say)) || !pt || Math.abs(pt.x - ch.x) < .03 ? 0 : pt.x >= ch.x ? 1 : -1;
            if (mv || !lf || lf.v !== v2) ch.ev.push({ t: fT, k: 'face', v: v2 }); } }
        if (step.say && ch && who !== 'Р' && !step.with) lastSpk = who;
        if (step.say && !step.with) { let k = 0; for (const id in C) { const o = C[id]; if (id === who || !o.vis || Math.abs(o.x - ch.x) < .03) continue;
            if (o.ev.some(e => (e.k === 'move' && e.t <= start + 1.2 && e.t1 >= start) || (e.k === 'act' && e.t <= start + .6 && e.t1 >= start))) continue;   // идёт или занят делом — не дёргаем
            let lp = null, lf = null; for (const e of o.ev) { if (e.t > start) continue; if (e.k === 'persist' && (!lp || e.t >= lp.t)) lp = e; if (e.k === 'face' && (!lf || e.t >= lf.t)) lf = e; } if (lp && lp.v !== 'none') continue;   // лежит, сидит, спит
            const v2 = ch.x >= o.x ? 1 : -1; if (lf && lf.v === v2) continue; o.ev.push({ t: start + .25 + (k++ % 3) * .12, k: 'face', v: v2 }); } }
      }
      const vtext = stepVoiceText(step), lp = laughParts(step); let pre = 0;
      const laughAt = (t0, short) => { const ll = laughLine(ep, lib, who, tl_vi++, short); if (!ll) return 0; const a = audio[ll.key], ld = a ? a.dur : 1.1;
        speech.push({ t: st0 + t0, dur: ld, key: ll.key, who, text: ll.text, vocal: true }); if (ch) { beats.push({ t: t0, t1: t0 + ld, k: 'say', who, vocal: true, text: '' }); ch.ev.push({ t: t0, k: 'say', t1: t0 + ld, key: ll.key, text: ll.text, vocal: true }); ch.ev.push({ t: t0, k: 'act', n: 'laugh', t1: t0 + ld + .15 }); } return ld; };
      if (lp.pre) { pre = laughAt(start, !!vtext) + .12; dur = Math.max(dur, pre); }
      if (vtext) {
        const ln = lineFor(ep, lib, who || 'Р', vtext, step, stepVocalKind(step) ? tl_vi++ : 0); const a = ln && audio[ln.key]; const sd = a ? a.dur : estSpeech(vtext);
        const lg = step.do === 'laugh' && !step.say ? Math.min(laughGrp, 4) : 0, vt = step.say ? start + pre : start + (dur > 1.5 ? .15 : .05) + lg * .22;
        speech.push(Object.assign({ t: st0 + vt, dur: sd, key: ln && ln.key, who: who || 'Р', text: vtext, vocal: !step.say }, (step.whisper && step.say) || lg ? { soft: true } : {}));
        beats.push({ t: vt, t1: vt + sd, k: 'say', who: who || 'Р', emo: step.emotion, to: step.to, text: vtext, vocal: !step.say });
        if (ch) ch.ev.push({ t: vt, k: 'say', t1: vt + sd, key: ln && ln.key, text: vtext, vocal: !step.say });
        dur = Math.max(dur, (vt - start) + sd + (step.say ? (step.pause != null ? step.pause : .3) : .1));
        if (lp.post) { const ld = laughAt(vt + sd + .08, true); dur = Math.max(dur, (vt - start) + sd + .08 + ld + .25); }
        if (narrOver) { narrEnd = vt + sd; dur = 1.2; }   // герои действуют под рассказ, а не ждут, пока он кончится
      }
      if (!step.say && !step.do && !step.wait && step.emotion && !step.with) dur = Math.max(dur, .4);
      if (emoEv) emoEv.t1 = start + dur + (step.say ? 1.6 : 2.6); // эмоция держится реплику (или пару секунд молча) и мягко уходит — лицо не застывает грустным до конца сцены
      if (fastIn && step.do === 'enter' && step.who) arriveAt[step.who] = start + dur;
      if (!step.with) prevAct = step.do && CHORUS.has(step.do) && !step.say ? (prevAct && prevAct.d === step.do && prevAct.who !== step.who && start < prevAct.t + 1 ? { d: step.do, who: step.who, t: start, n: prevAct.n + 1 } : { d: step.do, who: step.who, t: start, n: 1 }) : step.say || step.do ? null : prevAct;
      prevStart = start; cur = Math.max(cur, start + (xg && xg.trail && step.do === 'exit' ? Math.min(dur, xGroup ? 1.5 : 2.2) : fastIn && step.do === 'enter' ? Math.min(dur, 1.1) : dur));   // ушли в конце сцены — склейка, когда уже пошли
    }
    for (const id in C) autoStand(C[id].ev);   // «присел» — посмотрел и встал сам, а не сидит на корточках до конца сцены
    props.forEach(p => p.ev.sort((a, b) => a.t - b.t));
    const sdur = Math.max(1.5, cur + (sc.tail != null ? sc.tail : .8));
    const inits = {}; for (const cs of sc.cast || []) if (C[cs.who]) inits[cs.who] = { x0: cs._x != null ? cs._x : cs.x != null ? cs.x : .5, face0: cs.face === 'left' ? -1 : cs.face === 'camera' ? 0 : 1, vis0: !cs.hidden };
    // главный предмет серии (ГЛАВНОЕ: …) — в кадре в первые 10 с: уже стоит / появляется сам — камера его покажет; нет — мелькнёт волшебством (крупнее обычного)
    let coldPx = null, mainAt = null, coldSky = false; const at0 = id => { if (!inits[id]) return null; const st = evalChar(inits[id], C[id].ev.slice().sort((a, b) => a.t - b.t), .15, {}, 0); return st.vis ? st.x : null; };   // где герой на первом кадре (null — его ещё нет)
    if (cold && MAIN) { const mt = MAIN.type, ex = props.filter(p => p.type === mt), visAt = p => p.vis0 ? 0 : (p.ev.find(e => e.vis === true) || { t: 99 }).t;
      const early = ex.filter(p => visAt(p) <= 10).sort((a, b) => visAt(a) - visAt(b))[0];
      if (early) { mainAt = visAt(early); if (mainAt < 1) { coldPx = early.h0 && C[early.h0] ? at0(early.h0) : early.x0; coldSky = mt === 'moon' || mt === 'rainbow' ? mt : false; } }
      else if (Array.isArray(ep.absent) && (!ep.absent.includes(mt) || ep.mainSet) && skyOk(mt, lspec)) {   /* «ГЛАВНОЕ: …» написано явно — показываем, даже если по сюжету его ищут */ const xs = Object.keys(C).filter(id => evalChar(inits[id], C[id].ev.slice().sort((a, b) => a.t - b.t), 1, {}, 0).vis).map(id => evalChar(inits[id], C[id].ev.slice().sort((a, b) => a.t - b.t), 1, {}, 0).x);
        const big0 = ex[0] ? ex[0].big : MAIN.big || 1, need = big0 > 1.2 ? .16 : .1; let x = .5, best = -1;
        for (const cx of [.5, .42, .58, .34, .66, .26, .74, .18, .82]) { const m = xs.length ? Math.min(...xs.map(v => Math.abs(v - cx))) : 1; if (m >= need) { x = cx; best = m; break; } if (m > best) { best = m; x = cx; } }
        const later = ex.length ? Math.min(...ex.map(visAt)) : 99, tOff = Math.max(3.5, Math.min(7.5, later - .4)), T1 = 1;
        props.push({ id: '__main', type: mt, open0: ex[0] ? ex[0].open0 : mt === 'pinecone', color: ex[0] ? ex[0].color : ep.mainColor || null, kind: ex[0] ? ex[0].kind : null, phase: ex[0] ? ex[0].phase : null, x, x0: x, holder: null, h0: null, decor: big0 > 1.2, big: big0 * 1.3, vis0: false, glow0: false, vis: false, teaser: true,
          ev: [{ t: T1, vis: true, fx: 'appear' }, { t: tOff, vis: false, fx: 'quiet' }] });
        sfx.push({ t: st0 + T1, n: 'magic' }); sfx.push({ t: st0 + T1 + .05, n: 'sparkle' }); evts.push({ t: st0 + T1, k: 'prop', type: mt, state: 'appear', teaser: true });
        coldPx = x; mainAt = T1; coldSky = mt === 'moon' || mt === 'rainbow' ? mt : false; } }
    if (cold && coldPx == null) { const kp = props.find(p => KEY_PROP.has(p.type) && (p.vis0 ? true : (p.ev.find(e => e.vis === true) || { t: 99 }).t < 1) && !p.decor && (!p.h0 || at0(p.h0) != null)); if (kp) coldPx = kp.h0 && C[kp.h0] ? at0(kp.h0) : kp.x0; }   // важная вещь с первых строк — «вещь + кто на неё смотрит»
    if (ep.autoCam !== false) {
      const manual = cam.slice(1).filter(c => !c.auto && !c.shake); const auto = directScene(beats, C, inits, manual, { cold: cold && !(sc.camera && sc.camera !== 'wide') ? { px: coldPx, sky: coldSky } : null, capWide: coldOn && !sc.camera, tempo: coldOn });   // всё новое в режиссуре — только при «Начало серии: новое»; «как было» — кадр в кадр как раньше
      if (auto[0] && auto[0].cold) { const c0 = auto.shift(); if (sc.camera === 'wide') { c0.t = 1.5; auto.unshift(c0); } else Object.assign(cam[0], c0, { t: 0 }); }   // «КАМЕРА: общий план» в начале — не дольше 1,5 с
      const keep = cam.slice(1).filter(c => !c.auto); cam.length = 1; cam.push(...auto, ...keep); cam.sort((a, b) => a.t - b.t);
      for (const b of beats) if (b.k === 'act' && b.d === 'ride' && b.t1 > b.t) {   // 25.11.2026: съезжает с горки — общий план на всё катание (горка позади компании), потом режиссура как обычно
        const a0 = b.t - .1; for (let i = cam.length - 1; i >= 1; i--) if (cam[i].auto && cam[i].t >= a0 - .05 && cam[i].t < b.t1 - .2) cam.splice(i, 1);
        cam.push({ t: Math.max(0, a0), mode: 'wide', cut: true, auto: true, ride: 'wide', on: b.who }); if (b.go && !beats.some(o => o !== b && o.k === 'act' && o.d === 'ride' && o.t < b.t1 && o.t1 > b.t)) cam.push({ t: b.go - .1, mode: 'wide', cut: true, auto: true, ride: 'go', on: b.who });   /* бежит на горку — общий план с горкой; съезжает — камера впереди него на склоне (multik-3d.js camFor) */ const nx = cam.find(c => c.t >= b.t1 - .2); if (!nx) { const lst = cam.filter(c => c.t < a0).pop(); if (lst && lst.mode !== 'wide') cam.push(Object.assign({}, lst, { t: b.t1 + .1, cut: true, auto: true, _mf: undefined, _mfc: undefined })); } cam.sort((a, c) => a.t - c.t); }
      for (const b of beats) if (b.k === 'act' && b.d === 'release' && b.ptype === 'balloon') {   // 15.12.2026 (серия 69): шарик поднимается — общий план, пока летит
        const a0 = Math.max(0, b.t + .1), e0 = b.t1 + 1.6; let back = null; for (let i = cam.length - 1; i >= 1; i--) if (cam[i].auto && !cam[i].shake && cam[i].t >= a0 - .6 && cam[i].t < e0) { if (!back || cam[i].t > back.t) back = cam[i]; cam.splice(i, 1); }
        if (!back) back = cam.filter(c => !c.shake && c.t <= a0).pop() || cam[0]; const ret = Object.assign({}, back, { t: e0, cut: true, auto: true, _mf: undefined, _mfc: undefined }); delete ret.cold; cam.push({ t: a0, mode: 'wide', cut: true, auto: true }, ret); cam.sort((a, c) => a.t - c.t); }
      if (coldOn && MAIN && !cam.some(c => c.mode === 'prop')) {   // 21.11.2026: «крупно вещь» — главный предмет серии на весь кадр:
        // (1) герой берёт его — в первой сцене всегда, дальше не чаще раза в минуту (в 32-й компас был мелким, стрелку не видно);
        // (2) предмет меняется на глазах (шишка закрывается под дождём) — показываем, как меняется
        const wins = [], tk = beats.find(b => b.k === 'act' && b.d === 'take' && b.ptype === MAIN.type && C[b.who]);
        const tkP = tk && props.find(p => p.type === MAIN.type && MK.propAt(p, (tk.t1 != null ? tk.t1 : tk.t + .9) + .1).holder === tk.who), tkOpen = tkP ? MK.propAt(tkP, (tk.t1 != null ? tk.t1 : tk.t + .9) + .2).openK > .5 : null;
        if (tk && (si === 0 || t + tk.t - lastPropCam >= 60 || (lastPropOpen != null && tkOpen != null && tkOpen !== lastPropOpen))) { /* или вещь уже другая (шишка была закрытой — теперь раскрыта) */ const t0 = Math.max(tk.t1 != null ? tk.t1 + .1 : tk.t + .9, cam[0] && cam[0].cold ? 1.8 : 0); wins.push({ t0, t1: t0 + 1.9, on: tk.who }); }
        for (const p of props) if (p.type === MAIN.type) for (const e of p.ev) if (e.open != null && e.t > .8) wins.push({ t0: e.t - .35, t1: e.t + 2.3, pid: p.id });
        for (const b of beats) if (b.k === 'act' && b.d === 'peer') { const mp = props.find(p => p.type === MAIN.type && !(p.big > 1) && !p.skyMoon && MK.propAt(p, b.t + .3).vis && MK.propAt(p, b.t + .3).holder !== b.who);   // (5) смотрит в лупу — показываем, что видно в лупу (корешок ростка в 34-й)
          if (mp) wins.push({ t0: b.t + .4, t1: b.t + 3.2, pid: mp.id, lens: /^(magnifier)$/.test((props.find(p => p.holder === b.who || MK.propAt(p, b.t + .3).holder === b.who) || {}).type || '') }); }
        if (props.some(q => q.type === 'bowl')) for (const p of props) if (p.type === MAIN.type) for (const e of p.ev) if ('holder' in e && !e.holder && e.tb) wins.push({ t0: e.t - .1, t1: e.t + 2.1, pid: p.id });
        if (props.some(q => q.type === 'bowl')) for (const p of props) if (p.type === 'boat' && p.type !== MAIN.type) for (const e of p.ev) if (e.dip || ('holder' in e && !e.holder && e.tb)) wins.push({ t0: e.t - (e.dip ? .5 : .1), t1: e.t + 2.1, pid: p.id, other: true });   // 15.12.2026 (серия 69): кораблик в миске — крупно, как плывёт и выныривает   // кладут в миску с водой — показываем, как плывёт
        { const S2 = global.MKScript; for (const b of beats) if (b.k === 'say' && b.who && C[b.who]) { const tx = b.text || '';   // (3) «Смотрите! Шишка закрылась!» или удивлённо с ним в лапах — показываем вещь, пока говорит
          const look = /(смотри|гляди|глянь)/i.test(tx) && S2 && S2.mainOf && (S2.mainOf(tx) || {}).type === MAIN.type, held = b.emo === 'surprised' && props.some(p => p.type === MAIN.type && MK.propAt(p, b.t + .2).holder === b.who);
          if ((look || held) && props.some(p => p.type === MAIN.type && MK.propAt(p, b.t + .3).vis)) wins.push({ t0: b.t + .15, t1: b.t + 2.15, on: held ? b.who : null }); } }
        if (si === (ep.scenes || []).length - 1) { let best = null;   // (4) в последней сцене появилась вещь-крючок («Вот росток!» в конце 33-й) — последнюю из появившихся крупно
          for (const p of props) if (p.type !== MAIN.type && !(p.big > 1) && !/^(tree|moon|rainbow|sun|cloud|door|house|rocket|tent|castle|snowman|puddle|garland|ghost|bat|easel|rock)$/.test(p.type)) { const e = p.ev.find(e => e.vis === true && (e.fx === 'appear' || e.fx === 'quiet') && e.t > .5); if (e && (!best || e.t > best.t)) best = { t: e.t, pid: p.id }; }
          if (best && !wins.some(w => Math.abs(w.t0 - best.t) < 4)) wins.push({ t0: best.t + .2, t1: best.t + 2.2, pid: best.pid, other: true }); }
        for (const w of wins) if (cam[0] && cam[0].cold && w.t0 < 1.8) { w.t1 += 1.8 - w.t0; w.t0 = 1.8; }   // первый план серии держим хотя бы 1,6 с
        wins.sort((a, b) => a.t0 - b.t0);
        for (const w of wins) { const { t0, t1 } = w; if (cam.some(c => c.mode === 'prop' && Math.abs(c.t - t0) < 3) || cam.some(c => !c.auto && !c.shake && c.t > t0 - .3 && c.t < t1) || t1 > sdur - .5) continue;
          let back = null; for (let i = cam.length - 1; i >= 1; i--) { const c = cam[i]; if (c.auto && !c.shake && c.t > t0 - .25 && c.t < t1 + .4) { if (!back || c.t > back.t) back = c; cam.splice(i, 1); } }
          if (!back) back = cam.filter(c => !c.shake && c.t <= t0).pop() || cam[0]; const ret = Object.assign({}, back, { t: t1, cut: true, auto: true }); delete ret.cold;
          cam.push(Object.assign({ t: t0, mode: 'prop', on: w.on || null, prop: w.other ? (props.find(p => p.id === w.pid) || {}).type : MAIN.type, cut: true, auto: true }, w.pid ? { pid: w.pid } : {}, w.lens ? { lens: true } : {}), ret); cam.sort((a, b) => a.t - b.t); lastPropCam = t + t0; { const sp = w.pid ? props.find(p => p.id === w.pid) : props.find(p => p.type === MAIN.type && (!w.on || MK.propAt(p, t1 - .1).holder === w.on)); if (sp) lastPropOpen = MK.propAt(sp, t1 - .1).openK > .5; } } } }
    segs.push({ kind: 'scene', t0: t, t1: t + sdur, sc, loc: buildLocation(lspec), lspec, lkey: canon(lspec), C, props, cam, idx: si, theme: sc.theme || ep.theme || null, cold: cold || undefined, mainAt: mainAt != null ? t + mainAt : undefined });
    music.push({ t0: t, t1: t + sdur, mood: sc.music || ep.music || 'happy' });
    t += sdur;
  }
  if (intro === 'after' && titleAt == null) intro = 'overlay';   // одна сцена или первая склейка слишком поздно — плашкой поверх действия
  if (intro === 'overlay' && segs[0] && segs[0].kind === 'scene') sfx.push({ t: OVERLAY_T[0] + .1, n: 'sparkle', v: .5 });
  const sub = MK.subCfg(lib, ep), sl = END ? subLine(ep, lib) : null; let subMarks = [];
  if (sub && sub.badge) { const TD = titleAt != null ? INTRO_DUR : 0, L = t - TITLE - TD, fr = L >= 90 ? [.3, .7] : L >= 30 ? [.5] : [];   // доли от действия, без заставки; на заставку не попадаем
    subMarks = fr.map(f => { let m = TITLE + L * f; if (titleAt != null && m >= titleAt) m += TD; if (titleAt != null && m < titleAt + TD && m + SUB_BADGE > titleAt) m = titleAt + TD + .5; return Math.round(m * 10) / 10; }).filter(m => m + SUB_BADGE <= t); }   // плашка в углу: длинная серия — дважды, короткая — раз
  if (END) { let say = null, end = END; if (sl) { const a = audio[sl.key], d = a ? a.dur : estSpeech(sl.subText); say = { who: sl.who, t: .8, dur: d, key: sl.key, text: sl.subText }; end = Math.max(END, say.t + d + 1.6); }
    const liked = /лайк/i.test((sl && sl.subText) || ''), tap = sub && sub.badge ? (say ? say.t + say.dur * (liked ? .62 : .55) : 2) : null, likeTap = tap != null && liked ? (say ? say.t + say.dur * .38 : 1.2) : null;   // лапка жмёт «лайк» на словах «поставить лайк», потом «Подписаться» — на «подписаться на канал»
    segs.push({ kind: 'end', t0: t, t1: t + end, say, tap, likeTap }); music.push({ t0: t, t1: t + end, mood: 'happy' });
    if (say) speech.push({ t: t + say.t, dur: say.dur, key: say.key, who: say.who, text: say.text, vocal: false });
    if (tap != null) sfx.push({ t: t + tap, n: 'pop' });
    t += end; }
  // музыка: склеиваем подряд одинаковые
  const mus = []; for (const m of music) { if (m.t1 == null) { const s = segs.find(s => s.t0 <= m.t0 && s.t1 > m.t0); m.t1 = s ? s.t1 : t; } const last = mus[mus.length - 1]; if (last && last.mood === m.mood && Math.abs(last.t1 - m.t0) < .01) last.t1 = m.t1; else mus.push(Object.assign({}, m)); }
  return { ep, lib, segs, dur: t, sfx, speech, music: mus, audio, sub: sub ? { marks: subMarks } : null, evts,
    intro: { mode: intro, at: titleAt != null ? titleAt : TITLE ? 0 : null, dur: titleAt != null ? INTRO_DUR : TITLE, ov: intro === 'overlay' ? OVERLAY_T : null } };
};
/** Проверка «Начало серии» (✍️ Мой сценарий → Проверить): через 30 с остаётся 25–40% детей — что в начале мешает.
 *  [{k, text, fix?}] — fix: 'opening' (включить новое начало) / {main: 'радуга'} (вписать «ГЛАВНОЕ: …»). */
MK.introCheck = function (ep, lib) {
  const out = []; let tl; try { tl = MK.compile(ep, lib, {}); } catch (e) { return out; }
  const sc0 = (ep.scenes || [])[0]; if (!sc0) return out;
  const opening = MK.openingCfg(lib), hero = st => st.who && st.who !== 'Р', S2 = global.MKScript, objName = ty => (S2 && S2.OBJECTS && S2.OBJECTS[ty]) || ty;
  const nameOf = id => { const c = (lib.characters || {})[id], e2 = (ep.characters || []).find(x => x.id === id); return (c && c.spec && c.spec.name) || (e2 && e2.name) || id; };
  const steps = sc0.steps || [], lines = steps.filter(st => !st.with && (st.say || st.do || st.wait || (st.prop && st.state)));
  const iAll = lines.findIndex(st => st.say && hero(st)), cut0 = iAll < 0 ? steps.length : steps.indexOf(lines[iAll]);
  const ent = [...new Set(steps.slice(0, cut0).filter(st => st.do === 'enter' && st.who).map(st => nameOf(st.who)))];
  const cnt = opening === 'new' ? lines.filter((st, i) => !(st.do === 'enter' && !st.say && (iAll < 0 || i < iAll))) : lines, iFirst = cnt.findIndex(st => st.say && hero(st));   // при новом начале входы ничего не стоят — их не считаем
  if (ent.length) out.push(opening === 'new' ? { k: 'enter', text: `Первая сцена начинается со входа (${ent.join(', ')}) — поставлю их сразу на места, без проходки; первая речь — с первой секунды.` }
    : { k: 'enter', text: `Первая сцена начинается со входа (${ent.join(', ')}) — пока герои идут, дети уходят. Включи «Начало серии: новое» — поставлю их сразу на места.`, fix: 'opening' });
  const firstV = steps.find(st => stepVoiceText(st));
  if (firstV && firstV.say && !hero(firstV)) { const d = estSpeech(stepVoiceText(firstV)); if (d > 6) out.push({ k: 'narr', text: `Серия начинается с рассказчика ≈${Math.round(d)} с.${opening === 'new' ? ' Прочитаю его поверх действия (герои уже двигаются, камера на них), но' : ''} лучше начать с реплики героя, а рассказ сделать короче 6 с.` }); }
  const M = MK.mainOf(ep, lib), s0 = tl.segs.find(x => x.kind === 'scene');
  if (!M) { const cand = (s0 ? s0.props : []).find(p => !p.decor && p.type !== 'decor') || (ep.scenes || []).flatMap(x => x.props || []).find(p => !p.decor);
    out.push({ k: 'main', text: `Главный предмет серии не найден: в названии нет вещи, которую я умею показать.${cand ? ` Например: «ГЛАВНОЕ: ${objName(cand.type)}».` : ' Допиши строку «ГЛАВНОЕ: …».'} Он будет в кадре в первые 10 секунд и на обложке.`, fix: cand ? { main: objName(cand.type) } : null }); }
  else { const at = s0 && s0.mainAt != null ? s0.mainAt - s0.t0 : null;
    if (at == null || at > 10) out.push({ k: 'main', text: `Главный предмет «${objName(M.type)}» не в кадре в первые 10 секунд${(ep.absent || []).includes(M.type) && !ep.mainSet ? ' — по сюжету он появляется позже, заранее не показываю (если всё-таки показать — допиши строку «ГЛАВНОЕ: …»)' : ''}. Хорошо, если он появится или о нём скажут в первых строках.` }); }
  if (iFirst > 2) out.push({ k: 'late', text: `Первая реплика героя — только в ${iFirst + 1}-й строке первой сцены. Лучше, чтобы герой заговорил в первых трёх строках.` });
  if (iFirst < 0 && lines.length) out.push({ k: 'late', text: 'В первой сцене герои ничего не говорят — первая реплика героя должна быть в первых трёх строках.' });
  const END = tl.segs.find(x => x.kind === 'end'), tEnd = END ? END.t0 : tl.dur, scT = tl.segs.filter(x => x.kind === 'scene' || x.kind === 'title').map(x => x.t0);
  const ev = tl.evts.filter(e => e.k !== 'sfx' || !/^(step|tap|crunch)$/.test(e.n)).map(e => e.t);
  // новый герой знакомится дольше ~30 с без действия
  for (const c of ep.characters || []) { let t0 = null; for (const sg of tl.segs) { if (sg.kind !== 'scene' || !sg.C[c.id]) continue; const cd = sg.C[c.id], vs = sg.sc.cast.find(x => x.who === c.id); const tv = vs && !vs.hidden ? 0 : (cd.ev.find(e => e.k === 'vis' && e.v) || {}).t; if (tv != null) { t0 = sg.t0 + tv; break; } }
    if (t0 == null) continue; const nx = ev.filter(t => t > t0 + .5).concat(scT.filter(t => t > t0)).sort((a, b) => a - b)[0]; const gap = (nx != null ? nx : tEnd) - t0;
    if (gap > 30) out.push({ k: 'newhero', text: `${c.name || nameOf(c.id)} знакомится ≈${Math.round(gap)} с одними разговорами (с ${fmtT(t0)}). Пусть в первые 30 с что-то случится: появится вещь, кто-то прыгнет, упадёт, зазвучит звук.` }); }
  // отрезки дольше минуты без события
  const all = [0, ...ev, ...scT].filter(t => t <= tEnd).sort((a, b) => a - b); for (let i = 0; i < all.length; i++) { const a = all[i], b = i + 1 < all.length ? all[i + 1] : tEnd; if (b - a > 60) out.push({ k: 'quiet', text: `С ${fmtT(a)} до ${fmtT(b)} (≈${Math.round(b - a)} с) — одни разговоры, ничего не происходит. Добавь событие: вещь появилась/исчезла, большое действие, звук, новый герой, погода.` }); }
  if (tl.dur > 540) out.push({ k: 'long', text: `Серия ≈${fmtT(tl.dur)} — длиннее 9 минут. Лучше поставить «Длина серии» поменьше: разделю на части.` });
  return out;
};
function fmtT(t) { t = Math.max(0, Math.round(t)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); }
/** Где предмет в момент t: {holder, x, air} */
MK.propAt = function (p, t) { let holder = p.h0 || null, x = p.x0 != null ? p.x0 : p.x, air = 0, vis = p.vis0 !== false, glow = !!p.glow0, fx = null, fxT = 0, glowT = -9, tb = !!p.tb0, open = !!p.open0, openT = -9, pa0 = 0, pa1 = 0, paT = -9, lt = p.rise0 ? 'up' : null, ltT = -99, ltF = null, pullT = null, infl = p.flat ? .3 : 1, dipT = null; if (p.x0 == null) p.x0 = p.x;
  for (const e of p.ev) { if (e.t > t) break; if (e.let) { lt = e.let; ltT = e.t; ltF = e.from || null; pullT = null; } else if (e.holder && lt) { pullT = lt === 'up' ? e.t : null; lt = null; } if (e.dip) dipT = e.t; if (e.infl) infl = .3 + .7 * ease(clamp((t - e.t) / e.infl, 0, 1)); if (e.paint != null) { pa0 = pa1; pa1 = e.paint; paT = e.t; } if ('holder' in e) holder = e.holder || null; if (e.tb != null) tb = e.tb; if (e.open != null) { open = e.open; openT = e.t; } if (e.vis != null) vis = e.vis; if (e.fx) { fx = e.fx; fxT = e.t; } if (e.glow != null) { glow = e.glow; glowT = e.t; } if (e.fly) { const k = clamp((t - e.t) / (e.fly.t1 - e.t), 0, 1); if (k < 1) { x = lerp(e.fly.x0, e.fly.x1, k); air = Math.sin(k * Math.PI) * e.fly.h; holder = null; } else x = e.fly.x1; } else if (e.x != null) x = e.x; }
  const ok = clamp((t - openT) / 1.3, 0, 1); return { holder, x, air, vis, glow, glowK: glow ? Math.min(1, (t - glowT) / .6) : 0, fx, fxAge: fx ? t - fxT : 99, tb: tb && !holder && !air, openK: open ? ease(ok) : openT > 0 ? 1 - ease(ok) : 0, paintK: pa0 + (pa1 - pa0) * clamp((t - paT) / 2.2, 0, 1), let: lt, letAge: t - ltT, letFrom: ltF, pullAge: pullT != null ? t - pullT : 9, infl, dipAge: dipT != null ? t - dipT : 99 }; };
function faceVal(v, ch, C) { if (v === 'left') return -1; if (v === 'right') return 1; if (v === 'camera' || v === 'front') return 0; if (C[v]) return C[v].x >= ch.x ? 1 : -1; return ch.face; }

// состояние персонажа в момент t (время сцены)
function charState(cdef, t) {
  const s = { x: cdef.x0 !== undefined ? cdef.x0 : 0, face: 1, emo: 'neutral', vis: true, persist: 'none', pt: 0, act: null, walk: { on: false }, talk: 0, et: 9 };
  return s;
}
// ---------- форма рта по звукам реплики: «а» — широко, «о/у» — трубочкой, «и/е» — в улыбку, «м/б/п» — губы смыкаются ----------
const VIS_V = { 'а': [.8, .1, 1], 'я': [.8, .1, 1], 'о': [.35, .9, .85], 'ё': [.35, .9, .85], 'у': [.12, 1, .55], 'ю': [.12, 1, .55], 'ы': [.6, 0, .6], 'и': [1, 0, .5], 'е': [.85, 0, .7], 'э': [.85, 0, .75] };
const VIS_C = { 'м': 1, 'б': 1, 'п': 1, 'в': .55, 'ф': .55 };
const visCache = new Map();
function visSeq(text) { let q = visCache.get(text); if (q) return q; q = []; let tot = 0;
  for (const ch of String(text).toLowerCase()) { let u = null;
    if (VIS_V[ch]) u = { v: VIS_V[ch], w: 1.4 }; else if (/[а-яё]/.test(ch)) u = { c: VIS_C[ch] || 0, w: .75 }; else if (/[,.!?…;:—]/.test(ch)) u = { pause: 1, w: 2.2 }; else if (/\s/.test(ch)) u = { w: .3 };
    if (u) { u.a = tot; tot += u.w; q.push(u); } }
  q.tot = tot; if (visCache.size > 400) visCache.clear(); visCache.set(text, q); return q; }
MK.viseme = function (text, k, d) { const q = visSeq(text); if (!q.length || !q.tot) return null; const pos = clamp((k - .04) / Math.max(.2, d - .14), 0, 1) * q.tot;
  let i = 0; while (i < q.length - 1 && q[i].a + q[i].w <= pos) i++;
  let pv = null, nv = null, pd = 9, nd = 9; for (let j = i; j >= 0 && !pv; j--) if (q[j].v) { pv = q[j]; pd = pos - (q[j].a + q[j].w * .5); } for (let j = i; j < q.length && !nv; j++) if (q[j].v) { nv = q[j]; nd = (q[j].a + q[j].w * .5) - pos; }
  const A = pv || nv, B = nv || pv; if (!A) return { w: .5, r: .2, o: .6, c: 0 }; const f = A === B ? 0 : clamp(pd / Math.max(.01, pd + nd), 0, 1), sm = f * f * (3 - 2 * f);
  const u = q[i]; return { w: lerp(A.v[0], B.v[0], sm), r: lerp(A.v[1], B.v[1], sm), o: lerp(A.v[2], B.v[2], sm), c: u.c || 0 }; };
MK.FALL_UP = 3.0;   // 04.12.2026: упал — полежал ~2 с и сам встал (через столько секунд от начала падения); 0 — лежит до «X встаёт.», как было (43f: Рон пролежал всю первую сцену, ~40 с)
function autoStand(ev) {   // присел на корточки → через ~4 с (или перед тем, как пойти) встаёт; упал → через MK.FALL_UP встаёт; «прячется» — сидит, пока не скажут
  ev.sort((a, b) => a.t - b.t);
  for (let i = 0; i < ev.length; i++) { const e = ev[i]; if (e.k !== 'persist' || !(e.v === 'crouch' || (e.v === 'fallen' && MK.FALL_UP > 0))) continue;
    const fl = e.v === 'fallen', sd = fl ? .6 : .45;
    let up = e.t + (fl ? MK.FALL_UP : 4); const nextP = ev.find((x, j) => j > i && x.k === 'persist'); const mv = ev.find((x, j) => j > i && x.k === 'move' && x.t > e.t);
    if (mv && mv.t - .5 < up) up = Math.max(e.t + .8, mv.t - .5);
    for (const a of ev) if (a.k === 'act' && a.t <= up && a.t1 > up && a.n !== 'stand') up = a.t1;   // не посреди действия
    if (nextP && nextP.t <= up + .5) continue;
    ev.push({ t: up, k: 'act', n: 'stand', t1: up + sd }, { t: up + sd, k: 'persist', v: 'none' }); ev.sort((a, b) => a.t - b.t); }
}
MK.evalChar = (...a) => evalChar(...a);   // для проверок
function evalChar(init, ev, t, audio, T) {
  let rode = false, rodeTrk, rodeLane, x = init.x0, face = init.face0, faceFrom = init.face0, faceT = -9, emo = 'neutral', emoT = -9, emoT1 = Infinity, vis = init.vis0, persist = 'none', prev = 'none', pT = 0, act = null, walk = { on: false }, talk = 0, thinkText = null, vz = null;
  for (const e of ev) {
    if (e.t > t) break;
    switch (e.k) {
      case 'move': { const p = clamp((t - e.t) / (e.t1 - e.t), 0, 1); x = lerp(e.x0, e.x1, p); if (p < 1) { walk = { on: true, run: e.run, style: e.style, side: e.side, ph: (t - e.t) * (e.run ? 15 : e.style ? 6 : 9.5), x0: e.x0, x1: e.x1 }; } else walk = { on: false }; break; }
      case 'face': if (e.v !== face) { faceFrom = face; face = e.v; faceT = e.t; } break;
      case 'emo': emo = e.v; emoT = e.t; emoT1 = e.t1 != null ? e.t1 : Infinity; break;
      case 'vis': vis = e.v; break;
      case 'persist': prev = persist; persist = e.v; pT = e.t; break;
      case 'act': if (t < e.t1) act = { n: e.n, p: (t - e.t) / (e.t1 - e.t), t: t - e.t, to: e.to, trk: e.trk, lane: e.lane }, thinkText = e.text; else if (e.n === 'ride') { rode = true; rodeTrk = e.trk; rodeLane = e.lane; } break;
      case 'say': if (t < e.t1) { const a = audio[e.key]; if (a && a.env) { const i = Math.floor((t - e.t) * 50); talk = clamp((a.env[i] || 0) * 3.2, 0, 1); } else { const k = t - e.t; talk = (Math.sin(k * 21) * .5 + .5) * (Math.sin(k * 5.3) * .3 + .7) * (k > e.t1 - e.t - .15 ? 0 : 1); } vz = e.vocal ? null : MK.viseme(e.text || '', t - e.t, e.t1 - e.t); } break;
    }
  }
  const fk = ease((t - faceT) / .22); const fv = lerp(faceFrom, face, fk);
  let emoK = 1; if (t > emoT1 && emo !== 'sleepy') { emoK = clamp(1 - (t - emoT1) / .8, 0, 1); if (emoK <= 0) { emo = 'neutral'; emoK = 1; } }
  return { x, face: fv, emo, emoK, et: t - emoT, vis, persist, prev, pt: t - pT, act, walk, talk, thinkText, vz, rode, rodeTrk, rodeLane };
}

function camTarget(c, seg, t, S) {
  const pos = id => { const cd = seg.C[id]; if (!cd) return null; const st = S[id]; return st ? { x: st.x * W, y: GROUND - (seg._h[id] || .9) * UNIT * .55, h: seg._h[id] || .9 } : null; };
  let cx = W / 2, cy = H / 2, z = 1;
  if (c.mode === 'close' || c.mode === 'medium' || c.mode === 'prop') { const p = pos(c.on || Object.keys(seg.C)[0]); if (p) { z = c.zoom || (c.mode !== 'medium' ? 2.3 : 1.55); cx = p.x; cy = c.mode !== 'medium' ? GROUND - p.h * UNIT * .75 : GROUND - p.h * UNIT * .55; } }
  else if (c.mode === 'two') { const ids = Array.isArray(c.on) ? c.on : Object.keys(seg.C).slice(0, 2); const a = pos(ids[0]), b = pos(ids[1]); if (a && b) { cx = (a.x + b.x) / 2; z = c.zoom || clamp(W * .62 / (Math.abs(a.x - b.x) + 300), 1, 1.9); cy = GROUND - Math.max(a.h, b.h) * UNIT * .6; } }
  else if (c.mode === 'pan') { cx = (c.on != null ? +c.on : .5) * W; z = c.zoom || 1.3; cy = GROUND - UNIT * .5; }
  else if (c.mode === 'group') { const ps = (c.ids || Object.keys(seg.C)).map(pos).filter(Boolean); const xs = ps.map(p => p.x).concat((c.px || []).map(x => x * W)); if (xs.length) { const lo = Math.min(...xs), hi = Math.max(...xs); cx = (lo + hi) / 2; z = clamp(W * .7 / (hi - lo + 420), 1, 1.8); cy = GROUND - UNIT * .5; } }
  const hw = W / (2 * z), hh = H / (2 * z); cx = clamp(cx, hw, W - hw); cy = clamp(cy, hh, H - hh);
  return { cx, cy, z };
}

// ---------- рендер кадра ----------
/** Кадр в два шага (для сборки): сейчас — надписи и заказ картинки видеокарте, потом (finish) — картинка под надписи. Пока видеокарта рисует, телефон успевает сжать предыдущий кадр. */
MK.renderSplit = function (ctx, tl, T) { const M3 = global.MK3D; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height); ctx.restore();
  if (M3) { M3._defer = true; M3._blit = null; } let blit = null; try { MK.render(ctx, tl, T); blit = M3 && M3._blit; } finally { if (M3) { M3._defer = false; M3._blit = null; } }
  return () => { if (blit) blit(); }; };
MK.render = function (ctx, tl, T) {
  const seg = tl.segs.find(s => T >= s.t0 && T < s.t1) || tl.segs[tl.segs.length - 1];
  if (!seg) { ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); return; }
  const t = T - seg.t0;
  ctx.save();
  const card = seg.kind === 'title' || seg.kind === 'end', use3d = tl.style === '3d' && global.MK3D && global.MK3D.ready && !(card && global.MK3D._noMsaa); // облегчённый режим: заставки рисуем плоскими (5 пушистых героев сразу — самый тяжёлый кадр)
  if (use3d) { global.MK3D.draw(ctx, tl, seg, t, T); if (seg.kind === 'title' || seg.kind === 'end') drawCard(ctx, tl, seg, t, T, true); }
  else if (seg.kind === 'title' || seg.kind === 'end') drawCard(ctx, tl, seg, t, T);
  else drawScene(ctx, tl, seg, t, T);
  if (seg.kind === 'scene' && seg.cam) { let cs = null; for (const c of seg.cam) if (!c.shake && c.t <= t) cs = c;   // 21.11.2026: «вид в лупу» — круглое окошко с оправой, пока камера показывает, что видно в лупу
    if (cs && cs.lens) { const k = Math.min(1, (t - cs.t) / .25), cw = W, ch = H, r = Math.min(cw, ch) * (.62 - .12 * (1 - k)), x = cw / 2, y = ch / 2;
      ctx.save(); ctx.beginPath(); ctx.rect(0, 0, cw, ch); ctx.arc(x, y, r, 0, Math.PI * 2, true); ctx.fillStyle = 'rgba(20,14,8,.93)'; ctx.fill('evenodd');
      ctx.lineWidth = r * .07; ctx.strokeStyle = '#3b2210'; ctx.beginPath(); ctx.arc(x, y, r + r * .03, 0, Math.PI * 2); ctx.stroke(); ctx.lineWidth = r * .045; ctx.strokeStyle = '#e8b33c'; ctx.beginPath(); ctx.arc(x, y, r + r * .03, 0, Math.PI * 2); ctx.stroke();
      ctx.lineWidth = r * .03; ctx.strokeStyle = 'rgba(255,255,255,.45)'; ctx.beginPath(); ctx.arc(x, y, r * .82, Math.PI * 1.1, Math.PI * 1.35); ctx.stroke(); ctx.restore(); } }
  // переходы
  const si = tl.segs.indexOf(seg), sameP = tl.segs[si - 1], sameN = tl.segs[si + 1], same = o => o && o.kind === 'scene' && seg.kind === 'scene' && o.lkey === seg.lkey;
  const fin = same(sameP) ? 1 : clamp(t / .4, 0, 1), fout = same(sameN) ? 1 : clamp((seg.t1 - T) / .4, 0, 1), a = 1 - Math.min(fin, fout);
  if (a > 0 && !(seg === tl.segs[0] && t < .4)) { ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.fillRect(0, 0, W, H); }   // первый кадр серии — сразу картинка, без чёрного
  if (tl.intro && tl.intro.ov && seg.kind === 'scene') drawIntroBadge(ctx, tl, T);   // «Кот Барсик · Серия N» плашкой поверх действия
  if (tl.sub) drawSub(ctx, tl, seg, t, T, use3d);   // «Подписаться на канал»
  // субтитры
  if (tl.ep.subtitles) { const sp = tl.speech.find(s => T >= s.t && T < s.t + s.dur); if (sp) drawSubtitle(ctx, sp, tl.lib); }
  ctx.restore();
};
const SUB_BADGE = 7, SUB_TAP = 3.3, LIKE_TAP = 1.8, SUB_FONT = '-apple-system, "SF Pro Rounded", "Arial Rounded MT Bold", "DejaVu Sans", sans-serif';
/** Без слов (Михаил 23.11.2026, «на будущее сделай такое правило»): картинка серии одна для всех языков дубляжа, поэтому заставка, «Продолжение следует…»
 *  и кнопки подписки рисуются без букв — цифра серии, лапка, колокольчик, «▶ следующая». Вернуть надписи: lib.settings.words = true или ep.words = true. */
MK.wordless = (tl) => { const s = (tl && tl.lib && tl.lib.settings) || {}; return !(s.words === true || (tl && tl.ep && tl.ep.words === true)); };
let WORDLESS = true;   /* кнопки подписки: ставит drawSub по серии; для Shorts (MK._sub) — без слов */
/** Колокольчик (центр x,y; s=1 — около 64 пикселей ростом). */
function bellIcon(ctx, x, y, s, fill) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = fill;
  ctx.beginPath(); ctx.moveTo(-27, 17); ctx.quadraticCurveTo(-19, 10, -19, -4); ctx.bezierCurveTo(-19, -24, -10, -30, 0, -30); ctx.bezierCurveTo(10, -30, 19, -24, 19, -4); ctx.quadraticCurveTo(19, 10, 27, 17); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.arc(0, 23, 7.5, 0, Math.PI * 2); ctx.fill(); ctx.beginPath(); ctx.arc(0, -32, 5, 0, Math.PI * 2); ctx.fill(); ctx.restore(); }
/** Отпечаток лапки (центр x,y; s=1 — около 60 пикселей). */
function pawPrint(ctx, x, y, s, fill, rot) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0); ctx.scale(s, s); ctx.fillStyle = fill;
  ctx.beginPath(); ctx.ellipse(0, 10, 19, 15, 0, 0, Math.PI * 2); ctx.fill();
  for (const [tx, ty, a] of [[-22, -8, -.35], [-8, -20, -.12], [8, -20, .12], [22, -8, .35]]) { ctx.beginPath(); ctx.ellipse(tx, ty, 7.5, 10, a, 0, Math.PI * 2); ctx.fill(); }
  ctx.restore(); }
/** Значок серии: круг с номером и лапкой (цифры понятны на любом языке). */
function numBadge(ctx, cx, cy, r, num) { if (r <= 1) return; ctx.save(); ctx.translate(cx, cy);
  ctx.shadowColor = 'rgba(0,0,0,.32)'; ctx.shadowBlur = r * .2; ctx.shadowOffsetY = r * .07;
  const g = ctx.createLinearGradient(0, -r, 0, r); g.addColorStop(0, '#ffb35c'); g.addColorStop(1, '#ff6e46'); ctx.beginPath(); ctx.arc(0, 0, r, 0, Math.PI * 2); ctx.fillStyle = g; ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.lineWidth = r * .09; ctx.strokeStyle = '#ffd23f'; ctx.stroke(); ctx.lineWidth = r * .035; ctx.strokeStyle = '#3a1d10'; ctx.beginPath(); ctx.arc(0, 0, r * 1.045, 0, Math.PI * 2); ctx.stroke();
  pawPrint(ctx, -r * .62, -r * .62, r / 150, '#ffe36b', -.5);
  if (num) { const sz = Math.round(r * (String(num).length > 2 ? .82 : 1.02)); ctx.font = `900 ${sz}px ${SUB_FONT}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    ctx.lineWidth = sz * .2; ctx.strokeStyle = '#3a1d10'; ctx.strokeText(num, 0, r * .06); ctx.fillStyle = '#fff'; ctx.fillText(num, 0, r * .06); }
  ctx.restore(); }
/** «Продолжение следует» без слов: белая плашка с синим «▶» и номером следующей серии. */
function nextBadge(ctx, cx, cy, sc, num) { if (sc <= .01) return; const w = num ? 380 : 220, h = 170; ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc);
  ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 9; subRR(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.fillStyle = '#ffffff'; ctx.fill(); ctx.shadowColor = 'transparent'; ctx.lineWidth = 8; ctx.strokeStyle = '#ffd23f'; ctx.stroke();
  const tx = num ? -w / 2 + 92 : 0; ctx.fillStyle = '#3e6be0'; ctx.beginPath(); ctx.moveTo(tx - 30, -44); ctx.lineTo(tx + 46, 0); ctx.lineTo(tx - 30, 44); ctx.closePath(); ctx.lineJoin = 'round'; ctx.lineWidth = 14; ctx.strokeStyle = '#3e6be0'; ctx.stroke(); ctx.fill();
  if (num) { ctx.font = `900 112px ${SUB_FONT}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#3a1d10'; ctx.fillText(num, w / 2 - 118, 6); }
  ctx.restore(); }
/** Заставка и конец без слов. side — значок серии в углу (в 3D посередине стоит главная вещь серии). */
function wordlessCard(ctx, tl, t, title, side) { const ep = tl.ep, k = ease(t / .6), b = 1 + Math.sin(clamp(t / .6, 0, 1) * Math.PI) * .08;
  if (title) { const r = (side ? 118 : 150) * k * b; numBadge(ctx, side ? 40 + 140 : W / 2, side ? 40 + 140 : H * .3, r, ep.episode != null ? String(ep.episode) : ''); }
  else nextBadge(ctx, W / 2, H * .3, k * b, ep.episode != null && !ep.endText ? String(ep.episode + 1) : ''); }
function subRR(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
/** Кнопка «ПОДПИСАТЬСЯ» (центр cx,cy): до щелчка красная и чуть дышит, в момент щелчка вдавливается, после — серая «✓ ВЫ ПОДПИСАНЫ» и сердечки. */
function subButton(ctx, cx, cy, sc, k, tap) {
  const done = k >= tap, press = k > tap - .1 && k < tap + .12 ? .9 : 1, pulse = done ? 1 : 1 + Math.sin(k * 5.5) * .035, w = WORDLESS ? 250 : 440, h = 106;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(sc * press * pulse, sc * press * pulse);
  ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 7; subRR(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.fillStyle = done ? '#ececf1' : '#ff2a2a'; ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.lineWidth = 6; ctx.strokeStyle = done ? '#c3c3cc' : '#b30d0d'; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  if (WORDLESS) { if (!done) bellIcon(ctx, 0, 1, 1.08, '#fff');   /* без слов: красная кнопка с колокольчиком → серая с галочкой */
    else { bellIcon(ctx, 34, 1, .92, '#8a8a96'); ctx.lineWidth = 11; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.strokeStyle = '#2fb14a'; ctx.beginPath(); ctx.moveTo(-62, 2); ctx.lineTo(-46, 19); ctx.lineTo(-16, -18); ctx.stroke(); } }
  else if (!done) { ctx.font = `900 48px ${SUB_FONT}`; ctx.fillStyle = '#fff'; ctx.fillText('ПОДПИСАТЬСЯ', 0, 3); }
  else { ctx.font = `900 40px ${SUB_FONT}`; const tw = ctx.measureText('ВЫ ПОДПИСАНЫ').width, x0 = -(tw + 52) / 2; ctx.fillStyle = '#4a4a58'; ctx.fillText('ВЫ ПОДПИСАНЫ', x0 + 52 + tw / 2, 3);
    ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.strokeStyle = '#2fb14a'; ctx.beginPath(); ctx.moveTo(x0 + 4, 2); ctx.lineTo(x0 + 16, 15); ctx.lineTo(x0 + 38, -14); ctx.stroke(); }
  ctx.restore();
  if (done && k - tap < 1.3) { const q = (k - tap) / 1.3, r = rng(7); for (let i = 0; i < 9; i++) { const an = -Math.PI * (.08 + .84 * i / 8) + (r() - .5) * .3, d = (90 + r() * 70) * sc * ease(q * 1.6) + 40 * sc, s2 = (14 + r() * 10) * sc * (1 - q * .5);
    ctx.save(); ctx.globalAlpha = clamp((1 - q) * 1.6, 0, 1); ctx.translate(cx + Math.cos(an) * d * 1.9, cy + Math.sin(an) * d); ctx.rotate((r() - .5) * .8); ctx.fillStyle = ['#ff4d6d', '#ff8fab', '#ffd23f'][i % 3];
      ctx.beginPath(); ctx.moveTo(0, s2 * .35); ctx.bezierCurveTo(-s2 * 1.1, -s2 * .45, -s2 * .45, -s2 * 1.2, 0, -s2 * .45); ctx.bezierCurveTo(s2 * .45, -s2 * 1.2, s2 * 1.1, -s2 * .45, 0, s2 * .35); ctx.fill(); ctx.restore(); } }
}
/** Кнопка «лайк» (круг с пальцем вверх, центр cx,cy): до щелчка белая, палец бледный; после — синяя, палец яркий, «+1» и сердечки (22.11.2026). */
function likeButton(ctx, cx, cy, sc, k, tap) {
  const done = k >= tap, press = k > tap - .1 && k < tap + .12 ? .88 : 1, pulse = done ? 1 : 1 + Math.sin(k * 5.5 + 1) * .04, R = 56;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(sc * press * pulse, sc * press * pulse);
  ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 7; ctx.beginPath(); ctx.arc(0, 0, R, 0, Math.PI * 2); ctx.fillStyle = done ? '#3ea6ff' : '#ffffff'; ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.lineWidth = 6; ctx.strokeStyle = done ? '#1b6fd1' : '#c9ced8'; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `62px "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", ${SUB_FONT}`; ctx.globalAlpha = done ? 1 : .7; ctx.fillText('👍', 0, 4); ctx.globalAlpha = 1;
  ctx.restore();
  if (done && k - tap < 1.2) { const q = (k - tap) / 1.2; ctx.save(); ctx.globalAlpha = clamp((1 - q) * 1.8, 0, 1); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 ${Math.round(46 * sc)}px ${SUB_FONT}`; ctx.lineWidth = 8 * sc; ctx.strokeStyle = '#ffffff'; const px = cx - (62 + 18 * ease(q)) * sc, py = cy - (52 + 26 * ease(q)) * sc; ctx.strokeText('+1', px, py); ctx.fillStyle = '#1b6fd1'; ctx.fillText('+1', px, py);   /* «+1» слева сверху от кнопки — не наезжает на «Нравится мультик?» */ ctx.restore();
    const r = rng(9); for (let i = 0; i < 6; i++) { const an = -Math.PI * (.15 + .7 * i / 5) + (r() - .5) * .3, d = (60 + r() * 40) * sc * ease(q * 1.6) + 30 * sc, s2 = (12 + r() * 8) * sc * (1 - q * .5);
      ctx.save(); ctx.globalAlpha = clamp((1 - q) * 1.6, 0, 1); ctx.translate(cx + Math.cos(an) * d * 1.3, cy + Math.sin(an) * d); ctx.fillStyle = ['#ff4d6d', '#3ea6ff', '#ffd23f'][i % 3];
        ctx.beginPath(); ctx.moveTo(0, s2 * .35); ctx.bezierCurveTo(-s2 * 1.1, -s2 * .45, -s2 * .45, -s2 * 1.2, 0, -s2 * .45); ctx.bezierCurveTo(s2 * .45, -s2 * 1.2, s2 * 1.1, -s2 * .45, 0, s2 * .35); ctx.fill(); ctx.restore(); } }
}
/** Лапка-«палец»: подушечки сверху, (x,y) — куда жмёт. */
function subPaw(ctx, x, y, sc, rot, arm) { arm = arm || 150;
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.lineWidth = 5; ctx.strokeStyle = '#5a2e12';
  ctx.fillStyle = '#f5a54a'; ctx.beginPath(); ctx.moveTo(-34, 60); ctx.lineTo(-30, arm); ctx.lineTo(30, arm); ctx.lineTo(34, 60); ctx.fill(); ctx.stroke();   // лапа уходит за край
  ctx.beginPath(); ctx.ellipse(0, 52, 48, 42, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  const toes = [[-36, 10], [-13, -2], [13, -2], [36, 10]]; for (const [tx, ty] of toes) { ctx.beginPath(); ctx.ellipse(tx, ty + 6, 15, 19, tx * .008, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); }
  ctx.fillStyle = '#ff9fb2'; ctx.beginPath(); ctx.ellipse(0, 60, 24, 18, 0, 0, Math.PI * 2); ctx.fill(); for (const [tx, ty] of toes) { ctx.beginPath(); ctx.ellipse(tx, ty + 8, 8, 10, 0, 0, Math.PI * 2); ctx.fill(); }
  ctx.restore();
}
/** Лапка подходит к кнопке, жмёт в tap и уходит. bx,by — точка нажатия; side: 'down' — снизу, 'right' — из-за правого края (плашка в углу не залезает лапой в кадр). */
function subPawAt(ctx, bx, by, sc, k, tap, side) {
  const inK = ease((k - (tap - .9)) / .75), outK = ease((k - (tap + .35)) / .6); if (inK <= 0 || outK >= 1) return;
  const far = 330 * sc, p = inK * (1 - outK), dip = k > tap - .1 && k < tap + .12 ? 8 * sc : 0, R = side === 'right';
  subPaw(ctx, bx + (1 - p) * far * (R ? 1.2 : .8) + (R ? dip * .6 : 0), by + (1 - p) * far * (R ? .2 : 1) + dip, sc * .9, R ? -1.15 : -.45);
}
MK._sub = { button: subButton, paw: subPaw, like: likeButton };   // та же кнопка и лапка — картинками для Shorts (tools/multik/test/subpng.js)
function drawSub(ctx, tl, seg, t, T, use3d) {
  WORDLESS = MK.wordless(tl); const PX = WORDLESS ? 62 : 120;   /* куда жмёт лапка: на узкой кнопке ближе к середине */
  ctx.save();
  if (seg.kind === 'title' && seg.mid && seg.tap != null) { const k = t, D = seg.t1 - seg.t0, a = Math.min(ease((k - .1) / .35), ease((D - k - .05) / .3)), bounce = 1 + Math.sin(clamp((k - .1) / .35, 0, 1) * Math.PI) * .12;   // 02.12.2026: быстрый призыв на заставке
    if (a > 0) { const cy = H * (use3d ? .875 : .5), sc = 1.12 * a * bounce, cx = W / 2 + 70, lx = W / 2 - 250; likeButton(ctx, lx, cy, sc, k, seg.likeTap); subPawAt(ctx, lx + 20, cy + 18, 1.05, k, seg.likeTap); subButton(ctx, cx, cy, sc, k, seg.tap); subPawAt(ctx, cx + PX, cy + 18, 1.05, k, seg.tap); }
    ctx.restore(); return; }
  if (seg.kind === 'end') { if (seg.tap != null) { const k = t, a = ease((k - .5) / .45), bounce = 1 + Math.sin(clamp((k - .5) / .45, 0, 1) * Math.PI) * .12; if (a > 0) {
      const cy = H * (use3d ? .875 : .5), sc = 1.12 * a * bounce, cx = W / 2 + (seg.likeTap != null ? 70 : 0), lx = W / 2 - 250;   /* в 3D — на сцене под ногами героев, на плоской заставке — между надписью и героями */ if (seg.likeTap != null) { likeButton(ctx, lx, cy, sc, k, seg.likeTap); subPawAt(ctx, lx + 20, cy + 18, 1.05, k, seg.likeTap); } subButton(ctx, cx, cy, sc, k, seg.tap); subPawAt(ctx, cx + PX, cy + 18, 1.05, k, seg.tap); } }
    ctx.restore(); return; }
  if (seg.kind === 'scene') for (const m of tl.sub.marks) { const k = T - m; if (k < 0 || k >= SUB_BADGE) continue;
    const a = Math.min(ease(k / .45), ease((SUB_BADGE - k) / .45)), Z = .88, pw = WORDLESS ? 500 : 640, ph = WORDLESS ? 160 : 222, x = W - 40 - pw * Z / 2 + (1 - a) * (pw * Z + 80), y = 40 + ph * Z / 2;
    ctx.save(); ctx.translate(x, y); ctx.scale(Z, Z); ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8; subRR(ctx, -pw / 2, -ph / 2, pw, ph, 40); ctx.fillStyle = 'rgba(255,255,255,.95)'; ctx.fill(); ctx.shadowColor = 'transparent';
    ctx.lineWidth = 5; ctx.strokeStyle = '#ffd23f'; ctx.stroke(); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 44px ${SUB_FONT}`; ctx.fillStyle = '#3a1d10';
    if (WORDLESS) { likeButton(ctx, -150, 0, .95, k, LIKE_TAP); subPawAt(ctx, -130, 6, .85, k, LIKE_TAP, 'right'); subButton(ctx, 80, 0, .86, k, SUB_TAP); subPawAt(ctx, 80 + PX * .86, 6, .85, k, SUB_TAP, 'right'); ctx.restore(); continue; }   /* без слов: только «лайк» и колокольчик */
    ctx.fillText('Нравится мультик?', 0, -ph / 2 + 56);
    likeButton(ctx, -232, 34, .95, k, LIKE_TAP); subPawAt(ctx, -212, 40, .85, k, LIKE_TAP, 'right'); subButton(ctx, 82, 34, .86, k, SUB_TAP); subPawAt(ctx, 222, 40, .85, k, SUB_TAP, 'right'); ctx.restore(); }
  ctx.restore();
}
/** Заставка «плашкой поверх»: въезжает слева сверху на 2-й секунде, уезжает к 6-й; действие не останавливается. */
function drawIntroBadge(ctx, tl, T) { const [a0, a1] = tl.intro.ov, k = T - a0, D = a1 - a0; if (k < 0 || k >= D) return;
  if (MK.wordless(tl)) { const a = Math.min(ease(k / .45), ease((D - k) / .45)); numBadge(ctx, 40 + 95 - (1 - a) * 300, 40 + 95, 95, tl.ep.episode != null ? String(tl.ep.episode) : ''); return; }   /* без слов — значок серии в углу */
  const ep = tl.ep, a = Math.min(ease(k / .45), ease((D - k) / .45)), big = ep.series || ep.title || '', sub = ep.episode ? `Серия ${ep.episode}` + (ep.title ? '. ' + ep.title : '') : (ep.series ? ep.title || '' : '');
  ctx.save(); ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.font = `900 64px ${SUB_FONT}`; const w1 = ctx.measureText(big).width; ctx.font = `800 40px ${SUB_FONT}`; let s2 = sub; while (s2.length > 8 && ctx.measureText(s2).width > W * .5) s2 = s2.slice(0, -2).trim() + '…'; const w2 = ctx.measureText(s2).width;
  const pw = Math.max(w1, w2) + 90, ph = sub ? 170 : 110, x = 40 - (1 - a) * (pw + 80), y = 40;
  ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8; subRR(ctx, x, y, pw, ph, 36); const g = ctx.createLinearGradient(x, y, x, y + ph); g.addColorStop(0, 'rgba(255,170,80,.96)'); g.addColorStop(1, 'rgba(255,110,70,.96)'); ctx.fillStyle = g; ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.lineWidth = 5; ctx.strokeStyle = '#ffd23f'; ctx.stroke();
  ctx.lineJoin = 'round'; ctx.font = `900 64px ${SUB_FONT}`; ctx.lineWidth = 12; ctx.strokeStyle = '#3a1d10'; ctx.strokeText(big, x + 45, y + 58); ctx.fillStyle = '#fff'; ctx.fillText(big, x + 45, y + 58);
  if (sub) { ctx.font = `800 40px ${SUB_FONT}`; ctx.lineWidth = 9; ctx.strokeText(s2, x + 45, y + 124); ctx.fillStyle = '#ffe36b'; ctx.fillText(s2, x + 45, y + 124); }
  ctx.restore(); }
function drawSubtitle(ctx, sp, lib) { sp = Object.assign({}, sp, { text: String(sp.text || '').replace(/\u0301/g, '') });
  ctx.font = '700 46px -apple-system, "SF Pro Rounded", "DejaVu Sans", sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
  const words = sp.text.split(' '), lines = []; let ln = ''; for (const w of words) { if (ctx.measureText(ln + ' ' + w).width > W * .7 && ln) { lines.push(ln); ln = w; } else ln = ln ? ln + ' ' + w : w; } lines.push(ln);
  lines.forEach((l, i) => { const y = H - 60 - (lines.length - 1 - i) * 58; ctx.lineWidth = 10; ctx.strokeStyle = 'rgba(0,0,0,.75)'; ctx.strokeText(l, W / 2, y); ctx.fillStyle = '#fff'; ctx.fillText(l, W / 2, y); });
}
function drawCard(ctx, tl, seg, t, T, textOnly) {
  const ep = tl.ep, title = seg.kind === 'title';
  if (!textOnly) {
  const g = ctx.createRadialGradient(W / 2, H * .45, 50, W / 2, H / 2, W * .7); g.addColorStop(0, title ? '#ffd56b' : '#9ad0ff'); g.addColorStop(1, title ? '#ff7a59' : '#5a6fd8'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(T * .1); ctx.fillStyle = 'rgba(255,255,255,.1)'; for (let i = 0; i < 16; i++) { ctx.rotate(Math.PI / 8); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(W, -120); ctx.lineTo(W, 120); ctx.fill(); } ctx.restore();
  }
  const r = rng(11); for (let i = 0; i < 40; i++) { const x = r() * W, y = ((r() * H + T * (60 + r() * 80)) % H); ctx.fillStyle = ['#fff', '#ffd23f', '#ff6fa8', '#7fe0ff'][i % 4]; ctx.save(); ctx.translate(x, y); ctx.rotate(T * 2 + i); ctx.fillRect(-8, -4, 16, 8); ctx.restore(); }
  if (MK.wordless(tl)) wordlessCard(ctx, tl, t, title, textOnly && title && !!MK.mainOf(ep, tl.lib));   /* без слов; в 3D посередине — главная вещь серии, значок — в углу */
  else {
  const k = ease(t / .6), bounce = 1 + Math.sin(clamp(t / .6, 0, 1) * Math.PI) * .08;
  ctx.save(); ctx.translate(W / 2, H * (title ? .27 : .35)); ctx.scale(k * bounce, k * bounce); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const big = title ? (ep.series || ep.title || '') : (ep.endText || 'Продолжение следует…');
  // длинное название не вылезает за экран: переносим по словам на 2–3 строки и при нужде уменьшаем шрифт
  const fit = (text, weight, sizes, maxLines, fam) => { const maxW = W * .8; for (const sz of sizes) { ctx.font = `${weight} ${sz}px ${fam}`; const ws = String(text).split(/\s+/).filter(Boolean), lines = []; let cur = '';
      for (const w of ws) { const tryL = cur ? cur + ' ' + w : w; if (ctx.measureText(tryL).width <= maxW || !cur) cur = tryL; else { lines.push(cur); cur = w; } } if (cur) lines.push(cur);
      if (lines.length <= maxLines && lines.every(l => ctx.measureText(l).width <= maxW)) return { lines, sz }; if (sz === sizes[sizes.length - 1]) return { lines, sz }; } };
  const FB = '-apple-system, "SF Pro Rounded", "Arial Rounded MT Bold", "DejaVu Sans", sans-serif';
  const bf = fit(big, 900, big.length > 18 ? [104, 92, 80, 70] : [132, 116, 104, 92, 80], 2, FB); ctx.lineJoin = 'round'; ctx.font = `900 ${bf.sz}px ${FB}`;
  const subTxt = title && ep.title ? (ep.episode ? `Серия ${ep.episode}. ` : '') + ep.title : !title && ep.endSub ? ep.endSub : '';
  const subN = subTxt ? fit(subTxt, 800, title ? [62, 56, 50, 44] : [56, 50, 44], 3, '-apple-system, "SF Pro Rounded", "DejaVu Sans", sans-serif').lines.length : 0;
  const bLH = bf.sz * 1.05, bTop = -(bf.lines.length - 1) * bLH / 2 - (bf.lines.length > 1 ? bLH * .35 : 0) - Math.max(0, subN - 1) * 34;   // в две-три строки — весь текст чуть выше, чтобы не наезжал на прыгающих героев
  ctx.font = `900 ${bf.sz}px ${FB}`; bf.lines.forEach((ln, i) => { ctx.lineWidth = 26 * bf.sz / 132 + 6; ctx.strokeStyle = '#3a1d10'; ctx.strokeText(ln, 0, bTop + i * bLH); ctx.fillStyle = '#fff'; ctx.fillText(ln, 0, bTop + i * bLH); });
  const subY = bTop + (bf.lines.length - 1) * bLH + bf.sz * .5 + 60;
  const drawSub = (sub, sizes, fill, lw) => { const sf = fit(sub, 800, sizes, 3, '-apple-system, "SF Pro Rounded", "DejaVu Sans", sans-serif'); ctx.font = `800 ${sf.sz}px -apple-system, "SF Pro Rounded", "DejaVu Sans", sans-serif`; const lh = sf.sz * 1.15;
    sf.lines.forEach((ln, i) => { ctx.lineWidth = lw; ctx.strokeStyle = '#3a1d10'; ctx.strokeText(ln, 0, subY + i * lh); ctx.fillStyle = fill; ctx.fillText(ln, 0, subY + i * lh); }); };
  if (title && ep.title) drawSub((ep.episode ? `Серия ${ep.episode}. ` : '') + ep.title, [62, 56, 50, 44], '#ffe36b', 14);
  if (!title && ep.endSub) drawSub(ep.endSub, [56, 50, 44], '#ffe36b', 12);
  ctx.restore();
  }
  if (textOnly) return;
  // персонажи серии машут
  const ids = (ep.cardCast || Object.keys(tl.lib.characters).filter(id => (ep.scenes || []).some(s => (s.cast || []).some(c => c.who === id)))).slice(0, 5);
  ids.forEach((id, i) => { const lc = tl.lib.characters[id]; if (!lc) return; const ch = lc._n || (lc._n = normChar(lc.spec)); const x = W / 2 + (i - (ids.length - 1) / 2) * 330, appear = ease((t - .4 - i * .15) / .5);
    const sp = MK._cardTalk(tl, seg, id, t);
    drawChar(ctx, ch, { x, y: H + 40 - appear * (H * .02 + 40) + (1 - appear) * 300, s: 1.05, face: 0, emo: 'happy', act: sp ? null : { n: i % 2 || (seg.say && seg.say.who === id) ? 'wave' : 'jump', p: ((t * .7 + i * .3) % 1), t: t + i }, walk: {}, talk: sp ? sp.talk : 0, vz: sp ? sp.vz : null, persist: 'none' }, T); });
}
function drawScene(ctx, tl, seg, t, T) {
  const B = ctx.getTransform();
  const L = seg.loc;
  // состояния персонажей
  const S = {}; seg._h = seg._h || {};
  for (const id in seg.C) { const cd = seg.C[id]; if (!cd._init) { cd._init = { x0: cd.ev.length ? null : cd.x, face0: null, vis0: null }; } }
  for (const id in seg.C) {
    const cd = seg.C[id], cs = (seg.sc.cast || []).find(c => c.who === id) || {};
    const init = { x0: cs._x != null ? cs._x : cs.x != null ? cs.x : .5, face0: cs.face === 'left' ? -1 : cs.face === 'camera' ? 0 : 1, vis0: !cs.hidden };
    if (!cd._sorted) { cd.ev.sort((a, b) => a.t - b.t); cd._sorted = true; }
    S[id] = evalChar(init, cd.ev, t, tl.audio, T);
    const lc = tl.lib.characters[id]; if (lc) { lc._n = lc._n || normChar(lc.spec); seg._h[id] = lc._n.size * (lc._n.adult ? 1.15 : 1); }
  }
  // камера
  let ci = 0; const cams = seg.cam.filter(c => !c.shake); for (let i = 0; i < cams.length; i++) if (cams[i].t <= t) ci = i;
  const cur = camTarget(cams[ci], seg, t, S), prevC = ci > 0 ? camTarget(cams[ci - 1], seg, t, S) : cur, k = cams[ci].cut ? 1 : ease((t - cams[ci].t) / .9);
  const cam = { cx: lerp(prevC.cx, cur.cx, k), cy: lerp(prevC.cy, cur.cy, k), z: lerp(prevC.z, cur.z, k) };
  for (const c of seg.cam) if (c.shake && t >= c.t && t < c.t + c.shake) { const a = (1 - (t - c.t) / c.shake) * 14; cam.cx += Math.sin(t * 61) * a; cam.cy += Math.cos(t * 53) * a; }
  const apply = p => { const zz = 1 + (cam.z - 1) * Math.min(p, 1.3); ctx.setTransform(B); ctx.translate(W / 2, H / 2); ctx.scale(zz, zz); ctx.translate(-(W / 2 + (cam.cx - W / 2) * p), -(H / 2 + (cam.cy - H / 2) * p)); };
  const base = ctx.getTransform ? ctx.getTransform() : null;
  ctx.setTransform(B); drawSky(ctx, L, T); apply(.08); drawClouds(ctx, L, T, cam);
  L.layers.forEach((ly, i) => {
    if (ly.p > 1) return; apply(ly.p); const cv = layerCanvas(seg.lkey, i, ly); ctx.drawImage(cv, X0, 0);
    if (L.type === 'beach' && ly.p === .4) { ctx.strokeStyle = 'rgba(255,255,255,.6)'; ctx.lineWidth = 4; for (let j = 0; j < 7; j++) { ctx.beginPath(); const y = H * .53 + j * 26; for (let x = X0; x < X0 + XW; x += 40) ctx.lineTo(x, y + Math.sin(x * .01 + T * 2 + j) * 5); ctx.stroke(); } }
  });
  apply(1);
  // предметы на земле
  for (const p of seg.props) { const ps = MK.propAt(p, t); p._holder = ps.holder; p._vis = ps.vis; if (!ps.holder && ps.vis) drawProp(ctx, p, ps.x * W, GROUND + 6 - ps.air * UNIT * .6, UNIT * .55, T); }
  // персонажи по глубине
  const order = Object.keys(S).filter(id => S[id].vis && tl.lib.characters[id]).sort((a, b) => (seg.C[b].z - seg.C[a].z) || 0);
  for (const id of order) {
    const st = S[id], cd = seg.C[id]; const ch = tl.lib.characters[id]._n;
    const held = seg.props.find(p => p._holder === id && p._vis !== false) || null;
    drawChar(ctx, ch, Object.assign(st, { x: st.x * W, y: GROUND - cd.z * 70, s: 1 - cd.z * .18, prop: held || (cd.prop && !seg.props.length ? cd.prop : null), thinkText: st.thinkText }), T);
  }
  L.layers.forEach((ly, i) => { if (ly.p <= 1) return; apply(ly.p); ctx.drawImage(layerCanvas(seg.lkey, i, ly), X0, 0); });
  ctx.setTransform(B);
  drawWeather(ctx, L, T);
  if (L.night && L.type !== 'space') { ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = L.type === 'room' || L.type === 'kitchen' ? '#9aa0c8' : '#7d88c0'; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over'; }
  if (L.eve) { ctx.fillStyle = 'rgba(255,150,80,.08)'; ctx.fillRect(0, 0, W, H); }
  if (L.weather === 'rain') { ctx.fillStyle = 'rgba(40,60,90,.12)'; ctx.fillRect(0, 0, W, H); }
  // лёгкая виньетка
  const vg = ctx.createRadialGradient(W / 2, H / 2, H * .45, W / 2, H / 2, H * 1.05); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.22)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
}

/** Состояния героев в момент t (для 3D) */
// Не проходить сквозь друг друга: кто идёт мимо стоящего на пути — плавно обходит его сзади (если тот сам стоит дальше — спереди).
// Двое идут навстречу — один обходит сзади, другой спереди. Сдвиг плавный: начинается за 2 ширины, к началу и концу пути — к нулю.
function avoidWalkers(S, seg) {
  const ids = Object.keys(S).filter(id => S[id].vis), sm = (a, b, x) => { const k = clamp((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k); };
  const hugs = (A, b) => A.act && A.act.n === 'hug' && A.act.to === b;
  const dz = {};
  for (const a of ids) { const A = S[a], w = A.walk; if (!w || !w.on || w.x0 == null) continue;
    let best = 0;
    for (const b of ids) { if (b === a || hugs(A, b) || hugs(S[b], a)) continue; const B = S[b];
      if ((B.x - w.x0) * (B.x - w.x1) >= 0 || Math.abs((A.z || 0) - (B.z || 0)) > .3) continue; // не на пути или уже на другой глубине
      const need = (((seg.C[a] || {}).w || .1) + ((seg.C[b] || {}).w || .1)) / 2 + .005, dx = Math.abs(A.x - B.x);
      let k = sm(need * 2.2, need * .9, dx) * sm(0, .04, Math.abs(A.x - w.x0)) * sm(0, need * 1.3, Math.abs(A.x - w.x1)); /* к концу пути — плавно вперёд */ if (k <= 0) continue;
      const bw = B.walk && B.walk.on && B.walk.x0 != null && Math.sign(B.walk.x1 - B.walk.x0) !== Math.sign(w.x1 - w.x0), dir = (B.z || 0) > .2 ? -1 : bw ? (a < b ? 1 : -1) : -1;   /* встречные расходятся по разные стороны; мимо стоящего и попутного — проходит перед ним, а не прячется за спиной */   // мимо стоящего проходит перед ним, а не прячется за спиной
      const amt = .55 * k * dir; if (Math.abs(amt) > Math.abs(best)) best = amt; }
    if (best) dz[a] = best; }
  for (const a in dz) S[a].z = (S[a].z || 0) + dz[a];
}
MK._sceneState = function (tl, seg, t, T) {
  const S = {};
  for (const id in seg.C) {
    const cd = seg.C[id], cs = (seg.sc.cast || []).find(c => c.who === id) || {};
    const init = { x0: cs._x != null ? cs._x : cs.x != null ? cs.x : .5, face0: cs.face === 'left' ? -1 : cs.face === 'camera' ? 0 : 1, vis0: !cs.hidden };
    if (!cd._sorted) { cd.ev.sort((a, b) => a.t - b.t); cd._sorted = true; }
    S[id] = evalChar(init, cd.ev, t, tl.audio, T); S[id].z = cd.z || 0; { const nr = cd.ev.find(e => e.k === 'act' && e.n === 'ride' && e.t > t); if (nr) { S[id].willRide = true; S[id].willTrk = nr.trk; S[id].willLane = nr.lane; } }
  }
  avoidWalkers(S, seg);
  for (const p of seg.props) { const ps = MK.propAt(p, t); p._holder = ps.holder; p._x = ps.x; p._air = ps.air; p._vis = ps.vis; p._glow = ps.glowK; p._fx = ps.fx; p._fxAge = ps.fxAge; p._tb = ps.tb; p._open = ps.openK; p._paint = ps.paintK; p._let = ps.let; p._letAge = ps.letAge; p._letFrom = ps.letFrom; p._pull = ps.pullAge; p._infl = ps.infl; p._dip = ps.dipAge; }
  return S;
};

/** Портрет персонажа для карточки (canvas w×h) */
MK.portrait = function (canvas, spec, T, act) {
  const ctx = canvas.getContext('2d'), w = canvas.width, h = canvas.height; ctx.clearRect(0, 0, w, h);
  const g = ctx.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#cdeeff'); g.addColorStop(1, '#a8e08a'); ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
  const ch = normChar(spec); const k = h / (UNIT * 1.25 * ch.size * (ch.adult && ch.human ? 1 : 1));
  ctx.save(); ctx.scale(k, k); drawChar(ctx, ch, { x: w / 2 / k, y: h / k - 18 / k, s: 1, face: .6, emo: 'happy', act: act || { n: 'wave', p: 0, t: T || 0 }, walk: {}, talk: 0, persist: 'none' }, T || 0); ctx.restore();
};
MK.locPreview = function (canvas, spec, T) {
  const ctx = canvas.getContext('2d'); const k = canvas.width / W; ctx.save(); ctx.scale(k, k);
  const tl = { ep: {}, lib: { characters: {} }, audio: {}, speech: [], segs: [{ kind: 'scene', t0: 0, t1: 10, sc: { cast: [] }, loc: buildLocation(spec), lkey: canon(spec), C: {}, props: [], cam: [{ t: 0, mode: 'wide' }] }] };
  drawScene(ctx, tl, tl.segs[0], 2, T || 2); ctx.restore();
};

// ---------- звук ----------
const NOTE = n => 440 * Math.pow(2, (n - 69) / 12);
const MOODS = {
  happy: { bpm: 104, prog: [[60, 64, 67], [67, 71, 74], [69, 72, 76], [65, 69, 72]], drums: true, lead: 'triangle' },
  calm: { bpm: 78, prog: [[65, 69, 72], [60, 64, 67], [62, 65, 69], [58, 62, 65]], drums: false, lead: 'triangle' },
  tense: { bpm: 112, prog: [[57, 60, 64], [62, 65, 69], [64, 68, 71], [57, 60, 64]], drums: true, lead: 'triangle' },
  sad: { bpm: 68, prog: [[57, 60, 64], [53, 57, 60], [60, 64, 67], [55, 59, 62]], drums: false, lead: 'triangle' },
  adventure: { bpm: 116, prog: [[62, 66, 69], [57, 61, 64], [59, 62, 66], [55, 59, 62]], drums: true, lead: 'triangle' },
  magic: { bpm: 90, prog: [[60, 64, 67, 71], [57, 60, 64, 67], [65, 69, 72, 76], [67, 71, 74, 77]], drums: false, lead: 'sine' },
  night: { bpm: 64, prog: [[60, 63, 67], [56, 60, 63], [58, 62, 65], [55, 58, 62]], drums: false, lead: 'sine' },
};
MK.MOODS = Object.keys(MOODS).concat(['none']);

function scheduleMusic(ac, out, m, seed) {
  const md = MOODS[m.mood]; if (!md) return; const beat = 60 / md.bpm, r = rng(seed);
  const g = ac.createGain(); g.connect(out); g.gain.setValueAtTime(0, m.t0); g.gain.linearRampToValueAtTime(1, m.t0 + .6); g.gain.setValueAtTime(1, Math.max(m.t0 + .6, m.t1 - .6)); g.gain.linearRampToValueAtTime(0, m.t1);
  const lp = ac.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 1700; lp.connect(g);
  const rv = ac.createConvolver(); rv.buffer = roomIR(ac, 1.6); const rg = ac.createGain(); rg.gain.value = .22; lp.connect(rv); rv.connect(rg); rg.connect(g);
  const melody = []; for (let i = 0; i < 16; i++) melody.push(r() < .25 ? null : (r() * 4) | 0);
  for (let bt = m.t0, n = 0; bt < m.t1 - .05; bt += beat, n++) {
    const bar = Math.floor(n / 4), ch = md.prog[bar % md.prog.length];
    if (n % 4 === 0) for (const nn of ch) { const o = ac.createOscillator(), og = ac.createGain(); o.type = 'triangle'; o.frequency.value = NOTE(nn - 12); o.detune.value = (r() - .5) * 8; og.gain.setValueAtTime(0, bt); og.gain.linearRampToValueAtTime(.05, bt + .25); og.gain.setValueAtTime(.05, bt + beat * 3.4); og.gain.linearRampToValueAtTime(0, bt + beat * 4); o.connect(og); og.connect(lp); o.start(bt); o.stop(Math.min(m.t1, bt + beat * 4 + .05)); }
    { const o = ac.createOscillator(), og = ac.createGain(); o.type = 'sine'; o.frequency.value = NOTE(ch[0] - 24 + (n % 2 ? 7 : 0)); og.gain.setValueAtTime(.0001, bt); og.gain.linearRampToValueAtTime(.12, bt + .02); og.gain.exponentialRampToValueAtTime(.001, bt + beat * .9); o.connect(og); og.connect(lp); o.start(bt); o.stop(bt + beat); }
    for (let h = 0; h < 2; h++) { const mi = melody[(n * 2 + h) % 16]; if (mi == null) continue; const tt = bt + h * beat / 2, f = NOTE(ch[mi % ch.length] + (mi === 3 ? 12 : 0) + 12); const o = ac.createOscillator(), og = ac.createGain(); o.type = md.lead; o.frequency.value = f; const v = .045; og.gain.setValueAtTime(.0001, tt); og.gain.linearRampToValueAtTime(v, tt + .015); og.gain.exponentialRampToValueAtTime(.0008, tt + beat * .6); o.connect(og); og.connect(lp); o.start(tt); o.stop(tt + beat * .5); }
    if (md.drums) { if (n % 4 === 0) kick(ac, lp, bt, .2); if (n % 4 === 2) snare(ac, lp, bt, .035); if (n % 2 === 1) hat(ac, lp, bt + beat / 2, .012); }
  }
}
let noiseBuf = null; function noise(ac) { if (noiseBuf && noiseBuf.sampleRate === ac.sampleRate) return noiseBuf; const b = ac.createBuffer(1, ac.sampleRate, ac.sampleRate), d = b.getChannelData(0), r = rng(99); for (let i = 0; i < d.length; i++) d[i] = r() * 2 - 1; noiseBuf = b; return b; }
function kick(ac, out, t, v) { const o = ac.createOscillator(), g = ac.createGain(); o.frequency.setValueAtTime(110, t); o.frequency.exponentialRampToValueAtTime(45, t + .12); g.gain.setValueAtTime(v || .25, t); g.gain.exponentialRampToValueAtTime(.001, t + .25); o.connect(g); g.connect(out); o.start(t); o.stop(t + .26); }
// мягкое начало (4 мс): без него каждый шаг и стук давал щелчок-«треск» на всех частотах
function noiseHit(ac, out, t, dur, vol, type, freq, q) { const s = ac.createBufferSource(); s.buffer = noise(ac); const f = ac.createBiquadFilter(); f.type = type; f.frequency.value = freq; if (q) f.Q.value = q; const g = ac.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .004); g.gain.exponentialRampToValueAtTime(.001, t + Math.max(dur, .01)); s.connect(f); f.connect(g); g.connect(out); s.start(t, Math.random() * 0 + (t * 7919 % .5)); s.stop(t + dur + .02); return { f, g }; }
function snare(ac, out, t, v) { noiseHit(ac, out, t, .16, v, 'bandpass', 1800, .7); }
function hat(ac, out, t, v) { noiseHit(ac, out, t, .05, v, 'highpass', 7000); }
function tone(ac, out, t, f0, f1, dur, vol, type) { const o = ac.createOscillator(), g = ac.createGain(); o.type = type || 'sine'; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .004); g.gain.exponentialRampToValueAtTime(.001, t + Math.max(dur, .01)); o.connect(g); g.connect(out); o.start(t); o.stop(t + dur + .02); return o; }
const SFX = {
  boing: (ac, o, t) => { const x = tone(ac, o, t, 180, 520, .35, .35, 'sine'); const l = ac.createOscillator(), lg = ac.createGain(); l.frequency.value = 22; lg.gain.value = 40; l.connect(lg); lg.connect(x.frequency); l.start(t); l.stop(t + .36); },
  thud: (ac, o, t) => { tone(ac, o, t, 120, 40, .3, .5); noiseHit(ac, o, t, .2, .3, 'lowpass', 500); },
  whoosh: (ac, o, t) => { const h = noiseHit(ac, o, t, .45, .25, 'bandpass', 400, 1.5); h.f.frequency.exponentialRampToValueAtTime(3000, t + .4); },
  pop: (ac, o, t) => tone(ac, o, t, 600, 1400, .08, .3),
  clap: (ac, o, t) => noiseHit(ac, o, t, .09, .35, 'bandpass', 1500, .8),
  ding: (ac, o, t) => { for (const [f, v] of [[1320, .2], [2640, .08], [3960, .04]]) tone(ac, o, t, f, f * .999, 1.2, v); },
  sparkle: (ac, o, t) => { for (let i = 0; i < 6; i++) tone(ac, o, t + i * .07, 1500 + i * 300, 1500 + i * 300, .3, .08); },
  magic: (ac, o, t) => { for (let i = 0; i < 10; i++) tone(ac, o, t + i * .05, 800 + i * 180, 900 + i * 180, .4, .06, 'triangle'); },
  splash: (ac, o, t) => noiseHit(ac, o, t, .6, .4, 'lowpass', 1800),
  // тиканье часов (24.12.2026, серия 85): «тик-так-тик-так» — четыре сухих щелчка через 0,5 с, «тик» выше «так»
  tick: (ac, o, t) => { for (let i = 0; i < 4; i++) { const f = i % 2 ? 1700 : 2400; tone(ac, o, t + i * .5, f, f * .9, .025, .22, 'square'); noiseHit(ac, o, t + i * .5, .02, .12, 'bandpass', 3500, 1.5); } },
  knock: (ac, o, t) => { for (let i = 0; i < 3; i++) { tone(ac, o, t + i * .18, 220, 120, .08, .5); noiseHit(ac, o, t + i * .18, .05, .2, 'lowpass', 900); } },
  bell: (ac, o, t) => { for (let i = 0; i < 2; i++) for (const [f, v] of [[880, .15], [1760, .06]]) tone(ac, o, t + i * .4, f, f, 1, v); },
  step: (ac, o, t) => noiseHit(ac, o, t, .05, .12, 'lowpass', 700),
  drum: (ac, o, t) => { for (let i = 0; i < 12; i++) snare(ac, o, t + i * .06, .05 + i * .01); },
  meow: (ac, o, t) => { const x = tone(ac, o, t, 500, 700, .5, .18, 'sawtooth'); x.frequency.setValueAtTime(500, t); x.frequency.linearRampToValueAtTime(820, t + .2); x.frequency.linearRampToValueAtTime(420, t + .5); },
  bark: (ac, o, t) => { for (let i = 0; i < 2; i++) { tone(ac, o, t + i * .25, 400, 180, .15, .3, 'sawtooth'); } },
  laugh: (ac, o, t) => { for (let i = 0; i < 5; i++) tone(ac, o, t + i * .13, 520 - i * 20, 380 - i * 20, .1, .14, 'triangle'); },
  kick: (ac, o, t) => { tone(ac, o, t, 180, 70, .12, .45); noiseHit(ac, o, t, .06, .25, 'lowpass', 1200); },
  chomp: (ac, o, t) => { noiseHit(ac, o, t, .06, .25, 'bandpass', 900, 1.2); tone(ac, o, t, 260, 160, .06, .12, 'triangle'); },
  rustle: (ac, o, t) => { for (let i = 0; i < 6; i++) noiseHit(ac, o, t + i * .4, .25, .12, 'bandpass', 2500, .8); },
  // скрип снега на морозе (01.12.2026, серия 44): два шага «скрип-скрип» — в каждом россыпь коротких сухих щелчков (ломаются лучики снежинок) и мягкий хруст
  creak: (ac, o, t) => { const P = [[0, 2600], [.026, 1900], [.05, 3200], [.078, 2300], [.104, 2900], [.132, 2000], [.158, 3400], [.186, 2500]]; for (const s of [0, .36]) { noiseHit(ac, o, t + s, .2, .1, 'bandpass', 1100, .9); for (const [d, f] of P) noiseHit(ac, o, t + s + d, .03, .3, 'bandpass', f, 2.4); } },
};
MK.SFX = Object.keys(SFX); MK._SFX = SFX; MK._MOODS = MOODS;

/** Сводит всю дорожку: речь (AudioBuffer по ключу) + музыка + эффекты. → AudioBuffer (моно 44.1 кГц) */
MK.mixAudio = async function (tl, buffers) {
  const sr = 44100, len = Math.ceil((tl.dur + .5) * sr);
  const ac = new OfflineAudioContext(1, len, sr);
  const master = ac.createDynamicsCompressor(); master.threshold.value = -12; master.ratio.value = 3; master.connect(ac.destination);
  const musicBus = ac.createGain(); musicBus.gain.value = (tl.ep.musicVolume != null ? tl.ep.musicVolume : .42); musicBus.connect(master);
  const duck = ac.createGain(); duck.connect(musicBus); duck.gain.setValueAtTime(1, 0);
  for (const s of tl.speech) { duck.gain.setValueAtTime(1, Math.max(0, s.t - .15)); duck.gain.linearRampToValueAtTime(.28, s.t); duck.gain.setValueAtTime(.28, s.t + s.dur); duck.gain.linearRampToValueAtTime(1, s.t + s.dur + .3); }
  tl.music.forEach((m, i) => { if (m.mood !== 'none') scheduleMusic(ac, duck, m, hash32((tl.ep.series || '') + (tl.ep.episode || 0) + i + m.mood)); });
  const fx = ac.createGain(); fx.gain.value = .4; const fxlp = ac.createBiquadFilter(); fxlp.type = 'lowpass'; fxlp.frequency.value = 5000; fx.connect(fxlp); fxlp.connect(master);
  for (const s of tl.sfx) { const f = SFX[s.n]; if (!f) continue; for (let i = 0; i < (s.rep || 1); i++) f(ac, fx, s.t + i * (s.gap || .22)); }
  const vo = ac.createGain(); vo.gain.value = 1.0; vo.connect(master);
  for (const s of tl.speech) { const b = buffers && buffers[s.key]; if (!b) continue; const src = ac.createBufferSource(); src.buffer = b; src.connect(vo); src.start(s.t); }
  const out = await ac.startRendering(); const d = out.getChannelData(0); let pk = 0; for (let i = 0; i < d.length; i++) { const a = Math.abs(d[i]); if (a > pk) pk = a; }
  if (pk > 0) { const g = .89 / pk; for (let i = 0; i < d.length; i++) d[i] *= g; }
  return out;
};
MK.envelope = function (buf) { const d = buf.getChannelData(0), step = Math.floor(buf.sampleRate / 50), env = new Float32Array(Math.ceil(d.length / step)); for (let i = 0; i < env.length; i++) { let s = 0; for (let j = i * step; j < Math.min(d.length, (i + 1) * step); j++) s += d[j] * d[j]; env[i] = Math.sqrt(s / step); } return env; };
MK.wav = function (buf) {
  const d = buf.getChannelData(0), n = d.length, b = new ArrayBuffer(44 + n * 2), v = new DataView(b), w = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
  w(0, 'RIFF'); v.setUint32(4, 36 + n * 2, true); w(8, 'WAVE'); w(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, buf.sampleRate, true); v.setUint32(28, buf.sampleRate * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, n * 2, true);
  for (let i = 0; i < n; i++) v.setInt16(44 + i * 2, clamp(d[i], -1, 1) * 32767, true);
  return new Uint8Array(b);
};

global.MK = MK;
})(typeof window !== 'undefined' ? window : globalThis);
