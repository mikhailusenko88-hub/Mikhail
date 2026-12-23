/* «Наш декор» — конструктор мебели: управление, цена, заявка. Данные страницы — window.MB (собирает mebel.py). */
(() => {
"use strict";
const MB = window.MB || {}, N = window.NDModel, $ = i => document.getElementById(i); if (!N || !$("mbApp")) return;
const LEAD_API = "https://crm.nashdekor.ru/api/lead", ON_SITE = /(^|\.)nashdekor\.ru$/.test(location.hostname);
const fmt = n => Math.round(n).toLocaleString("ru-RU"), cm = v => String(Math.round(v / 10)), P = { rate: MB.rate, slat: MB.slat };
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const isOwn = v => /^#[0-9a-f]{6}$/i.test(v), cname = (v, set) => isOwn(v) ? "свой цвет " + (st.ral ? st.ral + " (" + v + ")" : v) : ((set || N.COL)[v] || {}).n || v;
const NUM = new Set(["l", "b", "hc", "d", "tall", "tvs", "slw", "fr", "col", "dw", "mir", "shelf"]);
const NAMES = { kitchen: "Кухня", wardrobe: "Шкаф", closet: "Гардеробная", tv: "ТВ-зона", wc: "Шкаф над инсталляцией" };
const saved = {}; let booted = false, st, B, V, showDims = true, sel = null, wasOpen = false;

/* ---------- состояние ↔ ссылка ---------- */
function enc(s) { const d = N.DEF[s.t], q = ["t=" + s.t]; for (const k in s) if (k !== "t" && String(s[k]) !== String(d[k]) && s[k] !== "" && s[k] != null) q.push(k + "=" + encodeURIComponent(String(s[k]).replace(/^#/, "~"))); return q.join("&"); }
function dec(h) { const q = new URLSearchParams(h.replace(/^#?m[:=]?/, "").replace(/^&/, "")); const t = q.get("t"); if (!N.DEF[t]) return null; const s = Object.assign({}, N.DEF[t]); for (const [k, v] of q) { if (k === "t") continue; if (k === "ral") { s.ral = v.slice(0, 30); continue; } if (!(k in s)) continue; if (NUM.has(k)) { if (isFinite(+v)) s[k] = +v; } else s[k] = v.replace(/^~/, "#").slice(0, 60); } return clean(s); }
function clean(s) { const d = N.DEF[s.t], ok = { c1: N.COL, c2: N.COL, top: N.TOP, hnd: N.HND, mat: N.MAT, slat: N.SLAT }; for (const k in ok) if (k in s && !(s[k] in ok[k]) && !((k === "c1" || k === "c2") && isOwn(s[k]))) s[k] = d[k]; return s; }
const link = () => location.origin + location.pathname + "#m&" + enc(st);

/* ---------- элементы управления ---------- */
const range = (k, label, note) => { const [a, b] = N.LIM[st.t][k]; return `<div class="mb-r"><label for="r_${k}">${label}${note ? ` <small>${note}</small>` : ""}</label><span class="mb-num"><input type="number" inputmode="numeric" id="n_${k}" data-n="${k}" min="${a / 10}" max="${b / 10}" value="${cm(st[k])}" aria-label="${label}, см"> см</span><input type="range" id="r_${k}" data-r="${k}" min="${a}" max="${b}" step="10" value="${st[k]}"></div>`; };
const seg = (k, label, opts) => `<div class="mb-f"><span class="mb-l">${label}</span><div class="mb-seg" role="group" aria-label="${label}">${opts.map(([v, n, d]) => `<button type="button" data-k="${k}" data-v="${v}" aria-pressed="${String(st[k]) === String(v)}">${n}${d ? `<small>${d}</small>` : ""}</button>`).join("")}</div></div>`;
const tog = (k, label, d) => `<label class="mb-t"><input type="checkbox" data-c="${k}" ${+st[k] ? "checked" : ""}><span>${label}${d ? `<small>${d}</small>` : ""}</span></label>`;
const bg = o => o.w ? `background:repeating-linear-gradient(91deg,rgba(40,20,5,.16) 0 1px,transparent 1px 4px,rgba(255,235,205,.13) 4px 5px,transparent 5px 9px),${o.c}` : o.s ? `background:linear-gradient(118deg,transparent 46%,rgba(90,90,90,.28) 49%,transparent 53%),${o.c}` : `background:${o.c}`;
const colors = (k, label, set, own) => { const cur = st[k]; return `<div class="mb-f"><span class="mb-l">${label}: <b>${esc(cname(cur, set))}</b></span><div class="mb-dots" role="group" aria-label="${label}">${Object.entries(set).map(([v, o]) => `<button type="button" data-k="${k}" data-v="${v}" title="${o.n}" aria-label="${o.n}" aria-pressed="${cur === v}" style="${bg(o)}"></button>`).join("")}${own ? `<label class="own${isOwn(cur) ? " on" : ""}" title="Свой цвет" ${isOwn(cur) ? `style="background:${cur}"` : ""}><input type="color" data-own="${k}" value="${isOwn(cur) ? cur : "#8c9a7b"}" aria-label="Свой цвет"></label>` : ""}</div>${own && isOwn(cur) ? `<input class="mb-ral" type="text" data-ral value="${esc(st.ral || "")}" placeholder="Код цвета RAL или NCS, если знаете" aria-label="Код цвета">` : ""}</div>`; };
const matSeg = () => seg("mat", "Материал фасадов", Object.entries(N.MAT).map(([k, o]) => [k, o.n, o.d]));
const hnd = () => seg("hnd", "Ручки", Object.entries(N.HND).map(([k, o]) => [k, o.n]));
const box = (t, h) => `<fieldset class="mb-g"><legend>${t}</legend>${h}</fieldset>`;
function secs() { return `<div class="mb-secs">${B.mods.filter(m => m.lvl === "sec").map(m => `<label><span>${m.code} <small>${cm(m.w)} см</small></span><select data-sec="${m.sec}">${Object.entries(N.FILL).map(([k, n]) => `<option value="${k}" ${m.kind === k ? "selected" : ""}>${n}</option>`).join("")}</select></label>`).join("")}</div>`; }
function panel() {
  const t = st.t; let h = "";
  if (t === "kitchen") {
    h += box("Размеры", seg("form", "Форма", [["line", "Прямая"], ["corner", "Угловая"]]) + range("l", st.form === "corner" ? "Стена с мойкой" : "Длина стены") + (st.form === "corner" ? range("b", "Стена с варкой") : "") + range("hc", "Высота потолка") + tog("mir", "Отразить зеркально", "если вода или окно с другой стороны"));
    h += box("Фасады", matSeg() + colors("c1", "Низ и пеналы", N.COL, 1) + (st.up !== "none" ? colors("c2", "Верх", N.COL, 1) : "") + hnd());
    h += box("Шкафы и техника", seg("up", "Верхние шкафы", [["ceil", "До потолка"], ["h7", "72 см"], ["none", "Без верхних"]]) + tog("fr", "Встроенный холодильник") + tog("col", "Духовка и СВЧ в колонне", "на уровне рук, не нагибаться") + tog("dw", "Посудомоечная машина"));
    h += box("Столешница и фартук", colors("top", "Столешница", N.TOP) + seg("apron", "Фартук", [["top", "Как столешница"], ["tile", "Плитка"], ["slab", "Под мрамор"], ["wall", "Крашеная стена"]]));
    const hw = B.info.hw; h += box("Высота под ваш рост", seg("tall", "Кто чаще готовит", [["1600", "до 165 см"], ["1700", "165–180 см"], ["1850", "выше 180 см"]]) + `<p class="mb-n">Столешница будет на высоте <b>${cm(hw)} см</b>: при такой меньше устаёт спина.</p>`);
  } else if (t === "wardrobe") {
    h += box("Размеры", seg("place", "Где стоит", [["niche", "В нише"], ["free", "У стены"]]) + range("l", st.place === "niche" ? "Ширина ниши" : "Ширина") + range("hc", "Высота") + range("d", "Глубина"));
    h += box("Двери", seg("door", "Как открываются", [["swing", "Распашные"], ["kupe", "Купе"], ["none", "Без дверей"]]) + (st.door !== "none" ? matSeg() + colors("c1", "Цвет дверей", N.COL, 1) + hnd() : ""));
    h += box("Внутри", secs() + colors("c2", "Цвет корпуса", N.COL, 1) + `<p class="mb-n">Наполнение можно менять и на картинке: нажмите на секцию.</p>`);
  } else if (t === "wc") {
    h += box("Размеры", range("l", "Ширина короба") + range("hc", "Высота потолка") + range("d", "Глубина короба") + `<p class="mb-n">Измерьте короб инсталляции от стены. Шкаф встаёт над ним до потолка, дверцы идут вровень с коробом.</p>`);
    h += box("Двери", matSeg() + colors("c1", "Цвет", N.COL, 1) + hnd());
  } else if (t === "closet") {
    h += box("Размеры", seg("form", "Форма", [["line", "Вдоль стены"], ["corner", "Угловая"]]) + range("l", "Длина стены") + (st.form === "corner" ? range("b", "Вторая стена") : "") + range("hc", "Высота потолка") + range("d", "Глубина полок") + tog("mir", "Отразить зеркально"));
    h += box("Наполнение", secs() + `<p class="mb-n">Нажмите на секцию на картинке, чтобы поменять её.</p>`); h += box("Цвет", colors("c2", "Корпус и полки", N.COL, 1) + colors("c1", "Ящики", N.COL, 1) + hnd());
  } else {
    h += box("Размеры", range("l", "Длина стены") + range("hc", "Высота потолка") + seg("tvs", "Телевизор", [["55", "55″"], ["65", "65″"], ["75", "75″"], ["85", "85″"]]) + seg("pen", "Пеналы", [["none", "Без"], ["one", "Один"], ["two", "Два"]]) + tog("mir", "Отразить зеркально") + tog("shelf", "Полка над телевизором"));
    h += box("Рейки за телевизором", colors("slat", "Декор", N.SLAT) + range("slw", "Ширина полосы") + `<p class="mb-n">Это панели из нашего каталога: ${B.info.slats} шт × ${fmt(P.slat[st.slat] || 0)} ₽ с запасом. <a href="${MB.root}p/${st.slat.toLowerCase()}/">Смотреть панель ${st.slat}</a></p>`);
    h += box("Мебель", matSeg() + colors("c1", "Фасады", N.COL, 1) + colors("c2", "Полка и крышка тумбы", N.COL, 1) + hnd());
  }
  $("mbPanel").innerHTML = h;
}

/* что входит в примерную цену: только то, что считает model.js */
function incl(s) {
  const end = "фурнитура, доставка и установка";
  if (s.t === "kitchen") return ["шкафы с фасадами, столешница" + (s.apron === "wall" ? ", " : " и фартук, ") + end, "техника, мойка и смеситель, подсветка"];
  if (s.t === "wardrobe") return ["корпус, " + (s.door === "none" ? "" : "двери, ") + "полки, штанги и ящики, " + end, "подсветка"];
  if (s.t === "closet") return ["корпус, полки, штанги и ящики, " + end, "подсветка"];
  if (s.t === "wc") return ["корпус с полками, дверцы, " + end, "инсталляция, сантехника и плитка"];
  return ["тумба, " + (s.pen === "none" ? "" : s.pen === "two" ? "пеналы, " : "пенал, ") + (B.mods.some(m => m.kind === "shelf") ? "полка, " : "") + "рейки за телевизором, доставка и установка", "телевизор, подсветка и электрика"];
}

/* ---------- сцена ---------- */
let fitT = 0;
const bbox = () => { const c = st.form === "corner" && (st.t === "kitchen" || st.t === "closet"); return [0, 0, 0, B.W, B.info.h, c ? B.B : st.t === "kitchen" ? 620 : 600]; };
function home() { const c = !!B.B, a = V.cv.width / V.cv.height, s = st.mir ? -1 : 1; const v = { az: (c ? .72 : st.t === "wc" ? .4 : st.t === "wardrobe" ? .16 : a < 1.1 ? .28 : .36) * s, el: c ? .15 : .09 }; let bb = bbox(); const f = V.fit(bb, a < 1.25 ? .90 : .82, Object.assign(v, { my: .92 })); f.tgt[1] += f.dist * .022; return f; }
function bounds() { V.keyx = B.B ? (st.mir ? -.5 : .5) : st.t === "wc" ? .5 : -.62; const z = (B.B || 700); V.bounds = { c: [B.W / 2, B.info.h * .5, z * .5], r: Math.hypot(B.W / 2 + 520, B.info.h / 2 + 260, z * .5 + 250) }; V.azLim = B.B ? (st.mir ? [-1.45, .12] : [-.12, 1.45]) : st.t === "wc" ? [-.05, 1.2] : [-1.1, 1.1]; }
function rebuild(refit) {
  B = N.build(st, P); for (const k of ["l", "b", "hc", "d", "slw"]) if (k in st) st[k] = B.s[k]; close();
  if (V) { V.setScene(B.scene); bounds(); if (wasOpen) { V.groups.forEach(g => { g.t = g.to = 1; }); V.upload(1, V.dyn); } if (refit !== false) { const h = home(); V.base = h.dist; if (refit === "fly") V.flyTo(h, 500); else Object.assign(V, h); } V.dirty(true); overlay(); }
  $("mbLo").textContent = fmt(B.price.lo / 1000); $("mbHi").textContent = fmt(B.price.hi / 1000); $("bLo").textContent = fmt(B.price.lo / 1000); $("bHi").textContent = fmt(B.price.hi / 1000);
  const inc = incl(st); $("mbIn").textContent = inc[0]; $("mbOut").textContent = inc[1];
  $("mbNote").textContent = B.notes.join(". "); $("mbNote").hidden = !B.notes.length; $("mbSum").textContent = summary(1);
  if (booted) try { localStorage.setItem("nd_mebel", enc(st)); localStorage.setItem("nd_mebel_p", location.pathname); } catch (e) {}   // помним только то, что человек сам менял
}
function upd(refit) { rebuild(refit); panel(); }
const openIdx = m => m ? m.g : null;
function toggleAll() { wasOpen = !wasOpen; V.open(null, wasOpen); $("mbOpen").setAttribute("aria-pressed", wasOpen); $("mbOpen").querySelector("span").textContent = wasOpen ? "Закрыть" : "Открыть"; }

/* размеры и коды — поверх картинки */
const world = (run, x, y, z) => { const r = B.scene.runs[run || 0]; let X = r.side ? r.x + z : r.x + x, Z = r.side ? r.z + x : r.z + z; if (B.scene.mirror != null) X = B.scene.mirror - X; return [X, y, Z]; };
function overlay() {
  const o = $("mbOver"); if (!showDims || !V.M) { o.innerHTML = ""; return; } const w = o.clientWidth, h = o.clientHeight, pr = p => { const q = V.project(p); return [q[0] * w, q[1] * h, q[2]]; }; let s = "";
  const line = (a, b, t) => { const p = pr(a), q = pr(b), dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l * 5, ny = dx / l * 5, mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2; const x = Math.max(24, Math.min(w - 24, mx)), y = Math.max(12, Math.min(h - 12, my)); s += `<path d="M${p[0]} ${p[1]}L${q[0]} ${q[1]}M${p[0] - nx} ${p[1] - ny}l${nx * 2} ${ny * 2}M${q[0] - nx} ${q[1] - ny}l${nx * 2} ${ny * 2}"/><rect x="${x - 21}" y="${y - 10}" width="42" height="20" rx="4"/><text x="${x}" y="${y + 4.5}">${cm(t)}</text>`; };
  const vx = st.mir ? 0 : B.W, off = st.mir ? -70 : 70; for (const d of B.dims) { if (d.v) { if (d.in) continue; line([vx + off, d.y || 0, 120], [vx + off, (d.y || 0) + d.t, 120], d.t); } else line(world(d.run, ...d.a), world(d.run, ...d.b), d.t); }
  const put = []; for (const m of B.mods) { const p = pr(world(m.run, m.x + (m.kind === "corner" ? m.w - 190 : m.w / 2), m.lvl === "base" ? m.y + m.h * (m.kind === "tv" ? .5 : .30) : m.lvl === "up" ? m.y + m.h * .72 : m.y + m.h * .62, m.d)); for (let k = 0; k < 4; k++) { const c = put.find(c => Math.abs(c[0] - p[0]) < 27 && Math.abs(c[1] - p[1]) < 19); if (!c) break; p[1] = c[1] + 20; } put.push(p); s += `<g class="c${sel === m.code ? " on" : ""}"><rect x="${p[0] - 13}" y="${p[1] - 9}" width="26" height="18" rx="9"/><text x="${p[0]}" y="${p[1] + 4}">${m.code}</text></g>`; }
  o.innerHTML = s;
}
function pick(u, v) { const r = V.ray(u, v); let best = null, bt = 1e9; for (const m of B.mods) { const a = world(m.run, m.x, m.y, m.z), b = world(m.run, m.x + m.w, m.y + m.h, m.z + m.d); let t0 = 0, t1 = 1e9; for (let i = 0; i < 3; i++) { const lo = Math.min(a[i], b[i]), hi = Math.max(a[i], b[i]); let p = (lo - r.o[i]) / r.d[i], q = (hi - r.o[i]) / r.d[i]; if (p > q) [p, q] = [q, p]; t0 = Math.max(t0, p); t1 = Math.min(t1, q); } if (t0 <= t1 && t0 < bt) { bt = t0; best = m; } } if (best) card(best); else close(); }
function card(m) {
  const again = sel === m.code; sel = m.code; if (m.g.length) V.open(m.g, again ? undefined : true); overlay(); const c = $("mbCard"); c.hidden = false;
  c.innerHTML = `<div><b>${m.code}</b> ${esc(m.name)} <span>${cm(m.w)} × ${cm(m.h)} × ${cm(m.d)} см</span></div>${m.lvl === "sec" ? `<div class="mb-seg">${Object.entries(N.FILL).map(([k, n]) => `<button type="button" data-fill="${k}" data-at="${m.sec}" aria-pressed="${m.kind === k}">${n}</button>`).join("")}</div>` : ""}<button type="button" class="x" aria-label="Закрыть">×</button>`;
  const on = c.querySelector("[aria-pressed=true]"); if (on) on.parentElement.scrollLeft = on.offsetLeft - 60;   // выбранное наполнение сразу видно
}
function close() { sel = null; const c = $("mbCard"); if (c) c.hidden = true; }
function setFill(i, k) { const cur = B.mods.filter(m => m.lvl === "sec").sort((a, b) => a.sec - b.sec).map(m => m.kind); cur[i] = k; st.fill = cur.join("."); upd(false); }

/* ---------- описание проекта ---------- */
function summary(short) {
  const s = st, q = []; const dim = B.B ? `${cm(B.W)} × ${cm(B.B)} см` : `${cm(B.W)} см`; q.push(`${B.info.title}, ${dim}, высота ${cm(B.info.h)} см`); if (short) return q[0];
  if (s.t === "wardrobe" || s.t === "closet" || s.t === "wc") q.push("глубина " + cm(s.d) + " см"); if (s.t !== "closet" && s.door !== "none") q.push("фасады " + N.MAT[s.mat].n);
  if (s.t === "kitchen") { q.push("низ — " + cname(s.c1)); if (s.up !== "none") q.push("верх — " + cname(s.c2)); q.push("столешница — " + N.TOP[s.top].n + ", высота " + cm(B.info.hw) + " см"); q.push("потолок " + cm(s.hc) + " см"); } else if (s.t === "tv") q.push("фасады — " + cname(s.c1), "полка и крышка — " + cname(s.c2), `телевизор ${s.tvs}″`, `рейки ${s.slat} — ${B.info.slats} шт`); else q.push((s.t === "closet" ? "ящики — " : "двери — ") + cname(s.c1), s.t === "wc" ? "" : "корпус — " + cname(s.c2));
  q.push("ручки — " + N.HND[s.hnd].n.toLowerCase()); q.push("модули: " + B.mods.map(m => `${m.code} ${m.name.toLowerCase()} ${cm(m.w)}`).join(", ")); return q.filter(Boolean).join("; ");
}

/* ---------- картинка, ссылка, примерка ---------- */
function picture() {
  V.vis = true; const keep = V.acc; V.dirty(); V.still(Math.min(24, V.maxAcc)); const c = document.createElement("canvas"), W = 1600, k = W / V.cv.width, ih = Math.round(V.cv.height * k), H = ih + 250; c.width = W; c.height = H; const g = c.getContext("2d"); g.fillStyle = "#F8F8F6"; g.fillRect(0, 0, W, H); g.imageSmoothingQuality = "high"; g.drawImage(V.cv, 0, 0, W, ih);
  if (showDims) { const o = $("mbOver"), q = W / o.clientWidth; g.save(); g.scale(q, q); g.textAlign = "center"; o.querySelectorAll("path").forEach(p => { g.strokeStyle = "#26292E"; g.lineWidth = 1.2; g.stroke(new Path2D(p.getAttribute("d"))); }); o.querySelectorAll("rect").forEach(r => { const f = n => +r.getAttribute(n), t = r.nextElementSibling; g.fillStyle = "rgba(255,255,255,.92)"; g.beginPath(); g.roundRect ? g.roundRect(f("x"), f("y"), f("width"), f("height"), f("rx")) : g.rect(f("x"), f("y"), f("width"), f("height")); g.fill(); g.fillStyle = "#26292E"; g.font = "600 12px Inter,sans-serif"; g.fillText(t.textContent, +t.getAttribute("x"), +t.getAttribute("y")); }); g.restore(); }
  g.fillStyle = "#26292E"; g.textAlign = "left"; g.font = "600 44px Inter,sans-serif"; g.fillText(summary(1), 48, ih + 78); g.font = "400 32px Inter,sans-serif"; g.fillStyle = "#585E66"; g.fillText(`Примерно ${fmt(B.price.lo / 1000)}–${fmt(B.price.hi / 1000)} тыс. ₽${st.t === "kitchen" ? " без техники" : ""}. Точная цена — после замера`, 48, ih + 134); g.fillText("Наш декор · Санкт-Петербург · nashdekor.ru", 48, ih + 192); return new Promise(r => c.toBlob(r, "image/jpeg", .92)); }
function toast(t) { const e = $("mbToast"); e.textContent = t; e.hidden = false; clearTimeout(toast.t); toast.t = setTimeout(() => { e.hidden = true; }, 3800); }
async function share() { const url = link(); try { if (navigator.share && matchMedia("(pointer: coarse)").matches) { await navigator.share({ title: summary(1), text: summary(1) + " — мой проект", url }); return; } } catch (e) { if (e && e.name === "AbortError") return; } try { await navigator.clipboard.writeText(url); toast("Ссылка на проект скопирована"); } catch (e) { prompt("Ссылка на ваш проект:", url); } }
async function savePic() { const b = await picture(), f = new File([b], "nash-dekor-proekt.jpg", { type: "image/jpeg" }); if (matchMedia("(pointer: coarse)").matches && navigator.canShare && navigator.canShare({ files: [f] })) { try { await navigator.share({ files: [f] }); return; } catch (e) { if (e && e.name === "AbortError") return; } } const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = f.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 9e3); }
const arOk = (() => { try { return document.createElement("a").relList.supports("ar"); } catch (e) { return false; } })();
function loadJs(u) { return new Promise((r, j) => { const s = document.createElement("script"); s.src = u; s.onload = r; s.onerror = j; document.head.appendChild(s); }); }
async function ar() { const b = $("mbAr"); b.disabled = true; try { if (!window.NDUsdz) await loadJs(MB.root + "assets/mebel/usdz.js?v=" + MB.v); const u = URL.createObjectURL(new Blob([NDUsdz(V, B.scene)], { type: "model/vnd.usdz+zip" })); const a = document.createElement("a"); a.rel = "ar"; a.href = u; a.download = "mebel.usdz"; a.appendChild(document.createElement("img")); document.body.appendChild(a); a.click(); setTimeout(() => { a.remove(); URL.revokeObjectURL(u); }, 6e4); } catch (e) { toast("Не получилось открыть камеру. Попробуйте ещё раз"); } b.disabled = false; }

/* ---------- события ---------- */
const pn = $("mbPanel"); let rT = 0;
pn.addEventListener("click", e => { const b = e.target.closest("button[data-k]"); if (!b) return; const k = b.dataset.k, v = b.dataset.v; st[k] = NUM.has(k) ? +v : v; if (k === "form") st.fill = ""; const y = b.getBoundingClientRect().top; upd(["form", "up", "place", "pen", "door"].includes(k) ? "fly" : false); const n = pn.querySelector(`button[data-k="${k}"][data-v="${CSS.escape(v)}"]`); if (n) { n.focus({ preventScroll: true }); const d = n.getBoundingClientRect().top - y; if (Math.abs(d) > 1) scrollBy({ top: d, behavior: "instant" }); } });
pn.addEventListener("input", e => { const t = e.target; if (t.dataset.r) { const k = t.dataset.r; st[k] = +t.value; $("n_" + k).value = cm(st[k]); cancelAnimationFrame(rT); rT = requestAnimationFrame(() => rebuild(true)); } else if (t.dataset.own) { st[t.dataset.own] = t.value; t.parentElement.style.background = t.value; cancelAnimationFrame(rT); rT = requestAnimationFrame(() => rebuild(false)); } else if ("ral" in t.dataset) { st.ral = t.value.slice(0, 30); } });
pn.addEventListener("change", e => { const t = e.target; if (t.dataset.c) { st[t.dataset.c] = t.checked ? 1 : 0; upd("fly"); } else if (t.dataset.n) { const k = t.dataset.n, [a, b] = N.LIM[st.t][k]; st[k] = Math.max(a, Math.min(b, Math.round(+t.value) * 10 || st[k])); if (k === "l" || k === "b") fixFill(); upd("fly"); } else if (t.dataset.r) { fixFill(); upd(false); } else if (t.dataset.own) upd(false); else if (t.dataset.sec) setFill(+t.dataset.sec, t.value); });
const fixFill = () => {};
document.querySelectorAll("[data-type]").forEach(b => b.addEventListener("click", () => setType(b.dataset.type)));
const inView = e => { const p = e && e.parentElement; if (p) p.scrollLeft += e.getBoundingClientRect().left - p.getBoundingClientRect().left - (p.clientWidth - e.offsetWidth) / 2; };   // текущий пункт прокручиваемой строки всегда на экране
inView(document.querySelector(".mb-nav [aria-current]"));
function setType(t, s) { inView(document.querySelector("[data-type=" + t + "]")); if (st) saved[st.t] = st; st = s || saved[t] || Object.assign({}, N.DEF[t]); wasOpen = false; const ob = $("mbOpen"); ob.setAttribute("aria-pressed", "false"); ob.querySelector("span").textContent = "Открыть"; document.querySelectorAll("[data-type]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.type === st.t))); upd(true); }
$("mbCard").addEventListener("click", e => { if (e.target.closest(".x")) { close(); overlay(); return; } const b = e.target.closest("[data-fill]"); if (b) { const i = +b.dataset.at; setFill(i, b.dataset.fill); const m = B.mods.find(q => q.sec === i); if (m) card(m); } });
$("mbOpen").onclick = toggleAll; $("mbDims").onclick = () => { showDims = !showDims; $("mbDims").setAttribute("aria-pressed", showDims); overlay(); };
$("mbEve").onclick = () => { V.evening = V.evening ? 0 : 1; $("mbEve").setAttribute("aria-pressed", !!V.evening); $("mbEve").querySelector("span").textContent = V.evening ? "День" : "Вечер"; $("mbStage").classList.toggle("eve", !!V.evening); V.dirty(); };
$("mbShare").onclick = share; $("mbPic").onclick = savePic; if (arOk) { $("mbAr").hidden = false; $("mbAr").onclick = ar; }
document.addEventListener("click", e => { const a = e.target.closest("a[data-m]"); if (!a) return; e.preventDefault(); const s = dec(a.dataset.m); if (s) { setType(s.t, s); $("konstruktor").scrollIntoView({ behavior: "smooth" }); } });
addEventListener("hashchange", () => { const s = /^#m&/.test(location.hash) && dec(location.hash.slice(2)); if (s) setType(s.t, s); });

/* ---------- вопросник: 3–4 вопроса → готовый пример с ценой, без телефона ---------- */
const QZ = {
  size: { kitchen: ["Какой длины стена?", [["До 2,4 м", 2200], ["2,4–3 м", 2700], ["3–3,6 м", 3300], ["Больше 3,6 м", 4000]]], wardrobe: ["Какой ширины место под шкаф?", [["До 1,5 м", 1300], ["1,5–2 м", 1800], ["2–2,5 м", 2300], ["Больше 2,5 м", 2900]]], closet: ["Какой длины стена?", [["До 2 м", 1800], ["2–2,5 м", 2300], ["2,5–3 м", 2800], ["Больше 3 м", 3400]]], tv: ["Какой длины стена?", [["До 3 м", 2700], ["3–4 м", 3600], ["Больше 4 м", 4500]]], wc: ["Какой ширины короб инсталляции?", [["До 80 см", 750], ["80–100 см", 900], ["Больше 100 см", 1200]]] },
  look: [["Светлый", ["milk", "white"], { kitchen: { c1: "milk", c2: "white", top: "oak" }, wardrobe: { c1: "milk", c2: "oak" }, closet: { c1: "white", c2: "white" }, tv: { c1: "cash", c2: "oak", slat: "3-7" }, wc: { c1: "white" } }], ["Тёмный", ["graph", "oakl"], { kitchen: { c1: "graph", c2: "oakl", top: "marble" }, wardrobe: { c1: "graph", c2: "oakl" }, closet: { c1: "walnut", c2: "walnut" }, tv: { c1: "graph", c2: "walnut", slat: "5-10" }, wc: { c1: "graph" } }], ["Под дерево", ["oak", "oakl"], { kitchen: { c1: "oak", c2: "white", top: "marble" }, wardrobe: { c1: "oak", c2: "oakl" }, closet: { c1: "oak", c2: "oak" }, tv: { c1: "oak", c2: "oak", slat: "3-7" }, wc: { c1: "oak" } }], ["Цветной", ["sage", "navy"], { kitchen: { c1: "sage", c2: "milk", top: "oak" }, wardrobe: { c1: "sage", c2: "oakl" }, closet: { c1: "sage", c2: "sage" }, tv: { c1: "sage", c2: "oak", slat: "3-7" }, wc: { c1: "sage" } }]],
  mat: [["ldsp", "Подешевле", "ЛДСП: прочно и недорого"], ["film", "Мягкий матовый вид", "МДФ в плёнке"], ["enamel", "Любой цвет RAL и NCS", "МДФ в эмали, дороже"]]
};
const qd = $("qz"), QA = {}; let qi = 0, quizNote = null;
const qList = () => { const t = qBase().t; return (MB.quiz.length > 1 ? ["what"] : []).concat(["size", "look"], t === "closet" ? [] : ["mat"]); };
const qBase = () => Object.assign(dec(MB.quiz[Math.max(0, QA.what == null ? 0 : QA.what)][2]));
function qState(mat) { const s = qBase(), t = s.t, z = QZ.size[t][1][QA.size], c = QZ.look[QA.look]; if (z) s.l = z[1]; if (c) Object.assign(s, c[2][t]); if (t !== "closet") s.mat = mat || (QA.mat >= 0 ? QZ.mat[QA.mat][0] : "film"); return s; }
const qPrice = s => { const p = N.build(s, P).price; return `${fmt(p.lo / 1000)}–${fmt(p.hi / 1000)} тыс. ₽`; };
function qShow() {
  const L = qList(), k = L[qi], t = qBase().t; let q, h;
  const b = (i, inner, cls) => `<button type="button" data-a="${i}" class="${cls || ""}" aria-pressed="${QA[k] === i}">${inner}</button>`, dn = b(-1, "Пока не знаю", "dn");
  if (k === "what") { q = MB.hub ? "Что нужно сделать?" : "Какой вариант ближе?"; h = `<div class="q-pics">${MB.quiz.map((o, i) => b(i, `<img src="${MB.root}img/mebel/${o[1]}" width="1200" height="900" alt=""><b>${o[0]}</b>`)).join("")}</div>${MB.hub ? "" : dn}`; }
  else if (k === "size") { q = t === "kitchen" && qBase().form === "corner" ? "Какой длины стена с мойкой?" : QZ.size[t][0]; h = `<div class="q-list">${QZ.size[t][1].map((o, i) => b(i, o[0])).join("")}${dn}</div>`; }
  else if (k === "look") { q = "Какой цвет ближе?"; h = `<div class="q-list">${QZ.look.map((o, i) => b(i, `<i style="${bg(N.COL[o[1][0]])}"></i><i style="${bg(N.COL[o[1][1]])}"></i>${o[0]}`, "qc")).join("")}${dn}</div>`; }
  else { q = "Какие фасады?"; h = `<p class="q-n">Цена примерная, для ваших размеров.</p><div class="q-list">${QZ.mat.map((o, i) => b(i, `<span><b>${o[1]}</b><small>${o[2]}</small></span><em>${qPrice(qState(o[0]))}</em>`, "mt")).join("")}${dn}</div>`; }
  qDraw(`Вопрос ${qi + 1} из ${L.length}`, q, h, qi > 0);
}
function qDraw(top, q, h, back) { qd.innerHTML = `<div class="q-top">${back ? `<button type="button" data-q="back">Назад</button>` : ""}<span>${top}</span><button type="button" data-q="x" class="x" aria-label="Закрыть">×</button></div><div class="q-body"><h2 tabindex="-1">${q}</h2>${h}</div>`; qd.scrollTop = 0; qd.querySelector("h2").focus({ preventScroll: true }); }
function qDone() {
  const s = clean(qState()), L = qList(), t = s.t, word = { what: () => MB.quiz[QA.what][0], size: () => QZ.size[t][1][QA.size][0], look: () => QZ.look[QA.look][0].toLowerCase(), mat: () => QZ.mat[QA.mat][2].split(":")[0].split(",")[0] }, nm = { what: "вариант", size: "размер", look: "цвет", mat: "фасады" };
  quizNote = [t, L.map(k => nm[k] + " — " + (QA[k] >= 0 ? word[k]() : "не знает")).join(", ")]; const was = booted; booted = true; setType(t, s); booted = was;
  let img = ""; if (V && V.sc) try { V.vis = true; V.dirty(); V.still(Math.min(16, V.maxAcc)); img = V.cv.toDataURL("image/jpeg", .9); } catch (e) {}
  const own3d = !!img; if (!img) img = MB.root + "img/mebel/" + MB.quiz[Math.max(0, QA.what || 0)][1]; const inc = incl(st);
  qDraw("Готово", "Вот что получилось", `<img class="q-img" src="${img}" alt="${esc(summary(1))}"><p class="q-pr"><b>Примерно ${fmt(B.price.lo / 1000)}–${fmt(B.price.hi / 1000)} тыс. ₽</b>${esc(summary(1))}. Точную цену назовём после замера.</p>${own3d ? "" : `<p class="q-n">На картинке похожий пример: цвет и размер могут отличаться от ваших.</p>`}<p class="q-n">Входит: ${inc[0]}. Не входит: ${inc[1]}.</p><div class="q-act"><button type="button" class="btn" data-q="lead">Оставить заявку</button><button type="button" class="btn ghost" data-q="d3">Открыть в 3D и поменять</button></div>`, true); qi = L.length;
}
const qClose = () => { qd.close(); };
if (qd.showModal && MB.quiz) {
  $("qOpen").onclick = () => { for (const k in QA) delete QA[k]; qi = 0; qd.showModal(); document.documentElement.classList.add("q-on"); qShow(); };
  qd.addEventListener("close", () => { document.documentElement.classList.remove("q-on"); qd.innerHTML = ""; });
  qd.addEventListener("click", e => { if (e.target === qd) return qClose(); const b = e.target.closest("button"); if (!b) return; const a = b.dataset.q; if (a === "x") return qClose(); if (a === "back") { qi--; return qShow(); } if (a === "lead" || a === "d3") { qClose(); $(a === "lead" ? "zayavka" : "konstruktor").scrollIntoView({ behavior: "smooth" }); if (a === "lead") $("mContact").focus({ preventScroll: true }); return; } if (b.dataset.a == null) return; QA[qList()[qi]] = +b.dataset.a; qi++; qi < qList().length ? qShow() : qDone(); });
} else $("qOpen").hidden = true;

/* ---------- запуск: сначала готовая картинка, потом живое 3D ---------- */
const fromHash = /^#m&/.test(location.hash) ? dec(location.hash.slice(2)) : null; let mem = null, here = false; try { const m = localStorage.getItem("nd_mebel"); if (m) mem = dec(m); here = localStorage.getItem("nd_mebel_p") === location.pathname; } catch (e) {}
const start = fromHash || (mem && here ? mem : null) || (MB.start ? dec(MB.start) : null) || (mem && (MB.hub || mem.t === MB.type) ? mem : null) || clean(Object.assign({}, N.DEF[MB.type || "kitchen"]));
const ov = $("mbOver"); setType(start.t, start);
function boot() { try { V = new window.NDView($("mbCv"), { maxAcc: matchMedia("(pointer: coarse)").matches ? 28 : 40, onLost: () => { $("mbStage").classList.remove("live"); } }); } catch (e) { $("mbStage").classList.add("no3d"); $("mbHint").textContent = "Ваш браузер не показывает 3D, но цена и заявка работают"; return; }
  V.oncam = overlay; V.onpick = (u, v) => { $("mbHint").hidden = true; pick(u, v); }; V.onfit = () => { if (!B || !V.sc) return; const h = home(); V.base = h.dist; if (!V.touched) Object.assign(V, h); }; V.ontouch = () => { $("mbHint").hidden = true; }; const S0 = V.frame.bind(V); let first = true; V.frame = function () { S0(); if (first) { first = false; $("mbStage").classList.add("live"); setTimeout(() => { $("mbHint").hidden = true; }, 6000); } }; rebuild(true); booted = true; window.NDMebel = { V, get st() { return st; }, get B() { return B; }, setType, dec, enc }; if (fromHash) $("konstruktor").scrollIntoView(); }
const go = () => (window.requestIdleCallback || (f => setTimeout(f, 60)))(boot, { timeout: 900 }); if (document.readyState === "complete") go(); else addEventListener("load", go);
/* нижняя полоса с ценой — пока виден конструктор */
new IntersectionObserver(e => document.body.classList.toggle("mb-on", e[0].isIntersecting), { rootMargin: "-30% 0px -20% 0px" }).observe($("konstruktor"));

/* ---------- заявка ---------- */
let via = "call"; const VIA = { call: ["Позвонить", "Позвоним"], max: ["Написать в MAX", "Напишем в MAX"], tg: ["Написать в Telegram", "Напишем в Telegram"] };
$("mVia").addEventListener("click", e => { const b = e.target.closest("[data-via]"); if (!b) return; via = b.dataset.via; $("mVia").querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", String(x === b))); });
const F = $("mForm"); F.addEventListener("submit", async e => {
  e.preventDefault(); const err = $("mErr"), name = $("mName").value.trim(), contact = $("mContact").value.trim(); err.hidden = true; const bad = contact.replace(/\D/g, "").length < 10 && !/@/.test(contact) ? "Укажите телефон, чтобы мы могли ответить" : !$("mAgree").checked ? "Нужно согласие на обработку данных" : ""; if (bad) { err.textContent = bad; err.hidden = false; return; }
  const btn = $("mSend"), withP = $("mWith").checked, msg = ["МЕБЕЛЬ НА ЗАКАЗ.", "Как ответить: " + VIA[via][0].toLowerCase().replace("max", "MAX").replace("telegram", "Telegram") + ".", $("mMaster").checked ? "Контакты мастеру: МОЖНО передать, клиент дал согласие (редакция 2026-12-23)." : "Контакты мастеру: НЕЛЬЗЯ, пока клиент не ответит «да» (галочку не поставил).", $("mMsg").value.trim(), quizNote && quizNote[0] === st.t ? "Подбор по вопросам: " + quizNote[1] + "." : "", withP ? "Проект: " + summary() + "." : "", withP ? `Клиент видел примерную цену: ${fmt(B.price.lo / 1000)}–${fmt(B.price.hi / 1000)} тыс. ₽ (на сайте написано, что точная — после замера).` : "", withP ? "Открыть в 3D: " + link() : ""].filter(Boolean).join("\n").slice(0, 1990); btn.disabled = true; btn.textContent = "Отправляем…"; let ok = false;
  if (ON_SITE) try { const c = new AbortController(), t = setTimeout(() => c.abort(), 12000); const r = await fetch(LEAD_API, { method: "POST", mode: "cors", credentials: "omit", signal: c.signal, headers: { "Content-Type": "application/json" }, body: JSON.stringify({ name: name || "Без имени", contact, email: "", who: "private", message: msg, calc: "", total: 0, consent: true, consentAt: new Date().toISOString(), consentVersion: "2026-11-23", intent: "lead", website: $("mHp").value, max: window.NDMax ? NDMax.lead() : undefined }) }); clearTimeout(t); ok = r.ok && (await r.json()).ok; } catch (x) { ok = false; }
  btn.disabled = false; btn.textContent = "Отправить заявку"; const d = $("mDone"); d.hidden = false; if (ok) { F.hidden = true; d.innerHTML = "<b>Заявка принята.</b> " + VIA[via][1] + " в рабочее время, уточним детали и договоримся о замере. После него будет точная цена. Проект сохранён в вашей ссылке, к нему можно вернуться."; } else { d.innerHTML = 'Заявка не отправилась. Напишите на <a href="mailto:info@nashdekor.ru?subject=' + encodeURIComponent("Мебель на заказ") + "&body=" + encodeURIComponent(msg) + '">info@nashdekor.ru</a>: проект уже вставлен в письмо.'; } });
})();
