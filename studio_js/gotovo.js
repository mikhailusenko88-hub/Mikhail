// 16.12.2026: node studio_js/gotovo.js jobs/<файл>.json — применить trTitle/trDesc (lang_lib.js) заранее: в странице Studio TR_CFG больше не нужен,
// хватает коротких помощников (sleep, vis, btnIn, getBlob, openLang, job, rows, runJobs).
const fs = require('fs'), path = require('path'); global.window = {}; global.document = { querySelectorAll: () => [] };
eval(fs.readFileSync(path.join(__dirname, 'lang_lib.js'), 'utf8'));
const f = process.argv[2], J = JSON.parse(fs.readFileSync(f, 'utf8'));
for (const k in J) for (const j of J[k].jobs) { if (!j.title) continue; j.title = window.trTitle(j.lang, j.title) || j.title; j.desc = window.trDesc(j.lang, j.desc) || j.desc; console.log(j.lang, [...j.title].length, j.title, '|', j.desc.split('\n')[0].slice(0, 60), '…', j.desc.length); }
fs.writeFileSync(f, JSON.stringify(J, null, 0));
