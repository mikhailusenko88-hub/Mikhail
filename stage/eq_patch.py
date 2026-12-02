#!/usr/bin/env python3
"""Эквалайзер своего голоса в цепочку бота (02.12.2026): albina.py → _to_audio получает имя диктора и,
если у голоса в voices.json есть "eq" (полосы и дБ из подбора svoy_proba), ставит firequalizer перед обрезкой тишины.
  python eq_patch.py albina.py voices.json      — правит albina.py на месте (повторно не правит)"""
import json, sys

src, vj = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
import re
old = re.search(r"VOICE_EQ = \{.*?\n\}\n", s, re.S)    # 02.12: уже вписан — пересобрать из voices.json (раньше молча пропускал)
V = json.load(open(vj, encoding="utf-8"))["voices"]
eq = {}
for name, v in V.items():
    e, tempo = v.get("eq"), v.get("tempo")
    f = f"atempo={float(tempo):.4f}," if tempo else ""          # 02.12: голос читает спокойнее (rate medium), звук чуть ускоряется
    if e:
        ent = ";".join(f"entry({h:g},{d:g})" for h, d in zip(e["hz"], e["db"]))
        f += f"firequalizer=gain_entry='{ent}':zero_phase=on,"
    if f:
        eq[name] = f
if old:
    s = s[:old.start()] + "VOICE_EQ = " + json.dumps(eq, ensure_ascii=False, indent=1) + "\n" + s[old.end():]
    open(src, "w", encoding="utf-8").write(s)
    print("эквалайзер пересобран:", ", ".join(eq) or "нет голосов с eq"); sys.exit(0)
a1 = "def _to_audio(wav, path):\n"
a2 = '    af = ("silenceremove='
a3 = "            _to_audio(wav, path)\n"
assert s.count(a1) == 1 and s.count(a2) == 1 and s.count(a3) == 1, "albina.py не тот"
s = s.replace(a1, "VOICE_EQ = " + json.dumps(eq, ensure_ascii=False, indent=1) + "\n\n\ndef _to_audio(wav, path, spk=None):\n")
s = s.replace(a2, '    af = VOICE_EQ.get(spk, "") + ("silenceremove=')
s = s.replace(a3, "            _to_audio(wav, path, spk)\n")
open(src, "w", encoding="utf-8").write(s)
print("эквалайзер вписан:", ", ".join(eq) or "нет голосов с eq")
