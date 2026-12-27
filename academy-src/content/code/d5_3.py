# 1. Which column does the forest need? Shuffle one column of the test mails and see what breaks.
forest = []
for i in range(40):
    b = rng.choice(train, len(train))
    forest.append(grow(X[b], y[b], rng, 2))
vote = lambda Z: np.mean([ask(t, Z) for t in forest], axis=0)
base = wrong(vote(X[test]))
print(f"forest: {base:.1%} wrong on new mails\n\nworse by, if this column is shuffled")
for j, n in enumerate(names):
    Z = X[test].copy(); Z[:, j] = rng.permutation(Z[:, j])
    print(f"  {n:12s} {100 * (wrong(vote(Z)) - base):5.1f} points")

# 2. Is the test fair? Some mails are in the table twice or more.
key = pd.Series(list(map(tuple, X))); known = key[test].isin(set(key[train])).to_numpy()
p = vote(X[test]) > .5
print(f"\n{known.mean():.0%} of the test mails have an exact twin in the training part")
print(f"wrong on twins: {np.mean(p[known] != y[test][known]):.1%}, on mails without a twin: {np.mean(p[~known] != y[test][~known]):.1%}")
print(f"spam among mails without a twin: {y[test][~known].mean():.0%}")
