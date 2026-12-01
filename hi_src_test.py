# Хинди: какой свободный голос-основа звучит естественнее и «по-индийски».
# Сравнение на одних и тех же репликах 42-й серии: Kokoro hf_alpha (нынешний) и AI4Bharat Indic Parler-TTS (Apache-2.0).
# Мерки: UTMOS (естественность), Whisper large-v3-turbo — понято по буквам и «уверенность, что это хинди» (без подсказки языка).
import json, os, sys, time, difflib, re, traceback
import numpy as np, soundfile as sf, torch

OUT = "out"
os.makedirs(OUT, exist_ok=True)
L = json.load(open("lines.json", encoding="utf-8"))
texts = [x["text"] for x in L]
log = open(os.path.join(OUT, "log.txt"), "w", encoding="utf-8")


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    log.write(s + "\n"); log.flush()


def resample(a, sr, to):
    if sr == to:
        return a.astype(np.float32)
    import librosa
    return librosa.resample(a.astype(np.float32), orig_sr=sr, target_sr=to)


VOICES = {}  # имя -> список (wav, sr)

# 1) Kokoro hf_alpha / hf_beta — как сейчас в дубляже
try:
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="h")
    for v in ("hf_alpha", "hf_beta"):
        outs = []
        for i, t in enumerate(texts):
            a = np.concatenate([np.asarray(x[2], dtype=np.float32) for x in pipe(t, voice=v)])
            sf.write(f"{OUT}/kokoro_{v}_{i:02d}.wav", a, 24000)
            outs.append((a, 24000))
        VOICES[f"kokoro_{v}"] = outs
        P("kokoro", v, "готово")
except Exception:
    P("KOKORO FAIL", traceback.format_exc()[-800:])

# 2) Indic Parler-TTS: сначала дообученная (может быть закрыта входом), потом открытая pretrained
DESCS = {
    "divya": "Divya speaks with a high pitch at a moderate pace in a clear, close-sounding environment. Her voice is expressive, cheerful and very clear.",
    "rohit": "Rohit speaks with a slightly high pitch at a moderate pace in a clear, close-sounding environment. His voice is expressive, cheerful and very clear.",
}
try:
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer
    model, repo = None, None
    for r in ("ai4bharat/indic-parler-tts", "ai4bharat/indic-parler-tts-pretrained"):
        try:
            model = ParlerTTSForConditionalGeneration.from_pretrained(r)
            repo = r
            break
        except Exception as e:
            P("PARLER нет доступа", r, str(e)[:300])
    if model is not None:
        P("PARLER модель", repo)
        tok = AutoTokenizer.from_pretrained(repo)
        dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
        sr = model.config.sampling_rate
        torch.manual_seed(0)
        for name, d in DESCS.items():
            outs = []
            di = dtok(d, return_tensors="pt")
            for i, t in enumerate(texts):
                t0 = time.time()
                pi = tok(t, return_tensors="pt")
                with torch.no_grad():
                    g = model.generate(input_ids=di.input_ids, attention_mask=di.attention_mask,
                                       prompt_input_ids=pi.input_ids, prompt_attention_mask=pi.attention_mask)
                a = g.cpu().numpy().squeeze().astype(np.float32)
                sf.write(f"{OUT}/parler_{name}_{i:02d}.wav", a, sr)
                outs.append((a, sr))
                P("parler", name, i, f"{len(a)/sr:.1f}с звука за {time.time()-t0:.0f}с")
            VOICES[f"parler_{name}" + ("" if repo.endswith("indic-parler-tts") else "_pre")] = outs
except Exception:
    P("PARLER FAIL", traceback.format_exc()[-1500:])

# 3) Мерки
utmos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
from faster_whisper import WhisperModel
wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")


def norm(s):
    s = s.replace("़", "").replace("ँ", "ं")
    return re.sub(r"[\s\.,!?;:।…\-—\"'()]", "", s)


res = {}
for name, outs in VOICES.items():
    m, c, lid = [], [], []
    for i, (a, sr) in enumerate(outs):
        a16 = resample(a, sr, 16000)
        with torch.no_grad():
            m.append(float(utmos(torch.from_numpy(a16).unsqueeze(0), 16000).item()))
        segs, info = wm.transcribe(a16, language="hi", beam_size=5)
        heard = "".join(s.text for s in segs)
        c.append(100 * difflib.SequenceMatcher(None, norm(texts[i]), norm(heard)).ratio())
        _, info2 = wm.transcribe(a16, beam_size=1)
        lid.append(float(info2.language_probability) if info2.language == "hi" else 0.0)
    res[name] = {"utmos": round(float(np.mean(m)), 2), "понято_по_буквам": round(float(np.mean(c)), 1),
                 "уверенность_хинди": round(float(np.mean(lid)), 2), "по_репликам_utmos": [round(x, 2) for x in m]}
    P(name, res[name]["utmos"], res[name]["понято_по_буквам"], res[name]["уверенность_хинди"])

json.dump(res, open(f"{OUT}/itog.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(f"{OUT}/itog.md", "w", encoding="utf-8") as f:
    f.write("# Хинди: голос-основа (42-я, 16 реплик)\n\n| голос | UTMOS | понято по буквам, % | уверенность «это хинди» |\n|---|---|---|---|\n")
    for k, v in res.items():
        f.write(f"| {k} | {v['utmos']} | {v['понято_по_буквам']} | {v['уверенность_хинди']} |\n")
# дорожка для сравнения на слух: одна реплика всеми голосами подряд
try:
    pieces = []
    for i in range(min(6, len(texts))):
        for name, outs in VOICES.items():
            a, sr = outs[i]
            a = resample(a, sr, 24000)
            pieces += [a / (np.max(np.abs(a)) + 1e-6) * 0.8, np.zeros(9600, np.float32)]
        pieces.append(np.zeros(19200, np.float32))
    sf.write(f"{OUT}/sravnenie.wav", np.concatenate(pieces), 24000)
except Exception:
    P("WAV FAIL", traceback.format_exc()[-500:])
