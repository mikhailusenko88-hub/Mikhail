// s18: «В наличии» и число штук у одного объявления + убрать первую строку «Под заказ…» из описания.
// 2.12.2026: опыт Михаила на A910 — «в наличии 12 шт.», посмотреть, будут ли обращения (слово «Да 12» в 09:33).
// Меняет только: «Доступность» → «В наличии», «Несколько штук в наличии» → вкл (числа у переключателя нет), первую строку FIRST убирает (или ставит LINE).
// Любое другое изменение переключателей формы, цены, заголовка или числа фото — СТОП без сохранения.
// Фрейм — как при чтении: 1366×3200, прозрачный, под страницей. Во фрейме на весь экран скрытой панели (100vw×100vh)
// 2.12 нижние блоки формы («Несколько штук в наличии») не появились за 60 с — первая попытка ушла впустую.
// Запуск без await, журнал — sessionStorage.nd_log18; ждать ~70 с и читать одним вызовом. Итого 2 запроса доступа.
// Чтобы вернуть «Под заказ»: AVAIL = 'Под заказ', MULTI = false (переключатель выключится), BACK = true (строка FIRST встанет обратно).
(() => {
const ID = '8523521242', ART = 'A910', AVAIL = 'В наличии', MULTI = true, QTY = '', LINE = '', BACK = false;
// MULTI — переключатель «Несколько штук в наличии» (2.12: поля для числа у него нет, ставит только скрытое stockMultiple=1);
// QTY — число, если поле когда-нибудь появится ('' — не искать); LINE — строка в начало описания вместо «Под заказ…» ('' — ничего).
const FIRST = 'Под заказ, срок поставки — 3–4 недели.';
const SS = sessionStorage; SS.setItem('nd_log18', '');
const L = (...a) => SS.setItem('nd_log18', (SS.getItem('nd_log18') || '') + new Date().toTimeString().slice(0, 8) + ' ' + a.join(' ') + '\n');
const mc = new MessageChannel(); let wake = null;
mc.port1.onmessage = () => { const r = wake; wake = null; if (r) r(); };
const tick = () => new Promise(r => { wake = r; mc.port2.postMessage(0); });
const sleep = async ms => { const t = Date.now() + ms; while (Date.now() < t) await tick(); };
const until = async (cond, ms, step = 250) => { const t = Date.now() + ms; while (Date.now() < t) { let ok = false; try { ok = cond(); } catch (e) {} if (ok) return true; await sleep(step); } return false; };
const norm = s => (s || '').replace(/[   ]/g, ' ').replace(/\s+/g, ' ').trim();
const ta = d => d.querySelector('textarea[name=description]');
const ti = d => (d.querySelector('input[name=title]') || {}).value;
const pr = d => (d.querySelector('input[name=price]') || {}).value;
const nPh = d => d.querySelectorAll('[data-marker^="preview("][data-marker$="/image"]').length;
const lbl = i => norm(((i.closest('label') || {}).innerText || '').split('\n')[0]);
const rc = d => [...d.querySelectorAll('input[type=radio], input[type=checkbox]')];
const key = i => [i.name, i.value, i.getAttribute('data-marker') || '', lbl(i)].join('|');
const snap = d => { const m = {}; rc(d).forEach(i => { m[key(i)] = i.checked; }); return m; };
const avail = d => rc(d).filter(i => /^(В наличии|Под заказ)$/.test(lbl(i))).map(i => lbl(i) + (i.checked ? '[✓]' : '[ ]')).join(' ');
const sw = d => d.querySelector('[data-marker="stock-management-switcher/toggle"]');
const box = d => d.querySelector('[data-marker="stock-management"]');
const qtyInp = d => { const b = box(d); return b ? [...b.querySelectorAll('input')].find(i => !/hidden|checkbox|radio/.test(i.type) && i.offsetParent) : null; };
const info = r => JSON.stringify([...r.querySelectorAll('input')].map(i => (i.name || i.getAttribute('data-marker') || '?') + ':' + i.type + '=' + i.value + (i.offsetParent ? '' : '(скрыт)')).slice(0, 15));
const fin = () => { document.getElementById('nd_fr')?.remove(); L('ВСЁ'); };
async function frame() {
  let fr = document.getElementById('nd_fr'); if (fr) fr.remove();
  fr = document.createElement('iframe'); fr.id = 'nd_fr';
  fr.setAttribute('sandbox', 'allow-scripts allow-same-origin allow-forms allow-popups allow-modals');
  fr.style.cssText = 'position:fixed;left:0;top:0;width:1366px;height:3200px;z-index:-1;border:0;opacity:0.01;pointer-events:none';
  fr.src = '/items/edit/' + ID; document.body.appendChild(fr);
  const login = () => { try { return /login/.test(fr.contentWindow.location.hash + fr.contentWindow.location.pathname); } catch (e) { return false; } };
  const base = () => { const d = fr.contentDocument; return d && d.body && ta(d) && /В наличии/.test(d.body.innerText); };
  await until(() => login() || base(), 45000, 400);
  if (login()) { L('СТОП: страница входа'); return null; }
  if (!base()) { let t = ''; try { const d = fr.contentDocument; t = fr.contentWindow.location.pathname + ' | ' + d.readyState + ' | текста ' + (d.body.innerText || '').length + ' | описание ' + !!ta(d) + ' | ' + norm(d.body.innerText).slice(0, 160); } catch (e) { t = e.message; } L('СТОП: форма не открылась:', t); return null; }
  const w = fr.contentWindow, d = fr.contentDocument;
  for (let k = 0; k < 12 && !sw(d); k++) { try { w.scrollTo(0, (k + 1) * 600); } catch (e) {} await sleep(700); }
  try { w.scrollTo(0, 0); } catch (e) {}
  if (!sw(d)) { L('СТОП: нет переключателя «Несколько штук». Маркеры stock:', JSON.stringify([...d.querySelectorAll('[data-marker*="stock"]')].map(e => e.getAttribute('data-marker')).slice(0, 10)), '| текст у «Несколько»:', norm((d.body.innerText.match(/Несколько штук[\s\S]{0,120}/) || [''])[0])); return null; }
  await sleep(1500); return fr;
}
const setv = (w, el, v) => { const p = el.tagName === 'TEXTAREA' ? w.HTMLTextAreaElement.prototype : w.HTMLInputElement.prototype; el.focus(); Object.getOwnPropertyDescriptor(p, 'value').set.call(el, v); ['input', 'change', 'blur'].forEach(e => el.dispatchEvent(new w.Event(e, { bubbles: true }))); };
(async () => {
 try {
  L('=== s18', ART, ID, AVAIL, MULTI ? 'несколько штук' : '', QTY, LINE ? 'строка: ' + LINE : '');
  let fr = await frame(); if (!fr) return fin();
  let d = fr.contentDocument; const w = fr.contentWindow;
  d.querySelectorAll('form').forEach(f => f.addEventListener('submit', e => e.preventDefault(), true));
  const desc0 = ta(d).value, t0 = ti(d), ph0 = nPh(d), p0 = pr(d), s0 = snap(d);
  L('было: доступность', avail(d), '| штуки', sw(d).checked ? 'вкл' : 'выкл', '| фото', ph0, '| цена', p0, '| заголовок «' + t0 + '» | описание', desc0.length, 'зн., начало «' + desc0.slice(0, 50).replace(/\n/g, '⏎') + '»');
  let nv;
  if (!BACK) { if (!desc0.startsWith(FIRST)) { L('СТОП: описание начинается не с первой строки «Под заказ…» — не трогаю'); return fin(); } nv = (LINE ? LINE + '\n\n' : '') + desc0.slice(FIRST.length).replace(/^\s+/, ''); }
  else { if (desc0.startsWith(FIRST)) { L('СТОП: строка «Под заказ…» уже стоит'); return fin(); } nv = FIRST + '\n\n' + desc0; }
  const r1 = rc(d).find(i => lbl(i) === AVAIL);
  if (!r1) { L('СТОП: нет варианта «' + AVAIL + '». Радио:', JSON.stringify(rc(d).filter(i => i.type === 'radio').map(i => i.name + '=' + i.value + ':' + lbl(i)).slice(0, 25))); return fin(); }
  if (!r1.checked) (r1.closest('label') || r1).click();
  await until(() => (rc(d).find(i => lbl(i) === AVAIL) || {}).checked, 5000); await sleep(1200);
  L('после «' + AVAIL + '»:', avail(d));
  const multi = d => { const h = d.querySelector('input[name=stockMultiple]'); return !!(sw(d) && sw(d).checked) && (!h || h.value === '1'); };
  if (MULTI) {
    const t = sw(d); if (!t) { L('СТОП: нет переключателя «Несколько штук» после выбора доступности'); return fin(); }
    if (!t.checked) (t.closest('label') || t).click();
    await until(() => multi(d), 6000); await sleep(800);
    if (!multi(d)) { L('СТОП: переключатель «Несколько штук» не включился | поля блока:', box(d) ? info(box(d)) : 'нет блока'); return fin(); }
    if (QTY) { const qi = qtyInp(d); if (!qi) { L('СТОП: поля числа штук нет | поля блока:', box(d) ? info(box(d)) : 'нет блока'); return fin(); } setv(w, qi, QTY); await sleep(800); }
    L('несколько штук: вкл | поля блока:', box(d) ? info(box(d)) : 'нет блока');
  } else if (sw(d) && sw(d).checked) { (sw(d).closest('label') || sw(d)).click(); await sleep(1000); }
  setv(w, ta(d), nv); await sleep(1000);
  const s1 = snap(d), ch = Object.keys(s0).filter(k => k in s1 && s1[k] !== s0[k] && !/\|(В наличии|Под заказ)$/.test(k) && !/stock-management/.test(k));
  const ok = (rc(d).find(i => lbl(i) === AVAIL) || {}).checked && (MULTI ? multi(d) && (!QTY || (qtyInp(d) || {}).value === QTY) : !(sw(d) && sw(d).checked)) && ta(d).value === nv && ti(d) === t0 && nPh(d) === ph0 && pr(d) === p0;
  L('перед сохранением: доступность', avail(d), '| несколько штук', multi(d) ? 'вкл' : 'выкл', '| описание', ta(d).value.length, 'зн. | заголовок', ti(d) === t0 ? 'тот же' : 'ИЗМЕНИЛСЯ', '| фото', nPh(d), '| цена', pr(d), '| другие переключатели изменились:', JSON.stringify(ch));
  if (!ok || ch.length) { L('СТОП: расхождение — не сохраняю'); return fin(); }
  const btn = d.querySelector('[data-marker="item-edit/button-next"]'); if (!btn) { L('СТОП: нет кнопки «Сохранить»'); return fin(); }
  let path = ''; const gone = () => { try { path = w.location.pathname; } catch (e) { path = '?'; } return !/\/items\/edit/.test(path); };
  btn.click();
  if (!(await until(gone, 6000, 300))) { const b2 = d.querySelector('[data-marker="item-edit/button-next"]'); if (b2) { b2.click(); L('второй клик по «Сохранить»'); } await until(gone, 30000, 300); }
  if (!gone()) { const errs = [...d.querySelectorAll('[class*=error],[data-marker*=error],[role=dialog],[aria-modal=true]')].map(e => norm(e.innerText).slice(0, 160)).filter(Boolean).slice(0, 6); L('СТОП: страница не ушла после «Сохранить»', JSON.stringify(errs)); return fin(); }
  L('СОХРАНЕНО →', path);
  await sleep(2500);
  fr = await frame(); if (!fr) { L('проверка: форма не открылась'); return fin(); }
  d = fr.contentDocument; const v = ta(d).value;
  L('ПРОВЕРКА: доступность', avail(d), '| несколько штук', sw(d).checked ? 'вкл' : 'выкл', (d.querySelector('input[name=stockMultiple]') || {}).value, '| описание', v.length, 'зн., начало «' + v.slice(0, 60).replace(/\n/g, '⏎') + '» | «Под заказ» в тексте:', /Под заказ/.test(v) ? 'ЕСТЬ' : 'нет', '| заголовок', ti(d) === t0 ? 'тот же' : '«' + ti(d) + '»', '| фото', nPh(d), '| цена', pr(d), '| адрес', (d.querySelector('input[name=address]') || {}).value || '?');
  fin();
 } catch (e) { L('ОШИБКА', String(e && e.stack || e).slice(0, 300)); fin(); }
})();
return 'запущено s18';
})()
// Чтение: sessionStorage.getItem('nd_log18')
