#!/usr/bin/env python3
# Генератор пробной озвучки по gen.txt. Строка: имя | голос | текст для озвучки | эталонный текст (необязательно)
# Голос: silero:kseniya (aidar, baya, eugene, xenia — модель v5_6_ru) или edge:ru-RU-DmitryNeural
# В тексте ударение можно ставить «+» перед гласной (зв+ёзды). Для edge «+» превращается в знак ударения.
import asyncio, hashlib, os, re, subprocess, time, urllib.request, wave
import numpy as np

os.makedirs("in", exist_ok=True); os.makedirs("models", exist_ok=True)
VOW = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
_silero = {}

def silero_model(mid="v5_6_ru"):
    if mid not in _silero:
        import torch
        f = f"models/{mid}.pt"
        if not os.path.exists(f):
            urllib.request.urlretrieve(f"https://models.silero.ai/models/tts/ru/{mid}.pt", f)
        m = torch.package.PackageImporter(f).load_pickle("tts_models", "model"); m.to("cpu")
        torch.set_num_threads(2)
        _silero[mid] = m
    return _silero[mid]

def save_wav(x, path, sr=48000):
    x = (np.asarray(x) * 32767).clip(-32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())

def plus_to_acute(t):
    return re.sub(r"\+([" + VOW + "])", lambda m: m.group(1) + "́", t)

def check_marks(name, text):
    """Сверяет ручные «+» со словарём ruaccent — чтобы ошибка разметки не ушла в озвучку незамеченной."""
    if "+" not in text:
        return
    import voice_check as vc
    mine = vc.tokenize(text)
    plain = text.replace("+", "")
    ref = vc.tokenize(plain)
    vc.accentize(plain, ref)
    bad = []
    if len(mine) == len(ref):
        for a, b in zip(mine, ref):
            if len(a["vows"]) >= 2 and "+" in a["raw"] and b["exp"] is not None and a["exp"] != b["exp"]:
                bad.append(f"{vc.mark(a['w'], a['exp'])} — по словарю {vc.mark(b['w'], b['exp'])}")
    open(f"in/{name}.marks_check", "w", encoding="utf-8").write(("\n".join(bad) or "ok") + "\n")
    print("метки", name, bad or "ok")


def qrise(path, st=8.0, win=0.35, fall=0.0, peak=1.0, stretch=1.0):
    """Вопросительная мелодия (Praat, PSOLA — тембр не меняется). В последние win секунд звучащей речи
    высота взлетает до st полутонов над средней высотой фразы (вершина — на доле peak окна),
    потом опускается на fall полутонов (русский вопрос: подъём на ударном слоге и спад после него).
    stretch — во сколько раз растянуть этот кусок (ударный слог чуть тянется)."""
    import parselmouth
    from parselmouth.praat import call
    snd = parselmouth.Sound(path)
    pitch = snd.to_pitch(time_step=0.01, pitch_floor=75, pitch_ceiling=600)
    f = pitch.selected_array["frequency"]
    voiced = [(t, v) for t, v in zip(pitch.xs(), f) if v > 0]
    if len(voiced) < 5:
        return
    base = float(np.median([v for _, v in voiced]))
    t_end = voiced[-1][0]
    t0 = t_end - win
    manip = call(snd, "To Manipulation", 0.01, 75, 600)
    tier = call(manip, "Extract pitch tier")
    new = call("Create PitchTier", "q", snd.xmin, snd.xmax)

    def sm(x):
        x = min(1.0, max(0.0, x))
        return x * x * (3 - 2 * x)

    n = call(tier, "Get number of points")
    for i in range(1, n + 1):
        t = call(tier, "Get time from index", i)
        v = call(tier, "Get value at index", i)
        if t >= t0:
            r = (t - t0) / max(win, 1e-3)
            if r <= peak:
                st_ = st * sm(r / max(peak, 1e-3))
                v = max(v, base * 2 ** (st_ / 12))
            else:
                st_ = st - fall * sm((r - peak) / max(1 - peak, 1e-3))
                v = base * 2 ** (st_ / 12)
        call(new, "Add point", t, v)
    call([manip, new], "Replace pitch tier")
    if abs(stretch - 1.0) > 0.01:
        dur = call("Create DurationTier", "d", snd.xmin, snd.xmax)
        call(dur, "Add point", max(snd.xmin, t0 - 0.02), 1.0)
        call(dur, "Add point", t0 + 0.03, stretch)
        call(dur, "Add point", t_end, stretch)
        call(dur, "Add point", min(snd.xmax, t_end + 0.03), 1.0)
        call([manip, dur], "Replace duration tier")
    out = call(manip, "Get resynthesis (overlap-add)")
    out.save(path, "WAV")


