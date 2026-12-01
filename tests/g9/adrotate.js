// 02.12, Михаил: на айфоне лёжа ролик «не загрузился», стоя — идёт. Лёжа на телефоне игра просит повернуть телефон и сама запрашивает ролик после поворота;
// ушёл с экрана — повторного запроса нет; на компьютере — прежнее «не загрузился». node tests/g9/adrotate.js
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const path = require('path'), fs = require('fs');
const DIR = path.resolve(__dirname, '../../dist/mud-pg'), STUB = fs.readFileSync(path.resolve(__dirname, '../g8/pgstub.js'), 'utf8'), OUT = '/tmp/adrotate'; fs.mkdirSync(OUT, { recursive: true });
const SV = { coins: 900, own: { awd: [1], low: [1], lock: [1], tires: [1], lift: [1] }, build: { awd: 1, low: 1, lock: 1, tires: 1, lift: 1 }, stars: { village: 3, farm: 3, creek: 3, pit: 3 }, seen: { first: 1, awd: 1, low: 1, lock: 1 }, ts: 1 };
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  let okN = 0, bad = 0; const ok = (c, m) => { if (c) okN++; else bad++; console.log((c ? 'OK   ' : 'FAIL ') + m); };
  const open = async (dev) => { const ctx = await b.newContext({ viewport: { width: 859, height: 237 }, deviceScaleFactor: 2, locale: 'ru-RU', hasTouch: dev === 'mobile', isMobile: dev === 'mobile' });
    await ctx.route('**/playgama-bridge.js', (r) => r.fulfill({ contentType: 'text/javascript', body: STUB }));
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', (e) => p.errs.push(e.message));
    await p.addInitScript(([sv, dev]) => { window.__pgLang = 'ru'; window.__pgNoInter = true; window.__pgDevice = dev; window.__adMode = 'landfail'; window.__pgStore0 = { 'mud4.save': JSON.stringify(sv) }; }, [SV, dev]);
    await p.goto('file://' + DIR + '/index.html'); await p.waitForFunction(() => window.__mud && window.__mud.S); await p.waitForTimeout(1500);
    await p.evaluate(() => { window.__mud.press('c:4'); window.__mud.press('go'); }); await p.waitForTimeout(300); await p.evaluate(() => { const S = window.__mud.S; S.truck.x = S.L.fin + 200; });
    await p.waitForFunction(() => window.__mud.mode === 'win' && window.__mud.res && window.__mud.buttons.some((q) => q.id === 'x2'), null, { timeout: 20000 }); await p.waitForTimeout(600); return p; };
  const ev = (p) => p.evaluate(() => window.__pg.ev.filter((q) => q[0] === 'ad_request').map((q) => q[1].result + (q[1].land != null ? ':' + q[1].land : '')));
  const rews = (p) => p.evaluate(() => window.__pg.ads.filter((q) => q.startsWith('rew')).length);
  // 1) телефон лёжа: «поверни телефон», после поворота ролик сам, награда
  let p = await open('mobile'); const c0 = await p.evaluate(() => window.__mud.save.coins);
  await p.evaluate(() => window.__mud.press('x2')); await p.waitForTimeout(900); await p.screenshot({ path: OUT + '/1rotate.png' });
  ok((await ev(p)).join() === 'failed:1,rotate' && (await p.evaluate(() => window.__mud.save.coins)) === c0, 'лёжа ролик не пришёл — просьба повернуть телефон, монеты пока прежние: ' + (await ev(p)));
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(2600); await p.screenshot({ path: OUT + '/2portrait.png' });
  const c1 = await p.evaluate(() => window.__mud.save.coins);
  ok((await rews(p)) === 2 && (await ev(p)).join() === 'failed:1,rotate,rotated,opened:0' && c1 > c0, 'повернул — ролик запросился сам, досмотрен, награда: ' + (await ev(p)) + ', монет ' + c0 + ' → ' + c1);
  ok(p.errs.length === 0, 'ошибок нет ' + p.errs.join('; ')); await p.context().close();
  // 2) не повернул, а ушёл к заказам — после поворота второго запроса нет
  p = await open('mobile');
  await p.evaluate(() => window.__mud.press('x2')); await p.waitForTimeout(900); await p.evaluate(() => window.__mud.press('menu')); await p.waitForTimeout(500);
  await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(2200);
  ok((await rews(p)) === 1 && (await p.evaluate(() => window.__mud.mode)) === 'menu', 'ушёл с экрана итога — после поворота ролик сам не запрашивается');
  ok(p.errs.length === 0, 'ошибок нет ' + p.errs.join('; ')); await p.context().close();
  // 3) компьютер (окно шире, чем выше) — прежнее «не загрузился», без просьбы повернуть
  p = await open('desktop');
  await p.evaluate(() => window.__mud.press('x2')); await p.waitForTimeout(900); await p.screenshot({ path: OUT + '/3desktop.png' });
  ok((await ev(p)).join() === 'failed:0', 'на компьютере просьбы повернуть нет: ' + (await ev(p)));
  ok(p.errs.length === 0, 'ошибок нет ' + p.errs.join('; ')); await p.context().close();
  console.log(`итог: ${okN} OK, ${bad} FAIL`); await b.close(); process.exit(bad ? 1 : 0); })();
