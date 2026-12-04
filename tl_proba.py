# Проба тагальского (филиппинского) дубляжа, 04.12.2026 (Михаил: «не можешь сам сделать из наших по-тагальски?»).
#   python tl_proba.py <тег> [вариант …]
# Свободного тагальского голоса нет, поэтому тагальский текст читают свободные голоса других языков:
#   es_ipa / it_ipa — Kokoro (Apache-2.0) испанским/итальянским голосом по нашим тагальским правилам (tl_g2p.py),
#   es_txt — Kokoro как испанский текст, ms_mtl — Chatterbox Multilingual (MIT) как малайский,
#   kontrol_edge — голос Microsoft fil-PH, ТОЛЬКО мерка (несвободный), в ролики не идёт.
# Мерки: понято слов (faster-whisper large-v3-turbo, тагальский), «это тагальский» (уверенность распознавателя в языке),
# естественность UTMOS. Два лучших свободных варианта перекрашиваются в голоса наших героев (образцы — их русские реплики
# из dub.zip сборки) и меряются снова. Итог: out_tl/<тег>/report.md, report.json, <вариант>.mp3, <вариант>_geroi.mp3.
import json, os, re, sys, time, traceback, unicodedata, zipfile

import numpy as np

import dubcore as D
import tl_g2p

ARGS = [a for a in sys.argv[1:] if not a.startswith("cfg=")]
CFGF = next((a[4:] for a in sys.argv[1:] if a.startswith("cfg=")), "tl_proba.json")
TAG = ARGS[0] if ARGS else "t1"
CFG = json.load(open(CFGF, encoding="utf-8"))
LANG = CFG.get("lang", "tl")                      # язык для распознавателя: tl, id
G2P = tl_g2p.g2p_id if LANG == "id" else tl_g2p.g2p
VAR = {k: v for k, v in CFG["variants"].items() if len(ARGS) <= 1 or k in ARGS[1:]}
OUT = os.path.join("out_tl", TAG)
os.makedirs(OUT, exist_ok=True)
G = json.load(open("geroi.json", encoding="utf-8"))
MALE = {"Топа"}


def _words(t):
    t = "".join(c for c in unicodedata.normalize("NFKD", t.lower()) if not unicodedata.combining(c))
    return re.findall(r"\w+", t)


D.words = _words

_kp = {}


def kokoro_ipa(text, lang, voice, speed=1.0):
    from kokoro import KPipeline
    if lang not in _kp:
        _kp[lang] = KPipeline(lang_code=lang)
    p = _kp[lang]
    ps = G2P(text)
    vocab = getattr(getattr(p, "model", None), "vocab", None)
    if vocab:
        miss = sorted({c for c in ps if c not in vocab and c != " "})
        if miss:
            D.log("нет в словаре Kokoro:", miss, "→ убираю")
            ps = "".join(c for c in ps if c in vocab or c == " ")
    parts = []
    for r in p.generate_from_tokens(tokens=ps, voice=voice, speed=speed):
        a = getattr(r, "audio", None)
        if a is None and isinstance(r, tuple):
            a = r[2]
        if a is not None:
            parts.append(D.to_np(a))
    return np.concatenate(parts) if parts else D.silence(0.1)


def source(text, spec, who):
    spec = dict(spec)
    if who in MALE and spec.get("male"):
        spec["voice"] = spec["male"]
    if spec["engine"] == "kokoro_ipa":
        return kokoro_ipa(text, spec["lang"], spec["voice"], spec.get("speed", 1.0))
    spec.pop("takes", None)
    return D.source(tl_g2p.plain(text), spec)


_lidm = []


def lid(a):
    """(язык, который услышал распознаватель; уверенность, что это наш язык; что это малайский)."""
    if not _lidm:
        m = D._wh.get("fw:large-v3-turbo")
        if m is None:
            from faster_whisper import WhisperModel
            m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
        _lidm.append(m)
    a16 = D.resample(a, D.SR, 16000).astype(np.float32)
    _, info = _lidm[0].transcribe(a16, beam_size=1)
    probs = dict(getattr(info, "all_language_probs", None) or [(info.language, info.language_probability)])
    return info.language, round(float(probs.get(LANG, 0.0)), 3), round(float(probs.get("ms", 0.0)), 3)


