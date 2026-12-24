"""Сборка роликов trend.py: python3 trend_asm.py out.mp4 events.json S E part1,part2,... [hold=45] [rev=2] [revskip=1] [text=...]
Части — out/<имя>/seg.mp4 (кадры по порядку от S) или папки с f_NNNN.jpg.
Ролик: кадры S..E вперёд, пауза hold кадров на последнем, затем (rev=k>0) обратный ход каждым k-м кадром до S.
Звук — trend_snd.py по events.json (кадр S — начало), на обратном ходу — «перемотка»; громкость −14 LUFS в два прохода."""
import glob
import json
import os
import shutil
import subprocess
import sys

out, evp, S, E, parts = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(",")
KW = dict(a.split("=", 1) for a in sys.argv[6:] if "=" in a)
HOLD = int(KW.get("hold", "45"))
REV = int(KW.get("rev", "0"))
TMP = "/tmp/tasm"
shutil.rmtree(TMP, ignore_errors=True)
os.makedirs(TMP + "/src")
os.makedirs(TMP + "/seq")
V709 = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
SC709 = "scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p"

# 1. все кадры S..E в один каталог (jpg q2)
fr = S
for p in parts:
    seg = os.path.join(p, "seg.mp4")
    if os.path.exists(seg):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", seg, "-q:v", "2", "-start_number", str(fr),
                        f"{TMP}/src/f_%04d.jpg"], check=True)
        n = len(glob.glob(f"{TMP}/src/f_*.jpg")) - (fr - S)
    else:
        fs = sorted(glob.glob(os.path.join(p, "f_*.jpg")))
        for f in fs:
            k = int(os.path.basename(f)[2:6])
            shutil.copy(f, f"{TMP}/src/f_{k:04d}.jpg")
        n = len(fs)
    fr += n
have = sorted(int(os.path.basename(f)[2:6]) for f in glob.glob(f"{TMP}/src/f_*.jpg"))
miss = [k for k in range(S, E + 1) if k not in have]
if miss:
    sys.exit(f"нет кадров: {miss[:20]}… всего {len(miss)}")

# 2. последовательность: вперёд, пауза, назад
seq = list(range(S, E + 1)) + [E] * HOLD
if REV:
    seq += list(range(E, S - 1, -REV))[1:]
for i, k in enumerate(seq):
    os.symlink(f"{TMP}/src/f_{k:04d}.jpg", f"{TMP}/seq/s_{i:05d}.jpg")
dur = len(seq) / 30.0

# 3. звук
args = ["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "trend_snd.py"), evp, f"{TMP}/a.wav", f"{dur:.3f}", f"start={S}"]
if REV:
    a = S + (E - S + 1) + HOLD
    args.append(f"rev={a}-{S + len(seq)}")
subprocess.run(args, check=True)

# 4. видео + звук, −14 LUFS
VF = SC709
if KW.get("text"):                                   # крупная надпись сверху в начале (text=…, tend=сек)
    FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    txt = KW["text"].replace(":", "\\:").replace("'", "\u2019")
    VF = (f"drawtext=fontfile={FONT}:text='{txt}':fontsize={KW.get('fs', '84')}:fontcolor=white:borderw=7:bordercolor=black@0.85:"
          f"x=(w-text_w)/2:y={KW.get('ty', '250')}:enable='lt(t,{KW.get('tend', '2.5')})'," + SC709)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", "30", "-i", f"{TMP}/seq/s_%05d.jpg", "-vf", VF, *V709,
                "-c:v", "libx264", "-preset", "slow", "-crf", "16", f"{TMP}/v.mp4"], check=True)
# редкие удары (мало событий) упираются в пик: сначала мягкий компрессор, потом громкость
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{TMP}/a.wav", "-af",
                "acompressor=threshold=-24dB:ratio=3:attack=3:release=120:makeup=1", f"{TMP}/a2.wav"], check=True)
os.replace(f"{TMP}/a2.wav", f"{TMP}/a.wav")
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{TMP}/a.wav", "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{TMP}/v.mp4", "-i", f"{TMP}/a.wav", "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-af", ln, "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
               check=True)
print(f"готово: {out}, {len(seq)} кадров, {dur:.1f} с")
