# 83 samples of four childhood tumours that look alike under the microscope. 2,308 genes of each one.
import numpy as np, pandas as pd
d = pd.read_csv("genes.csv"); X, y = d.iloc[:, 2:].to_numpy(), d.tumour.to_numpy(); learn = (d.group == "learn").to_numpy(); test = ~learn; kinds = sorted(set(y))
print(f"{learn.sum()} samples to learn from: {pd.Series(y[learn]).value_counts().to_dict()}\n{test.sum()} samples that the program has not seen: {pd.Series(y[test]).value_counts().to_dict()}\n")
def rank(X, y):
    """how far apart are the kinds, measured by the spread inside them? The best gene first"""
    m = X.mean(0); K = [X[y == k] for k in set(y)]; return np.argsort(-sum(len(k) * (k.mean(0) - m) ** 2 for k in K) / sum(((k - k.mean(0)) ** 2).sum(0) for k in K), kind="stable")
def nearest(X, y, Z, g):
    """the middle of each kind. A new sample belongs to the nearest one"""
    names = sorted(set(y)); M = np.array([X[y == k][:, g].mean(0) for k in names]); s = np.sqrt(sum(((X[y == k][:, g] - m) ** 2).sum(0) for k, m in zip(names, M)) / (len(y) - len(names))); return np.array(names)[(((Z[:, None, g] - M[None]) / s) ** 2).sum(2).argmin(1)]
G = rank(X[learn], y[learn]); print("genes used    right, of 20")
for k in (1, 2, 5, 10, 20, 100, 2308): print(f"{k:10d} {(nearest(X[learn], y[learn], X[test], G[:k]) == y[test]).sum():10d}")
one = G[0]; print(f"\nthe best single gene, {d.columns[2 + one]}, mean in each kind: ", "  ".join(f"{k} {X[learn][y[learn] == k][:, one].mean():+.1f}" for k in kinds))