def check(a, text):
    ref = tl_g2p.plain(text)
    hyp = D.heard(a, LANG, "fw:large-v3-turbo")
    pct, extra = D.clear_pct(ref, hyp)
    lang, ptl, pms = lid(a)
    try:
        mos = D.utmos(a)
    except Exception:
        traceback.print_exc()
        mos = None
    return {"heard": hyp, "pct": pct, "extra": extra, "lang": lang, "tl": ptl, "ms": pms, "utmos": mos, "sec": round(len(a) / D.SR, 2)}


def mp3(pieces, path):
    wav = path[:-4] + ".wav"
    gap = D.silence(0.6)
    D.save(np.concatenate([x for p in pieces for x in (p, gap)]), wav)
    D.ff("-i", wav, "-ac", "1", "-b:a", "96k", path)
    os.remove(wav)


def summary(rows):
    ok = [r for r in rows if "pct" in r]
    if not ok:
        return {}
    mos = [r["utmos"] for r in ok if r.get("utmos") is not None]
    return {"pct": round(float(np.mean([r["pct"] for r in ok])), 1),
            "tl": round(float(np.mean([r["tl"] for r in ok])), 3),
            "tl_top": sum(r["lang"] == LANG for r in ok), "ms_top": sum(r["lang"] == "ms" for r in ok), "n": len(ok),
            "utmos": round(float(np.mean(mos)), 2) if mos else None}


def hero_refs():
    """Образцы героев — их русские реплики из dub.zip сборки (как в dub.py), ~12 с."""
    name = CFG["build"]
    src_dir = os.path.join("tmp_dubsrc", name)
    if not os.path.isdir(os.path.join(src_dir, "dub")):
        zipfile.ZipFile(os.path.join(src_dir, "dub.zip")).extractall(src_dir)
    dd = os.path.join(src_dir, "dub")
    L = json.load(open(os.path.join(dd, "lines.json"), encoding="utf-8"))
    refs, f0s = {}, {}
    for who in sorted({w for _, w, _ in CFG["lines"]}):
        mine = sorted([ln for ln in L["lines"] if ln["name"] == who and not ln["vocal"]], key=lambda x: -x["bdur"])
        pieces, tot = [], 0.0
        for ln in mine:
            if tot > 12:
                break
            a = D.trim(D.load(os.path.join(dd, "lines", f"{ln['i']:03d}.wav")))
            pieces += [a, D.silence(0.3)]
            tot += len(a) / D.SR
        p = os.path.join(OUT, f"ref_{G['slug'].get(who, who)}.wav")
        D.save(np.concatenate(pieces), p)
        refs[who] = p
        f0s[who] = G.get("f0", {}).get(who) or D.measure(np.concatenate(pieces))["f0"]
    return refs, f0s


