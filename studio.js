// Студия «Кот Барсик»: сборка серии без телефона. Открывает настоящую страницу приложения (multik.html из ветки mebel-3d)
// в Chrome и подменяет телефон: голос Apple (Пик, Рон и другие) — программой tts, нейроголос — страницей voice.html,
// кадры и звук — в ffmpeg. Картинка и звук получаются тем же кодом, что в приложении.
//   ENG=<клон mebel-3d> VOICE=<клон multik-voice> node studio.js сценарий.txt папка [--std] [--soft] [--res=720] [--fps=25] [--cover]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const http = require('http');
const { spawn, spawnSync } = require('child_process');
const args = process.argv.slice(2), flag = k => args.includes('--' + k), opt = (k, d) => { const a = args.find(x => x.startsWith('--' + k + '=')); return a ? a.split('=').slice(1).join('=') : d; };
const pos = args.filter(a => !a.startsWith('--')), SCN = pos[0], OUT = path.resolve(pos[1] || 'out');
const ENG = process.env.ENG, ROOT = path.join(ENG, 'Resources/Mebel'), VDIR = process.env.VOICE || '';
const FFMPEG = process.env.FFMPEG || (() => { try { return require('ffmpeg-static'); } catch (e) { return 'ffmpeg'; } })();
const TTS = path.resolve(process.env.TTS || './tts');
// Утверждённые Михаилом голоса героев — golosa.json рядом со сборщиком («имя»: «тип каталога[:P=…:F=…]»); флаг --golos=Имя:… важнее, «Имя:off» — голос как раньше.
const GOLOSA = (() => { let g = opt('golos', ''); try { const d = JSON.parse(fs.readFileSync(path.join(__dirname, 'golosa.json'), 'utf8')), have = new Set(g.split(',').filter(Boolean).map(x => x.split(':')[0]));
  for (const k in d) if (k[0] !== '_' && !have.has(k)) g += (g ? ',' : '') + k + ':' + d[k]; } catch (e) {} return g.split(',').filter(x => x && x.split(':')[1] !== 'off').join(','); })();
const STD = flag('std'), SOFT = flag('soft'), RES = +opt('res', 1080), FPS = +opt('fps', 25), ONLY = opt('only', '');
fs.mkdirSync(path.join(OUT, 'tts'), { recursive: true });
const T0 = Date.now(), el = () => Math.round((Date.now() - T0) / 1000);
const LOG = path.join(OUT, 'log.txt'); fs.writeFileSync(LOG, '');
const log = (...a) => { const s = `[${String(Math.floor(el() / 60)).padStart(2, '0')}:${String(el() % 60).padStart(2, '0')}] ` + a.map(x => typeof x === 'string' ? x : JSON.stringify(x)).join(' '); console.log(s); fs.appendFileSync(LOG, s + '\n'); };
const stat = { tts: 0, ttsFail: 0, voice: 0, voiceFail: 0, voiceSec: 0, ttsSec: 0, frames: 0, dialogs: [], errors: [], stages: [] };

// ---- страница приложения и файлы голоса — по http (как в приложении: всё из одной папки) ----
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.wasm': 'application/wasm', '.wav': 'audio/wav', '.mp3': 'audio/mpeg', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); const f = /^\/(voice|ort)\//.test(u) && VDIR ? path.join(VDIR, u) : path.join(ROOT, u);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });

// ---- «телефон»: голос Apple ----
function appleTTS(m) { const t = Date.now(), key = String(m.key || 'k').replace(/[\/\\:]/g, '_'), dir = path.join(OUT, 'tts'), wav = path.join(dir, key + '.wav');
  if (/\u00ad/.test(String(m.text || ''))) { stat.appleFix = (stat.appleFix || 0) + 1; if (stat.appleFix <= 3) log('голос Apple: правка ударения (мягкий перенос):', String(m.text).replace(/\u00ad/g, '|').slice(0, 80)); }   // 21.11.2026: видно, что «ши|шка» дошла до голоса
  if (!fs.existsSync(wav)) { const v = m.voice || {};
    if (!fs.existsSync(TTS)) { stat.ttsFail++; return null; }
    const jf = path.join(dir, key + '.json'); fs.writeFileSync(jf, JSON.stringify([{ name: key, text: String(m.text || ''), ipa: v.ipa || [], base: v.base || 'female', pitch: v.pitch, rate: v.rate }]));
    let ok = false; for (let k = 0; k < 2 && !ok; k++) { const r = spawnSync(TTS, [jf, dir, '0'], { timeout: 60000, encoding: 'utf8' }); const caf = path.join(dir, key + '.caf');
      ok = fs.existsSync(caf) && fs.statSync(caf).size > 1000; if (!ok) log('голос Apple: сбой', key, String(m.text).slice(0, 40), (r.stdout || '').slice(-160), (r.stderr || '').slice(-160));
      else spawnSync('afconvert', ['-f', 'WAVE', '-d', 'LEI16', '-c', '1', caf, wav]); }
    if (!ok || !fs.existsSync(wav)) { stat.ttsFail++; return null; } }
  stat.tts++; stat.ttsSec += (Date.now() - t) / 1000; return { wav: fs.readFileSync(wav).toString('base64') }; }

