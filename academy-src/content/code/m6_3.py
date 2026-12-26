# how much would the first direction move if other countries had been in the file?
rng = np.random.default_rng(1)
Zn, first = Z.to_numpy(), W[:, 0]
angles, shares = [], []
for _ in range(2000):
    s = Zn[rng.integers(0, len(Zn), len(Zn))]        # draw countries with repetition
    l, V = np.linalg.eigh(np.cov(s.T))
    angles.append(np.degrees(np.arccos(min(1, abs(V[:, -1] @ first)))))
    shares.append(l[-1] / l.sum())
print("the direction turns by up to", np.quantile(angles, .95).round(1), "degrees in 95% of the draws")
print("share of variance, 95% interval:", np.quantile(shares, [.025, .975]).round(3))

# and if we forget to standardise and skip the logs?
raw = d.loc[keep, X.columns]
l, V = np.linalg.eigh(np.cov(raw.T))
print("raw units: PC1 explains", (l[-1] / l.sum()).round(3), "and is made of", dict(zip(X.columns, np.abs(V[:, -1]).round(3).tolist())))
