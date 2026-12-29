import numpy as np
# Two forecasters, 5,000 days. Both know the weather equally well. One of them exaggerates.
r = np.random.default_rng(4)
z = r.normal(-.6, 1.3, 5000); sure = 1 / (1 + np.exp(-z)); rain = r.random(5000) < sure
loud = 1 / (1 + np.exp(-2.5 * z))                                # the same order of days, but always too certain
def table(p):
    b = np.minimum((p * 5).astype(int), 4)
    return [((b == i).sum(), p[b == i].mean(), rain[b == i].mean()) for i in range(5)]
print("said             the honest one: days   said   came      the loud one: days   said   came")
for i, (a, b) in enumerate(zip(table(sure), table(loud))): print(f"{20*i:2d} to {20*i+20:3d}% {a[0]:25d} {a[1]:7.0%} {a[2]:6.0%} {b[0]:23d} {b[1]:6.0%} {b[2]:6.0%}")
right = lambda p: ((p > .5) == rain).mean(); brier = lambda p: ((p - rain)**2).mean()
print(f"\nright, if one only asks “more likely than not?”: {right(sure):.1%} and {right(loud):.1%}")
print(f"mean squared error of the percentages: {brier(sure):.3f} and {brier(loud):.3f}   always saying {rain.mean():.0%}: {brier(rain.mean()):.3f}")
