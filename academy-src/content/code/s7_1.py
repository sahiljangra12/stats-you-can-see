import numpy as np
from math import comb
# Eight cups of tea, four with the milk first. The lady names four. How often is a pure guess that good?
ways = comb(8, 4)
for k in range(4, -1, -1):
    w = comb(4, k) * comb(4, 4 - k)
    print(f"{k} of 4 right: {w:2d} of {ways} ways = {w / ways:5.1%}")

# The same idea for any comparison: if the label meant nothing, one could deal it anew.
old = np.array([31, 28, 35, 30, 33, 29, 36, 32.])               # minutes for a way, old route
new = np.array([27, 30, 26, 29, 25, 31, 28, 24.])               # and new route
seen = old.mean() - new.mean()
both, r = np.r_[old, new], np.random.default_rng(1)
deal = np.array([both[np.argsort(r.random(16))] for _ in range(20000)])
luck = deal[:, :8].mean(1) - deal[:, 8:].mean(1)
p = np.mean(np.abs(luck) >= abs(seen) - 1e-9)
print(f"\nthe new route is {seen:.2f} minutes faster")
print(f"dealt anew 20,000 times, a difference this large appears in {p:.2%}")
