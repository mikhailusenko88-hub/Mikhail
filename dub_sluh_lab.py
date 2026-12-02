# Пробы улучшений звучания дубляжа «для носителя» (26.11.2026, по итогам dub_sluh.py):
#   q   — вопросы «да/нет» в английском звучат как утверждения (у 37i 8 из 8 без подъёма): подъём конца +3/+5 пт (Praat);
#   pik — Пик хуже всех (UTMOS 3,0 против 4,3 у Барсика): другие родные голоса-источники, с поднятием высоты и без;
#   pre — Филя и Рон теряют 0,2–0,4 на подгонке высоты после перекраски: поднимать высоту источника ДО перекраски.
#   python dub_sluh_lab.py <сборка> <язык> <q|pik|pre>
# Меряет: UTMOS итога, узнаваемость героя (ECAPA с образцом), разборчивость, мелодию конца. Пары «было → стало» — mp3.
import json, traceback, os, sys, time

import numpy as np
from parselmouth.praat import call

import dubcore as D
import dub_sluh as S

NAME, LANG, WHAT = sys.argv[1], sys.argv[2], sys.argv[3]
OUT = os.path.join("out_sluh", NAME)
os.makedirs(os.path.join(OUT, "tmp"), exist_ok=True)


def qrise(arr, st=4.0, tail=0.35):
    """Конец фразы: от высоты за tail секунд до конца — плавный подъём на st полутонов (выпуклый, к самому концу)."""
    s = D.snd(arr)
    man = call(s, "To Manipulation", 0.01, 75, 700)
    pt = call(man, "Extract pitch tier")
    n = int(call(pt, "Get number of points"))
    if n < 5:
        return arr
    tv = [(call(pt, "Get time from index", i), call(pt, "Get value at index", i)) for i in range(1, n + 1)]
    tend = tv[-1][0]
    t0 = tend - tail
    before = [v for t, v in tv if t < t0]
    base = float(np.median(before[-5:])) if before else tv[0][1]
    call(pt, "Remove points between", t0, tend + 0.01)
    for t, v in tv:
        if t >= t0:
            x = (t - t0) / max(1e-3, tend - t0)
            call(pt, "Add point", t, base * 2 ** (st * x * x / 12))
    call([pt, man], "Replace pitch tier")
    out = call(man, "Get resynthesis (overlap-add)")
    a = np.asarray(out.values[0], dtype=np.float32)
    pk = float(np.max(np.abs(a))) or 1.0
    return a / pk * 0.9 if pk > 0.99 else a


def setup():
    rp = f"out_dub/{NAME}/report_{LANG}.json"
    if not os.path.exists(rp):   # 02.12: язык ещё в пробе (турецкий) — основного отчёта нет, берём «лучшее из проходов»
        import glob
        c = sorted(glob.glob(f"out_dub/{NAME}/report_{LANG}_best*.json")) or sorted(glob.glob(f"out_dub/{NAME}/report_{LANG}_*.json"))
        rp = c[-1]
    REP = json.load(open(rp, encoding="utf-8"))
    src_dir = os.path.join("tmp_dubsrc", NAME)
    if not os.path.isdir(os.path.join(src_dir, "dub")):
        import zipfile
        zipfile.ZipFile(os.path.join(src_dir, "dub.zip")).extractall(src_dir)
    dd = os.path.join(src_dir, "dub")
    L = json.load(open(os.path.join(dd, "lines.json"), encoding="utf-8"))
    refs, f0s = {}, {}
    for name in sorted({ln["name"] for ln in L["lines"] if not ln["vocal"]}):
        mine = sorted([ln for ln in L["lines"] if ln["name"] == name and not ln["vocal"]], key=lambda x: -x["bdur"])
        pieces, tot = [], 0.0
        for ln in mine:
            if tot > 12:
                break
            a = D.trim(D.resample(D.load(os.path.join(dd, "lines", f"{ln['i']:03d}.wav"), 44100), 44100, D.SR))
            pieces += [a, D.silence(0.3)]
            tot += len(a) / D.SR
        p = os.path.join(OUT, "tmp", f"ref_{name}.wav")
        ref = np.concatenate(pieces)
        D.save(ref, p)
        refs[name] = p
        f0s[name] = D.measure(ref)["f0"]
    return REP, refs, f0s


def spec_for(name, speed):
    hero = S.G["heroes"].get(name, {})
    spec = dict((hero.get("src") or {}).get(LANG) or S.G["src"][LANG])
    spec["speed"] = speed
    pre = (hero.get("pre") or {}).get(LANG) or hero.get("pre_all")
    return spec, pre


