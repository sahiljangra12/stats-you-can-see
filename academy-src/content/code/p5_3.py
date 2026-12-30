# A map of the whole field from some of its places. How good is it? That depends on how one asks.
Z = a[["east", "north", "brightness"]].to_numpy(); y = a.corn.to_numpy(); r = np.random.default_rng(53)
def near(train, test, cols, k=5):
    s = np.array([100, 100, 10.])[cols]; D = ((Z[test][:, None, cols] / s - Z[train][None][:, :, cols] / s) ** 2).sum(2); return y[train][np.argsort(D, 1, kind="stable")[:, :k]].mean(1)
def score(folds, cols):
    p = np.zeros(len(y))
    for f in np.unique(folds): te = np.flatnonzero(folds == f); tr = np.flatnonzero(folds != f); p[te] = near(tr, te, cols)
    return 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()
lot = (r.random(len(y)) * 10).astype(int); strips = (a.east // (a.east.max() / 5 + 1e-6)).astype(int).to_numpy()
print("how much of the differences does the map explain?\n\n                              tested at places drawn by lot    tested on strips that it has never seen")
for name, c in (("position", [0, 1]), ("position and brightness", [0, 1, 2]), ("brightness alone", [2])): print(f"{name:28s} {score(lot, c):20.0%} {score(strips, c):38.0%}")
g = [a[a.place == p] for p in ("low ground", "hilltop")]; print(f"\nseven metres further, corn differs by {np.abs(np.diff(y[:80])).mean():.1f} on average. Between low ground and hilltop: {g[0].corn.mean() - g[1].corn.mean():.1f}")
