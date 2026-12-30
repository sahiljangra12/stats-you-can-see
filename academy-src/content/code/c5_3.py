# Sixty parts of a program. An arrow means: this one uses that one. If one changes, who may have to change as well?
import numpy as np
def reach(U): R = (U | np.eye(len(U), dtype=bool)); [R := (R.astype(int) @ R.astype(int)) > 0 for _ in range(6)]; return R
def build(kind, n=60, k=2, seed=53):
    r = np.random.default_rng(seed); U = np.zeros((n, n), bool)
    for i in range(n):
        for _ in range(k):
            g = i // 10
            if kind == "everybody uses everybody": j = int(r.random() * n)
            elif kind == "only downwards, never up": j = int(r.random() * max(1, i))
            else: j = g * 10 + int(r.random() * max(1, i - g * 10)) if r.random() < .6 or g == 0 else (int(r.random() * g)) * 10      # six rooms. From outside one only gets to the counter, part 0 of each room
            if j != i: U[i, j] = True
    return U
print(f"{'arrangement':34s}{'arrows':>8s}{'a change reaches, on average':>30s}{'at worst':>10s}{'in circles':>12s}")
for kind in ("everybody uses everybody", "only downwards, never up", "six rooms, each with a counter"): U = build(kind); R = reach(U); w = R.sum(0); print(f"{kind:34s}{U.sum():8d}{w.mean():24.1f} parts{w.max():10d}{((R & R.T).sum(1) > 1).sum():12d}")
print("\none more arrow for each part, everybody uses everybody:"); print("  arrows for each part  ", *[f"{k:5d}" for k in (1, 2, 3, 4)]); print("  a change reaches      ", *[f"{np.mean([reach(build('everybody uses everybody', k=k, seed=s)).mean() for s in range(8)]):5.0%}" for k in (1, 2, 3, 4)])
