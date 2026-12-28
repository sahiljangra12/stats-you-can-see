# The winner of many is praised too much. 80 cases of pure noise, 40 settings, and a fair coin as truth.
r = np.random.default_rng(3)
n, p = 80, 200
def scores(X, y, tr, te, keep_shrink):
    """A small family of models: use the k strongest columns, and pull the weights towards zero."""
    d = X[tr][y[tr] == 1].mean(0) - X[tr][y[tr] == 0].mean(0); mid = X[tr].mean(0); o = np.argsort(-np.abs(d))
    out = []
    for k, s in keep_shrink:
        w = np.zeros(p); w[o[:k]] = np.sign(d[o[:k]]) * np.maximum(0, np.abs(d[o[:k]]) - s)
        out.append((((X[te] - mid) @ w > 0) == y[te]).mean())
    return np.array(out)
grid = [(k, s) for k in (1, 2, 3, 5, 8, 12, 20, 50) for s in (0, .1, .2, .3, .4)]
def folds(m): return np.argsort(r.random(m)) % 5
def cross(X, y, rows): f = folds(rows.size); return np.mean([scores(X, y, rows[f != j], rows[f == j], grid) for j in range(5)], 0)
top, nested = [], []
for _ in range(40):
    X = r.normal(size=(n, p)); y = np.argsort(r.random(n)) % 2; all_ = np.arange(n)
    top.append(cross(X, y, all_).max())                          # tune, and report the score of the winner
    f = folds(n); inner = []
    for j in range(5):                                           # nested: tune inside, judge outside
        w = cross(X, y, all_[f != j]).argmax(); inner.append(scores(X, y, all_[f != j], all_[f == j], [grid[w]])[0])
    nested.append(np.mean(inner))
print(f"score of the best of {len(grid)} settings: {np.mean(top):.0%} right")
print(f"the same choice, judged from outside: {np.mean(nested):.0%} right (truth: a coin)")

# Two dials, one of them hardly matters. 25 attempts: in a grid, or drawn by lot?
peak = lambda a, b: np.exp(-((a - .37) / .06)**2) + .05 * b
g = np.linspace(0, 1, 5); in_grid = peak(*np.meshgrid(g, g)).max()
lot = np.mean([peak(*r.random((2, 25))).max() for _ in range(2000)])
print(f"\nbest of 25 attempts, 1.05 is possible: grid {in_grid:.2f}, drawn by lot {lot:.2f}")