def _contour(path, shape):
    """Общая часть: Praat-манипуляция, новая высота f0 = shape(t, v, base, t_start, t_end) для каждой точки."""
    import parselmouth
    from parselmouth.praat import call
    snd = parselmouth.Sound(path)
    pitch = snd.to_pitch(time_step=0.01, pitch_floor=75, pitch_ceiling=600)
    f = pitch.selected_array["frequency"]
    voiced = [(t, v) for t, v in zip(pitch.xs(), f) if v > 0]
    if len(voiced) < 5:
        return
    base = float(np.median([v for _, v in voiced]))
    ts, te = voiced[0][0], voiced[-1][0]
    manip = call(snd, "To Manipulation", 0.01, 75, 600)
    tier = call(manip, "Extract pitch tier")
    new = call("Create PitchTier", "q", snd.xmin, snd.xmax)
    for i in range(1, call(tier, "Get number of points") + 1):
        t = call(tier, "Get time from index", i)
        v = call(tier, "Get value at index", i)
        call(new, "Add point", t, shape(t, v, base, ts, te))
    call([manip, new], "Replace pitch tier")
    call(manip, "Get resynthesis (overlap-add)").save(path, "WAV")


def qtpl(path, tpl="q_template.json", scale=1.0):
    """Мелодия целиком по шаблону (снят с живого голоса): полутоны от средней высоты по доле звучащей речи."""
    import json as _j
    d = _j.load(open(tpl, encoding="utf-8"))
    xs, ys = np.array(d["x"]), np.array(d["st"]) * scale

    def shape(t, v, base, ts, te):
        r = (t - ts) / max(te - ts, 1e-3)
        return base * 2 ** (float(np.interp(r, xs, ys)) / 12)
    _contour(path, shape)


def qvrise(path, low=-3.0, high=6.5, win=0.32, pre=0.14):
    """Русский вопрос по живому образцу: перед последним словом голос проваливается (low),
    затем взлетает до high полутонов к самому концу (win секунд), без спада. Остальное не трогаем."""
    def sm(x):
        x = min(1.0, max(0.0, x))
        return x * x * (3 - 2 * x)

    def shape(t, v, base, ts, te):
        a = te - win          # начало взлёта
        if t < a - pre:
            return v
        if t < a:              # спуск в провал
            k = sm((t - (a - pre)) / pre)
            cur = 12 * np.log2(max(v, 1) / base)
            return base * 2 ** ((cur + (low - cur) * k) / 12)
        return base * 2 ** ((low + (high - low) * sm((t - a) / win)) / 12)
    _contour(path, shape)

