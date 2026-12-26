// Картинка Mud Haul глазами игрока: телефон лёжа (844×390, плотность 2), кнопки на месте; кадр — в момент, когда буксует в грязи, въехал в брод и т. п.
// node tests/g9/look.js [папка] [имена кадров]
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const path = require('path'), fs = require('fs');
const PAGE = 'file://' + path.resolve(__dirname, '../../dist/' + (process.env.MUD_DIST || 'mud-side') + '/index.html') + '?ru', OUT = process.argv[2] || '/tmp/look9'; fs.mkdirSync(OUT, { recursive: true });
const ALL = ['village', 'farm', 'creek', 'pit', 'mill', 'bog', 'layers', 'dunes', 'wetclay', 'windows', 'twofords', 'longhaul', 'pass', 'stones', 'mine', 'scree', 'gorge'];
const own = { awd: [1], lock: [1], low: [1], base: [1, 2], lift: [1, 2], wheel: [1, 2], axles: [3], tires: [1, 2], eng: [1, 2, 3, 4, 5], snorkel: [1], tank: [1], winch: [1], ctis: [1], skid: [1], trailer: [1, 2] };
const SAVE = (b) => ({ coins: 3460, own, build: Object.assign({ awd: 1, lock: 1, low: 1, base: 1, lift: 1, wheel: 1, axles: 3, tires: 1, eng: 2, snorkel: 1, tank: 1, winch: 1, skid: 1 }, b || {}), stars: Object.fromEntries(ALL.map((k, i) => [k, 1 + (i % 3)])), seen: { first: 1, awd: 1, lock: 1, low: 1 }, tl: { awd: 3, lock: 3, low: 3 }, ts: 1 });
// [имя, заказ, условие кадра, сборка, задержка после условия мс]
const SHOTS = [
  ['mud_spin', 6, 'S.inMud > 0 && T.x > 1500 && S.slip.some((q) => q > 120)', { eng: 1 }, 120],
  ['mud_deep', 5, 'S.inMud > 0 && T.x > 1200', null, 0],
  ['ford', 10, 'S.wade > 0 && T.x > 600', null, 300],
  ['bog', 6, 'S.dirt > 0.5 && S.inMud === 0 && T.x > 2600', null, 0],
];
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const only = process.argv.slice(3);
  for (const [name, ci, cond, bld, delay] of SHOTS.filter((q) => !only.length || only.includes(q[0]))) {
    const p = await b.newPage({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.addInitScript((s) => localStorage.setItem('mud4.save', JSON.stringify(s)), SAVE(bld)); await p.goto(PAGE); await p.waitForFunction(() => window.__mud && window.__mud.S); await p.waitForTimeout(1200);
    await p.evaluate(([ci, cond]) => { const m = window.__mud; m.toMenu(); m.press('c:' + ci); m.press('lg='); m.press('go'); const test = new Function('S', 'T', 'return ' + cond);
      window.__ap = setInterval(() => { const S = m.S, T = S.truck; if (m.mode !== 'play') return; for (const k of ['awd', 'lock', 'low']) if (S.cfg.b[k] && !m.sw[k]) m.sw[k] = true; m.keys.ArrowRight = true; if (S.t > 1 && test(S, T)) { clearInterval(window.__ap); window.__got = true; } }, 5); }, [ci, cond]);
    const ok = await p.waitForFunction(() => window.__got, null, { timeout: 240000 }).then(() => true).catch(() => false);
    if (delay) await p.waitForTimeout(delay); await p.screenshot({ path: path.join(OUT, name + '.png') }); console.log(name, ok ? 'ok' : 'НЕ ДОЖДАЛСЯ', errs.length ? 'ошибки: ' + errs.join('; ') : ''); await p.close();
  }
  await b.close();
})();