// ---- «телефон»: нейроголос в отдельной странице (как MultikVoiceHost) ----
let browser = null, port = 0, vctx = null, vp = null;
const ENC = `const y=await MKVoice.speak(a.text,a.opts);const n=y.length,b=new Uint8Array(n*2);for(let i=0;i<n;i++){let v=Math.max(-1,Math.min(1,y[i]));v=Math.round(v<0?v*32768:v*32767);b[2*i]=v&255;b[2*i+1]=(v>>8)&255;}let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode.apply(null,b.subarray(i,i+32768));return{pcm:btoa(s),n:n,last:MKVoice.lastText||''};`;
async function voiceSpeak(m) { const t = Date.now();
  try { if (!vp) { vctx = await browser.newContext(); vp = await vctx.newPage(); vp.on('pageerror', e => log('страница голоса: ошибка', String(e.message).slice(0, 200))); await vp.goto(`http://localhost:${port}/voice.html`); await vp.waitForFunction(() => window.MKVoice, null, { timeout: 120000 }); }
    const r = await vp.evaluate(new Function('a', 'return (async()=>{' + ENC + '})()'), { text: m.text, opts: m.opts }); stat.voice++; stat.voiceSec += (Date.now() - t) / 1000; return r; }
  catch (e) { stat.voiceFail++; log('нейроголос: сбой', String(e && e.message || e).slice(0, 200)); return { error: String(e && e.message || e) }; } }
async function voiceUnload() { if (vctx) { const c = vctx; vctx = null; vp = null; try { await c.close(); } catch (e) {} } return true; }

// ---- громкость: приложение сводит звук тихо (около −24 LUFS) — в студии доводим до −15 LUFS (для YouTube), пики срезает ограничитель ----
function loudness(file) { const r = spawnSync(FFMPEG, ['-hide_banner', '-nostats', '-i', file, '-af', 'ebur128', '-f', 'null', '-'], { encoding: 'utf8' }); const m = [...String(r.stderr).matchAll(/I:\s+(-?[\d.]+) LUFS/g)]; return m.length ? +m[m.length - 1][1] : null; }
function normalize(src) { try { const TARGET = +opt('lufs', -15), dst = src.replace(/\.wav$/, '_norm.wav'); let I = loudness(src); if (I == null) return src; let gain = TARGET - I; stat.lufs_in = I;
    for (let k = 0; k < 3; k++) { spawnSync(FFMPEG, ['-y', '-loglevel', 'error', '-i', src, '-af', `volume=${gain.toFixed(2)}dB,alimiter=limit=0.80:attack=5:release=80:level=disabled`, '-ar', '44100', dst]);
      const J = loudness(dst); if (J == null) return src; stat.lufs_out = J; stat.gain_db = +gain.toFixed(1); if (Math.abs(J - TARGET) < 0.4) break; gain += TARGET - J; }
    log('громкость:', stat.lufs_in, '→', stat.lufs_out, 'LUFS, усиление', stat.gain_db, 'дБ'); return dst; } catch (e) { log('громкость: сбой', String(e.message)); return src; } }

// ---- «телефон»: запись видео ----
let ff = null, ffName = '', ffErr = '', ffFrames = 0, ffT0 = 0, waiters = [], videos = [];
function videoBegin(m) { const name = String(m.name || 'Серия'), dir = path.join(OUT, 'video'); fs.mkdirSync(dir, { recursive: true }); const out = path.join(dir, name + '.mp4'), fps = String(m.fps || 25);
  const a = ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', fps, '-c:v', 'mjpeg', '-i', '-'];
  if (m.audioSrc) a.push('-ss', String(m.audioFrom || 0), '-i', path.join(OUT, m.audioSrc)); else a.push('-i', flag('nonorm') ? path.join(OUT, 'audio.wav') : normalize(path.join(OUT, 'audio.wav')));
  a.push('-map', '0:v', '-map', '1:a', '-vf', 'scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-g', String(2 * +fps), '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart'); if (m.audioSrc) a.push('-shortest'); a.push(out);
  if (ff) { try { ff.kill('SIGKILL'); } catch (e) {} }
  ff = spawn(FFMPEG, a, { stdio: ['pipe', 'ignore', 'pipe'] }); ffErr = ''; ff.stderr.on('data', d => { ffErr += d; }); ff.stdin.on('error', e => { ffErr += 'stdin: ' + e.message; });
  ffName = name; ffFrames = 0; ffT0 = Date.now(); log('видео: начало', name, m.w + '×' + m.h, fps + ' к/с'); return { ok: true, frames: 0 }; }
