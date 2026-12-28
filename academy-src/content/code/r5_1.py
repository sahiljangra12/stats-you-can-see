import numpy as np
# 400 patients. How ill they are decides about half of what happens to them. The treatment does nothing at all.
r = np.random.default_rng(1)
n = 400
def study(who):
    ill, hidden = r.normal(size=n), r.normal(size=n)            # what the doctor sees, and what nobody has measured
    if who == "doctor": gets = ill + r.normal(0, .7, n) < 0     # he spares the very ill, with the best intentions
    else: gets = r.random(n) < .5
    health = 50 - 6 * ill - 6 * hidden + r.normal(0, 6, n)
    return [v[gets].mean() - v[~gets].mean() for v in (health, ill, hidden)]
for who in ("doctor", "coin"):
    S = np.array([study(who) for _ in range(2000)])
    print(f"the {who} decides")
    for name, v in zip(("points better with the treatment", "difference in illness", "difference in the hidden thing"), S.T):
        print(f"   {name:34s} on average {v.mean() + 0:6.2f}, usually within {1.96 * v.std():.2f}")
