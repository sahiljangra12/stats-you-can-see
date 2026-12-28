# Pure noise: 60 patients, 5,000 measured values, and a disease that has nothing to do with any of them.
r = np.random.default_rng(2)
n, p, keep = 60, 5000, 10

def best(X, y): return np.argsort(-np.abs(X[y == 1].mean(0) - X[y == 0].mean(0)))[:keep]
def judge(X, y, new):
    a, b = X[y == 1].mean(0), X[y == 0].mean(0)                 # which middle is closer?
    return ((new - a)**2).sum(1) < ((new - b)**2).sum(1)

leak, clean, monday = [], [], []
for _ in range(20):
    X = r.normal(size=(n, p)); y = (np.argsort(r.random(n)) < n // 2).astype(int)
    fold = np.argsort(r.random(n)) % 5
    all_rows = best(X, y)                                       # here is the mistake: the test rows have helped to choose
    a = b = 0
    for f in range(5):
        tr, te = fold != f, fold == f
        a += (judge(X[tr][:, all_rows], y[tr], X[te][:, all_rows]) == y[te]).sum()
        c = best(X[tr], y[tr])
        b += (judge(X[tr][:, c], y[tr], X[te][:, c]) == y[te]).sum()
    leak.append(a / n); clean.append(b / n)
    new, truth = r.normal(size=(200, p)), (r.random(200) < .5).astype(int)
    monday.append((judge(X[:, all_rows], y, new[:, all_rows]) == truth).mean())
print(f"values chosen with all patients, then tested: {np.mean(leak):.0%} right")
print(f"values chosen without the test patients:      {np.mean(clean):.0%} right")
print(f"new patients on Monday:                       {np.mean(monday):.0%} right")