def make(text, spec, pre, ref, f0):
    s = D.source(text, spec)
    if pre:
        s = D.change(s, f0=pre.get("f0", 0), F=pre.get("F", 1.0), rng=pre.get("range", 1.0))
    raw = D.trim(D.vc(D.trim(s), ref))
    out, shift = D.match_pitch(raw, f0, 1.5)
    return D.trim(out), shift


def score(a, text, refemb):
    e = D.embed(a)
    h = D.heard(a, LANG, "fw:large-v3-turbo")
    return {"mos": S.utmos(a), "sim": round(float(np.dot(e, refemb)), 3), "clear": D.clear_pct(text, h)[0], "heard": h,
            "end": (S.pitch(a) or {}).get("end"), "dur": round(len(a) / D.SR, 2)}


def mp3(pieces, name):
    p = os.path.join(OUT, "tmp", name + ".wav")
    D.save(np.concatenate(pieces), p)
    D.ff("-i", p, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-codec:a", "libmp3lame", "-q:a", "4", os.path.join(OUT, name + ".mp3"))


def nrm(a):
    return a * 0.9 / max(1e-4, float(np.abs(a).max()))


TVH = {"pik": "Пик", "ron": "Рон", "bars": "Барсик", "filya": "Филя", "topa": "Топа"}


def tv(REP, refs, f0s, rows):
    """02.12: свои настройки голоса для языка (турецкий — естественность теряется сильнее всех). Один герой — одна задача.
    Варианты: now — как сейчас (основа встроенным голосом → перекраска в родной образец → подгонка высоты);
    nopitch — то же без подгонки высоты после перекраски; clone — основа сразу клонирует родной образец героя (audio_prompt);
    clone_nv — клон без перекраски (только подгонка высоты); calm — как сейчас, но спокойнее (cfg 0,3, exag 0,35)."""
    from faster_whisper import WhisperModel
    wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")

    def lid(a):
        a16 = D.resample(a, D.SR, 16000).astype(np.float32)
        _, info = wm.transcribe(a16, beam_size=1)
        return round(float(info.language_probability) if info.language == LANG else 0.0, 3)
    name = TVH[WHAT.split("-", 1)[1]]
    base = dict(S.G["src"][LANG])
    nat = S.G.get("natref", {}).get(LANG, {}).get(name)
    sel = [r for r in rows if r["name"] == name and len(r["text"].split()) >= 2][:7]
    ref_ru = refs[name]
    # родной образец героя, как в dub.py: первые реплики (от 3 слов) основой языка со сдвигом к высоте героя
    natp = None
    if nat:
        pcs = []
        for r in [r for r in REP["rows"] if r.get("name") == name and len((r.get("text") or "").split()) >= 3][:4]:
            pcs += [D.trim(D.change(D.trim(D.source(r["text"], dict(base, voice=nat[0]))), f0=f0s[name], F=nat[1])), D.silence(0.3)]
        natp = os.path.join(OUT, "tmp", f"natref_{name}.wav")
        D.save(np.concatenate(pcs), natp)
    vref = natp or ref_ru
    embr = D.embed(D.load(ref_ru))
    embn = D.embed(D.load(vref))
    res, pieces = [], []
    for r in sel:
        sp = r.get("speed") or 1.0
        spec, pre = spec_for(name, sp)
        V = {}
        s0 = D.trim(D.source(r["text"], spec))
        if pre and not natp:
            s0 = D.trim(D.change(s0, f0=pre.get("f0", 0), F=pre.get("F", 1.0), rng=pre.get("range", 1.0)))
        raw = D.trim(D.vc(s0, vref))
        V["now"], sh = D.match_pitch(raw, f0s[name], 1.5)
        V["nopitch"] = raw
        sc = D.trim(D.source(r["text"], dict(spec, ref_default=False, ref=vref)))
        V["clone"], _ = D.match_pitch(D.trim(D.vc(sc, vref)), f0s[name], 1.5)
        V["clone_nv"], _ = D.match_pitch(sc, f0s[name], 1.5)
        s2 = D.trim(D.source(r["text"], dict(spec, cfg=0.3, exag=0.35)))
        V["calm"], _ = D.match_pitch(D.trim(D.vc(s2, vref)), f0s[name], 1.5)
        row = {"i": r["i"], "name": name, "text": r["text"], "shift_now": sh, "src_mos": S.utmos(s0)}
        for k, a in V.items():
            a = D.trim(a)
            e = D.embed(a)
            h = D.heard(a, LANG, "fw:large-v3-turbo")
            row[k] = {"mos": S.utmos(a), "clear": D.clear_pct(r["text"], h)[0], "lid": lid(a), "heard": h,
                      "sim_ru": round(float(np.dot(e, embr)), 3), "sim_nat": round(float(np.dot(e, embn)), 3),
                      "f0": round(D.measure(a)["f0"] or 0), "dur": round(len(a) / D.SR, 2)}
        res.append(row)
        if len(res) <= 3:
            pieces += sum([[nrm(D.trim(a)), D.silence(0.4)] for a in V.values()], []) + [D.silence(0.7)]
        D.log(name, r["i"], {k: row[k]["mos"] for k in V}, "понято", {k: row[k]["clear"] for k in V})
    mp3(pieces, f"lab_{WHAT}_{LANG}")
    K = ["now", "nopitch", "clone", "clone_nv", "calm"]
    LB = {"now": "как сейчас", "nopitch": "без подгонки высоты", "clone": "основа клонирует образец героя + перекраска",
          "clone_nv": "клон без перекраски", "calm": "спокойнее (cfg 0,3, exag 0,35)"}
    M = [f"# Проба «{WHAT}» — {NAME} {LANG}, {name}, реплик {len(res)}", "",
         f"Основа до перекраски (как сейчас): UTMOS {np.mean([r['src_mos'] for r in res]):.2f}; высота героя {round(f0s[name])} Гц; подгонка высоты сейчас в среднем {np.mean([abs(r['shift_now']) for r in res]):.1f} пт", ""]
    for k in K:
        M.append(f"- {LB[k]}: UTMOS {np.mean([r[k]['mos'] for r in res]):.2f}, понято {np.mean([r[k]['clear'] for r in res]):.1f}, язык {np.mean([r[k]['lid'] for r in res]):.2f}, "
                 f"сходство с героем (рус.) {np.mean([r[k]['sim_ru'] for r in res]):.3f}, с образцом {np.mean([r[k]['sim_nat'] for r in res]):.3f}, высота {np.mean([r[k]['f0'] for r in res]):.0f} Гц")
    M.append(f"\nПары (lab_{WHAT}_{LANG}.mp3, первые 3 реплики): " + " → ".join(LB[k] for k in K))
    json.dump({"what": WHAT, "name": name, "rows": res}, open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.md"), "w", encoding="utf-8").write("\n".join(M) + "\n")


def tv2(REP, refs, f0s, rows):
    """02.12 (2-й круг): высоту героя ставим ДО перекраски (основа → сдвиг к высоте героя → перекраска), а не после.
    Варианты: now — как сейчас (pitch_thr языка); pre — основа сдвинута к высоте героя до перекраски; fettah — основа Piper
    tr_TR-fettah (набор CC0) со сдвигом к герою; mtlf — Chatterbox по образцу голоса fettah (родной турецкий тембр) + сдвиг."""
    from faster_whisper import WhisperModel
    wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")

    def lid(a):
        a16 = D.resample(a, D.SR, 16000).astype(np.float32)
        _, info = wm.transcribe(a16, beam_size=1)
        return round(float(info.language_probability) if info.language == LANG else 0.0, 3)
    name = TVH[WHAT.split("-", 1)[1]]
    base = dict(S.G["src"][LANG])
    thr = S.G.get("pitch_thr", {}).get(LANG, 1.5)
    nat = S.G.get("natref", {}).get(LANG, {}).get(name)
    sel = [r for r in rows if r["name"] == name and len(r["text"].split()) >= 2][:7]
    ref_ru = refs[name]
    natp = None
    if nat:
        pcs = []
        for r in [r for r in REP["rows"] if r.get("name") == name and len((r.get("text") or "").split()) >= 3][:4]:
            pcs += [D.trim(D.change(D.trim(D.source(r["text"], dict(base, voice=nat[0]))), f0=f0s[name], F=nat[1])), D.silence(0.3)]
        natp = os.path.join(OUT, "tmp", f"natref_{name}.wav")
        D.save(np.concatenate(pcs), natp)
    vref = natp or ref_ru
    F = nat[1] if nat else 1.0
    FET = "tr/tr_TR/fettah/medium/tr_TR-fettah-medium"
    embr, embn = D.embed(D.load(ref_ru)), D.embed(D.load(vref))
    res, pieces = [], []
    for r in sel:
        sp = r.get("speed") or 1.0
        spec, pre = spec_for(name, sp)
        V = {}
        s0 = D.trim(D.source(r["text"], spec))
        V["now"], sh = D.match_pitch(D.trim(D.vc(s0, vref)), f0s[name], thr)
        sp0 = D.trim(D.change(s0, f0=f0s[name]))
        V["pre"], _ = D.match_pitch(D.trim(D.vc(sp0, vref)), f0s[name], thr)
        sf = D.trim(D.source(r["text"], {"engine": "piper", "model": FET, "speed": sp}))
        V["fettah"], _ = D.match_pitch(D.trim(D.vc(D.trim(D.change(sf, f0=f0s[name], F=1.1)), vref)), f0s[name], thr)
        sm = D.trim(D.source(r["text"], {"engine": "mtl", "lang": LANG, "ref_piper": FET, "ref_text": "Bugün hava çok güzel. Çocuklar dışarıda karda oynuyor ve neşeyle gülüyor.", "speed": sp, "cfg": 0.5, "exag": 0.5}))
        V["mtlf"], _ = D.match_pitch(D.trim(D.vc(D.trim(D.change(sm, f0=f0s[name])), vref)), f0s[name], thr)
        row = {"i": r["i"], "name": name, "text": r["text"], "shift_now": sh, "src_mos": S.utmos(s0)}
        for k, a in V.items():
            a = D.trim(a)
            e = D.embed(a)
            h = D.heard(a, LANG, "fw:large-v3-turbo")
            row[k] = {"mos": S.utmos(a), "clear": D.clear_pct(r["text"], h)[0], "lid": lid(a), "heard": h,
                      "sim_ru": round(float(np.dot(e, embr)), 3), "sim_nat": round(float(np.dot(e, embn)), 3),
                      "f0": round(D.measure(a)["f0"] or 0), "dur": round(len(a) / D.SR, 2)}
        res.append(row)
        if len(res) <= 3:
            pieces += sum([[nrm(D.trim(a)), D.silence(0.4)] for a in V.values()], []) + [D.silence(0.7)]
        D.log(name, r["i"], {k: row[k]["mos"] for k in V}, "понято", {k: row[k]["clear"] for k in V})
    mp3(pieces, f"lab_{WHAT}_{LANG}")
    K = ["now", "pre", "fettah", "mtlf"]
    LB = {"now": f"как сейчас (подгонка после перекраски от {thr} пт)", "pre": "высота героя до перекраски",
          "fettah": "основа Piper fettah + высота до перекраски", "mtlf": "Chatterbox по образцу fettah + высота до перекраски"}
    M = [f"# Проба «{WHAT}» — {NAME} {LANG}, {name}, реплик {len(res)}", "",
         f"Основа (как сейчас): UTMOS {np.mean([r['src_mos'] for r in res]):.2f}; высота героя {round(f0s[name])} Гц", ""]
    for k in K:
        M.append(f"- {LB[k]}: UTMOS {np.mean([r[k]['mos'] for r in res]):.2f}, понято {np.mean([r[k]['clear'] for r in res]):.1f}, язык {np.mean([r[k]['lid'] for r in res]):.2f}, "
                 f"сходство с героем (рус.) {np.mean([r[k]['sim_ru'] for r in res]):.3f}, с образцом {np.mean([r[k]['sim_nat'] for r in res]):.3f}, высота {np.mean([r[k]['f0'] for r in res]):.0f} Гц")
    M.append(f"\nПары (lab_{WHAT}_{LANG}.mp3, первые 3 реплики): " + " → ".join(LB[k] for k in K))
    json.dump({"what": WHAT, "name": name, "rows": res}, open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.md"), "w", encoding="utf-8").write("\n".join(M) + "\n")


def tv3(REP, refs, f0s, rows):
    """02.12 (3-й круг, Михаил: «поищи, которые турецкие хорошо работают, и их перекрасить»): новые свободные турецкие голоса.
    now — как сейчас (Chatterbox, встроенный голос); canora — Canora Turkish (Apache-2.0) elif/emre + свой родной образец;
    canora_pre — то же, но высота героя до перекраски; yazgi_pre — Yazgı-TTS-1 (Apache-2.0) female-04/male-02, высота до перекраски."""
    from faster_whisper import WhisperModel
    wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")

    def lid(a):
        a16 = D.resample(a, D.SR, 16000).astype(np.float32)
        _, info = wm.transcribe(a16, beam_size=1)
        return round(float(info.language_probability) if info.language == LANG else 0.0, 3)
    name = TVH[WHAT.split("-", 1)[1]]
    thr = S.G.get("pitch_thr", {}).get(LANG, 1.5)
    nat = S.G.get("natref", {}).get(LANG, {}).get(name)
    F = nat[1] if nat else 1.0
    male = name == "Топа"
    SP = {"now": dict(S.G["src"][LANG]), "canora": {"engine": "canora", "voice": "emre" if male else "elif"},
          "yazgi": {"engine": "yazgi", "voice": "male-02" if male else "female-04"}}
    if (S.G["heroes"].get(name, {}).get("src") or {}).get(LANG):
        SP["now"] = dict(S.G["heroes"][name]["src"][LANG])
    texts = [r["text"] for r in REP["rows"] if r.get("name") == name and len((r.get("text") or "").split()) >= 3][:4]
    NR = {}
    for k, sp in SP.items():   # родной образец героя этим голосом (как в dub.py): его реплики со сдвигом к высоте героя
        try:
            pcs = []
            for t in texts:
                pcs += [D.trim(D.change(D.trim(D.source(t, sp)), f0=f0s[name], F=F)), D.silence(0.3)]
            NR[k] = os.path.join(OUT, "tmp", f"natref_{k}_{name}.wav")
            D.save(np.concatenate(pcs), NR[k])
        except Exception:
            D.log("нет голоса", k, traceback.format_exc()[-300:])
    sel = [r for r in rows if r["name"] == name and len(r["text"].split()) >= 2][:7]
    embr = D.embed(D.load(refs[name]))
    res, pieces = [], []
    for r in sel:
        sp = r.get("speed") or 1.0
        V = {}
        for k in ("now", "canora", "yazgi"):
            if k not in NR:
                continue
            s0 = D.trim(D.source(r["text"], dict(SP[k], speed=sp)))
            if k in ("now", "canora"):
                V[k], _ = D.match_pitch(D.trim(D.vc(s0, NR[k])), f0s[name], thr)
            if k in ("canora", "yazgi"):
                V[k + "_pre"], _ = D.match_pitch(D.trim(D.vc(D.trim(D.change(s0, f0=f0s[name])), NR[k])), f0s[name], thr)
            if k != "now":
                V[k + "_src"] = s0
        row = {"i": r["i"], "name": name, "text": r["text"]}
        for k, a in V.items():
            a = D.trim(a)
            h = D.heard(a, LANG, "fw:large-v3-turbo")
            row[k] = {"mos": S.utmos(a), "clear": D.clear_pct(r["text"], h)[0], "lid": lid(a), "heard": h,
                      "sim_ru": round(float(np.dot(D.embed(a), embr)), 3), "f0": round(D.measure(a)["f0"] or 0)}
        res.append(row)
        if len(res) <= 3:
            pieces += sum([[nrm(D.trim(V[k])), D.silence(0.4)] for k in V if not k.endswith("_src")], []) + [D.silence(0.7)]
        D.log(name, r["i"], {k: row[k]["mos"] for k in V}, "понято", {k: row[k]["clear"] for k in V})
    mp3(pieces, f"lab_{WHAT}_{LANG}")
    K = [k for k in ("now", "canora", "canora_pre", "yazgi_pre", "canora_src", "yazgi_src") if res and k in res[0]]
    LB = {"now": "как сейчас (Chatterbox)", "canora": "Canora + перекраска", "canora_pre": "Canora, высота до перекраски",
          "yazgi_pre": "Yazgı, высота до перекраски", "canora_src": "Canora сам по себе (до перекраски)", "yazgi_src": "Yazgı сам по себе (до перекраски)"}
    M = [f"# Проба «{WHAT}» — {NAME} {LANG}, {name}, реплик {len(res)}, высота героя {round(f0s[name])} Гц", ""]
    for k in K:
        M.append(f"- {LB[k]}: UTMOS {np.mean([r[k]['mos'] for r in res]):.2f}, понято {np.mean([r[k]['clear'] for r in res]):.1f}, язык {np.mean([r[k]['lid'] for r in res]):.2f}, "
                 f"сходство с героем {np.mean([r[k]['sim_ru'] for r in res]):.3f}, высота {np.mean([r[k]['f0'] for r in res]):.0f} Гц")
    M.append(f"\nПары (lab_{WHAT}_{LANG}.mp3, первые 3 реплики): " + " → ".join(LB[k] for k in K if not k.endswith("_src")))
    json.dump({"what": WHAT, "name": name, "rows": res}, open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.md"), "w", encoding="utf-8").write("\n".join(M) + "\n")


def main():
    t0 = time.time()
    REP, refs, f0s = setup()
    remb = {n: D.embed(D.load(p)) for n, p in refs.items()}
    rows = [r for r in REP["rows"] if r.get("text") and r.get("name") in refs]
    if WHAT.startswith("tv-"):
        return tv(REP, refs, f0s, rows)
    if WHAT.startswith("tv2-"):
        return tv2(REP, refs, f0s, rows)
    if WHAT.startswith("tv3-"):
        return tv3(REP, refs, f0s, rows)
    res, pieces = [], []
    if WHAT == "q":
        qs = [r for r in rows if S.kind(r["text"]) == "вопр-да/нет"]
        for r in qs:
            spec, pre = spec_for(r["name"], r.get("speed") or 1.0)
            out, _ = make(r["text"], spec, pre, refs[r["name"]], f0s[r["name"]])
            row = {"i": r["i"], "name": r["name"], "text": r["text"], "base": score(out, r["text"], remb[r["name"]])}
            v = {}
            for st in (3.0, 5.0):
                a = qrise(out, st)
                row[f"rise{int(st)}"] = score(a, r["text"], remb[r["name"]])
                v[st] = a
            res.append(row)
            pieces += [nrm(out), D.silence(0.4), nrm(v[3.0]), D.silence(0.4), nrm(v[5.0]), D.silence(1.0)]
            D.log(row["i"], row["name"], {k: (row[k]["mos"], row[k]["end"]) for k in ("base", "rise3", "rise5")})
        mp3(pieces, f"lab_q_{LANG}")
    elif WHAT == "qsrc":
        # 27.11: подъём поверх готового звука (PSOLA) стоит 0,3–0,4 UTMOS — пробуем поднимать конец у родного голоса ДО перекраски:
        # перекраска заново синтезирует звук и снимает «шов» PSOLA, а мелодию в основном переносит.
        qs = [r for r in rows if S.kind(r["text"]) == "вопр-да/нет"]
        for r in qs:
            spec, pre = spec_for(r["name"], r.get("speed") or 1.0)
            s = D.source(r["text"], spec)
            if pre:
                s = D.change(s, f0=pre.get("f0", 0), F=pre.get("F", 1.0), rng=pre.get("range", 1.0))
            s = D.trim(s)
            row = {"i": r["i"], "name": r["name"], "text": r["text"]}
            outs = {}
            for key, st in (("base", 0), ("src4", 4.0), ("src7", 7.0)):
                ss = qrise(s, st) if st else s
                raw = D.trim(D.vc(ss, refs[r["name"]]))
                out, _ = D.match_pitch(raw, f0s[r["name"]], 1.5)
                out = D.trim(out)
                row[key] = score(out, r["text"], remb[r["name"]])
                outs[key] = out
            res.append(row)
            pieces += [nrm(outs["base"]), D.silence(0.4), nrm(outs["src4"]), D.silence(0.4), nrm(outs["src7"]), D.silence(1.0)]
            D.log(row["i"], row["name"], {k: (row[k]["mos"], row[k]["end"]) for k in ("base", "src4", "src7")})
        mp3(pieces, f"lab_qsrc_{LANG}")
    elif WHAT == "pik":
        pk = [r for r in rows if r["name"] == "Пик"]
        hero = S.G["heroes"]["Пик"]
        base_pre = hero.get("pre_all")
        voices = {"en": ["af_heart", "af_sky", "af_nicole", "af_bella", "af_nova", "af_kore", "af_jessica"],
                  "hi": ["hf_alpha", "hf_beta"], "pt": ["pf_dora"]}.get(LANG, [])   # 30.11: hi и pt — Пик там хуже всех (UTMOS 2,1 и 2,4)
        variants = [("сейчас", None, base_pre)] + [(f"{v} без подъёма", v, None) for v in voices] + [(f"{v} подъём", v, base_pre) for v in voices[1:4]]
        if LANG in ("hi", "pt"):   # 01.12: Chatterbox Multilingual (MIT) — как у немецкого Пика; образец — сам Пик или встроенный голос
            variants += [("mtl образец Пика", {"engine": "mtl", "lang": LANG, "ref": refs["Пик"], "cfg": 0.3, "exag": 0.5}, None),
                         ("mtl встроенный подъём", {"engine": "mtl", "lang": LANG, "ref_default": True, "cfg": 0.3, "exag": 0.5}, base_pre)]
        best = {}
        for label, voice, pre in variants:
            agg = []
            for r in pk:
                spec, _ = spec_for("Пик", r.get("speed") or 1.0)
                if isinstance(voice, dict):
                    spec = dict(voice, speed=spec.get("speed", 1.0))
                elif voice:
                    spec = dict(spec, voice=voice)
                try:
                    out, shift = make(r["text"], spec, pre, refs["Пик"], f0s["Пик"])
                    sc = score(out, r["text"], remb["Пик"])
                    sc["shift"] = shift
                    agg.append(dict(sc, i=r["i"]))
                    best.setdefault(label, []).append(out)
                except Exception as e:
                    agg.append({"i": r["i"], "error": str(e)[:200]})
            ok = [a for a in agg if "mos" in a]
            res.append({"variant": label, "mos": round(float(np.mean([a["mos"] for a in ok])), 2) if ok else None,
                        "sim": round(float(np.mean([a["sim"] for a in ok])), 3) if ok else None,
                        "clear": round(float(np.mean([a["clear"] for a in ok])), 1) if ok else None,
                        "shift": round(float(np.mean([abs(a["shift"]) for a in ok])), 1) if ok else None, "lines": agg})
            D.log(label, res[-1]["mos"], res[-1]["sim"], res[-1]["clear"])
        top = sorted([x for x in res[1:] if x["mos"]], key=lambda x: -(x["mos"] + 4 * (x["sim"] - res[0]["sim"])))[:2]
        for k in range(min(5, len(best.get("сейчас", [])))):
            pieces += [nrm(best["сейчас"][k]), D.silence(0.4)] + sum([[nrm(best[t["variant"]][k]), D.silence(0.4)] for t in top if len(best.get(t["variant"], [])) > k], []) + [D.silence(0.8)]
        mp3(pieces, f"lab_pik_{LANG}")
        res.append({"pairs_order": ["сейчас"] + [t["variant"] for t in top]})
    elif WHAT == "pre":
        for name in ("Филя", "Рон"):
            sel = [r for r in rows if r["name"] == name and len(r["text"].split()) >= 3][:10]
            for r in sel:
                spec, pre0 = spec_for(name, r.get("speed") or 1.0)
                out0, sh0 = make(r["text"], spec, pre0, refs[name], f0s[name])
                pre1 = dict(pre0 or {}, f0=f0s[name])
                out1, sh1 = make(r["text"], spec, pre1, refs[name], f0s[name])
                row = {"i": r["i"], "name": name, "text": r["text"], "base": dict(score(out0, r["text"], remb[name]), shift=sh0),
                       "pre": dict(score(out1, r["text"], remb[name]), shift=sh1)}
                res.append(row)
                if len(pieces) < 40:
                    pieces += [nrm(out0), D.silence(0.4), nrm(out1), D.silence(1.0)]
                D.log(name, r["i"], row["base"]["mos"], "→", row["pre"]["mos"], "сходство", row["base"]["sim"], "→", row["pre"]["sim"])
        mp3(pieces, f"lab_pre_{LANG}")
    if WHAT in ("native", "native2"):   # 01.12: свои голоса языка без перекраски — звучит ли «роднее» (уверенность распознавателя в языке), естественнее, различимы ли герои
        from faster_whisper import WhisperModel
        wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")

        def lid(a):
            a16 = D.resample(a, D.SR, 16000).astype(np.float32)
            _, info = wm.transcribe(a16, beam_size=1)
            return round(float(info.language_probability) if info.language == LANG else 0.0, 3)
        NV = {"hi": {"Барсик": ("hf_beta", 1.12), "Филя": ("hf_alpha", 1.15), "Пик": ("hf_alpha", 1.2), "Рон": ("hm_psi", 1.1), "Топа": ("hm_omega", 1.0)}}.get(LANG, {})
        if WHAT == "native2":   # женские основы для детских голосов (меньше сдвиг высоты), различие — формантами; + перекраска в СВОЙ хинди-образец героя
            NV = {"hi": {"Барсик": ("hf_beta", 1.08), "Рон": ("hf_alpha", 0.97), "Пик": ("hf_alpha", 1.25), "Филя": ("hf_beta", 1.18), "Топа": ("hm_omega", 1.0)}}.get(LANG, {})
        natref = {}
        embs = {"base": {}, "native": {}, "native_vc": {}}
        for name in ("Барсик", "Рон", "Пик", "Филя", "Топа"):
            if name not in refs or name not in NV:
                continue
            sel = [r for r in rows if r["name"] == name and len(r["text"].split()) >= 3][:6]
            for r in sel:
                spec, pre = spec_for(name, r.get("speed") or 1.0)
                base, _ = make(r["text"], spec, pre, refs[name], f0s[name])
                v, F = NV[name]
                src = D.trim(D.source(r["text"], dict(spec, engine="kokoro", voice=v)))
                nat = D.trim(D.change(src, f0=f0s[name], F=F))
                variants = [("base", base), ("native", nat)]
                if WHAT == "native2":
                    if name not in natref:   # хинди-образец героя: его же первые реплики родным голосом со сдвигом, ~10 с
                        pcs = []
                        for r2 in sel[:4]:
                            s2 = D.trim(D.source(r2["text"], dict(spec, engine="kokoro", voice=v)))
                            pcs += [D.trim(D.change(s2, f0=f0s[name], F=F)), D.silence(0.3)]
                        p = os.path.join(OUT, "tmp", f"natref_{name}.wav")
                        D.save(np.concatenate(pcs), p)
                        natref[name] = p
                    nv = D.trim(D.vc(D.trim(src), natref[name]))
                    nv, _ = D.match_pitch(nv, f0s[name], 1.5)
                    variants.append(("native_vc", D.trim(nv)))
                row = {"i": r["i"], "name": name, "text": r["text"]}
                for key, a in variants:
                    row[key] = dict(score(a, r["text"], remb[name]), lid=lid(a))
                    embs[key].setdefault(name, []).append(D.embed(a))
                row["src_lid"] = lid(src)
                res.append(row)
                if sum(1 for x in res if x["name"] == name) <= 2:
                    pieces += sum([[nrm(a), D.silence(0.4)] for _, a in variants], []) + [D.silence(0.6)]
                D.log(name, r["i"], "UTMOS", row["base"]["mos"], "→", row["native"]["mos"], "язык", row["base"]["lid"], "→", row["native"]["lid"], "понято", row["base"]["clear"], "→", row["native"]["clear"])
        # различимость героев: среднее сходство между РАЗНЫМИ героями (ниже — лучше различимы)
        def cross(E):
            ks = list(E)
            m = [float(np.dot(np.mean(E[a], 0), np.mean(E[b], 0)) / (np.linalg.norm(np.mean(E[a], 0)) * np.linalg.norm(np.mean(E[b], 0))))
                 for i, a in enumerate(ks) for b in ks[i + 1:]]
            return round(float(np.mean(m)), 3) if m else None
        res.append({"cross": {k: cross(v) for k, v in embs.items() if v}})
        mp3(pieces, f"lab_{WHAT}_{LANG}")
    json.dump({"what": WHAT, "rows": res, "minutes": round((time.time() - t0) / 60, 1)},
              open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # коротко
    M = [f"# Проба «{WHAT}» — {NAME} {LANG}", ""]
    if WHAT in ("q", "qsrc"):
        for k in (("base", "rise3", "rise5") if WHAT == "q" else ("base", "src4", "src7")):
            M.append(f"- {k}: UTMOS {np.mean([r[k]['mos'] for r in res]):.2f}, сходство {np.mean([r[k]['sim'] for r in res]):.3f}, понято {np.mean([r[k]['clear'] for r in res]):.1f}, конец {np.mean([r[k]['end'] or 0 for r in res]):+.1f} пт")
        M.append("\nПары: как сейчас → +3/+4 пт → +5/+7 пт (lab_q_*.mp3 — поверх итога; lab_qsrc_*.mp3 — у источника до перекраски)")
    elif WHAT == "pik":
        M += [f"- {x['variant']}: UTMOS {x['mos']}, сходство с Пиком {x['sim']}, понято {x['clear']}, подгонка высоты {x['shift']} пт" for x in res if "variant" in x]
        M.append(f"\nПары (lab_pik_*.mp3): {res[-1]['pairs_order']}")
    elif WHAT in ("native", "native2"):
        R = [r for r in res if "name" in r]
        LBL = {"base": "как сейчас (перекраска в голос героя)", "native": "свои голоса языка, без перекраски", "native_vc": "свой голос языка + перекраска в хинди-образец героя"}
        for k in [k for k in ("base", "native", "native_vc") if k in R[0]]:
            M.append(f"- {LBL[k]}: UTMOS {np.mean([r[k]['mos'] for r in R]):.2f}, понято {np.mean([r[k]['clear'] for r in R]):.1f}, уверенность в языке {np.mean([r[k]['lid'] for r in R]):.2f}, сходство с героем {np.mean([r[k]['sim'] for r in R]):.3f}")
        M.append(f"- источник до перекраски: уверенность в языке {np.mean([r['src_lid'] for r in R]):.2f}")
        M.append(f"- различимость героев (сходство между разными, ниже — лучше): {res[-1]['cross']}")
        for name in ("Барсик", "Рон", "Пик", "Филя", "Топа"):
            Rn = [r for r in R if r["name"] == name]
            if Rn:
                ks = [k for k in ("base", "native", "native_vc") if k in Rn[0]]
                M.append(f"  - {name}: UTMOS " + " → ".join(f"{np.mean([r[k]['mos'] for r in Rn]):.2f}" for k in ks) + "; язык " + " → ".join(f"{np.mean([r[k]['lid'] for r in Rn]):.2f}" for k in ks) + "; понято " + " → ".join(f"{np.mean([r[k]['clear'] for r in Rn]):.1f}" for k in ks))
        M.append(f"\nПары: {' → '.join(LBL[k] for k in ('base', 'native', 'native_vc') if k in R[0])} (lab_{WHAT}_*.mp3)")
    else:
        for name in ("Филя", "Рон"):
            R = [r for r in res if r["name"] == name]
            if R:
                M.append(f"- {name}: UTMOS {np.mean([r['base']['mos'] for r in R]):.2f} → {np.mean([r['pre']['mos'] for r in R]):.2f}; сходство {np.mean([r['base']['sim'] for r in R]):.3f} → {np.mean([r['pre']['sim'] for r in R]):.3f}; понято {np.mean([r['base']['clear'] for r in R]):.1f} → {np.mean([r['pre']['clear'] for r in R]):.1f}")
        M.append("\nПары: как сейчас → высота до перекраски (lab_pre_*.mp3)")
    open(os.path.join(OUT, f"lab_{WHAT}_{LANG}.md"), "w", encoding="utf-8").write("\n".join(M) + "\n")


if __name__ == "__main__":
    main()
