import numpy as np, pandas as pd
d = pd.read_csv("nile.csv"); v = d.volume.to_numpy(float); n = len(v)
print(f"The Nile at Aswan, {d.year.min()} to {d.year.max()}: mean {v.mean():.0f}, standard deviation {v.std(ddof=1):.0f} (100 million cubic metres a year)")
def alike(v, k): z = v - v.mean(); return (z[k:] * z[:len(z) - k]).sum() / (z ** 2).sum()
print("\nyears apart    how alike")
for k in (1, 2, 3, 5, 10, 20): print(f"{k:11d} {alike(v, k):12.2f}  {'#' * round(max(0, 40 * alike(v, k)))}")
r = alike(v, 1); worth = n * (1 - r) / (1 + r)
print(f"\n100 years are worth only {worth:.0f} independent ones.")
print(f"uncertainty of the mean: {v.std(ddof=1) / n ** .5:.1f} if the years knew nothing of each other, {v.std(ddof=1) / worth ** .5:.1f} as they are")
a, b = v[d.year <= 1898], v[d.year > 1898]
print(f"until 1898: {a.mean():.0f}   later: {b.mean():.0f}   how alike neighbours are within the two parts: {alike(a, 1):.2f} and {alike(b, 1):.2f}")
