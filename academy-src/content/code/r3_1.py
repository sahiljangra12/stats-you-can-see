import numpy as np, pandas as pd
d = pd.read_csv("bcg.csv")                                     # thirteen trials of the vaccine against tuberculosis
a, n1, c, n2 = d.ill_vaccine, d.ill_vaccine + d.well_vaccine, d.ill_without, d.ill_without + d.well_without
y = np.log((a / n1) / (c / n2)).to_numpy(); v = (1 / a - 1 / n1 + 1 / c - 1 / n2).to_numpy()   # logarithm of the risk ratio, and its uncertainty
print("trial                    year    risk with : without    95% interval")
for i, r in d.iterrows(): print(f"{r.trial:24s} {r.year} {np.exp(y[i]):15.2f} {np.exp(y[i] - 1.96 * v[i] ** .5):13.2f} to {np.exp(y[i] + 1.96 * v[i] ** .5):.2f}")
def together(y, v, spread=0.): w = 1 / (v + spread); return (w * y).sum() / w.sum(), w.sum() ** -.5
m, s = together(y, v); Q = ((y - m) ** 2 / v).sum(); k = len(y)            # do they differ more than luck allows?
print(f"\nif all measure the same thing:  {np.exp(m):.2f}   ({np.exp(m - 1.96 * s):.2f} to {np.exp(m + 1.96 * s):.2f})")
print(f"spread that luck would explain: {k - 1}, spread that one sees: {Q:.0f}. So {1 - (k - 1) / Q:.0%} is not luck")
w = 1 / v; tau2 = (Q - (k - 1)) / (w.sum() - (w ** 2).sum() / w.sum()); M, S_ = together(y, v, tau2)
print(f"if each has its own truth:      {np.exp(M):.2f}   ({np.exp(M - 1.96 * S_):.2f} to {np.exp(M + 1.96 * S_):.2f})")
print(f"a new trial could find:         {np.exp(M - 2.2 * (tau2 + S_ ** 2) ** .5):.2f} to {np.exp(M + 2.2 * (tau2 + S_ ** 2) ** .5):.2f}")
