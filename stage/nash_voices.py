#!/usr/bin/env python3
"""Свои голоса «ничьи» (12.11.2026) для модели Silero v5 CIS: ru_nash1 (спокойный), ru_nash2 (живее), ru_nash3 (моложе).
Голос — смесь отпечатков нескольких мужских дикторов той же модели (лицензия MIT), подогнанная по силе к обычному диктору.
Отпечатки лежат в voices.json (три таблицы: длительности, высоты, основная). Вписываются на место дикторов-двойников
на других языках (bak_/tat_/erz_…), которые бот не использует, и получают свои имена.

  import nash_voices; nash_voices.apply(model, "voices.json")   — после загрузки модели (torch.package)
"""
import json

# места для своих голосов: дикторы-двойники на других языках (ru_-версии остаются как были)
# подобраны с близким размахом высоты (mean_std_coef 3,62 / 3,74 / 3,29 при наших 3,64 / 3,77 / 3,29) — если поправить его не выйдет
SLOTS = ["bak_miyau", "kat_vika", "ukr_igor",
         "mdf_oksana", "hye_zara", "ukr_roman"]
SPARE = ["erz_alexandr", "chv_ekaterina", "aze_gamat"]   # 02.12.2026: если место из SLOTS занял голос со своим "slot"   # 25.11.2026: ru_svoy1, ru_manera1, ru_manera2 (размах высоты 5,20 / 5,30 / 3,98 при наших 5,14 / 5,14 / 3,93)


def _close(a, b, tol=1e-4):
    return len(a) == len(b) and max(abs(float(x) - float(y)) for x, y in zip(a, b)) < tol


def apply(model, path, log=print):
    import torch
    V = json.load(open(path, encoding="utf-8"))
    pack = model.packages[0]
    jm = pack.models[0]
    ids = pack.speaker_to_ids[0]
    a = ids["ru_albina"]
    tables = {
        "dp.spe.weight": jm.dur_predictor.dur_pred.speaker_embedding.weight,
        "pp.spe.weight": jm.pitch_predictor.pitch_pred.speaker_embedding.weight,
        "spe.weight": jm.tacotron.speaker_embedding.weight,
    }
    fp = V["fingerprint"]["ru_albina"]
    for n, t in tables.items():      # та ли это модель: строка Альбины совпадает с телефонной
        if not _close(t[a].tolist(), fp[n]):
            raise RuntimeError(f"таблица {n} не совпадает с отпечатком Альбины — другая модель")
    coef = getattr(jm, "mean_std_coef", None)
    names = []
    with torch.no_grad():
        fixed = {v["slot"] for v in V["voices"].values() if v.get("slot")}      # 02.12: голос со своим местом (ru_n4 — место, где его мерили)
        order, spare = iter(SLOTS), iter([s for s in SPARE if s not in fixed])
        for name, v in V["voices"].items():
            slot = v.get("slot") or next(order)      # прочие — по-старому, по порядку SLOTS (ru_nash3 остаётся на ukr_igor)
            if not v.get("slot") and slot in fixed:  # место занято голосом со своим местом — этому запасное
                slot = next(spare)
            sid = ids[slot]
            for n, t in tables.items():
                t[sid].copy_(torch.tensor(v["rows"][n], dtype=t.dtype))
            if coef is not None:
                try:
                    coef[sid] = v["coef"]
                except Exception as e:      # высота «high/low» в SSML без поправки — почти так же
                    log(f"свои голоса: высоту для {name} не поправил ({e})")
            names.append((name, slot))
    # модель сверяет имя диктора со своим списком — своё имя подменяем на место, куда вписан голос
    alias = dict(names)
    orig = model.apply_tts
    if not getattr(orig, "_nash", False):
        def apply_tts(*a, **k):
            if k.get("speaker") in alias:
                k["speaker"] = alias[k["speaker"]]
            return orig(*a, **k)
        apply_tts._nash = True
        model.apply_tts = apply_tts
    log("свои голоса подключены: " + ", ".join(f"{n} (на месте {s})" for n, s in names))
    return [n for n, _ in names]
