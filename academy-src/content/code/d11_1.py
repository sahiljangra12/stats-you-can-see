import numpy as np, pandas as pd
d = pd.read_csv("co2.csv"); y = d.co2.to_numpy(); n = len(y)
print(f"carbon dioxide on Mauna Loa, {n} months, {y[0]:.0f} to {y[-1]:.0f} parts in a million")
# Four ways to say what will be in h months, using only what is known at time s.
def last(s, h): return y[s - 1]
def last_year(s, h): return y[s - 1 - (-h) % 12]
def with_growth(s, h): return last_year(s, h) + -(-h // 12) * (y[s - 12:s].mean() - y[s - 24:s - 12].mean())
def curve(s, h):                                                              # a straight line and a yearly wave, from the last ten years
    m = np.arange(s - 120, s); f = lambda t: np.column_stack([np.ones_like(t, float), (t - s) / 12] + [g(2 * np.pi * k * t / 12) for k in (1, 2) for g in (np.sin, np.cos)])
    return (f(np.array([s + h - 1])) @ np.linalg.lstsq(f(m), y[m], rcond=None)[0])[0]
ways = dict(last=last, last_year=last_year, with_growth=with_growth, curve=curve)
print("\nmean error, always tested on what came later\nmonths ahead " + "".join(f"{k:>13s}" for k in ways))
E = {k: {} for k in ways}
for h in (1, 6, 12, 36, 60):
    for k, f in ways.items(): E[k][h] = np.mean([abs(f(s, h) - y[s + h - 1]) for s in range(240, n - 60)])
    print(f"{h:12d} " + "".join(f"{E[k][h]:13.2f}" for k in ways))
