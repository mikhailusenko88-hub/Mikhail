"""Касания шаров по out/<физика>/pos.npz: кадр, где осколки шара начинают разлетаться (минус полкадра)."""
import json, sys
import numpy as np
d = sys.argv[1]
P = np.load(f"{d}/pos.npz")
pos = P["pos"].astype(np.float32)
c = json.load(open(f"{d}/centers.json"))
n = len(c["fimp"]); per = pos.shape[1] // n
out = []
for i in range(n):
    b = pos[:, i * per:(i + 1) * per, :]
    cen = b.mean(1)
    sp = np.linalg.norm(b - cen[:, None, :], axis=2).max(1)
    f0 = max(1, c["fr"][i])
    hit = next(f for f in range(f0 + 1, len(sp)) if abs(sp[f] - sp[f0]) > 0.001)
    pre = float(np.ptp(sp[f0:hit]))
    out.append(hit + 0.5)
    print(f"шар {i:2d} отпуск {c['fr'][i]:3d} нота {c['fimp'][i]:3d} касание {hit + 0.5:6.1f} разброс до удара {pre:.4f} {'!' if abs(hit + 0.5 - c['fimp'][i]) > 1.5 else ''}")
print(",".join(f"{v:g}" for v in out))
