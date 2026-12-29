import numpy as np, pandas as pd
d = pd.read_csv("wines.csv"); X = d.drop(columns="variety"); names = list(X.columns); X = X.to_numpy(float)
Z = (X - X.mean(0)) / X.std(0)                                             # the same scale for each column
def shadow(Z):
    value, way = np.linalg.eigh(np.cov(Z.T)); o = value.argsort()[::-1]; way = way[:, o]
    way = way * np.sign(way[abs(way).argmax(0), range(way.shape[1])]); return value[o] / value.sum(), way     # signs are arbitrary, so we fix them
share, way = shadow(Z); P = Z @ way
print(f"{len(X)} wines, {len(names)} measurements\n\nshadow    keeps    together")
for k in range(5): print(f"{k + 1:4d} {share[k]:10.1%} {share[:k + 1].sum():9.1%}")
top = [names[i] for i in (-abs(way[:, 0])).argsort()[:3]]; print("\nthe first shadow is mostly", ", ".join(top))
# Nobody has told the calculation that there are three kinds of grapes. Can one see it in the shadow?
g = d.variety.to_numpy()
for k in (1, 2, 3): print(f"variety {k}: centre of the {(g == k).sum()} wines at ({P[g == k, 0].mean():+.1f}, {P[g == k, 1].mean():+.1f})")
c = np.array([P[g == k, :2].mean(0) for k in (1, 2, 3)]); near = ((P[:, None, :2] - c[None]) ** 2).sum(2).argmin(1) + 1
print(f"nearest centre in the two shadows = the right variety: {(near == g).sum()} of {len(g)}")
