#!/usr/bin/env python3
"""Живой голос для «Почему так?» (03.12.2026, Михаил по пробе 6 роликов: «хорошо уже… эту озвучку применяй»).

Qwen3-TTS 1.7B Base (Apache-2.0) копирует тембр нынешнего голоса (свой №4) по образцу qwen/ref.wav и читает
живее (естественность по UTMOS 3,9 против 3,3), но иногда путает ударения («сосны́», «скре́пком»). Поэтому каждая фраза
основного голоса бота проходит так:
  1) 4 дубля Qwen;
  2) ни один не годен — 3 дубля, где перед фразой Qwen слышит ЕЁ ЖЕ нынешним голосом (так он повторяет верные ударения);
  3) годного нет — остаётся нынешний голос.
Годен дубль, если распознаватель понял его не хуже нынешнего голоса (нет новых промахов и лишних слов), нет ни
одного расхождения ударения сверх нынешнего (даже неуверенного: 03.12 неуверенное «сосны́» Михаил услышал), длина
разумная, голос похож на образец. Из годных — самый естественный (UTMOS).
Ферма Silero (farm.py) делает фразу нынешним голосом; годный дубль Qwen кладётся под тот же ключ (бот ничего не
меняет, по-прежнему скачивает v/<ключ>.mp3), нынешний — в b/<ключ>.mp3, решения — в qwen.json.
Знак ударения и заглавная гласная Qwen не помогают (03.12: «со́сны» → «союзные»), в текст их не ставить.

  python qwen/qwen_farm.py plan <папка озвучки> <bank.json> <plan.json>
  python qwen/qwen_farm.py gen <plan.json> <i/n> <папка озвучки> <выход> [--max-minutes M]
  python qwen/qwen_farm.py publish <папка озвучки> <часть1> <часть2> …
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
os.environ["ALBINA_NO_GH"] = "1"
import albina  # noqa: E402

QVER = "1"            # поменять — все фразы пройдут заново
CHK = "4"             # 05.12: вторая проверка (по готовому файлу) и исправленное сравнение чисел — все фразы пройдут её один раз
                      # 05.12 23:20 (CHK 3): + «перевес ударного слога» против нынешнего голоса (STRESS_DROP)
STRESS_DROP = 2.0   # 06.12 (CHK 4): было 2,5; Михаил 01:17: «не скажу, что 100 % все… меняй по своим правилам» — строже
#     # 05.12: ударный слог у дубля выделен слабее, чем у нынешнего, на 2,5+ балла — для уха ударение не там.
                      # Михаил на слух: «красили» (перевес 3,33 → 0,09), «колокол» (4,46 → 1,63), «обувь» (3,82 → 0,76) — плохо;
                      # «светящихся» (3,45 → 3,29), «правила» (3,27 → 2,53), «изменил» (1,54 → 0,77), «охраны», «жуткий» — хорошо
TARGET_LUFS = -17.5   # 05.12: одна громкость для всех фраз (короткие «Жуткий факт о …» были на 3–5 дБ тише длинных)
T1, T2 = 4, 3         # дублей в первом и втором заходе
MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-Base"
CHK_PY = os.environ.get("QWEN_CHK_PY", sys.executable)   # питон с проверкой (отдельное окружение)
SIM_MIN = 0.62
PIN = HERE / "pin"     # закреплённые дубли: pin/<ключ>.mp3 + pin.json {ключ: что это}; ферма их не трогает, выкладка ставит как есть


def md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


def rj(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return default


def wj(p, d):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=0), encoding="utf-8")


def qtext(line):
    """Текст для Qwen: числа словами, без кавычек; правки ударений Silero («+», «с+амаму») — не нужны."""
    t = str(line or "")
    for a, b in (("«", ""), ("»", ""), ("„", ""), ("“", ""), ("”", ""), ("…", "..."), ("\u00a0", " ")):
        t = t.replace(a, b)
    t = albina.numbers(t)
    t = albina.fix_letters(t).replace("+", "")
    return re.sub(r"\s+", " ", t).strip()


def main_keys(bank):
    """Ключи основного голоса бота в порядке банка (ближайшие ролики первыми) — как в farm.needed."""
    voice = (bank.get("voices") or ["albina"])[0]
    out = {}
    st = bank.get("selftest") or albina.SELFTEST_TEXT
    for line in [st] + list(bank.get("extra") or []) + ["А ты это знал?"]:
        out.setdefault(albina.cache_key(line, voice), line)
    for s in bank.get("scripts", []):
        for line in s.get("lines", []):
            out.setdefault(albina.cache_key(line, voice), line)
    return voice, out


# ---------------- план ----------------

def noqwen_word(text):
    """06.12: слово из списка qwen/noqwen.json (живой голос говорит его неверно в любом виде) — или None."""
    words = re.findall(r"[а-яё]+", (text or "").lower())
    for stem in rj(HERE / "noqwen.json", {}):
        if not stem.startswith("_") and any(w.startswith(stem) and len(w) <= len(stem) + 3 for w in words):   # формы слова, не «колокольчик»
            return stem
    return None


def plan(voice_dir, bank_path, out_path):
    vd = Path(voice_dir)
    bank = rj(bank_path, {})
    voice, keys = main_keys(bank)
    qj, index = rj(vd / "qwen.json", {}), rj(vd / "index.json", {})
    todo, done, nobase = [], 0, 0
    for k, line in keys.items():
        v = vd / "v" / f"{k}.mp3"
        if not v.exists() or k not in index:
            nobase += 1
            continue
        if (PIN / f"{k}.mp3").exists():
            done += 1
            continue
        e = qj.get(k)
        nq = noqwen_word(index[k].get("t") or line)
        if nq:
            if not (e and e.get("use") == "base" and e.get("v_md5") == md5(v)):
                todo.append({"key": k, "line": line, "q": qtext(line), "m": index[k].get("m") or line, "base_md5": md5(v),
                             "base_file": "b" if (vd / "b" / f"{k}.mp3").exists() and e and e.get("use") == "q" else "v",
                             "noqwen": nq})
            else:
                done += 1
            continue
        lost_q = e and e.get("use") == "q" and (e.get("base_heard") or "").rstrip().endswith("?") \
            and not (e.get("heard") or "").rstrip().endswith("?")      # решено до правила о вопросе — пройти заново
        if e and e.get("ver") == QVER and e.get("v_md5") == md5(v) and not lost_q and e.get("chk") == CHK:
            done += 1
            continue
        if e and e.get("ver") == QVER and e.get("v_md5") == md5(v) and not lost_q and e.get("use") == "q" \
                and (vd / "b" / f"{k}.mp3").exists():
            # 05.12: «красили» прошло проверку черновика, а в готовом файле ударение не там (Михаил: «неправильно») —
            # готовый файл проверяется ещё раз; не прошёл — фраза озвучивается заново
            todo.append({"key": k, "line": line, "q": qtext(line), "m": index[k].get("m") or line, "base_md5": md5(v),
                         "base_file": "b", "recheck": True})
            continue
        todo.append({"key": k, "line": line, "q": qtext(line), "m": index[k].get("m") or line, "base_md5": md5(v),
                     "base_file": "b" if lost_q and (vd / "b" / f"{k}.mp3").exists() else "v"})
    lim = int(os.environ.get("QWEN_LIMIT") or 0)          # проба: только первые N фраз
    if lim:
        todo = todo[:lim]
    wj(out_path, {"voice": voice, "made": time.strftime("%F %T"), "todo": todo})
    print(f"голос {voice}: фраз {len(keys)}, уже прошли Qwen {done}, ждут {len(todo)}, нет нынешней озвучки {nobase}")
    return todo


# ---------------- проверка ----------------

def norm(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"(\d)\s*-\s*[а-я]{1,3}\b", r"\1", s)     # 05.12: «20-х» → «20» (было «20» и «х», и «х» шла лишним словом)
    return re.sub(r"[^а-яa-z0-9 ]+", " ", s).split()


NUM = r"^(од|дв|тр|чет|пят|шест|сем|вос|дев|дес|сто|тыс|милл|двад|трид|сор|девян|сот|ста|перв|втор)"


def miss(r):
    t, h = norm(r["t"]), norm(r.get("heard") or "")
    m = [w for w in t if w not in set(h)]
    if any(c.isdigit() for c in " ".join(h)):        # распознаватель пишет числа цифрами
        m = [w for w in m if not re.match(NUM, w)]
    return set(m)


def extra(r):
    t = set(norm(r["t"]))
    return {w for w in norm(r.get("heard") or "") if w not in t and not any(c.isdigit() for c in w)}


def smis(r):
    """Любое расхождение ударения, даже неуверенное."""
    return {w[0] for w in r.get("words") or [] if isinstance(w, list) and len(w) > 3
            and w[1] is not None and w[2] is not None and w[1] != w[2]}


def weak(r, b):
    """05.12: слова, где у дубля ударный слог выделен намного слабее, чем у нынешнего голоса (там ударение верное)."""
    bw = {(i, w[0]): w for i, w in enumerate(b.get("words") or []) if isinstance(w, list) and len(w) > 3}
    out = set()
    for i, w in enumerate(r.get("words") or []):
        if not (isinstance(w, list) and len(w) > 3) or w[1] is None or w[2] is None or w[1] != w[2] or w[3] is None:
            continue
        x = bw.get((i, w[0]))
        if x and x[1] is not None and x[2] == x[1] and x[3] is not None and x[3] - w[3] >= STRESS_DROP:
            out.add(w[0])
    return out


def judge(r, b, sim):
    if not r or r.get("heard") is None:
        return "нет проверки"
    b = b if b and b.get("heard") is not None else {"t": r["t"], "heard": r["t"], "words": []}
    worse = (miss(r) - miss(b)) | (extra(r) - extra(b))
    if worse:
        return "понято хуже: " + ", ".join(sorted(worse))
    st = smis(r) - smis(b)
    if st:
        return "ударение: " + ", ".join(sorted(st))
    wk = weak(r, b)
    if wk:
        return "ударение слабое: " + ", ".join(sorted(wk))
    if (b.get("heard") or "").rstrip().endswith("?") and not (r.get("heard") or "").rstrip().endswith("?"):
        return "нет вопроса в голосе"                       # 03.12: «А ты это знал?» вышло утверждением
    d, db = r.get("dur") or 0, b.get("dur") or 0
    if db and (d > 1.6 * db + 0.4 or d < 0.6 * db):
        return f"длина {d:.1f} с против {db:.1f} с"
    if sim is not None and sim < SIM_MIN and d >= 2.0:      # на коротких (меньше 2 с) мерка сходства врёт: «А ты это знал?» 0,4–0,6
        return f"не похож на образец ({sim:.2f})"
    return None


def check(folder, items):
    """items: {имя: {t, m}}, звук — folder/v/<имя>.mp3. Возвращает {имя: результат проверки}."""
    wj(Path(folder) / "index.json", items)
    out = Path(folder) / "check.json"
    work = Path(folder) / "work"
    work.mkdir(exist_ok=True)
    r = subprocess.run([CHK_PY, str(HERE / "stage_check.py"), str(Path(folder).resolve()), str(out.resolve())],
                       cwd=work, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-1500:], r.stderr[-3000:])
    res = rj(out, {})
    sims = sim_ref(folder, list(items))
    for k, s in sims.items():
        if k in res:
            res[k]["sim_ref"] = s
    return res


def sim_ref(folder, names):
    code = r"""
