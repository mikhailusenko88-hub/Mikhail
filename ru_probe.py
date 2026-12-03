#!/usr/bin/env python3
# Проба живых голосов для «Почему так?» (03.12.2026, Claude; Михаил: «веди его… очень хорошего уровня»).
# Нынешний голос — свой №4 (Silero v5_cis, «ru_n4d@low»). Кандидаты копируют ЕГО тембр по образцу (3 фразы, ~9 с):
#   qwen06 / qwen17 — Qwen3-TTS-12Hz-0.6B/1.7B-Base (Apache-2.0), клон голоса по образцу;
#   cbx            — Chatterbox Multilingual (MIT), язык ru, образец как audio_prompt.
#   python ru_probe.py <движок> <папка со звуком stage-voice> <выход>
import sys, os, json, subprocess, time, traceback
import numpy as np, soundfile as sf
eng, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
S = json.load(open(os.environ.get("PROBE_SET") or "ru_probe_set.json", encoding="utf-8"))   # ru_probe_fix.json — проба ударений в трудных словах
os.makedirs(f"{out}/v", exist_ok=True)

def mp3_to_wav(p, w, sr=24000):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ac", "1", "-ar", str(sr), w], check=True)

def save(arr, sr, key):
    w = f"{out}/v/{key}.wav"; sf.write(w, np.asarray(arr, dtype=np.float32), sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-ac", "1",
                    "-c:a", "libmp3lame", "-q:a", "2", f"{out}/v/{key}.mp3"], check=True)
    os.remove(w)

# образец: три фразы нынешнего голоса подряд с паузой 0,3 с
parts = []
for r in S["ref"]:
    w = f"/tmp/ref_{r['key']}.wav"; mp3_to_wav(f"{src}/v/{r['key']}.mp3", w)
    a, sr = sf.read(w); parts += [a, np.zeros(int(.3 * sr))]
ref = "/tmp/ref.wav"; sf.write(ref, np.concatenate(parts), 24000)
ref_text = " ".join(r["t"] for r in S["ref"])
idx, t0 = {}, time.time()

if eng == "base":
    import shutil
    for it in S["set"]:
        shutil.copy(f"{src}/v/{it['key']}.mp3", f"{out}/v/{it['key']}.mp3")
VOW = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
def accented(t, m):
    """ударение из разметки бота («+» перед ударной гласной) — знаком над гласной обычного текста: «зал+ив» → «зали́в»"""
    tw, mw = t.split(" "), m.split(" ")
    if len(tw) != len(mw):
        return t
    out = []
    for a, b in zip(tw, mw):
        if "+" in b and "ё" not in a.lower() and sum(c in VOW for c in a) >= 2:
            n = sum(c in VOW for c in b[:b.index("+")].replace("+", ""))
            k = -1
            for i, c in enumerate(a):
                if c in VOW:
                    k += 1
                    if k == n:
                        a = a[:i + 1] + "\u0301" + a[i + 1:]
                        break
        out.append(a)
    return " ".join(out)
if eng.startswith("qwen"):
    import torch
    from qwen_tts import Qwen3TTSModel
    import re as _re
    base_eng = _re.match(r"qwen(06|17)", eng).group(0)
    name = {"qwen06": "Qwen/Qwen3-TTS-12Hz-0.6B-Base", "qwen17": "Qwen/Qwen3-TTS-12Hz-1.7B-Base"}[base_eng]
    acc = eng.endswith("a")   # qwen17a — с ударениями знаком над гласной (03.12: ломает, не брать)
    seed = int(_re.search(r"s(\d+)", eng[len(base_eng):]).group(1)) if _re.search(r"s(\d+)", eng[len(base_eng):]) else None   # qwen17s2 — свой дубль
    gk = {"top_p": 0.7} if "p" in eng[len(base_eng):] else {}   # qwen17p — осторожнее выбор (top_p 0.7)
    torch.set_num_threads(os.cpu_count() or 4)
    m = Qwen3TTSModel.from_pretrained(name, device_map="cpu", dtype=torch.float32)
    prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=ref_text)
    ctx = "c" in eng[len(base_eng):]   # qwen17cs1 — 03.12: в образец добавлена эта же фраза нынешним голосом (верные ударения)
    for it in S["set"]:
        try:
            if ctx:
                ck = it.get("ctx_key") or it["key"]     # 03.12: подсказка — другая фраза нынешним голосом (с трудным словом)
                w = f"/tmp/ctx_{ck}.wav"; mp3_to_wav(f"{src}/v/{ck}.mp3", w)
                a0, _ = sf.read(ref); a1, _ = sf.read(w)
                sf.write("/tmp/ctx.wav", np.concatenate([a0, np.zeros(int(.3 * 24000)), a1]), 24000)
                prompt = m.create_voice_clone_prompt(ref_audio="/tmp/ctx.wav", ref_text=ref_text + " " + (it.get("ctx_t") or it["t"]))
            if seed is not None:
                torch.manual_seed(seed * 1000 + len(idx)); import random as _r; _r.seed(seed)
            try:
                wavs, sr = m.generate_voice_clone(text=it.get("say") or (accented(it["t"], it["m"]) if acc else it["t"]), language="Russian", voice_clone_prompt=prompt, **gk)
            except TypeError:
                wavs, sr = m.generate_voice_clone(text=it.get("say") or (accented(it["t"], it["m"]) if acc else it["t"]), language="Russian", voice_clone_prompt=prompt)
            save(wavs[0], sr, it["key"])
        except Exception:
            traceback.print_exc()
        print(eng, it["key"], round(time.time() - t0), "с", flush=True)
if eng == "cbx":
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
    m = M.from_pretrained(device="cpu")
    for it in S["set"]:
        try:
            w = m.generate(text=it["t"], language_id="ru", audio_prompt_path=ref, exaggeration=0.5, cfg_weight=0.5, temperature=0.8)
            save(w.squeeze().cpu().numpy(), m.sr, it["key"])
        except Exception:
            traceback.print_exc()
        print(eng, it["key"], round(time.time() - t0), "с", flush=True)

for it in S["set"]:
    if os.path.exists(f"{out}/v/{it['key']}.mp3"):
        idx[it["key"]] = {"t": it["t"], "m": it["m"]}
json.dump(idx, open(f"{out}/index.json", "w", encoding="utf-8"), ensure_ascii=False)
os.system(f"cp {ref} {out}/ref.wav")
print(eng, "готово", len(idx), "фраз за", round(time.time() - t0), "с")
