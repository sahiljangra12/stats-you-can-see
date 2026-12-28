# 1,000 ideas. 100 of them are true, 900 are not. Each one is tested once.
from statistics import NormalDist
print(f"twenty useless ideas: at least one looks useful in {1 - .95**20:.0%} of the cases")
r = np.random.default_rng(5)
m, true = 1000, np.arange(1000) < 100
z = r.normal(size=m) + 3.0 * true                               # a true idea shifts the result by three standard errors
cdf = np.vectorize(NormalDist().cdf)
p = 2 * (1 - cdf(np.abs(z)))

def step_up(p, q=.05):                                          # Benjamini and Hochberg, 1995
    o = np.argsort(p); ok = p[o] <= q * np.arange(1, m + 1) / m
    cut = np.flatnonzero(ok).max() + 1 if ok.any() else 0
    pick = np.zeros(m, bool); pick[o[:cut]] = True
    return pick

print("\nrule                      found  false among them  true ones missed")
for name, pick in (("each below 0.05", p < .05), ("each below 0.05 / 1000", p < .05 / m), ("Benjamini and Hochberg", step_up(p))):
    f = (pick & ~true).sum()
    print(f"{name:24s} {pick.sum():6d} {f:6d} = {f / max(1, pick.sum()):4.0%} {(true & ~pick).sum():14d}")
