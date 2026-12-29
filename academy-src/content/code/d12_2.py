# A model finds sick lungs in pictures. The sick ones come from the big hospital, whose machine leaves a small mark.
r = np.random.default_rng(122)
def pictures(n, big_if_sick, big_if_well):
    sick = r.random(n) < .4; big = r.random(n) < np.where(sick, big_if_sick, big_if_well)
    lung = sick + 1.6 * (r.random(n) + r.random(n) - 1); return np.column_stack([lung, big + .2 * r.random(n), np.ones(n)]), sick, big
def learn(X, y, rounds=30):
    w = np.zeros(X.shape[1])
    for _ in range(rounds): p = 1 / (1 + np.exp(-X @ w)); w += np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X + 1e-6 * np.eye(len(w)), X.T @ (y - p))
    return w
X, y, _ = pictures(20000, .9, .1); w = learn(X, y); w2 = learn(X[:, [0, 2]], y)
print("                               with the mark    lung only")
for name, a, b in (("the same hospitals", .9, .1), ("a new town, both alike", .5, .5), ("the machines are exchanged", .1, .9)):
    Z, s, _ = pictures(20000, a, b); print(f"{name:28s} {((Z @ w > 0) == s).mean():12.0%} {((Z[:, [0, 2]] @ w2 > 0) == s).mean():14.0%}")
Z, s, big = pictures(20000, .9, .1); ok = (Z @ w > 0) == s
print(f"\nmean {ok.mean():.0%}. But: sick in the small hospital {ok[s & ~big].mean():.0%} ({(s & ~big).mean():.0%} of all), well in the big one {ok[~s & big].mean():.0%}")