import json, sys, subprocess, numpy as np, torch
from speechbrain.inference.speaker import EncoderClassifier
m = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
def emb(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = torch.from_numpy(np.frombuffer(raw, np.float32).copy()).unsqueeze(0)
    with torch.no_grad(): e = m.encode_batch(x).squeeze().numpy()
    return e / np.linalg.norm(e)
ref, folder, names = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
R = emb(ref); out = {}
for n in names:
    try: out[n] = round(float(emb(f"{folder}/v/{n}.mp3") @ R), 3)
    except Exception: pass
print("SIM" + json.dumps(out))
"""
    r = subprocess.run([CHK_PY, "-c", code, str(HERE / "ref.wav"), str(folder), json.dumps(names)],
                       capture_output=True, text=True)
    for line in r.stdout.splitlines():
        if line.startswith("SIM"):
            return json.loads(line[3:])
    print("сходство не посчиталось:", r.stderr[-800:])
    return {}


# ---------------- звук ----------------

def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


TRIM = ("silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.04,areverse,"
        "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.10,areverse")


def lufs(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(p), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def final_mp3(wav, base_mp3, out_mp3):
    """Как у farm (_to_audio): без тишины по краям, 44,1 кГц моно mp3; громкость — одна для всех фраз (TARGET_LUFS).
    До 05.12 громкость копировалась с нынешней фразы, и короткие фразы выходили на 3–5 дБ тише."""
    tmp = Path(out_mp3).with_suffix(".t.wav")
    ff("-i", str(wav), "-af", TRIM, "-ar", "44100", "-ac", "1", str(tmp))
    lq = lufs(tmp)
    g = (TARGET_LUFS - lq) if lq is not None else 0.0
    ff("-i", str(tmp), "-af", f"volume={g:.2f}dB,alimiter=limit=0.89:level=false", "-ar", "44100", "-ac", "1",
       "-c:a", "libmp3lame", "-q:a", "2", str(out_mp3))
    tmp.unlink()


def level(src, dst):
    """Готовый mp3 → та же фраза с громкостью TARGET_LUFS (если отличается больше чем на 0,5 дБ). True — файл изменён."""
    lv = lufs(src)
    if lv is None or abs(TARGET_LUFS - lv) <= 0.5:
        if Path(src) != Path(dst):
            shutil.copyfile(src, dst)
        return False
    tmp = Path(dst).with_suffix(".lv.mp3")
    ff("-i", str(src), "-af", f"volume={TARGET_LUFS - lv:.2f}dB,alimiter=limit=0.89:level=false", "-ar", "44100", "-ac", "1",
       "-c:a", "libmp3lame", "-q:a", "2", str(tmp))
    shutil.move(str(tmp), str(dst))
    return True


# ---------------- озвучка ----------------

def gen(plan_path, shard, voice_dir, out_dir, max_minutes=0):
    import numpy as np
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel

    t0 = time.time()
    P = rj(plan_path, {})
    i, n = (int(x) for x in shard.split("/"))
    items = [x for x in P.get("todo", []) if int(x["key"][:8], 16) % n == i]
    out = Path(out_dir).resolve()
    (out / "q").mkdir(parents=True, exist_ok=True)
    vd = Path(voice_dir)
    items = [x for x in items if (vd / "v" / f"{x['key']}.mp3").exists() and md5(vd / "v" / f"{x['key']}.mp3") == x["base_md5"]]
    print(f"часть {i}/{n}: фраз {len(items)}", flush=True)

    def bfile(x):                       # нынешний голос: обычно v/, а если фразу проходят заново после Qwen — b/
        return vd / x.get("base_file", "v") / f"{x['key']}.mp3"
    if not items:
        wj(out / "sel.json", {})
        return
    ref_text = rj(HERE / "ref.json", {})["text"]
    torch.set_num_threads(os.cpu_count() or 4)
    m = Qwen3TTSModel.from_pretrained(MODEL, device_map="cpu", dtype=torch.float32)
    prompt0 = m.create_voice_clone_prompt(ref_audio=str(HERE / "ref.wav"), ref_text=ref_text)
    a_ref, sr_ref = sf.read(str(HERE / "ref.wav"))
    print(f"модель за {time.time() - t0:.0f} с", flush=True)

    def say(text, prompt, seed, path):
        torch.manual_seed(seed)
        np.random.seed(seed % (2 ** 32))
        wavs, sr = m.generate_voice_clone(text=text, language="Russian", voice_clone_prompt=prompt)
        sf.write(str(path), np.asarray(wavs[0], dtype=np.float32), sr)

    def to_chk(wav, mp3):
        ff("-i", str(wav), "-af", TRIM + ",loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-ac", "1",
           "-c:a", "libmp3lame", "-q:a", "2", str(mp3))

    def run_pass(tag, todo, ntakes, prompt_of):
        """Дубли для списка фраз → проверка → {ключ: [(имя, результат)]}"""
        d = out / f"chk_{tag}"
        (d / "v").mkdir(parents=True, exist_ok=True)
        (out / "raw").mkdir(exist_ok=True)
        idx = {}
        for x in todo:
            k = x["key"]
            if max_minutes and time.time() - t0 > max_minutes * 60:
                print("! время вышло — остальное в следующий раз", flush=True)
                break
            shutil.copyfile(bfile(x), d / "v" / f"{k}__base.mp3")
            idx[f"{k}__base"] = {"t": x["q"], "m": x["m"]}
            pr = prompt_of(x)
            for j in range(ntakes):
                name = f"{k}__{tag}{j}"
                seed = int(k[:8], 16) % 100000 * 10 + j + (500 if tag == "c" else 0)
                try:
                    say(x["q"], pr, seed, out / "raw" / f"{name}.wav")
                    to_chk(out / "raw" / f"{name}.wav", d / "v" / f"{name}.mp3")
                    idx[name] = {"t": x["q"], "m": x["m"]}
                except Exception:
                    traceback.print_exc()
            print(f"  {tag} {k} {time.time() - t0:.0f} с", flush=True)
        res = check(d, idx) if idx else {}
        return res

    def decide(todo, res, tag, ntakes, dec):
        left = []
        for x in todo:
            k = x["key"]
            b = res.get(f"{k}__base")
            if b is None and f"{k}__base" not in res and not any(f"{k}__{tag}{j}" in res for j in range(ntakes)):
                continue                                   # не дошли (время)
            good, why = [], []
            for j in range(ntakes):
                r = res.get(f"{k}__{tag}{j}")
                w = judge(r, b, (r or {}).get("sim_ref"))
                if w is None:
                    good.append((r.get("utmos") or 0, j, r))
                else:
                    why.append(f"{tag}{j}: {w}")
            dec[k] = {"base_md5": x["base_md5"], "base_file": x.get("base_file", "v"), "base_heard": (b or {}).get("heard"), "base_utmos": (b or {}).get("utmos"),
                      "why": dec.get(k, {}).get("why", []) + why}
            if good:
                good.sort(key=lambda g: -g[0])
                u, j, r = good[0]
                dec[k].update({"use": "q", "pass": 1 if tag == "a" else 2, "take": f"{tag}{j}", "utmos": u,
                               "sim": r.get("sim_ref"), "heard": r.get("heard"),
                               "cands": [f"{tag}{jj}" for (_, jj, _) in good]})
            else:
                dec[k]["use"] = "base"
                left.append(x)
        return left

    dec = {}
    # 05.12: фраза уже живым голосом, но готовый файл ещё не проверен (CHK) — проверить; не прошёл — озвучить заново
    for x in items:
        if x.get("noqwen"):                       # 06.12: слово из списка — сразу нынешний голос
            dec[x["key"]] = {"base_md5": x["base_md5"], "base_file": x["base_file"], "use": "base", "pass": 0,
                             "why": [f"слово из списка noqwen: {x['noqwen']}"]}
    items = [x for x in items if not x.get("noqwen")] + [x for x in items if x.get("noqwen")]
    rech = [x for x in items if x.get("recheck")]
    gen_items = [x for x in items if not x.get("recheck") and not x.get("noqwen")]
    if rech:
        d = out / "chk_r"
        (d / "v").mkdir(parents=True, exist_ok=True)
        idx = {}
        for x in rech:
            k = x["key"]
            if max_minutes and time.time() - t0 > max_minutes * 60 * 0.3:
                break
            shutil.copyfile(bfile(x), d / "v" / f"{k}__base.mp3")
            shutil.copyfile(vd / "v" / f"{k}.mp3", d / "v" / f"{k}__cur.mp3")
            idx[f"{k}__base"] = idx[f"{k}__cur"] = {"t": x["q"], "m": x["m"]}
        res = check(d, idx) if idx else {}
        for x in rech:
            k = x["key"]
            b, r = res.get(f"{k}__base"), res.get(f"{k}__cur")
            if f"{k}__cur" not in idx:
                continue                                   # не дошли (время)
            w = judge(r, b, (r or {}).get("sim_ref"))
            if w is None:
                dec[k] = {"base_md5": x["base_md5"], "base_file": "b", "use": "q", "pass": 0, "take": "keep",
                          "utmos": (r or {}).get("utmos"), "sim": (r or {}).get("sim_ref"), "heard": (r or {}).get("heard"),
                          "base_heard": (b or {}).get("heard"), "base_utmos": (b or {}).get("utmos"), "why": []}
                level(vd / "v" / f"{k}.mp3", out / "q" / f"{k}.mp3")
            else:
                gen_items.append({kk: vv for kk, vv in x.items() if kk != "recheck"})
                dec[k] = {"why": [f"готовый файл: {w}"]}
        print(f"проверка готовых: годны {sum(1 for v in dec.values() if v.get('take') == 'keep')} из {len(rech)}", flush=True)
    items = gen_items + [x for x in rech if x["key"] in dec and dec[x["key"]].get("take") == "keep"]
    res1 = run_pass("a", gen_items, T1, lambda x: prompt0)
    left = decide(gen_items, res1, "a", T1, dec)
    print(f"первый заход: годных {sum(1 for v in dec.values() if v['use'] == 'q')} из {len(dec)}", flush=True)

    def ctx_prompt(x):
        w = out / "raw" / f"{x['key']}__basectx.wav"
        ff("-i", str(bfile(x)), "-ac", "1", "-ar", str(sr_ref), str(w))
        a1, _ = sf.read(str(w))
        sf.write(str(out / "raw" / "ctx.wav"), np.concatenate([a_ref, np.zeros(int(.3 * sr_ref)), a1]), sr_ref)
        return m.create_voice_clone_prompt(ref_audio=str(out / "raw" / "ctx.wav"), ref_text=ref_text + " " + x["q"])

    if left:
        res2 = run_pass("c", left, T2, ctx_prompt)
        decide(left, res2, "c", T2, dec)
    # 05.12: вторая проверка — по ГОТОВОМУ файлу (тот, что уйдёт боту). «красили» в черновике прошло, в готовом — ударение
    # не там. Не прошёл — следующий годный дубль; годных не осталось — нынешний голос.
    by_key = {x["key"]: x for x in items}
    pending = {k: list(v.get("cands") or [v["take"]]) for k, v in dec.items() if v.get("use") == "q" and v.get("take") != "keep"}
    rnd = 0
    while pending and rnd < 3:
        d = out / f"chk_f{rnd}"
        (d / "v").mkdir(parents=True, exist_ok=True)
        idx, cur = {}, {}
        for k, cands in pending.items():
            x = by_key[k]
            take = cands[0]
            final_mp3(out / "raw" / f"{k}__{take}.wav", bfile(x), d / "v" / f"{k}__fin.mp3")
            shutil.copyfile(bfile(x), d / "v" / f"{k}__base.mp3")
            idx[f"{k}__fin"] = idx[f"{k}__base"] = {"t": x["q"], "m": x["m"]}
            cur[k] = take
        res = check(d, idx)
        nxt = {}
        for k, take in cur.items():
            r, b = res.get(f"{k}__fin"), res.get(f"{k}__base")
            w = judge(r, b, (r or {}).get("sim_ref"))
            if w is None:
                shutil.copyfile(d / "v" / f"{k}__fin.mp3", out / "q" / f"{k}.mp3")
                dec[k].update({"take": take, "utmos": (r or {}).get("utmos", dec[k].get("utmos")),
                               "sim": (r or {}).get("sim_ref"), "heard": (r or {}).get("heard")})
            else:
                dec[k]["why"] = dec[k].get("why", []) + [f"{take} готовый: {w}"]
                if pending[k][1:]:
                    nxt[k] = pending[k][1:]
                else:
                    dec[k]["use"] = "base"
        pending, rnd = nxt, rnd + 1
    for k in pending:
        dec[k]["use"] = "base"
    dec = {k: v for k, v in dec.items() if v.get("use")}      # не дошли до озвучки (время) — в следующий раз
    for v in dec.values():
        v.pop("cands", None)
    wj(out / "sel.json", dec)
    nq = sum(1 for v in dec.values() if v.get("use") == "q")
    print(f"часть {i}/{n}: Qwen {nq}, нынешний голос {len(dec) - nq}, не дошли {len(items) - len(dec)}, {time.time() - t0:.0f} с")
    shutil.rmtree(out / "raw", ignore_errors=True)


# ---------------- выкладка ----------------

def publish(voice_dir, parts):
    vd = Path(voice_dir)
    qj = rj(vd / "qwen.json", {})
    index = rj(vd / "index.json", {})
    (vd / "b").mkdir(exist_ok=True)
    put = kept = skip = 0
    for part in parts:
        for sp in Path(part).glob("**/sel.json"):
            sel = rj(sp, {})
            for k, d in sel.items():
                v = vd / "v" / f"{k}.mp3"
                if not v.exists() or md5(v) != d.get("base_md5"):
                    skip += 1                      # нынешнюю фразу за это время переозвучили — пройдёт в следующий раз
                    continue
                e = {"ver": QVER, "chk": CHK, "use": d.get("use"), "made": time.strftime("%F"),
                     **{f: d.get(f) for f in ("pass", "take", "utmos", "sim", "heard", "base_heard", "base_utmos")}}
                if d.get("why"):
                    e["why"] = d["why"][:8]
                inb = d.get("base_file") == "b" and (vd / "b" / f"{k}.mp3").exists()   # нынешний голос уже в b/
                if d.get("use") == "q":
                    q = sp.parent / "q" / f"{k}.mp3"
                    if not q.exists() or q.stat().st_size < 2000:
                        skip += 1
                        continue
                    if not inb:
                        shutil.copyfile(v, vd / "b" / f"{k}.mp3")
                    shutil.copyfile(q, v)
                    e["b_md5"] = md5(vd / "b" / f"{k}.mp3")
                    if k in index:
                        index[k]["eng"] = "qwen"
                    put += 1
                else:
                    kept += 1
                    if inb:
                        shutil.copyfile(vd / "b" / f"{k}.mp3", v)            # вернуть нынешний голос
                    level(v, v)                                              # 05.12: одна громкость для всех фраз
                    if k in index:
                        index[k].pop("eng", None)
                e["v_md5"] = md5(v)
                qj[k] = e
    # закреплённые дубли (подобраны вручную и одобрены на слух)
    pins = rj(HERE / "pin.json", {})
    for f in sorted(PIN.glob("*.mp3")):
        k, v = f.stem, vd / "v" / f"{f.stem}.mp3"
        if not v.exists():
            continue
        if md5(v) == md5(f) and (qj.get(k) or {}).get("use") == "pin":
            continue                                           # уже стоит
        if md5(v) != md5(f):
            e = qj.get(k) or {}
            if not (e.get("use") in ("q", "pin") and (vd / "b" / f"{k}.mp3").exists() and e.get("v_md5") == md5(v)):
                shutil.copyfile(v, vd / "b" / f"{k}.mp3")       # в v/ сейчас нынешний голос — сберечь
            shutil.copyfile(f, v)
            put += 1
        qj[k] = {"ver": QVER, "use": "pin", "made": time.strftime("%F"), "note": pins.get(k, ""), "v_md5": md5(v)}
        if k in index:
            index[k]["eng"] = "qwen"
    # убрать записи о фразах, которых больше нет, и лишние исходники
    qj = {k: e for k, e in qj.items() if (vd / "v" / f"{k}.mp3").exists()}
    for f in (vd / "b").glob("*.mp3"):
        if qj.get(f.stem, {}).get("use") not in ("q", "pin"):
            f.unlink()
    wj(vd / "qwen.json", qj)
    wj(vd / "index.json", index)
    if not (put or kept or skip):
        (vd / ".unchanged").write_text("1")                   # нечего выкладывать
    nq = sum(1 for e in qj.values() if e.get("use") in ("q", "pin"))
    rep = [f"## Живой голос (Qwen) — {time.strftime('%Y-%m-%d %H:%M')} UTC",
           f"- в этот раз: Qwen {put}, оставлен нынешний голос {kept}, отложено {skip}",
           f"- всего по основному голосу: Qwen {nq}, нынешний {len(qj) - nq}",
           "", "### Оставлены нынешним голосом (почему)"]
    for k, e in qj.items():
        if e.get("use") == "base":
            rep.append(f"- {e.get('base_heard') or k}: " + "; ".join((e.get('why') or [])[:3]))
    old = (vd / "report.md").read_text(encoding="utf-8") if (vd / "report.md").exists() else ""
    old = old.split("\n## Живой голос (Qwen)")[0].rstrip("\n")
    (vd / "report.md").write_text(old + "\n\n" + "\n".join(rep) + "\n", encoding="utf-8")
    print("\n".join(rep[:4]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "plan":
        plan(a[1], a[2], a[3])
    elif a and a[0] == "gen":
        mm = float(a[a.index("--max-minutes") + 1]) if "--max-minutes" in a else 0
        gen(a[1], a[2], a[3], a[4], mm)
    elif a and a[0] == "publish":
        publish(a[1], a[2:])
    else:
        print(__doc__)
        sys.exit(2)