async function videoFrame(m) { if (!ff) return 0; if (m.i !== ffFrames) return -ffFrames - 1;
  const buf = Buffer.from(m.d, 'base64'); ffFrames++; stat.frames++;
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (ffFrames % 500 === 0) log('кадр', ffFrames, `${((Date.now() - ffT0) / ffFrames).toFixed(0)} мс/кадр`);
  return 1; }
async function videoEnd(m) { if (!ff) return { error: 'нет записи' }; const f = ff, name = ffName; ff = null;
  const code = await new Promise(r => { f.on('close', r); f.stdin.end(); }); const p = path.join(OUT, 'video', name + '.mp4');
  if (m && m.comment) fs.writeFileSync(path.join(OUT, 'video', name + '.txt'), String(m.comment));
  const ok = code === 0 && fs.existsSync(p) && fs.statSync(p).size > 10000; const v = { name, path: 'video/' + name + '.mp4', frames: ffFrames, sec: Math.round((Date.now() - ffT0) / 1000), ok, err: ffErr.slice(-400) };
  videos.push(v); log('видео: конец', v); waiters.splice(0).forEach(w => w(v)); return ok ? { path: v.path } : { error: 'ffmpeg: ' + ffErr.slice(-200) }; }
const nextVideo = (ms) => new Promise((res, rej) => { waiters.push(res); setTimeout(() => rej(new Error('время вышло: видео не закончено')), ms); });

// ---- мост приложения ----
let libJson = null, audioFile = path.join(OUT, 'audio.wav');
async function native(m) { const c = m && m.cmd;
  switch (c) {
    case 'load': return libJson;
    case 'save': libJson = m.json; return true;
    case 'stage': if (m.text && stat.stages[stat.stages.length - 1] !== m.text) { stat.stages.push(m.text); } return true;
    case 'resolveVoice': return { id: '', name: 'Milena (студия)' };
    case 'voices': return [{ name: 'Milena', id: '', quality: 'обычный' }];
    case 'tts': return appleTTS(m);
    case 'voiceSpeak': return voiceSpeak(m);
    case 'voiceUnload': return voiceUnload();
    case 'audioChunk': { const d = Buffer.from(m.d || '', 'base64'); if (m.first) fs.writeFileSync(audioFile, d); else fs.appendFileSync(audioFile, d); return true; }
    case 'videoBegin': return videoBegin(m);
    case 'videoFrame': return videoFrame(m);
    case 'videoEnd': return videoEnd(m);
    case 'videoCancel': if (ff && !(m && m.keep)) { try { ff.kill('SIGKILL'); } catch (e) {} ff = null; } log('видео: отмена', m || {}); return true;
    case 'writeFile': { const p = path.join(OUT, 'files', String(m.path || 'file').replace(/\.\./g, '_')); fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, Buffer.from(m.d || '', 'base64')); if (m.note) fs.writeFileSync(p + '.txt', String(m.note)); return { path: 'files/' + m.path }; }
    case 'fetch': try { const r = await fetch(m.url); return r.ok ? await r.text() : null; } catch (e) { return null; }
    case 'thermal': return 0;
    case 'parked': return false;
    case 'crashInfo': return null;
    case 'appInfo': return { build: 'студия', version: process.env.ENGINE || '' };
    case 'keepAwake': case 'buildDone': case 'share': case 'copy': case 'removeFile': case 'speak': return true;
    default: return null; } }

