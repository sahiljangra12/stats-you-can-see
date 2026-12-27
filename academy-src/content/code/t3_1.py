import itertools
import numpy as np
import pandas as pd
from scipy import stats

# 24 honest-looking ways to analyse pure noise
def ways(rng, n=100):
    group = rng.integers(0, 2, n)
    y = rng.normal(size=(n, 2))                       # two outcomes, nothing to find in either
    y[:, 1] = 0.5 * y[:, 0] + 0.866 * y[:, 1]
    woman, old = rng.integers(0, 2, n), rng.integers(0, 2, n)
    outcomes = (y[:, 0], y[:, 1], y.mean(1))
    people = (np.ones(n, bool), woman == 1, woman == 0, old == 1)
    for v, who, trim in itertools.product(outcomes, people, (False, True)):
        keep = who & (abs(v - v.mean()) < 2 * v.std()) if trim else who
        yield stats.ttest_ind(v[keep & (group == 1)], v[keep & (group == 0)]).pvalue

rng = np.random.default_rng(1)
P = np.array([list(ways(rng)) for _ in range(400)])
print("ways to analyse the same data        :", P.shape[1])
print(f"first plan only, 'significant'       : {100 * (P[:, 0] < .05).mean():.0f}% of studies")
print(f"at least one way is 'significant'    : {100 * (P.min(1) < .05).mean():.0f}% of studies")
