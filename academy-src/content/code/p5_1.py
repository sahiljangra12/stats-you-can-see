import numpy as np, pandas as pd
d = pd.read_csv("corn.csv"); a = d[d.year == 1999].reset_index(drop=True)            # a field in Argentina. A machine has weighed the corn every ten metres
print(f"{len(a):,} places on a field of {a.east.max():.0f} by {a.north.max():.0f} metres\n\nplace           corn (100 kg a hectare)    brightness of the soil, seen from above")
for p in ("low ground", "east slope", "west slope", "hilltop"): g = a[a.place == p]; print(f"{p:14s} {g.corn.mean():17.1f} {g.brightness.mean():36.0f}")
print(f"\ncorrelation of brightness and corn, place by place: {a.brightness.corr(a.corn):.2f}")
# Does fertiliser pay? A hundred kilos of corn brought 6.85 dollars, a kilo of nitrogen cost 0.4348.
print("\nplace          without nitrogen    with 124.6 or 131.5 kg    more money, dollars a hectare   1999     2001")
for p in ("low ground", "east slope", "west slope", "hilltop"):
    out = []
    for y in (1999, 2001): g = d[(d.year == y) & (d.place == p)]; top = g.nitrogen.max(); z, m = g[g.nitrogen == 0].corn.mean(), g[g.nitrogen == top].corn.mean(); out.append((z, m, (m - z) * 6.85 - top * .4348))
    print(f"{p:14s} {out[0][0]:16.1f} {out[0][1]:25.1f} {out[0][2]:41.0f} {out[1][2]:8.0f}")