// ---- элементы для обложки: каждый герой отдельно (мордочки и позы), вещи, фоны всех мест серии ----
async function elements(page, start) {
  return await page.evaluate(async ([se, n, W, H]) => {
    const P = Lib.data.projects.find(p => p.series === se), E = P.episodes.find(e => e.episode === n), ep = E.script, lib = Lib.data, PS = window.MKPoster;
    if (!PS) return { ok: false, err: 'нет multik-poster.js' };
    await Build.wait3d(); await prepHeroes(lib, null);
    const names = {}; for (const id in lib.characters) names[id] = (lib.characters[id].spec || {}).name || id;
    const cv = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; };
    const lib2 = Object.assign({}, lib, { settings: Object.assign({}, lib.settings, { opening: 'new', intro: 'none' }) });
    const mk = (scene, cam) => { const e2 = Object.assign({}, ep, { scenes: [scene], titleCard: false, endCard: false, subscribe: false, autoCam: false, main: false, mainSet: false, subtitles: false });
      const tl = MK.compile(e2, lib2, {}); tl.style = '3d'; const sg = tl.segs.find(x => x.kind === 'scene'); if (sg && cam) sg.cam = [Object.assign({ t: 0, cut: true }, cam)]; return tl; };
    const draw = (c0, tl, t) => { const c = c0.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H); c.setTransform(W / 1920, 0, 0, H / 1080, 0, 0); MK.render(c, tl, Math.max(0, t - .1)); MK.render(c, tl, t); c.setTransform(1, 0, 0, 1, 0, 0); };
    const cut = (tl, t) => { const A = cv(), B = cv(); try { MK3D._studio = '#000000'; draw(A, tl, t); MK3D._studio = '#bfbfbf'; draw(B, tl, t); } finally { MK3D._studio = null; } return PS.matte(A, B); };
    const small = (c, maxH) => { if (!c) return null; const k = Math.min(1, maxH / c.height); if (k >= 1) return c; const o = document.createElement('canvas'); o.width = Math.round(c.width * k); o.height = Math.round(c.height * k); const x = o.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, o.width, o.height); return o; };
    const save = async (name, c, type, q) => { if (!c) return false; const d = c.toDataURL(type || 'image/png', q); await Native.call('writeFile', { path: 'el/' + name, d: d.slice(d.indexOf(',') + 1) }); return true; };
    const hs = PS.heroes(ep, lib).slice(0, 6), loc0 = (ep.scenes[0] || {}).location, list = [];
    for (let i = 0; i < hs.length; i++) { const id = hs[i], nm = names[id], cast = [{ who: id, x: .5, face: 'camera' }];
      const shots = [['smeh', [{ who: id, emotion: 'smeh' }, { wait: 2 }], 'close', [1.2]], ['smehl', [{ who: id, emotion: 'smeh', do: 'cheer' }, { wait: 2 }], 'medium', [.45, .8]], ['udiv', [{ who: id, emotion: 'surprised', say: 'Ого-о-о!' }, { wait: 2 }], 'close', null], ['rad', [{ who: id, emotion: 'happy', say: 'Ура-а-а!' }, { wait: 2 }], 'close', null], ['vot', [{ who: id, emotion: 'happy', say: 'Вот это да!' }, { wait: 2 }], 'close', .3],
        ['likuet', [{ who: id, emotion: 'happy', do: 'cheer' }, { wait: 2 }], 'medium', [.45, .8]], ['pokaz', [{ who: id, emotion: 'surprised', do: 'point' }, { wait: 2 }], 'medium', [.5, .9]], ['mashet', [{ who: id, emotion: 'happy', do: 'wave' }, { wait: 2 }], 'medium', [.6]], ['pryg', [{ who: id, emotion: 'happy', do: 'jump' }, { wait: 2 }], 'medium', [.35]], ['dumaet', [{ who: id, do: 'think', text: '?' }, { wait: 2 }], 'medium', [.9]]];
      for (const [tag, steps, cam, ts] of shots) { try { const tl = mk({ id: 'Э1', location: loc0, cast, props: [], steps, tail: 0 }, { mode: cam, on: id });
        const sp = (tl.speech || []).find(x => x.who === id); const times = Array.isArray(ts) ? ts : [sp ? sp.t + (ts || .374) : 1.2];
        for (let k = 0; k < times.length; k++) { const nmf = `g${i + 1}_${nm}_${tag}${times.length > 1 ? k + 1 : ''}.png`; if (await save(nmf, small(cut(tl, times[k]), 760))) list.push(nmf); await new Promise(r => setTimeout(r, 0)); } } catch (e) { console.log('студия: элемент', nm, tag, e && e.message); } } }
    // вещи: главный предмет и всё, что показано в серии
    const types = new Set(); const M = MK.mainOf(ep, lib); if (M && M.type) types.add(M.type); for (const sc of ep.scenes) for (const p of sc.props || []) if (p.type) types.add(p.type);
    for (const t of [...types].slice(0, 14)) { try { const A = document.createElement('canvas'), B = document.createElement('canvas'); A.width = A.height = B.width = B.height = 900;
        MK3D._studio = '#000000'; MK3D.propSheet(A, [t], 1); MK3D._studio = '#bfbfbf'; MK3D.propSheet(B, [t], 1); MK3D._studio = null; const nmf = `v_${t}${M && M.type === t ? '_GLAVNOE' : ''}.png`; if (await save(nmf, small(PS.matte(A, B), 620))) list.push(nmf); } catch (e) { MK3D._studio = null; console.log('студия: вещь', t, e && e.message); } }
    // фоны: каждое место серии, общий план без героев
    const seen = new Set(); let b = 0; for (const sc of ep.scenes) { const key = JSON.stringify(lib.locations[sc.location] ? lib.locations[sc.location].spec : sc.location); if (seen.has(key)) continue; seen.add(key);
      try { const tl = mk({ id: 'Ф1', location: sc.location, cast: [], props: [], steps: [{ wait: 3 }], tail: 0 }, { mode: 'wide' }); const c = cv(); draw(c, tl, 1); const L = (lib.locations[sc.location] || {}).spec || {}; const nmf = `f${++b}_${L.type || 'mesto'}_${L.time || ''}.jpg`; if (await save(nmf, c, 'image/jpeg', .92)) list.push(nmf); } catch (e) { console.log('студия: фон', e && e.message); } if (b >= 8) break; }
    return { ok: list.length > 0, n: list.length, heroes: hs.map(id => names[id]), main: M && M.type, list };
  }, [start.series, start.episode, 1920, 1080]);
}

