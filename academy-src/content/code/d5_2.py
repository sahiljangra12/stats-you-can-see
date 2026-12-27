def grow(X, y, rng, tries, depth=0, least=3):
    """A tree: a question, and a tree for each answer. A leaf is the share of spam."""
    if depth == 14 or len(y) < 2 * least or y.min() == y.max():
        return y.mean()
    g, j, t = best_split(X, y, rng.choice(X.shape[1], tries, replace=False))
    if j is None:
        return y.mean()
    up = X[:, j] > t
    return j, t, grow(X[~up], y[~up], rng, tries, depth + 1, least), grow(X[up], y[up], rng, tries, depth + 1, least)

def ask(tree, X):
    if not isinstance(tree, tuple):
        return np.full(len(X), tree)
    j, t, no, yes = tree; up = X[:, j] > t; out = np.empty(len(X))
    out[~up], out[up] = ask(no, X[~up]), ask(yes, X[up])
    return out

rng = np.random.default_rng(5)
mix = rng.permutation(len(y)); test, train = mix[:1500], mix[1500:]
wrong = lambda p: np.mean((p > .5) != y[test])

one = grow(X[train], y[train], rng, 6)
print(f"one careful tree : {np.mean((ask(one, X[train]) > .5) != y[train]):.1%} wrong on mails it knows, {wrong(ask(one, X[test])):.1%} on new ones")
votes = []
for i in range(60):
    b = rng.choice(train, len(train))                 # draw mails with replacement
    votes.append(ask(grow(X[b], y[b], rng, 2), X[test]))   # and only two random columns for each question
print(f"one careless tree: {np.mean([wrong(v) for v in votes]):.1%} on new ones, on average")
for k in (3, 10, 30, 60):
    print(f"{k:3d} careless trees: {wrong(np.mean(votes[:k], axis=0)):.1%}")
