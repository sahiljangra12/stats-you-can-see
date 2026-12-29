import numpy as np
# Eight people. For once we know both results: y0 without the course, y1 with it. In life, one of the two is always hidden.
y0 = np.array([12, 15, 18, 20, 23, 26, 30, 32])
y1 = np.array([17, 19, 21, 22, 24, 27, 30, 32])
print(f"true average effect: {np.mean(y1 - y0):.2f}")

def compare(gets):
    seen = np.where(gets, y1, y0)
    naive = seen[gets].mean() - seen[~gets].mean()
    treated = (y1 - y0)[gets].mean()                             # effect on those who took part
    start = y0[gets].mean() - y0[~gets].mean()                   # how different they would have been anyway
    return naive, treated, start
print("\nwho takes part        what one sees   =   effect on them   +   difference from the start")
for name, gets in (("the four strongest", y0 >= 23), ("the four weakest", y0 < 23)):
    print(f"{name:20s} {'%13.2f %18.2f %21.2f' % compare(gets)}")

from itertools import combinations
every = [compare(np.isin(np.arange(8), c)) for c in combinations(range(8), 4)]
print(f"drawn by lot, mean of all {len(every)} ways {'%6.2f %18.2f %21.2f' % tuple(np.mean(every, 0) + 0.)}")
