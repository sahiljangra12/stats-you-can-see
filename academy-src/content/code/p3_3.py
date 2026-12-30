# Which genes are "the" genes? Three tests of our own result.
r = np.random.default_rng(33); A, B, a, b = X[learn], X[test], y[learn], y[test]; pick = lambda k: np.argsort(r.random(X.shape[1]))[:k]
print("1. genes drawn by lot, 300 times each\n   genes    right, of 20 (mean)    the best 20 genes: ", (nearest(A, a, B, G[:20]) == b).sum())
for k in (1, 5, 20, 100): print(f"{k:8d} {np.mean([(nearest(A, a, B, pick(k)) == b).sum() for _ in range(300)]):14.1f}")
halves = []
for _ in range(100):
    o = np.argsort(r.random(63)); h, g = o[:31], o[31:]
    if min(pd.Series(a[h]).value_counts().min(), pd.Series(a[g]).value_counts().min()) >= 2 and len(set(a[h])) == len(set(a[g])) == 4: halves.append(len(set(rank(A[h], a[h])[:20]) & set(rank(A[g], a[g])[:20])))
print(f"\n2. learn from one half of the samples, then from the other. Of the best 20 genes, {np.mean(halves):.0f} are the same")
def folds(y, outside, k=20):
    ok = 0; g = rank(A, y)[:k]
    for f in range(7): t = np.arange(63) % 7 == f; g = g if outside else rank(A[~t], y[~t])[:k]; ok += (nearest(A[~t], y[~t], A[t], g) == y[t]).sum()
    return ok / 63
lots = [a[np.argsort(r.random(63))] for _ in range(30)]; print(f"\n3. the names of the tumours are dealt out like cards. Now there is nothing to find.\n   genes chosen with all samples, then tested:   {np.mean([folds(s, True) for s in lots]):.0%} right\n   genes chosen anew without the tested samples: {np.mean([folds(s, False) for s in lots]):.0%} right")