// ---- кадр для обложки (Claude, 01.12.2026): своя сцена «все герои у предмета» одним 3D-кадром, как обложки 20–26 ----
// --only=kadr --plan=<файл.json>: {"shots":[{"name","loc":"winter/evening"|номер сцены,"cast":[{who,x,z,face}],"props":[{type,x,big,holder,glow}],
//   "steps":[{who,emotion,do,to,with}],"cam":{mode,on,ids,zoom},"times":[1.2,1.6]}]}  → files/kadr/<name>_<t>.jpg (1920×1080)
async function kadr(page, start, plan) {
  return await page.evaluate(async ([se, n, W, H, plan]) => {
    const P = Lib.data.projects.find(p => p.series === se), E = P.episodes.find(e => e.episode === n), ep = E.script, lib = Lib.data;
    await Build.wait3d(); await prepHeroes(lib, null);
    const ids = {}; for (const id in lib.characters) ids[(lib.characters[id].spec || {}).name || id] = id; const I = x => (x && ids[x]) || x;
    const lib2 = Object.assign({}, lib, { settings: Object.assign({}, lib.settings, { opening: 'new', intro: 'none' }) });
    const draw = (c0, tl, t) => { const c = c0.getContext('2d'); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H); c.setTransform(W / 1920, 0, 0, H / 1080, 0, 0); MK.render(c, tl, Math.max(0, t - .1)); MK.render(c, tl, t); c.setTransform(1, 0, 0, 1, 0, 0); };
    const locOf = q => { if (typeof q === 'number') return (ep.scenes[q] || ep.scenes[0]).location; if (typeof q === 'string' && q.includes('/')) { const [ty, tm] = q.split('/');
        for (const sc of ep.scenes) { const L = (lib.locations[sc.location] || {}).spec || {}; if (L.type === ty && (!tm || L.time === tm)) return sc.location; } } return q || ep.scenes[0].location; };
    const out = [], errs = [];
    // герои по одному (вырезка по двум фонам, как элементы обложки): разные позы и повороты — для сборки обложки без наложений
    const cvs = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; };
    const cut = (tl, t) => { const A = cvs(), B = cvs(); try { MK3D._studio = '#000000'; draw(A, tl, t); MK3D._studio = '#bfbfbf'; draw(B, tl, t); } finally { MK3D._studio = null; } return window.MKPoster.matte(A, B); };
    const small = (c, maxH) => { if (!c) return null; const k = Math.min(1, maxH / c.height); if (k >= 1) return c; const o = document.createElement('canvas'); o.width = Math.round(c.width * k); o.height = Math.round(c.height * k); const x = o.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, o.width, o.height); return o; };
    for (const sp of plan.sprites || []) { try {
      const id = I(sp.who), loc = locOf(sp.loc), st = (sp.steps || [{ emotion: 'happy', say: 'Ура-а-а!' }]).map((s, i) => Object.assign({ who: id }, s, i ? {} : {})).concat([{ wait: 2 }]);
      const props = (sp.props || []).map(p => Object.assign({}, p, p.holder ? { holder: I(p.holder) } : {}));
      const e2 = Object.assign({}, ep, { scenes: [{ id: 'С1', location: loc, cast: [{ who: id, x: .5, face: sp.face || 'camera' }], props, steps: st, tail: 0 }], titleCard: false, endCard: false, subscribe: false, autoCam: false, main: false, mainSet: false, subtitles: false });
      const tl = MK.compile(e2, lib2, {}); tl.style = '3d'; const sg = tl.segs.find(x => x.kind === 'scene'); if (sg) sg.cam = [{ t: 0, cut: true, mode: sp.cam || 'medium', on: id, zoom: sp.zoom }];
      for (const t of sp.times || [.9]) { const c = small(cut(tl, t), 760); if (!c) continue; const d = c.toDataURL('image/png'); const nm = `kadr/s_${sp.who}_${sp.tag || 'x'}_${String(t).replace('.', '_')}.png`;
        await Native.call('writeFile', { path: nm, d: d.slice(d.indexOf(',') + 1) }); out.push(nm); await new Promise(r => setTimeout(r, 0)); }
    } catch (e) { errs.push('sprite ' + sp.who + ' ' + sp.tag + ': ' + (e && e.message)); console.log('студия: спрайт', e && e.stack); } }
    for (const sh of plan.shots || []) { try {
      const cast = (sh.cast || []).map(c => Object.assign({}, c, { who: I(c.who) }));
      const props = (sh.props || []).map(p => Object.assign({}, p, p.holder ? { holder: I(p.holder) } : {}));
      const steps = (sh.steps || []).map(s => Object.assign({}, s, s.who ? { who: I(s.who) } : {}, s.to ? { to: I(s.to) } : {}));
      const e2 = Object.assign({}, ep, { scenes: [{ id: 'К1', location: locOf(sh.loc), cast, props, steps, tail: 0 }], titleCard: false, endCard: false, subscribe: false, autoCam: false, main: false, mainSet: false, subtitles: false });
      const tl = MK.compile(e2, lib2, {}); tl.style = '3d'; const sg = tl.segs.find(x => x.kind === 'scene');
      if (sg && sh.cam) { const cam = Object.assign({ t: 0, cut: true }, sh.cam); if (cam.on) cam.on = Array.isArray(cam.on) ? cam.on.map(I) : I(cam.on); if (cam.ids) cam.ids = cam.ids.map(I); sg.cam = [cam]; }
      for (const t of sh.times || [1.2, 1.8]) { const c = document.createElement('canvas'); c.width = W; c.height = H; draw(c, tl, t);
        const d = c.toDataURL('image/jpeg', .93); const nm = `kadr/${sh.name}_${String(t).replace('.', '_')}.jpg`; await Native.call('writeFile', { path: nm, d: d.slice(d.indexOf(',') + 1) }); out.push(nm); await new Promise(r => setTimeout(r, 0)); }
    } catch (e) { errs.push(sh.name + ': ' + (e && e.message)); console.log('студия: кадр', sh.name, e && e.stack); } }
    return { ok: out.length > 0, n: out.length, out, errs };
  }, [start.series, start.episode, 1920, 1080, plan]);
}

