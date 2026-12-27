import numpy as np, pandas as pd

m = pd.read_csv("mails.csv")
X, y = m.drop(columns="spam").to_numpy(), m.spam.to_numpy()
names = list(m.columns[:-1])

def best_split(X, y, cols):
    """The question 'is column j above t?' that leaves the purest two groups (Gini)."""
    best = (np.inf, None, None)
    for j in cols:
        o = np.argsort(X[:, j], kind="stable"); v, s = X[o, j], y[o]
        n = np.arange(1, len(y)); left = np.cumsum(s)[:-1]; right = s.sum() - left; r = len(y) - n
        g = 2 * left * (1 - left / n) + 2 * right * (1 - right / r)
        g[v[1:] == v[:-1]] = np.inf
        i = g.argmin()
        if g[i] < best[0]:
            best = (g[i], j, (v[i] + v[i + 1]) / 2)
    return best

print(f"{len(y):,} mails, {y.mean():.1%} of them spam")
_, j, t = best_split(X, y, range(6))
yes = X[:, j] > t
print(f"best first question: is {names[j]} above {t:.3f}?")
print(f"  yes: {yes.sum():,} mails, {y[yes].mean():.0%} spam")
print(f"  no : {(~yes).sum():,} mails, {y[~yes].mean():.0%} spam")
