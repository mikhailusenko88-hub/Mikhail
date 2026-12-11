// 11.12.2026: старое объявление (8068817087) — по решению Михаила 10.12 пять новых не продлеваем, а в старое добавляем
// по одному кадру сильных позиций. Удаляем прежние фото с номерами DEL_POS (по порядку в форме), остальные прежние остаются
// на местах, новые встают в конец (Авито ставит новые фото последними; прежние кадры в форме — только уменьшенные копии,
// перезаливать их нельзя). Плюс строка в описание после абзаца ANCHOR. Любое расхождение — СТОП без сохранения.
// Сохранение после правки описания уходит со второго клика (навык avito-vykladka). После сохранения страница уходит
// на /performance/<номер> — там ничего не нажимать. В конце — проверка повторным открытием. Журнал — sessionStorage.nd_log19.
// Запускать только после того, как объявления, откуда взяты кадры, ушли в архив (риск «дублей»).
(() => {
const ID = '8068817087';
const N0 = 9;                       // сколько фото должно быть сейчас
const DEL_POS = [3, 5, 6, 9];       // какие прежние удалить (1 = первое)
const REF = 'e0a7fed078519d3b67f1583096078a16ba4d4ec8';   // коммит ветки paneli-render с наборами
const RAW = 'https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/' + REF + '/avito_foto/';
const ADD = [['A910', 'A910v6/1.jpg'], ['3-15', '3-15v6/2.jpg'], ['3-7', '3-7v5/1.jpg'], ['3-9', '3-9v5/1.jpg'], ['A703', 'A703v5/1.jpg']];
const ANCHOR = 'Цена в объявлении — за молдинг A35';
const LINE = 'Популярные позиции: белая реечная панель «волна» A910 под покраску — 1 950 ₽ (3 м); реечные панели под дерево 3-7 (дуб), 3-15 (светлое дерево), 3-9 (орех) — 1 045 ₽ (3 м); плинтус напольный A703 под покраску, 80 мм — 475 ₽ (2 м).';
const SS = sessionStorage; SS.setItem('nd_log19', '');
const L = (...a) => { SS.setItem('nd_log19', (SS.getItem('nd_log19') || '') + new Date().toTimeString().slice(0, 8) + ' ' + a.join(' ') + '\n'); };
const mc = new MessageChannel(); let wake = null;
mc.port1.onmessage = () => { const r = wake; wake = null; if (r) r(); };
const tick = () => new Promise(r => { wake = r; mc.port2.postMessage(0); });
const sleep = async ms => { const t = Date.now() + ms; while (Date.now() < t) await tick(); };
const until = async (cond, ms, step = 250) => { const t = Date.now() + ms; while (Date.now() < t) { let ok = false; try { ok = cond(); } catch (e) {} if (ok) return true; await sleep(step); } return false; };
async function frame(url) {
  let fr = document.getElementById('nd_fr'); if (fr) fr.remove();
  fr = document.createElement('iframe'); fr.id = 'nd_fr';
  fr.setAttribute('sandbox', 'allow-scripts allow-same-origin allow-forms allow-popups allow-modals');
  fr.style.cssText = 'position:fixed;left:0;top:0;width:1366px;height:3200px;z-index:-1;background:#fff;border:0;opacity:0.01';
  fr.src = url; document.body.appendChild(fr);
  const ok = await until(() => fr.contentDocument && fr.contentDocument.querySelector('textarea[name=description]') && pv(fr.contentDocument).length > 0, 60000);
  if (!ok) { let t = ''; try { t = fr.contentWindow.location.href.replace(/^https:\/\/www\.avito\.ru/, ''); } catch (e) {} L('СТОП: форма не открылась', t); return null; }
  await sleep(3000);
  return fr;
}
const pv = d => [...d.querySelectorAll('[data-marker^="preview("][data-marker$="/image"]')];
const srcOf = e => e.src || (e.querySelector('img') || {}).src || '';
const ids = d => pv(d).map(e => (e.getAttribute('data-marker').match(/preview\(([^)]+)\)/) || [])[1]).filter(Boolean);
const loadedN = d => pv(d).filter(e => /img\.avito\.st/.test(srcOf(e))).length;
const leafTexts = (d, before) => [...new Set([...d.querySelectorAll('body *')].filter(e => !before.has(e) && !e.children.length && (e.innerText || e.textContent || '').trim()).map(e => (e.innerText || e.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40)))].join(' | ');
const realClick = (w, e) => { const r = e.getBoundingClientRect(), o = { bubbles: true, cancelable: true, view: w, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2, button: 0 }; ['pointerdown', 'mousedown', 'pointerup', 'mouseup'].forEach(t => e.dispatchEvent(new (t.startsWith('pointer') ? w.PointerEvent : w.MouseEvent)(t, o))); e.click(); };
const DEL = /^Удалить(\s+\S+)?$/i, tx = e => (e.textContent || '').trim(), vis = e => !!(e.offsetParent || e.getClientRects().length);
async function delPhoto(d, w, p) {
  const direct = d.querySelector(`[data-marker="preview(${p})/delete-button"]`);
  if (direct) { direct.click(); return await until(() => !ids(d).includes(p), 8000, 150); }
  const ab = d.querySelector(`[data-marker="actions(${p})/actions-button"]`);
  if (!ab) { L('СТОП: у фото', p, 'нет ни кнопки удаления, ни меню действий'); return false; }
  const before = new Set(d.querySelectorAll('body *'));
  const pre = new Set([...before].filter(e => DEL.test(tx(e)) && vis(e)));
  const delItem = () => [...d.querySelectorAll('body *')].filter(e => !pre.has(e) && DEL.test(tx(e)) && vis(e)).pop();
  ab.click();
  if (!(await until(() => !!delItem(), 2500, 150))) { realClick(w, ab); await until(() => !!delItem(), 3000, 150); }
  const it = delItem();
  if (!it) { L('СТОП: в меню фото', p, 'нет пункта «Удалить»:', leafTexts(d, before) || 'меню не открылось'); return false; }
  const b2 = new Set(d.querySelectorAll('body *'));
  (it.closest('button,[role=menuitem],[role=button],li,a') || it).click();
  if (await until(() => !ids(d).includes(p), 4000, 150)) return true;
  const conf = [...d.querySelectorAll('[role=dialog] button,[aria-modal=true] button')].filter(e => !b2.has(e) && /^(Удалить|Да|Подтвердить)/i.test((e.innerText || '').trim()))[0];
  if (conf) { L('подтверждение удаления:', (conf.innerText || '').trim()); conf.click(); return await until(() => !ids(d).includes(p), 6000, 150); }
  L('СТОП: фото', p, 'не удалилось'); return false;
}
const titleOf = d => (d.querySelector('input[name=title]') || {}).value || '';
const priceOf = d => (d.querySelector('input[name=price]') || {}).value || '';
const descOf = d => (d.querySelector('textarea[name=description]') || {}).value || '';
(async () => {
  try {
    L('=== старое', ID, '===');
    // кадры берём из пяти объявлений, срок которых кончился 11.12: если какое-то ещё активно — не трогаем (риск «дублей»)
    const FIVE = ['8402676722', '8530976650', '8546190071', '8523521242', '8495178294'];
    {
      let pf = document.getElementById('nd_fr'); if (pf) pf.remove();
      pf = document.createElement('iframe'); pf.id = 'nd_fr';
      pf.setAttribute('sandbox', 'allow-scripts allow-same-origin allow-forms allow-popups allow-modals');
      pf.style.cssText = 'position:fixed;left:0;top:0;width:1366px;height:2400px;z-index:-1;background:#fff;border:0;opacity:0.01';
      pf.src = '/profile'; document.body.appendChild(pf);
      await until(() => pf.contentDocument && pf.contentDocument.querySelector('[data-marker^="item-snippet/"]'), 30000);
      await sleep(4000);
      const pd = pf.contentDocument;
      const live = FIVE.filter(x => /Осталось|Остался/.test(((pd && pd.querySelector('[data-marker="item-snippet/' + x + '"]')) || {}).innerText || ''));
      L('кабинет: старое', pd && pd.querySelector('[data-marker="item-snippet/' + ID + '"]') ? 'в списке' : 'НЕ ВИДНО', '| из пяти ещё активны:', live.length);
      pf.remove();
      if (live.length) { L('СТОП: пять новых ещё активны (' + live.join(', ') + ') — фото не трогаю'); return L('ВСЁ'); }
    }
    const fr = await frame('/items/edit/' + ID);
    if (!fr) return L('ВСЁ');
    const d = fr.contentDocument, w = fr.contentWindow;
    d.querySelectorAll('form').forEach(f => f.addEventListener('submit', e => e.preventDefault(), true));
    const old = ids(d), title0 = titleOf(d), price0 = priceOf(d), desc0 = descOf(d);
    L('было: «' + title0 + '» | цена', price0, '| фото', old.length, '| описание', desc0.length, 'знаков');
    if (old.length !== N0) { L('СТОП: фото не', N0, '— не трогаю'); return L('ВСЁ'); }
    if (desc0.split(ANCHOR).length !== 2) { L('СТОП: якорь в описании не один — не трогаю'); return L('ВСЁ'); }
    if (desc0.includes('Популярные позиции:')) { L('СТОП: строка уже есть — не трогаю'); return L('ВСЁ'); }
    const files = [];
    for (const [art, f] of ADD) {
      let r; try { r = await w.fetch(RAW + f, { cache: 'no-store' }); } catch (e) { L('СТОП: не скачалось', f, e.message); return L('ВСЁ'); }
      if (!r.ok) { L('СТОП:', f, 'HTTP', r.status); return L('ВСЁ'); }
      const b = await r.blob();
      if (b.size < 50000) { L('СТОП:', f, 'слишком маленькое', b.size); return L('ВСЁ'); }
      files.push(new w.File([b], art + '.jpg', { type: 'image/jpeg' }));
    }
    L('скачано', files.length, 'фото,', Math.round(files.reduce((s, f) => s + f.size, 0) / 1024), 'КБ');
    const keep = old.filter((x, i) => !DEL_POS.includes(i + 1));
    for (const pos of DEL_POS) { if (!(await delPhoto(d, w, old[pos - 1]))) { L('СТОП: удаление не прошло — не сохраняю'); return L('ВСЁ'); } }
    if (!(await until(() => ids(d).join() === keep.join(), 8000))) { L('СТОП: после удаления не то:', ids(d).length, '— не сохраняю'); return L('ВСЁ'); }
    L('удалено', DEL_POS.length, ', осталось', keep.length, 'в прежнем порядке');
    const inp = d.querySelector('input[type=file][accept*="image"]');
    if (!inp) { L('СТОП: нет поля загрузки — не сохраняю'); return L('ВСЁ'); }
    const dt = new w.DataTransfer(); files.forEach(f => dt.items.add(f));
    inp.files = dt.files; inp.dispatchEvent(new w.Event('change', { bubbles: true }));
    const N = keep.length + files.length;
    const ok = await until(() => ids(d).length === N && loadedN(d) === N, 180000, 500);
    if (!ok) { L('СТОП: фото не загрузились: превью', ids(d).length, 'готово', loadedN(d), '— не сохраняю'); return L('ВСЁ'); }
    await sleep(1200);
    if (ids(d).slice(0, keep.length).join() !== keep.join()) { L('СТОП: прежние фото сдвинулись — не сохраняю'); return L('ВСЁ'); }
    L('фото: всего', ids(d).length, '(прежних', keep.length, '+ новых', files.length, ')');
    const ta = d.querySelector('textarea[name=description]');
    const parts = desc0.split('\n\n'); const k = parts.findIndex(p => p.includes(ANCHOR));
    parts.splice(k + 1, 0, LINE);
    const desc1 = parts.join('\n\n');
    Object.getOwnPropertyDescriptor(w.HTMLTextAreaElement.prototype, 'value').set.call(ta, desc1);
    ['input', 'change', 'blur'].forEach(t => ta.dispatchEvent(new w.Event(t, { bubbles: true })));
    await sleep(1500);
    if (descOf(d) !== desc1) { L('СТОП: описание не встало — не сохраняю'); return L('ВСЁ'); }
    if (titleOf(d) !== title0 || priceOf(d) !== price0) { L('СТОП: заголовок или цена изменились сами — не сохраняю'); return L('ВСЁ'); }
    L('описание:', desc0.length, '→', desc1.length, 'знаков');
    const btn = () => d.querySelector('[data-marker="item-edit/button-next"]');
    if (!btn()) { L('СТОП: нет кнопки «Сохранить»'); return L('ВСЁ'); }
    let path = '';
    const left = () => { try { path = w.location.pathname; } catch (e) { path = '?'; } return !/\/items\/edit/.test(path); };
    L('жму:', (btn().innerText || '').trim().replace(/\s+/g, ' '));
    btn().click();
    if (!(await until(left, 6000, 300)) && btn()) { L('страница не ушла — жму второй раз'); btn().click(); }
    await until(left, 60000, 300);
    if (!left()) {
      const errs = [...d.querySelectorAll('[class*=error],[data-marker*=error],[role=dialog],[aria-modal=true]')].map(e => (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 140)).filter(Boolean).slice(0, 6);
      L('СТОП: страница не ушла после «Сохранить»', JSON.stringify(errs)); return L('ВСЁ');
    }
    L('СОХРАНЕНО →', path, '(ничего не нажимаю)');
    await sleep(3000);
    L('=== ПРОВЕРКА ===');
    const f2 = await frame('/items/edit/' + ID);
    if (!f2) return L('ВСЁ');
    const d2 = f2.contentDocument;
    L('фото', ids(d2).length, ids(d2).length === N ? 'ОК' : 'НЕ ' + N, '| строка в описании:', descOf(d2).includes(LINE) ? 'ОК' : 'НЕТ', '| заголовок', titleOf(d2) === title0 ? 'прежний' : 'ИЗМЕНИЛСЯ: ' + titleOf(d2), '| цена', priceOf(d2) === price0 ? 'прежняя' : 'ИЗМЕНИЛАСЬ: ' + priceOf(d2));
    f2.remove();
    L('ВСЁ');
  } catch (e) { L('ОШИБКА', String(e && e.stack || e).slice(0, 300)); L('ВСЁ'); }
})();
return 'запущено: старое ' + ID;
})();
