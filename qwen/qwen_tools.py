#!/usr/bin/env python3
"""Инструменты к живому голосу «Почему так?» (05.12.2026).

Михаил 05.12 на слух: «красили» — неправильное ударение, и у дубля a1, и у a3, хотя анализатор у a3 ставил ✓.
Анализатор выбирает ударный слог по баллам S (длина, громкость, высота гласных). У нынешнего голоса (Silero со своими
метками, ударение верное) у «красили» перевес ударного слога 3,3 балла, у плохих дублей Qwen — 0,1–0,5: слоги почти
равны, и ухо слышит ударение не там. Поэтому сравнивать надо не «совпал ли слог», а перевес — с нынешним голосом.

  python qwen/qwen_tools.py scan <папка озвучки> <i/n> <выход.json>
      все фразы живого голоса (qwen.json: use q/pin): готовый v/ и нынешний b/ — баллы слогов каждого слова;
  python qwen/qwen_tools.py proba <spec.json> <папка озвучки> <выход>
      дубли одной фразы разными способами (spec: {"key": …, "ref": N, "ctx": N}) → mp3 + проверка.
"""
import json
import os
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qwen_farm as F  # noqa: E402


def scan(voice_dir, shard, out_path):
    vd = Path(voice_dir)
    qj, index = F.rj(vd / "qwen.json", {}), F.rj(vd / "index.json", {})
    i, n = (int(x) for x in shard.split("/"))
    keys = [k for k, e in qj.items() if e.get("use") in ("q", "pin") and (vd / "b" / f"{k}.mp3").exists()
            and (vd / "v" / f"{k}.mp3").exists() and int(k[:8], 16) % n == i]
    d = Path(out_path).resolve().parent / f"scan_{i}"
    (d / "v").mkdir(parents=True, exist_ok=True)
    idx = {}
    for k in keys:
        t = F.qtext(index.get(k, {}).get("t") or "")
        m = index.get(k, {}).get("m") or t
        shutil.copyfile(vd / "v" / f"{k}.mp3", d / "v" / f"{k}__q.mp3")
        shutil.copyfile(vd / "b" / f"{k}.mp3", d / "v" / f"{k}__b.mp3")
        idx[f"{k}__q"] = idx[f"{k}__b"] = {"t": t, "m": m}
    res = F.check(d, idx) if idx else {}
    out = {}
    for k in keys:
        q, b = res.get(f"{k}__q") or {}, res.get(f"{k}__b") or {}
        out[k] = {"t": index.get(k, {}).get("t"), "use": qj[k].get("use"),
                  "q": {"heard": q.get("heard"), "utmos": q.get("utmos"), "words": q.get("words")},
                  "b": {"heard": b.get("heard"), "utmos": b.get("utmos"), "words": b.get("words")}}
    F.wj(out_path, out)
    print("фраз", len(out))


def proba(spec_path, voice_dir, out_dir):
    import numpy as np
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel

    spec = F.rj(spec_path, {})
    vd, out = Path(voice_dir), Path(out_dir).resolve()
    (out / "raw").mkdir(parents=True, exist_ok=True)
    (out / "v").mkdir(parents=True, exist_ok=True)
    index = F.rj(vd / "index.json", {})
    ref_text = F.rj(HERE / "ref.json", {})["text"]
    torch.set_num_threads(os.cpu_count() or 4)
    m = Qwen3TTSModel.from_pretrained(F.MODEL, device_map="cpu", dtype=torch.float32)
    prompt0 = m.create_voice_clone_prompt(ref_audio=str(HERE / "ref.wav"), ref_text=ref_text)
    a_ref, sr_ref = sf.read(str(HERE / "ref.wav"))
    idx = {}
    for item in spec.get("items", []):
        k = item["key"]
        t = F.qtext(index[k]["t"])
        mk = index[k].get("m") or t
        base = vd / ("b" if (vd / "b" / f"{k}.mp3").exists() else "v") / f"{k}.mp3"
        shutil.copyfile(base, out / "v" / f"{k}__base.mp3")
        idx[f"{k}__base"] = {"t": t, "m": mk}
        w = out / "raw" / "basectx.wav"
        F.ff("-i", str(base), "-ac", "1", "-ar", str(sr_ref), str(w))
        a1, _ = sf.read(str(w))
        sf.write(str(out / "raw" / "ctx.wav"), np.concatenate([a_ref, np.zeros(int(.3 * sr_ref)), a1]), sr_ref)
        pctx = m.create_voice_clone_prompt(ref_audio=str(out / "raw" / "ctx.wav"), ref_text=ref_text + " " + t)
        for tag, pr, nt in (("r", prompt0, item.get("ref", 0)), ("c", pctx, item.get("ctx", 0))):
            for j in range(nt):
                name = f"{k}__{tag}{j}"
                torch.manual_seed(1000 + 37 * j + (500 if tag == "c" else 0))
                wavs, sr = m.generate_voice_clone(text=t, language="Russian", voice_clone_prompt=pr)
                sf.write(str(out / "raw" / f"{name}.wav"), np.asarray(wavs[0], dtype=np.float32), sr)
                F.final_mp3(out / "raw" / f"{name}.wav", base, out / "v" / f"{name}.mp3")
                idx[name] = {"t": t, "m": mk}
                print(name, flush=True)
    res = F.check(out, idx)
    F.wj(out / "check.json", res)
    shutil.rmtree(out / "raw", ignore_errors=True)
    print("готово", len(res))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "scan":
        scan(a[1], a[2], a[3])
    elif a and a[0] == "proba":
        proba(a[1], a[2], a[3])
    else:
        print(__doc__)
        sys.exit(2)
