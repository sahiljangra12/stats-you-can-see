# The job programme once more, where a lot gives us the answer: about +1,790 dollars. How much do our choices matter?
import pandas as pd
d = pd.read_csv("jobs.csv"); d = d[d.group != "lot"].reset_index(drop=True)
t = (d.group == "course").to_numpy(); y = d.earned_1978.to_numpy(float)
all_ = ["age", "school", "black", "married", "earned_1974", "earned_1975"]
def study(cols, k, limit):
    p = score(d[cols].to_numpy(float), t); L = np.log(p / (1 - p)); A, B = np.flatnonzero(t), np.flatnonzero(~t)
    far = abs(L[A][:, None] - L[B][None]); edge = np.sort(far, 1)[:, k - 1]; near = far <= edge[:, None] + 1e-7      # those who are equally close all count
    ok = edge <= limit * L.std(); w = (near[ok] / near[ok].sum(1, keepdims=True)).mean(0)                               # how much each of the others counts
    worst = max(abs(d[c].to_numpy(float)[A[ok]].mean() - w @ d[c].to_numpy(float)[B]) / d[c][t].std() for c in all_)
    return y[A[ok]].mean() - w @ y[B], ok.sum(), worst
print("what we use                    twins   closest only?   people   largest imbalance   effect")
for name, cols in (("all six columns", all_), ("without the earnings before", all_[:4]), ("only age and school", all_[:2])):
    for k, limit in ((1, 9), (1, .05), (5, 9)):
        f, m, b = study(cols, k, limit); print(f"{name:28s} {k:5d} {'yes' if limit < 1 else 'no':>12s} {m:11d} {b:15.2f} {f:+14,.0f}")
