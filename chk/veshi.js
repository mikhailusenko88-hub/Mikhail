// Проверка сценария глазами движка (Claude, 09.12.2026): ошибки разбора, какие вещи встанут в каждой сцене, тема рисунка на мольберте
// и КАКАЯ РЕПЛИКА вызывает каждую вещь (лишние вещи от слов «вот / смотрите / это / там / огромный / у меня» рядом с названием вещи).
//   ENG=<клон mebel-3d> node chk/veshi.js scripts/<N>.txt
// Клон движка: git clone --depth 1 --filter=blob:none --sparse -b mebel-3d <репо> eng && (cd eng && git sparse-checkout set Resources/Mebel)
const fs = require('fs'), vm = require('vm'), path = require('path');
const ENG = process.env.ENG; if (!ENG) { console.error('нужен ENG=<клон mebel-3d>'); process.exit(2); }
const ctx = { console, Math, Date, JSON, Object, Array, Set, Map, Float32Array, Int16Array, Uint8Array, Uint32Array, Int32Array, Float64Array, String, Number, RegExp, Error, isNaN, parseInt, parseFloat, Promise, setTimeout };
ctx.window = ctx; ctx.self = ctx; ctx.globalThis = ctx; vm.createContext(ctx);
for (const f of ['multik-engine.js', 'multik-audio.js', 'multik-maker.js', 'multik-script.js']) vm.runInContext(fs.readFileSync(path.join(ENG, 'Resources/Mebel', f), 'utf8'), ctx, { filename: f });
const txt = fs.readFileSync(process.argv[2], 'utf8');
const r = ctx.MKScript.parse(txt, { characters: {}, locations: {} }, {});
console.log(JSON.stringify({ errors: r.errors, unknownWords: r.unknownWords, unknownObjects: r.unknownObjects, unknownNames: r.unknownNames }));
for (const ep of r.episodes || []) ep.scenes.forEach((sc, i) => console.log('сцена', i, sc.theme ? 'тема=' + sc.theme : '', (sc.props || []).map(p => p.type + (p.kind ? '(' + p.kind + ')' : '') + (p.pic ? '[рисунок: ' + p.pic + ']' : '') + (p.holder ? '@' + p.holder : '')).join(', ')));
// какая реплика даёт вещь: каждую реплику разбираем отдельно в своей сцене
const L = txt.split('\n'), head = L.filter(l => /^(СЕРИАЛ|СЕРИЯ|ПЕРСОНАЖ)/.test(l)).join('\n') + '\n\n'; let scene = 'СЦЕНА: зима, день';
// 17.12.2026 (77): «Рон съел печенье.» — прошедшее время, движок отдал строку рассказчику, и в серии заговорил чужой голос. Рассказчика у нас нет — такие строки переписать («Рон ест печенье.»)
for (const ep of r.episodes || []) ep.scenes.forEach((sc, i) => (sc.steps || []).forEach(s => { if (s.who === 'Р' && s.say) console.log('❌ РАССКАЗЧИК, сцена', i, '—', s.say); }));
console.log('--- вещи от реплик (проверить, что каждая нужна):');
for (const l of L) { if (/^СЦЕНА/.test(l)) { scene = l; continue; }
  if (!/^[А-ЯЁ][а-яё]+( и [А-ЯЁ][а-яё]+)?( \([^)]*\))?:/.test(l) || /^(СЕРИ|ПЕРСОНАЖ|ГЛАВНОЕ|МУЗЫКА|ЗВУК|КАМЕРА)/.test(l)) continue;
  const q = ctx.MKScript.parse(head + scene + '\n' + l + '\n', { characters: {}, locations: {} }, {}); const sc = ((q.episodes || [])[0] || {}).scenes || [];
  const pr = sc.flatMap(s => (s.props || []).map(p => p.type)).join(','); if (pr) console.log('  ' + pr.padEnd(16) + '| ' + l.slice(0, 100)); }
