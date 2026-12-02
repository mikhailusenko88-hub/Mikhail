#!/usr/bin/env python3
"""Имена своих голосов из voices.json — в список дикторов службы голоса (02.12.2026).
server.py молча заменяет незнакомого диктора на ru_albina (строка `speaker if speaker in SPEAKERS else "ru_albina"`),
поэтому голос, которого нет в SPEAKERS, звучит Альбиной. Запуск после patch_server.py:
  python speakers_patch.py /opt/multik-tts/server.py voices.json"""
import json, sys

src, vj = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
names = sorted(json.load(open(vj, encoding="utf-8"))["voices"])
line = "SPEAKERS |= {" + ", ".join(f'"{n}"' for n in names) + "}  # speakers_patch: все голоса voices.json\n"
if "speakers_patch:" in s:
    print("уже вписано"); sys.exit(0)
a = 'RATES = {"x-slow", "slow", "medium", "fast", "x-fast"}'
assert s.count(a) == 1, "server.py не тот"
s = s.replace(a, line + a)
open(src, "w", encoding="utf-8").write(s)
print("дикторы добавлены:", ", ".join(names))
