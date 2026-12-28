# Give the same work to a stranger. What does he get?
import numpy as np, pandas as pd
finger8 = lambda x: hashlib.sha1(repr(x).encode()).hexdigest()[:8]
ages = np.array([31, 38, 45, 27, 52, 29.])
print("the same word, two libraries:")
print(f"   numpy  std = {np.std(ages):.4f}\n   pandas std = {pd.Series(ages).std():.4f}")

v = np.random.default_rng(1).normal(size=1000) * 1e6
def add(values):
    total = 0.0
    for x in values: total += x
    return total
a, b = add(v.tolist()), add(sorted(v.tolist()))
print("the same numbers, added in another order:")
print(f"   fingerprints {finger8(a)} and {finger8(b)}, rounded to 3 places {finger8(round(a, 3))} and {finger8(round(b, 3))}")

def result(seed=None):                                          # a small simulation: does the older half walk slower?
    r = np.random.default_rng(seed); return round(float(r.normal(.3, 1, 50).mean()), 3)
print("a simulation, run three times:")
print("   without a seed: all three the same?", len({result() for _ in range(3)}) == 1)
print("   with seed 8:    all three the same?", len({result(8) for _ in range(3)}) == 1)

print("chance that a program still runs, if each package breaks something with 3% a year:")
for k in (5, 20, 60): print(f"   {k:2d} packages: after 1 year {.97**k:4.0%}, after 5 years {.97**(5 * k):4.0%}")