def main():
    t0 = time.time()
    rep = {"tag": TAG, "build": CFG["build"], "variants": {}, "geroi": {}}
    srcs = {}
    for vk, spec in VAR.items():
        rows, pieces, srcs[vk] = [], [], {}
        D.log("вариант", vk)
        for i, who, text in CFG["lines"]:
            row = {"i": i, "who": who, "text": tl_g2p.plain(text)}
            if spec["engine"] == "kokoro_ipa":
                row["ipa"] = G2P(text)
            try:
                best = None   # несколько дублей (Chatterbox случаен) — лучший по «понято», потом по «это наш язык»
                for t in range(int(spec.get("takes", 1))):
                    a = D.trim(source(text, spec, who))
                    r = check(a, text)
                    D.log("  дубль", t + 1, r["pct"], r["lang"], r["tl"])
                    if best is None or (r["pct"], r["tl"]) > (best[1]["pct"], best[1]["tl"]):
                        best = (a, r)
                    if r["pct"] >= 100 and r["tl"] >= 0.75:
                        break
                a, r = best
                srcs[vk][i] = a
                pieces.append(a)
                row.update(r)
            except Exception as e:
                traceback.print_exc()
                row["error"] = str(e)[:200]
            D.log(vk, i, row.get("pct"), row.get("lang"), row.get("tl"), row.get("utmos"), "|", row.get("heard"))
            rows.append(row)
        if pieces:
            mp3(pieces, os.path.join(OUT, f"{vk}.mp3"))
        rep["variants"][vk] = {"sum": summary(rows), "rows": rows}
        json.dump(rep, open(os.path.join(OUT, "report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # перекраска двух лучших свободных вариантов в наших героев
    free = [k for k in rep["variants"] if not k.startswith("kontrol") and rep["variants"][k]["sum"]]
    best = sorted(free, key=lambda k: -rep["variants"][k]["sum"]["pct"])[:2]
    try:
        refs, f0s = hero_refs()
        D.log("высота героев", f0s)
    except Exception:
        traceback.print_exc()
        best = []
    NAT = CFG.get("natref") or {}
    for vk in best:
        rows, pieces = [], []
        vrefs = dict(refs)
        if NAT:   # «родной» образец героя (как у хинди 01.12): его же реплики этим голосом, высота и форманты к герою
            for who, F in NAT.items():
                mine = [srcs[vk][i] for i, w, _ in CFG["lines"] if w == who and i in srcs[vk]][:4]
                if who in f0s and mine:
                    pcs = [x for a in mine for x in (D.trim(D.change(a, f0=f0s[who], F=F)), D.silence(0.3))]
                    p = os.path.join(OUT, f"natref_{vk}_{G['slug'].get(who, who)}.wav")
                    D.save(np.concatenate(pcs), p)
                    vrefs[who] = p
        for i, who, text in CFG["lines"]:
            if i not in srcs[vk]:
                continue
            row = {"i": i, "who": who, "text": tl_g2p.plain(text)}
            try:
                s = srcs[vk][i]
                hero = G["heroes"].get(who, {})
                if hero.get("pre_all") and vrefs[who] == refs[who]:
                    s = D.change(s, f0=hero["pre_all"].get("f0", 0), F=hero["pre_all"].get("F", 1.0))
                raw = D.vc(s, vrefs[who])
                a, shift = D.match_pitch(raw, f0s[who], 1.5)
                a = D.trim(a)
                pieces.append(a)
                row.update(check(a, text), shift=shift)
            except Exception as e:
                traceback.print_exc()
                row["error"] = str(e)[:200]
            D.log("герои", vk, i, who, row.get("pct"), row.get("tl"), row.get("utmos"), "|", row.get("heard"))
            rows.append(row)
        if pieces:
            mp3(pieces, os.path.join(OUT, f"{vk}_geroi.mp3"))
        rep["geroi"][vk] = {"sum": summary(rows), "rows": rows}
        json.dump(rep, open(os.path.join(OUT, "report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # отчёт
    md = [f"# Язык {LANG} — проба {TAG} (сборка {CFG['build']}, {len(CFG['lines'])} реплик)", "",
          f"Понято — слова, которые распознаватель (faster-whisper large-v3-turbo, язык {LANG}) услышал как в тексте. "
          f"«Это {LANG}» — его уверенность в языке без подсказки (0–1) и сколько реплик он сам назвал этим языком "
          "(и сколько — малайским). UTMOS — естественность (живой диктор ≈ 4–4,5). kontrol_edge — голос Microsoft, только мерка.", "",
          f"| вариант | понято, % | это {LANG} | назвал {LANG} / ms | UTMOS |", "|---|---|---|---|---|"]
    for title, block in (("", rep["variants"]), (" → герои", rep["geroi"])):
        for vk, v in block.items():
            s = v["sum"]
            if s:
                md.append(f"| {vk}{title} | {s['pct']} | {s['tl']} | {s['tl_top']} / {s.get('ms_top', 0)} из {s['n']} | {s['utmos']} |")
    for title, block in (("Источник", rep["variants"]), ("Герои", rep["geroi"])):
        for vk, v in block.items():
            md += ["", f"## {title}: {vk}", ""]
            for r in v["rows"]:
                md.append(f"- {r['i']} {r['who']} — {r.get('pct')} % · {r.get('lang')} {r.get('tl')} (ms {r.get('ms')}) · {r.get('utmos')}  \n"
                          f"  текст: {r['text']}  \n  услышал: {r.get('heard') or r.get('error')}")
    md += ["", f"Время: {round((time.time() - t0) / 60, 1)} мин."]
    open(os.path.join(OUT, "report.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    D.log("готово", OUT)


def cpct(text, hyp):
    """Понято по буквам (без пробелов и знаков) — слияние слов («kakikutidak») не считается ошибкой."""
    import difflib
    a, b = "".join(_words(tl_g2p.plain(text))), "".join(_words(hyp or ""))
    return round(100 * difflib.SequenceMatcher(None, a, b).ratio(), 1) if a else 0.0


def main_pick():
    """Режим «лучшее на героях»: на каждую реплику — несколько кандидатов (голоса и дубли), каждый перекрашивается
    в героя по его «родному» образцу этого голоса, остаётся самый понятный (потом — больше уверенность в языке)."""
    t0 = time.time()
    refs, f0s = hero_refs()
    NAT = CFG.get("natref") or {}
    cands = {i: [] for i, _, _ in CFG["lines"]}     # i -> [(вариант, дубль, звук)]
    for vk, spec in VAR.items():
        D.log("источник", vk)
        for i, who, text in CFG["lines"]:
            for t in range(int(spec.get("takes", 1))):
                try:
                    cands[i].append((vk, t, D.trim(source(text, spec, who))))
                except Exception:
                    traceback.print_exc()
    # «родной» образец героя для каждого голоса: его реплики первым дублем со сдвигом высоты к герою
    nref = {}
    for vk in VAR:
        for who, F in NAT.items():
            mine = [a for i, w, _ in CFG["lines"] if w == who for (v, t, a) in cands[i] if v == vk and t == 0][:4]
            if who in f0s and mine:
                pcs = [x for a in mine for x in (D.trim(D.change(a, f0=f0s[who], F=F)), D.silence(0.3))]
                p = os.path.join(OUT, f"natref_{vk}_{G['slug'].get(who, who)}.wav")
                D.save(np.concatenate(pcs), p)
                nref[(vk, who)] = p
    rows, pieces, order = [], [], CFG.get("order") or list(VAR)
    for i, who, text in CFG["lines"]:
        tried, best = [], None
        cl = sorted(cands[i], key=lambda c: (order.index(c[0]) if c[0] in order else 99, c[1]))
        for vk, t, s in cl:
            try:
                ref = nref.get((vk, who), refs[who])
                raw = D.vc(s, ref)
                a, shift = D.match_pitch(raw, f0s[who], 1.5)
                a = D.trim(a)
                r = check(a, text)
                r["cpct"] = cpct(text, r["heard"])
                key = (r["pct"], r["cpct"], r["tl"] + r["ms"], r.get("utmos") or 0)
                tried.append(f"{vk}#{t + 1}: {r['pct']}/{r['cpct']} {r['lang']}")
                D.log("герой", i, who, vk, t + 1, r["pct"], r["cpct"], r["lang"], r["tl"], r["ms"], "|", r["heard"])
                if best is None or key > best[0]:
                    best = (key, vk, t, a, r)
                if r["pct"] >= 100 and r["tl"] + r["ms"] >= 0.75:
                    break
            except Exception:
                traceback.print_exc()
        if best is None:
            continue
        _, vk, t, a, r = best
        pieces.append(a)
        rows.append(dict(r, i=i, who=who, text=tl_g2p.plain(text), pick=f"{vk}#{t + 1}", tried=tried))
    mp3(pieces, os.path.join(OUT, "luchshee_geroi.mp3"))
    sm = summary(rows)
    sm["cpct"] = round(float(np.mean([r["cpct"] for r in rows])), 1) if rows else None
    rep = {"tag": TAG, "build": CFG["build"], "lang": LANG, "sum": sm, "rows": rows}
    json.dump(rep, open(os.path.join(OUT, "report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = [f"# Язык {LANG} — проба {TAG}: лучшее на героях (сборка {CFG['build']}, {len(rows)} реплик)", "",
          f"Понято по словам {sm.get('pct')} %, по буквам {sm.get('cpct')} %; «это {LANG}» {sm.get('tl')}; "
          f"назвал {LANG} — {sm.get('tl_top')}, малайским — {sm.get('ms_top')} из {sm.get('n')}; UTMOS {sm.get('utmos')}.", "",
          "Выбрано: " + ", ".join(f"{k} — {sum(r['pick'].startswith(k + '#') for r in rows)}" for k in VAR), ""]
    for r in rows:
        md.append(f"- {r['i']} {r['who']} — {r['pick']}: {r['pct']} % (буквы {r['cpct']}) · {r['lang']} {r['tl']} (ms {r['ms']}) · {r.get('utmos')}  \n"
                  f"  текст: {r['text']}  \n  услышал: {r['heard']}  \n  пробовал: {'; '.join(r['tried'])}")
    md += ["", f"Время: {round((time.time() - t0) / 60, 1)} мин."]
    open(os.path.join(OUT, "report.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    D.log("готово", OUT)


if __name__ == "__main__":
    main_pick() if CFG.get("pick") == "geroi" else main()
