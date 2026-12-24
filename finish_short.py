"""Довести ролик до выкладки: надпись-крючок в начале (необязательно) и громкость −14 LUFS в два прохода.
python3 finish_short.py in.mp4 out.mp4 [text=…] [tend=2.4] [fs=78] [ty=230]"""
import json
import os
import subprocess
import sys
import tempfile

src, out = sys.argv[1], sys.argv[2]
KW = dict(a.split("=", 1) for a in sys.argv[3:] if "=" in a)
tmp = tempfile.mkdtemp(prefix="fin_")
SC709 = "scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p"
V709 = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
vid = src
if KW.get("text"):
    tf = os.path.join(tmp, "t.txt")
    open(tf, "w").write(KW["text"])
    font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    vf = (f"drawtext=fontfile={font}:textfile={tf}:fontsize={KW.get('fs', '78')}:fontcolor=white:borderw=7:"
          f"bordercolor=black@0.85:x=(w-text_w)/2:y={KW.get('ty', '230')}:enable=lt(t\\,{KW.get('tend', '2.4')}),{SC709}")
    vid = os.path.join(tmp, "v.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, *V709, "-c:v", "libx264", "-preset", "slow", "-crf", "16",
                    "-an", vid], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", ln,
                "-ar", "44100", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
print("готово", out, [l.strip() for l in r.splitlines() if l.strip().startswith("I:")][-1:])