def main():
    for line in open("gen.txt", encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 3:
            print("пропуск (мало полей):", line); continue
        name, voice, text = parts[:3]
        sh = os.environ.get("SHARD")   # «i/N»: только своя доля (как в voice_check.py)
        if sh and int(hashlib.md5(name.encode()).hexdigest(), 16) % int(sh.split("/")[1]) != int(sh.split("/")[0]):
            continue
        ref = parts[3] if len(parts) > 3 and parts[3] else text
        h = hashlib.md5(line.encode()).hexdigest()
        if os.path.exists(f"in/{name}.gen") and open(f"in/{name}.gen").read().strip() == h:
            print("уже есть:", name); continue
        try:
            check_marks(name, text)
        except Exception as e:
            print("проверка меток не удалась", repr(e))
        eng, _, spk = voice.partition(":")
        try:
            if eng == "silero":
                m = silero_model()
                try:
                    a = m.apply_tts(text=text, speaker=spk, sample_rate=48000, put_accent=True, put_yo=True)
                except TypeError:
                    a = m.apply_tts(text=text, speaker=spk, sample_rate=48000)
                save_wav(a.numpy() if hasattr(a, "numpy") else a, f"in/{name}.wav")
            elif eng == "silero_cis":
                # свободная (MIT) модель без авторасстановки ударений — недостающие ставим через ruaccent
                # голос можно уточнить: silero_cis:ru_albina@slow,low  (темп: x-slow/slow/medium/fast, тон: x-low/low/high)
                import voice_check as vc
                spk, _, opts = spk.partition("@")
                if "ssml" in opts.split(","):
                    # готовая разметка: текст уже с «+» и тегами <prosody> (пробы интонации бота «Почему так?»)
                    m = silero_model("v5_cis_base")
                    body = text if text.startswith("<speak>") else "<speak>" + text + "</speak>"
                    open(f"in/{name}.marked", "w", encoding="utf-8").write(body + "\n")
                    a = m.apply_tts(ssml_text=body, speaker=spk, sample_rate=48000)
                    save_wav(a.numpy() if hasattr(a, "numpy") else a, f"in/{name}.wav")
                    text = ""
                ws = vc.tokenize(text) if text else []
                if ws:
                    vc.accentize(text, ws)
                out = []
                for w in ws:
                    e = w["exp"]
                    if len(w["vows"]) >= 2 and e is not None:
                        k = -1; t2 = ""
                        for c in w["w"]:
                            if c in vc.VOW:
                                k += 1
                                if k == e:
                                    t2 += "+"
                            t2 += c
                        out.append(t2 + w["punct"])
                    else:
                        out.append(w["w"] + w["punct"])
                marked = " ".join(out)
                if not ws:
                    pass
                else:
                    open(f"in/{name}.marked", "w", encoding="utf-8").write(marked + "\n")
                m = silero_model("v5_cis_base")
                if not ws:
                    pass
                elif opts:
                    rate = next((o for o in opts.split(",") if o in ("x-slow", "slow", "medium", "fast", "x-fast")), "medium")
                # «soft» — только обработка звука, на синтез не влияет
                    pitch = next((o for o in opts.split(",") if o in ("x-low", "low", "medium", "high", "x-high")), "medium")
                    ssml = f'<speak><prosody rate="{rate}" pitch="{pitch}">{marked}</prosody></speak>'
                    a = m.apply_tts(ssml_text=ssml, speaker=spk, sample_rate=48000)
                else:
                    a = m.apply_tts(text=marked, speaker=spk, sample_rate=48000)
                save_wav(a.numpy() if hasattr(a, "numpy") else a, f"in/{name}.wav")
                # мелодия вопроса (Praat) — после записи файла, иначе её затирает (так было 08.11)
                # rise9w300f4p60s125: +9 полутонов, окно 300 мс, спад 4 после вершины на 60% окна, растяжение 1,25
                rq = next((re.match(r"rise(\d+)(?:w(\d+))?(?:f(\d+))?(?:p(\d+))?(?:s(\d+))?$", o)
                           for o in opts.split(",") if o.startswith("rise")), None)
                if rq:
                    qrise(f"in/{name}.wav", float(rq.group(1)), int(rq.group(2) or 350) / 1000,
                          float(rq.group(3) or 0), int(rq.group(4) or 100) / 100, int(rq.group(5) or 100) / 100)
                if "tpl" in opts.split(","):
                    qtpl(f"in/{name}.wav")
                vr = next((re.match(r"vrise(?:w(\d+))?(?:h(\d+))?$", o) for o in opts.split(",") if o.startswith("vrise")), None)
                if vr:
                    qvrise(f"in/{name}.wav", win=int(vr.group(1) or 320) / 1000, high=float(vr.group(2) or 65) / 10)
                if "soft" in opts.split(","):
                    # мягкий тон: теплее, без резкости и шипящих, ровная громкость (без сдвига высоты)
                    af = ("highpass=f=70,bass=g=2.5:f=160:w=0.7,equalizer=f=3200:t=q:w=1.0:g=-2.5,deesser=i=0.35,"
                          "acompressor=threshold=-22dB:ratio=2.2:attack=12:release=220:makeup=1.5,"
                          "aecho=0.85:0.6:28|47:0.08|0.05,loudnorm=I=-16:TP=-1.5:LRA=9")
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"in/{name}.wav", "-af", af, "-ar", "48000",
                                    "-ac", "1", f"in/{name}.tmp.wav"], check=True)
                    os.replace(f"in/{name}.tmp.wav", f"in/{name}.wav")
            elif eng == "silero_random":
                # новый, случайно придуманный голос (Silero v4); сохраняется в voices/, чтобы потом звучать так же
                import torch
                m = silero_model("v4_ru")
                os.makedirs("voices", exist_ok=True)
                vp = f"voices/random_{spk}.pt"
                if os.path.exists(vp):
                    a = m.apply_tts(text=text, voice_path=vp, sample_rate=48000, put_accent=True, put_yo=True)
                else:
                    torch.manual_seed(int(spk))
                    a = m.apply_tts(text=text, speaker="random", sample_rate=48000, put_accent=True, put_yo=True)
                    m.save_random_voice(vp)
                save_wav(a.numpy() if hasattr(a, "numpy") else a, f"in/{name}.wav")
            elif eng == "morph":
                # morph:<голос Silero>:<сдвиг формант>:<средняя высота, Гц> — новый тембр из готового голоса (Praat «Change gender»)
                import parselmouth
                from parselmouth.praat import call
                src, fs, pm = spk.split(":")
                m = silero_model()
                a = m.apply_tts(text=text, speaker=src, sample_rate=48000, put_accent=True, put_yo=True)
                x = (a.numpy() if hasattr(a, "numpy") else np.asarray(a)).astype(np.float64)
                snd = parselmouth.Sound(x, 48000)
                out = call(snd, "Change gender", 75, 600, float(fs), float(pm), 1.0, 1.0)
                save_wav(out.values[0], f"in/{name}.wav")
            elif eng == "edge":
                import edge_tts
                for att in range(5):   # edge-tts иногда отдаёт пустой ответ — повторить с паузой
                    try:
                        asyncio.run(edge_tts.Communicate(plus_to_acute(text), spk).save(f"in/{name}.mp3"))
                        if os.path.getsize(f"in/{name}.mp3") > 1000:
                            break
                    except Exception as e:
                        print("edge повтор", name, att + 1, repr(e))
                    time.sleep(4 * (att + 1))
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"in/{name}.mp3", f"in/{name}.wav"], check=True)
                os.remove(f"in/{name}.mp3")
            else:
                print("неизвестный движок:", voice); continue
            open(f"in/{name}.txt", "w", encoding="utf-8").write(ref + "\n")
            open(f"in/{name}.voice", "w", encoding="utf-8").write(voice + "\n")
            open(f"in/{name}.gen", "w").write(h + "\n")
            print("готово:", name)
        except Exception as e:
            print("ошибка", name, repr(e))

if __name__ == "__main__":
    main()