(async () => {
  await new Promise(r => srv.listen(0, r)); port = srv.address().port;
  const gpu = SOFT ? ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] : ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'];
  browser = await chromium.launch(Object.assign({ headless: true, timeout: 180000, args: gpu.concat(['--autoplay-policy=no-user-gesture-required']) }, SOFT ? {} : { channel: 'chromium' }));
  const ctx = await browser.newContext({ viewport: { width: 430, height: 900 } });
  await ctx.addInitScript(() => { window.webkit = { messageHandlers: { multik: { postMessage: m => window.__native(m) } } }; });
  const page = await ctx.newPage(); await page.exposeFunction('__native', native);
  page.on('pageerror', e => { const s = String(e.message).slice(0, 300); if (stat.errors.length < 30) stat.errors.push(s); log('ошибка страницы:', s); });
  page.on('console', m => { const t = m.text(); if (m.type() === 'error' || /^(vocal|decode|нейроголос|омографы|БАРС|3D не|студия)/.test(t)) log('страница:', t.slice(0, 300)); });
  page.on('dialog', d => { const s = d.type() + ': ' + d.message().slice(0, 300).replace(/\n/g, ' | '); stat.dialogs.push(s); log('окно:', s); d.accept().catch(() => {}); });
  await page.goto(`http://localhost:${port}/multik.html`);
  await page.waitForFunction(() => typeof Lib !== 'undefined' && Lib.data && window.MK3D && MK3D.ready, null, { timeout: 180000 });
  const gl = await page.evaluate(() => { const c = document.createElement('canvas'), g = c.getContext('webgl2') || c.getContext('webgl'); if (!g) return 'нет WebGL'; const e = g.getExtension('WEBGL_debug_renderer_info'); return e ? g.getParameter(e.UNMASKED_RENDERER_WEBGL) : '?'; });
  log('страница готова; видеокарта:', gl);
  const start = await page.evaluate(async ([txt, q, res, fps, only, gol, fxs, dub]) => {
    const R = MKScript.parse(txt, Lib.data); if (!R.episodes || !R.episodes.length) return { err: 'в сценарии нет серий', errors: R.errors };
    const ep = R.episodes[0], v = await Lib.importText(JSON.stringify(ep), true); if (v && v.errors && v.errors.length) return { err: v.errors };
    // пробы голосов: --golos=Имя:тип[:P=1.1:F=1.2:T=.95:R=1.2][,…] — паспорт нейроголоса из каталога BARSGolos.CATALOG; --fx=Имя:тембр[,…] — тембр голоса iPhone (MK.VOICE_FX)
    const probe = [], byName = nm => Object.keys(Lib.data.characters).find(k => ((Lib.data.characters[k].spec || {}).name || '') === nm);
    for (const part of (gol || '').split(',').filter(Boolean)) { const [nm, type, ...kv] = part.split(':'), id = byName(nm), cat = typeof BARSGolos !== 'undefined' && BARSGolos.CATALOG && BARSGolos.CATALOG[type];
      if (!id || !cat) { probe.push(nm + ': НЕ ПРИМЕНЁН (' + (!id ? 'нет героя' : 'нет голоса «' + type + '»') + ')'); continue; }
      const g = Object.assign({}, cat); delete g.name; for (const x of kv) { const [k, v] = x.split('='); g[k] = isNaN(+v) ? v : +v; } Lib.data.characters[id].golos = g; probe.push(nm + ': ' + JSON.stringify(g)); }
    for (const part of (fxs || '').split(',').filter(Boolean)) { const [nm, preset] = part.split(':'), id = byName(nm);
      if (!id || !MK.VOICE_FX[preset]) { probe.push(nm + ': тембр НЕ ПРИМЕНЁН'); continue; } Lib.data.characters[id].fx = { preset }; probe.push(nm + ': тембр ' + preset); }
    Lib.data.settings = Object.assign(Lib.data.settings || {}, { res, fps, quality: q }); try { MK3D.setQuality(q); } catch (e) {} await Lib.save();
    const P = Lib.data.projects.find(p => p.series === ep.series), E = P.episodes.find(e => e.episode === ep.episode);
    // для приёмки: чистые голоса героев (до музыки) и расписание реплик — в момент сведения звука
    const mix0 = MK.mixAudio; MK.mixAudio = async function (tl, bufs) { try {
      const names = {}; for (const id in Lib.data.characters) names[id] = (Lib.data.characters[id].spec || {}).name || id; names['Р'] = 'Рассказчик';
      const by = {}; for (const s of tl.speech) { const b = bufs && bufs[s.key]; if (!b || s.vocal) continue; (by[s.who] = by[s.who] || []).push({ s, b }); }
      for (const who in by) { const top = by[who].filter(x => x.b.duration > 1.2).sort((a, b) => b.b.duration - a.b.duration).slice(0, 5); let k = 0;
        for (const { s, b } of top) await Native.call('writeFile', { path: `voices/${names[who] || who}_${k++}.wav`, d: b64(MK.wav(b)), note: s.text }); }
      const J = { dur: tl.dur, names, speech: tl.speech.map(s => ({ t: +s.t.toFixed(3), dur: +s.dur.toFixed(3), who: s.who, name: names[s.who] || s.who, text: s.text, vocal: !!s.vocal })), segs: tl.segs.map(g => ({ t0: +g.t0.toFixed(3), kind: g.kind, loc: g.lkey || '' })) };
      await Native.call('writeFile', { path: 'speech.json', d: btoa(unescape(encodeURIComponent(JSON.stringify(J)))) });
    } catch (e) { console.log('студия: голоса не сохранены', e && e.message); }
      const out = await mix0.call(this, tl, bufs);
      // для дубляжа на другие языки (ветка golos-en, dub.py): каждая реплика отдельно (и смех), музыка и шумы без голосов — папка dub/
      if (dub) { try { const names = {}; for (const id in Lib.data.characters) names[id] = (Lib.data.characters[id].spec || {}).name || id; names['Р'] = 'Рассказчик';
          const D = []; for (let i = 0; i < tl.speech.length; i++) { const s = tl.speech[i], b = bufs && bufs[s.key]; if (!b) continue;
            await Native.call('writeFile', { path: `dub/lines/${String(i).padStart(3, '0')}.wav`, d: b64(MK.wav(b)) });
            D.push({ i, t: +s.t.toFixed(3), dur: +s.dur.toFixed(3), bdur: +b.duration.toFixed(3), sr: b.sampleRate, who: s.who, name: names[s.who] || s.who, text: s.text, vocal: !!s.vocal, soft: !!s.soft }); }
          await Native.call('writeFile', { path: 'dub/lines.json', d: btoa(unescape(encodeURIComponent(JSON.stringify({ dur: tl.dur, sr: out.sampleRate, lines: D })))) });
        } catch (e) { console.log('студия: реплики для дубляжа не сохранены', e && e.message); }
        try { const me = await mix0.call(this, tl, {}), d = me.getChannelData(0), CH = me.sampleRate * 30;
          for (let k = 0, i = 0; i < d.length; i += CH, k++) { const n = Math.min(CH, d.length - i), c = new AudioBuffer({ length: n, sampleRate: me.sampleRate, numberOfChannels: 1 }); c.copyToChannel(d.subarray(i, i + n), 0);
            await Native.call('writeFile', { path: `dub/me_${String(k).padStart(2, '0')}.wav`, d: b64(MK.wav(c)) }); }
        } catch (e) { console.log('студия: музыка без голосов не сохранена', e && e.message); } }
      return out; };
    if (!only) Build.run(P, E);
    return { ok: true, series: ep.series, episode: ep.episode, title: ep.title, scenes: ep.scenes.length, errors: R.errors, unknownWords: R.unknownWords, unknownObjects: R.unknownObjects, unknownNames: R.unknownNames, probe };
  }, [fs.readFileSync(SCN, 'utf8'), STD ? 'std' : 'hq', RES, FPS, ONLY, GOLOSA, opt('fx', ''), !flag('nodub')]);
  log('серия принята:', start); if (!start.ok) { fs.writeFileSync(path.join(OUT, 'result.json'), JSON.stringify({ ok: false, start, stat }, null, 1)); await browser.close(); process.exit(3); }
  if (ONLY === 'kadr') { const r = await kadr(page, start, JSON.parse(fs.readFileSync(opt('plan', 'kadr.json'), 'utf8'))); fs.writeFileSync(path.join(OUT, 'result.json'), JSON.stringify({ ok: !!r.ok, kadr: r, start, stat, gl, total_sec: el() }, null, 1)); log('ИТОГ кадр', r); await browser.close(); srv.close(); process.exit(r.ok ? 0 : 1); }
  if (ONLY === 'elements') { const r = await elements(page, start); fs.writeFileSync(path.join(OUT, 'result.json'), JSON.stringify({ ok: !!r.ok, elements: r, start, stat, gl, total_sec: el() }, null, 1)); log('ИТОГ элементы', r); await browser.close(); srv.close(); process.exit(r.ok ? 0 : 1); }
  let last = ''; const tick = setInterval(async () => { try { const t = await page.evaluate(() => Build.txt + ' · ' + document.getElementById('bbS').textContent); if (t !== last) { last = t; log(t.slice(0, 160)); } } catch (e) {} }, 30000);
  let video = null, err = null; try { video = await nextVideo(+opt('limit', 100) * 60000); } catch (e) { err = String(e.message || e); log('СБОЙ:', err); }
  clearInterval(tick); await new Promise(r => setTimeout(r, 1500));
  let card = null; try { card = await page.evaluate(([se, n]) => { const P = Lib.data.projects.find(p => p.series === se), E = P && P.episodes.find(e => e.episode === n); return E ? { status: E.status, dur: E.dur, video: E.video, voiceFb: E.voiceFb, made: E.made, perf: Lib.data.settings.buildPerf } : null; }, [start.series, start.episode]); } catch (e) {}
  // обложка — кнопкой приложения (постер), если просили
  if (video && video.ok && flag('cover')) { try { await page.evaluate(async ([se, n]) => { const P = Lib.data.projects.find(p => p.series === se), E = P.episodes.find(e => e.episode === n); await Cover.make(P, E, null); }, [start.series, start.episode]); log('обложка приложения готова'); } catch (e) { log('обложка приложения: сбой', String(e.message).slice(0, 200)); } }
  // Shorts — кнопкой приложения: самый живой кусок 20–30 с, вертикальный кадр на героя
  if (video && video.ok && flag('shorts')) { try { const w = nextVideo(15 * 60000); page.evaluate(([se, n]) => { const P = Lib.data.projects.find(p => p.series === se), E = P.episodes.find(e => e.episode === n); Shorts.make(P, E, null); }, [start.series, start.episode]).catch(() => {});
      const v = await w; log('Shorts готов', v); await new Promise(r => setTimeout(r, 1500)); } catch (e) { log('Shorts: сбой', String(e.message).slice(0, 200)); } }
  if (libJson) fs.writeFileSync(path.join(OUT, 'lib.json'), libJson);
  const res = { ok: !!(video && video.ok), err, start, video, card, stat: Object.assign({}, stat, { ttsSec: Math.round(stat.ttsSec), voiceSec: Math.round(stat.voiceSec) }), gl, total_sec: el(), mode: STD ? 'обычное' : 'как в кино', res: RES, fps: FPS };
  fs.writeFileSync(path.join(OUT, 'result.json'), JSON.stringify(res, null, 1)); log('ИТОГ', res.ok ? 'готово' : 'не готово', `за ${Math.floor(el() / 60)} мин ${el() % 60} с`);
  await browser.close(); srv.close(); process.exit(res.ok ? 0 : 1);
})().catch(e => { log('СБОЙ студии:', String(e && e.stack || e).slice(0, 600)); process.exit(2); });
