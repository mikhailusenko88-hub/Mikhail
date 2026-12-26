// Mud Haul 7.0: подстройка разрешения объёмной картинки на слабом телефоне — понижает ступенями, кнопки чёткие; если не помогло — возвращает и замирает
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const path = require('path');
const SAVE = { coins: 500, own: { awd: [1], lock: [1], low: [1] }, build: { awd: 1, lock: 1, low: 1 }, stars: { village: 2, farm: 2, creek: 2, pit: 2, mill: 2 }, seen: { first: 1, awd: 1, lock: 1, low: 1 }, tl: { awd: 3, lock: 3, low: 3 }, ts: 1 };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); let ok = 0, bad = 0; const chk = (c, m) => { if (c) ok++; else bad++; console.log((c ? 'OK  ' : 'FAIL') + ' ' + m); };
  const p = await b.newPage({ viewport: { width: 360, height: 170 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.addInitScript((s) => localStorage.setItem('mud4.save', JSON.stringify(s)), SAVE); await p.goto('file://' + path.resolve(__dirname, '../../dist/mud-side/index.html') + '?ru'); await p.waitForFunction(() => window.__mud && window.__mud.S);
  const g0 = await p.evaluate(() => window.__mud.gq); chk(g0 === 1, 'на старте полная чёткость');
  await p.evaluate(() => { const m = window.__mud; m.toMenu(); m.press('c:4'); m.press('go'); m.keys.ArrowRight = true; for (const k of ['awd', 'lock', 'low']) m.sw[k] = true; });
  await p.waitForTimeout(8000); chk((await p.evaluate(() => window.__mud.gq)) === 1, 'в проверках (webdriver) без флага не трогает');
  await p.evaluate(() => { window.__mud.dbg.adapt = true; }); const seen = new Set();
  for (let i = 0; i < 40; i++) { await p.waitForTimeout(1000); const q = await p.evaluate(() => [window.__mud.gq, window.__mud.pf.lock, window.__mud.S.state]); seen.add(q[0]); if (q[2] !== 'play') await p.evaluate(() => { const m = window.__mud; m.toMenu(); m.press('c:4'); m.press('go'); m.keys.ArrowRight = true; }); if (q[1]) break; }
  const st = await p.evaluate(() => ({ gq: window.__mud.gq, lock: window.__mud.pf.lock, hud: document.getElementById('c').width, gl: document.getElementById('gl').width }));
  chk(seen.size > 1, 'медленные кадры — понижал: ' + [...seen].join(' → '));
  chk(st.hud === 360 * 2, 'кнопки и надписи остаются в полной чёткости: ' + st.hud + ', объёмная картинка ' + st.gl);
  chk(st.gq >= 0.5 && st.gq <= 1, 'не ниже 0,5: ' + st.gq + (st.lock ? ' (замер окончен)' : ''));
  chk(errs.length === 0, 'ошибок нет ' + errs.join('; ')); console.log(`итого: ${ok} OK, ${bad} FAIL`); await b.close(); process.exit(bad ? 1 : 0);
})();
