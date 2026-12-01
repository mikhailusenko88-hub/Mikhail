// Закрытые глаза: node tools/multik/test/glaza.js сценарий.txt [шаг=0.1] [--json]
// По состояниям сцены (без рисования) считает, когда у героя закрыты глаза — та же формула, что в multik-3d.js (лицо):
// сон, смех (первые MK3D.laughEyes с: эмоция laugh, пока герой молчит; действие laugh), объятие, зевок, чих, катание со смехом, эмоция joy («^^» у героев heroes6).
// Печатает куски дольше MIN (1,5 с) и сумму по героям. Сон (persist sleep) — отдельно: там закрытые глаза по сюжету.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const args = process.argv.slice(2), file = args.find(a => !a.startsWith('--') && isNaN(+a)), step = +(args.find(a => !a.startsWith('--') && !isNaN(+a)) || .1), asJson = args.includes('--json');
const MIN = +(process.env.MIN || 1.5);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 640, height: 360 } }); p.on('pageerror', e => console.error('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'frame.html') + '?noh6#nobarsik'); await p.waitForFunction(() => window.ready, null, { timeout: 180000 });
  const src = fs.readFileSync(file, 'utf8');
  if (process.env.LE) await p.evaluate(v => { MK3D.laughEyes = +v; }, process.env.LE);
  const info = await p.evaluate(t => setupText(t), src);
  const out = await p.evaluate(([st, MIN]) => {
    const name = id => { const c = TL.lib.characters[id]; return (c && c.spec && c.spec.name) || id; };
    const res = [], tot = {}, totSleep = {}, open = {}, said = [];
    const why = (S) => { const act = S.act || {}, an = act.n, ap = act.p || 0, emo = S.emo === 'smile' ? 'happy' : (S.emo || 'neutral'), ek = S.emoK != null ? S.emoK : 1;
      const speaking = (S.talk || 0) > .02 && !!S.vz;
      if (S.persist === 'sleep') return 'сон';
      const LE = MK3D.laughEyes != null ? MK3D.laughEyes : .7; if ((emo === 'laugh' && !speaking && !an && ek > .5 && (S.et || 0) < LE) || (an === 'laugh' && (act.t || 0) < LE) || (an === 'roll' && emo === 'laugh')) return 'смех';
      if (an === 'hug') return 'обнимает'; if (an === 'yawn') return 'зевает'; if (an === 'sneeze' && ap > .3 && ap < .62) return 'чихает'; if (emo === 'joy') return 'joy';
      return null; };
    const close = (id, t) => { const o = open[id]; if (!o) return; delete open[id]; const d = t - o.t0; (o.why === 'сон' ? totSleep : tot)[o.n] = ((o.why === 'сон' ? totSleep : tot)[o.n] || 0) + d; if (d >= MIN) res.push({ sc: o.sc, n: o.n, t0: +o.t0.toFixed(1), t1: +t.toFixed(1), d: +d.toFixed(1), why: o.why }); };
    for (const seg of TL.segs) { if (seg.kind !== 'scene' || !seg.C) continue;
      for (let t = 0; t <= seg.t1 - seg.t0; t += st) { const T = seg.t0 + t, S = MK._sceneState(TL, seg, t, T);
        for (const id of Object.keys(S)) { if (!TL.lib.characters[id]) continue; const s = S[id], w = s.vis ? why(s) : null;
          if (w && !open[id]) open[id] = { t0: T, n: name(id), sc: seg.idx, why: w }; else if (!w && open[id]) close(id, T); else if (w && open[id] && open[id].why !== w && w === 'сон') { close(id, T); open[id] = { t0: T, n: name(id), sc: seg.idx, why: w }; } } }
      for (const id in open) close(id, seg.t1); }
    return { res, tot, totSleep, dur: TL.dur }; }, [step, MIN]);
  await b.close();
  const mmss = t => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2, '0');
  if (asJson) { console.log(JSON.stringify(out)); return; }
  console.log('длина ' + (out.dur || info.dur || 0).toFixed(0) + ' с; глаза закрыты (без сна), с: ' + Object.entries(out.tot).map(([k, v]) => k + ' ' + v.toFixed(1)).join(', '));
  if (Object.keys(out.totSleep).length) console.log('сон (по сюжету): ' + Object.entries(out.totSleep).map(([k, v]) => k + ' ' + v.toFixed(1)).join(', '));
  const long = out.res.filter(r => r.why !== 'сон'); console.log('кусков ≥ ' + MIN + ' с: ' + long.length);
  for (const r of long) console.log('  сцена ' + r.sc + '  ' + mmss(r.t0) + '–' + mmss(r.t1) + '  ' + r.n + '  ' + r.d + ' с  (' + r.why + ')');
})();
