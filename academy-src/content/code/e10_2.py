# The year after the party. The traffic grows week by week, in week 30 a bridge is closed, in week 41 a clock runs wrong.
import numpy as np
def year(plan, gate=False, seed=102, W=52, back=6):
    r = np.random.default_rng(seed); bell = lambda n: np.sqrt(-2 * np.log(1 - r.random(n))) * np.cos(2 * np.pi * r.random(n)); X, Y, off, trained = [], [], [], 0
    fit = lambda S: np.polyfit(np.concatenate([X[s] for s in S]), np.concatenate([Y[s] for s in S]), 1); miss = lambda b, s: abs(np.polyval(b, X[s]) - Y[s]).mean()
    for w in range(-back, W):
        x = .5 + 6 * r.random(300); y = 8 + (4 + .035 * max(0, w)) * x + (7 if w >= 30 else 0) + 2.5 * bell(300); X.append(x); Y.append(y * (3 if w == 41 else 1))         # what the table says
        i = len(X) - 1
        if w == -1: b = fit(range(back)); start = miss(b, 0); continue
        if w < 0: continue
        off.append(abs(np.polyval(b, x) - y).mean()); seen = miss(b, i)                            # what the customers feel, and what the table shows
        if plan(w, seen, start):                                                                  # tonight a new one is trained, from the last weeks
            S = [s for s in range(i - back + 1, i + 1) if not gate or .5 < Y[s].mean() / np.median([Y[q].mean() for q in range(i - back + 1, i + 1)]) < 2]; new = fit(S); trained += 1
            if not gate or miss(new, S[-1]) < miss(b, S[-1]): b = new
    return np.array(off), trained, start
print(f"{'after the launch':44s}{'mean':>6s}{'worst week':>12s}{'week 52':>9s}{'trained':>9s}")
for name, plan, g in (("nobody looks", lambda w, o, s: False, 0), ("a new one every 13 weeks", lambda w, o, s: w % 13 == 12, 0), ("a new one every week", lambda w, o, s: True, 0), ("only when it is 25% worse than at the start", lambda w, o, s: o > 1.25 * s, 0), ("the same, but data and model are tested first", lambda w, o, s: o > 1.25 * s, 1)):
    o, n, s = year(plan, g); print(f"{name:44s}{o.mean():6.1f}{o.max():12.1f}{o[-1]:9.1f}{n:9d}")
print(f"\non the day of the party it was {s:.1f} minutes")
