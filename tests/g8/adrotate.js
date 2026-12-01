// 02.12, Михаил: на айфоне лёжа ролик не приходит, стоя — идёт. Hook Truck: лёжа на телефоне просим повернуть телефон и сами запрашиваем ролик после поворота;
// ушёл с экрана — повторного запроса нет; на компьютере — прежнее «реклама недоступна». node tests/g8/adrotate.js
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const path = require('path'), fs = require('fs');
const DIR = path.resolve(__dirname, '../../dist/hook-truck-pg'), STUB = fs.readFileSync(path.join(__dirname, 'pgstub.js'), 'utf8'), OUT = '/tmp/hookrot'; fs.mkdirSync(OUT, { recursive: true });
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  let okN = 0, bad = 0; const ok = (c, m) => { if (c) okN++; else bad++; console.log((c ? 'OK   ' : 'FAIL ') + m); };
  const open = async (dev) => { const ctx = await b.newContext({ viewport: { width: 859, height: 237 }, deviceScaleFactor: 2, locale: 'ru-RU', hasTouch: dev === 'mobile', isMobile: dev === 'mobile' });
    await ctx.route('**/playgama-bridge.js', (r) => r.fulfill({ contentType: 'text/javascript', body: STUB }));
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', (e) => p.errs.push(e.message));
    await p.addInitScript((dev) => { window.__pgLang = 'ru'; window.__pgNoInter = true; window.__pgDevice = dev; window.__adMode = 'landfail'; window.__pgStore0 = { hooktruck_v1: JSON.stringify({ stars: [1, 1, 1], best: [], duo: false, tut: [1, 1], coins: 100, ts: 1 }) }; }, dev);
    await p.goto('file://' + DIR + '/index.html'); await p.waitForTimeout(2500);
    await p.evaluate(() => window.__hook.start(false, 0)); await p.waitForTimeout(400);
    await p.evaluate(() => { const S = window.__hook.S; S.L.star.got = true; S.state = 'win'; S.wonT = 1; S.wonAt = 5.2; }); await p.waitForTimeout(1800); return p; };
  const ev = (p) => p.evaluate(() => window.__pg.ev.filter((q) => q[0] === 'ad_request').map((q) => q[1].result + (q[1].land != null ? ':' + q[1].land : '')));
  const rews = (p) => p.evaluate(() => window.__pg.ads.filter((q) => q.startsWith('rew')).length), coins = (p) => p.evaluate(() => window.__hook.save().coins);
  // 1) телефон лёжа: просьба повернуть, после поворота ролик сам, награда
  let p = await open('mobile'); ok((await p.evaluate(() => window.__hook.mode)) === 'win' && (await p.evaluate(() => !!window.__hook.btns.find((q) => q.id === 'x2'))), 'экран победы с ×2');
  const c0 = await coins(p); await p.evaluate(() => window.__hook.press ? window.__hook.press('x2') : null);
  if (!(await rews(p))) { const q = await p.evaluate(() => { const b = window.__hook.btns.find((q) => q.id === 'x2'); return [b.x + b.w / 2, b.y + b.h / 2]; }); await p.touchscreen.tap(q[0], q[1]); }
  await p.waitForTimeout(900); await p.screenshot({ path: OUT + '/1rotate.png' });
  ok((await ev(p)).join() === 'failed:1,rotate' && (await coins(p)) === c0 && (await p.evaluate(() => !!window.__hook.btns.find((q) => q.id === 'x2'))), 'лёжа ролик не пришёл — просьба повернуть, ×2 не спрятана: ' + (await ev(p)));
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForFunction(() => window.__pg.ads.filter((q) => q.startsWith('rew')).length === 2 && !window.__hook.pg.pend, null, { timeout: 30000 }).catch(() => 0); await p.waitForTimeout(500); await p.screenshot({ path: OUT + '/2portrait.png' });
  const c1 = await coins(p); ok((await rews(p)) === 2 && (await ev(p)).join() === 'failed:1,rotate,rotated,opened:0' && c1 > c0, 'повернул — ролик сам, награда: ' + (await ev(p)) + ', монет ' + c0 + ' → ' + c1);
  ok(p.errs.length === 0, 'ошибок нет ' + p.errs.join('; ')); await p.context().close();
  // 2) компьютер — прежнее поведение
  p = await open('desktop'); const q = await p.evaluate(() => { const b = window.__hook.btns.find((q) => q.id === 'x2'); return [b.x + b.w / 2, b.y + b.h / 2]; }); await p.mouse.click(q[0], q[1]); await p.waitForTimeout(900);
  ok((await ev(p)).join() === 'failed:0' && (await p.evaluate(() => !window.__hook.btns.find((q) => q.id === 'x2'))), 'на компьютере просьбы повернуть нет, ×2 прячется: ' + (await ev(p)));
  ok(p.errs.length === 0, 'ошибок нет ' + p.errs.join('; ')); await p.context().close();
  console.log(`итог: ${okN} OK, ${bad} FAIL`); await b.close(); process.exit(bad ? 1 : 0); })();
