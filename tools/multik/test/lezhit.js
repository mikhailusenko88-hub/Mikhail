// Лежит на полу: node tools/multik/test/lezhit.js сценарий.txt [--json]   (04.12.2026, Михаил: «Рон падает и лежит… с ним постоянно проблемы»)
// По состояниям сцены (без рисования) ищет куски, где герой лежит после падения (persist fallen) или «лёг» (lie) дольше MAX секунд (по умолчанию 5).
// Сон (sleep) не считается — там лежат по сюжету. В приёмке студии: найдено — сборку не выпускать (qa.json → lezhit, ok=false).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const args = process.argv.slice(2), file = args.find(a => !a.startsWith('--')), asJson = args.includes('--json');
const MAX = +(process.env.MAX || 5), ST = .1;
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 640, height: 360 } }); p.on('pageerror', e => console.error('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'frame.html') + '?noh6#nobarsik'); await p.waitForFunction(() => window.ready, null, { timeout: 180000 });
  await p.evaluate(t => setupText(t), fs.readFileSync(file, 'utf8'));
  const out = await p.evaluate(([ST, MAX]) => {
    const name = id => { const c = TL.lib.characters[id]; return (c && c.spec && c.spec.name) || id; };
    const res = [], open = {};
    const close = (id, T) => { const o = open[id]; if (!o) return; delete open[id]; const d = T - o.t0; if (d > MAX) res.push({ sc: o.sc, n: o.n, kak: o.v, t0: +o.t0.toFixed(1), sec: +d.toFixed(1) }); };
    for (const seg of TL.segs) { if (seg.kind !== 'scene' || !seg.C) continue;
      for (let t = 0; t <= seg.t1 - seg.t0; t += ST) { const T = seg.t0 + t, S = MK._sceneState(TL, seg, t, T);
        for (const id of Object.keys(S)) { if (!TL.lib.characters[id]) continue; const s = S[id], v = s.vis && (s.persist === 'fallen' || s.persist === 'lie') ? s.persist : null;
          if (v && !open[id]) open[id] = { t0: T, n: name(id), sc: seg.idx, v }; else if (!v && open[id]) close(id, T); } }
      for (const id in open) close(id, seg.t1); }
    return { max: MAX, long: res, dur: TL.dur }; }, [ST, MAX]);
  await b.close();
  if (asJson) { console.log(JSON.stringify(out)); return; }
  if (!out.long.length) console.log(`лежит дольше ${MAX} с: нет`);
  for (const r of out.long) console.log(`сцена ${r.sc}: ${r.n} ${r.kak === 'fallen' ? 'упал и лежит' : 'лежит'} с ${r.t0} с — ${r.sec} с`);
})();
