import numpy as np, pandas as pd
from itertools import product
d = pd.read_csv("jobs.csv"); y = d.earned_1978.to_numpy(float); course = (d.group == "course").to_numpy()   # a job programme: what did it bring?
def effect(keep, columns, logs):
    X = [np.ones(len(d)), course] + [d[c].to_numpy(float) for c in columns] + ([d.age.to_numpy(float) ** 2] if "age" in columns else [])
    Y = np.log(y + 1000) if logs else y; A = np.column_stack(X)[keep]; b, *_ = np.linalg.lstsq(A, Y[keep], rcond=None)
    e = Y[keep] - A @ b; H = np.linalg.pinv(A.T @ A); s = np.sqrt((H @ (A.T * e ** 2) @ A @ H)[1, 1]); return b[1], b[1] / s
with_whom = {"drawn by lot": d.group != "survey", "a survey": d.group != "lot"}
who = {"everybody": d.age > 0, "18 to 40": (d.age >= 18) & (d.age <= 40), "without a job before": d.earned_1975 == 0}
known = {"nothing": [], "person": ["age", "school", "black", "married"], "pay in 1975": ["earned_1975"], "pay in both years": ["earned_1974", "earned_1975"], "all": ["age", "school", "black", "married", "earned_1974", "earned_1975"]}
R = [(g, p, k, *effect((with_whom[g] & who[p]).to_numpy(), known[k], False)) for g, p, k in product(with_whom, who, known)]
print("compared with    ways to calculate    smallest effect    middle    largest    called certain")
for g in with_whom: E = np.array([(e, t) for a, _, _, e, t in R if a == g]); print(f"{g:16s} {len(E):17d} {E[:, 0].min():18,.0f} {np.median(E[:, 0]):9,.0f} {E[:, 0].max():10,.0f} {(abs(E[:, 1]) > 1.96).sum():10d} of {len(E)}")
low, high = min(R, key=lambda r: r[3]), max(R, key=lambda r: r[3])
for n, r in (("worst", low), ("best", high)): print(f"{n}: {r[3]:+,.0f} dollars, compared with {r[0]}, people: {r[1]}, known: {r[2]}")
