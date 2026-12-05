"""Длина индонезийского перевода против русского (по слогам).
python3 perevod/src/id_dlina.py <сборка>  → в среднем (норма ≤ 1,17; 46b — 1,14, понято 93 %) и список «Сократить»:
реплики, где слогов в 1,3+ раза больше русского и на 3+ слога больше. Chatterbox-индонезийский читает
не быстрее русского голоса, длинную реплику приходится ускорять — разборчивость падает."""
import json, re, sys
b = sys.argv[1]
d = json.load(open(f"perevod/{b}.json", encoding="utf-8"))
ru, tr, who = d["ru"], d["id"], d.get("who", {})
syl_ru = lambda t: len(re.findall(r"[аеёиоуыэюя]", t.lower()))
def syl_id(t):
    t = re.sub(r"(ai|au|oi)(?=\W|$)", "a", t.lower())       # конечные дифтонги — один слог
    return len(re.findall(r"[aeiouéè]", t))
a = sum(syl_ru(r) for r in ru.values()); s = sum(syl_id(tr[k]) for k in ru)
print(f"{b}: слогов id/ru в среднем {s / a:.2f} (норма ≤ 1,17)")
bad = []
for k, r in ru.items():
    x, y = syl_ru(r), syl_id(tr[k])
    if x and y / x > 1.3 and y - x >= 3:
        bad.append((y / x, k))
if bad:
    print("Сократить:")
    for q, k in sorted(bad, reverse=True):
        print(f"  {k} ({who.get(k, '')}) ×{q:.2f} | {ru[k]} | {tr[k]}")
