// Уровень 3 «Два кольца» (02.12): игрок с Android упал 12 раз. Два новичка: «держит каждое кольцо 2 с» (привычка с первого кольца, с запасом)
// и «слушается руки» (жмёт на «держи», отпускает на «отпусти» с реакцией 0,3 с). С подсказками уровня 3 оба должны пройти.
// node tests/g7/lvl3help.js [папка игры, по умолчанию g8-hook3d]
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const path = require('path');
const DIR = path.resolve(process.argv[2] || path.join(__dirname, '../../g8-hook3d'));
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  let bad = 0;
  for (const who of (process.env.WHO || 'long,hand').split(',')) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, locale: 'ru-RU', hasTouch: true, isMobile: true });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.addInitScript(() => { try { localStorage.setItem('hooktruck_v1', JSON.stringify({ stars: [2, 2], best: [], duo: false, tut: [1, 1], coins: 100, ts: 1 })); } catch (e) { /* */ } });
    await p.goto('file://' + DIR + '/index.html'); await p.waitForTimeout(900);
    await p.evaluate(() => { window.__hook.setCtl('auto'); window.__hook.start(false, 2); }); await p.waitForTimeout(700);
    const st = () => p.evaluate(() => { const H = window.__hook, S = H.S, a = S.rope ? S.ropeA : S.target; return { mode: H.mode, wait: H.wait, tut: H.tut, rope: !!S.rope, ri: a ? a.i : -1, x: Math.round(S.truck.x), ax: a ? Math.round(a.x) : null, state: S.state, att: S.attempts, t: S.t }; });
    await p.keyboard.down('Space'); await p.waitForTimeout(120); await p.keyboard.up('Space');
    let down = false, tDown = 0, falls = [], q, lastAtt = -1, relSeen = 0; const t0 = Date.now(); const fr0 = await p.evaluate(() => performance.now());
    while (Date.now() - t0 < 240000 && (q ? q.att : 0) < 9) {
      q = await st(); if (q.mode === 'win') break;
      if (q.att !== lastAtt) { if (lastAtt >= 0 && process.env.DBG) console.error('  попытка', q.att, 'TA', JSON.stringify(await p.evaluate(() => ({ fall: window.__hook.ta.fall, n: window.__hook.ta.n }))), 'с', Math.round((Date.now() - t0) / 1000)); lastAtt = q.att; }
      if (q.state !== 'play') { if (down) { await p.keyboard.up('Space'); down = false; } await p.waitForTimeout(60); continue; }
      if (q.wait) { await p.keyboard.down('Space'); await p.waitForTimeout(80); await p.keyboard.up('Space'); continue; }
      if (who === 'long') { // держит каждое кольцо 2 с по настоящим часам — дольше, чем прощает последнее кольцо (бот: до 0,8 с); жмёт, когда до кольца 250 px
        if (!down && !q.rope && q.ax != null && q.x > q.ax - 250 && q.x < q.ax + 40) { await p.keyboard.down('Space'); down = true; tDown = Date.now(); }
        else if (down && Date.now() - tDown > (+process.env.HOLD || 2000)) { await p.keyboard.up('Space'); down = false; }
      } else { // слушается руки
        if (q.tut === 'hold' && !down) { await p.waitForTimeout(300); await p.keyboard.down('Space'); down = true; }
        else if (q.tut === 'rel' && down) { await p.waitForTimeout(300); await p.keyboard.up('Space'); down = false; }
      }
      await p.evaluate((ri) => { window.__lastRi = ri; }, q.ri); q.lastRi = q.ri;
      await p.waitForTimeout(20);
    }
    const fps = await p.evaluate(() => window.__hook.pf ? Math.round(window.__hook.pf.fps || 0) : 0);
    const att = q.att, ok = q.mode === 'win';
    console.log(who === 'long' ? 'держит по ' + ((+process.env.HOLD || 2000) / 1000) + ' с' : 'слушается руки', ok ? 'ПРОШЁЛ' : 'НЕ ПРОШЁЛ', 'падений', ok ? att - 1 : att, errs.length ? errs.slice(0, 2) : '');
    if (!ok || errs.length) bad++; await ctx.close(); }
  await b.close(); process.exit(bad ? 1 : 0); })();
