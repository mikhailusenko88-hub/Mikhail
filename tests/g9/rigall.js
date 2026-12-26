// Mud Haul 7.1: новый грузовик собирается во всех вариантах гаража без ошибок; кадры нескольких сборок — /tmp/rigall
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const path = require('path'), fs = require('fs'); fs.mkdirSync('/tmp/rigall', { recursive: true });
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); let ok = 0, bad = 0; const chk = (c, m) => { if (c) ok++; else bad++; console.log((c ? 'OK  ' : 'FAIL') + ' ' + m); };
  const p = await b.newPage({ viewport: { width: 1100, height: 600 }, deviceScaleFactor: 1 }); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.addInitScript(() => localStorage.setItem('mud4.save', JSON.stringify({ coins: 99999, own: {}, build: {}, stars: { village: 3 }, seen: { first: 1 }, ts: 1 })));
  await p.goto('file://' + path.resolve(__dirname, '../../dist/mud-side/index.html') + '?ru'); await p.waitForFunction(() => window.__mud && window.__mud.S); await p.evaluate(() => window.__mud.toGarage()); await p.waitForTimeout(800);
  const frame = () => p.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  const set = async (bd) => { await p.evaluate((bd) => { const m = window.__mud; for (const [k, v] of Object.entries(bd)) m.save.build[k] = v; m.setPart('paint', bd.paint == null ? 0 : bd.paint); }, bd); await frame(); };
  const r = (n) => Math.floor(Math.random() * n); let n = 0; const e0 = errs.length;
  const fixed = [{ base: 0, axles: 2, wheel: 0, tires: 0 }, { base: 2, axles: 3, trailer: 2, wheel: 2, tires: 2, lift: 2, eng: 8, snorkel: 1, tank: 1, winch: 1, ctis: 1, skid: 1, paint: 4 }, { base: 1, axles: 3, trailer: 1, wheel: 1, tires: 1, eng: 4, paint: 2 }, { base: 1, axles: 2, wheel: 2, tires: 2, lift: 1, snorkel: 1, paint: 5 }];
  for (const [i, f] of fixed.entries()) { await set(Object.assign({ base: 0, axles: 2, trailer: 0, wheel: 0, tires: 0, lift: 0, eng: 0, snorkel: 0, tank: 0, winch: 0, ctis: 0, skid: 0 }, f)); await p.waitForTimeout(600); await p.screenshot({ path: '/tmp/rigall/' + i + '.png' }); n++; }
  for (let i = 0; i < 70; i++) { const base = r(3), axles = 2 + r(2); await set({ base, axles, trailer: base && axles === 3 ? r(3) : 0, wheel: r(3), tires: r(3), lift: r(3), eng: r(9), snorkel: r(2), tank: r(2), winch: r(2), ctis: r(2), skid: r(2), paint: r(6) }); n++; }
  chk(errs.length === e0, n + ' сборок без ошибок ' + errs.slice(0, 3).join('; '));
  const info = await p.evaluate(() => window.Hook3D.info()); chk(info.calls < 220 && info.tris < 140000, 'гараж: вызовов ' + info.calls + ', треугольников ' + info.tris);
  console.log(`итого: ${ok} OK, ${bad} FAIL`); await b.close(); process.exit(bad ? 1 : 0);
})();
