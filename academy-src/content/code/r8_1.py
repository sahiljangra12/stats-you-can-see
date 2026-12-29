import numpy as np
# Who gets help? People who are older and in debt get a counsellor more often, and they are worse off anyway.
r = np.random.default_rng(2)
n = 3000
age, debt = r.normal(45, 12, n), r.exponential(10, n)
chance = 1 / (1 + np.exp(-(-3 + .04 * (age - 45) + .16 * debt)))
helped = r.random(n) < chance
result = 60 - .4 * (age - 45) - 1.2 * debt + 5 * helped + r.normal(0, 6, n)      # the truth: help brings 5
print(f"{helped.sum()} helped, {(~helped).sum()} not. As one sees it: {result[helped].mean() - result[~helped].mean():+.1f}")

def score(X, t, rounds=30):
    """Logistic regression: how likely was it that somebody like this gets help?"""
    A = np.column_stack([np.ones(len(X)), (X - X.mean(0)) / X.std(0)]); w = np.zeros(A.shape[1])
    for _ in range(rounds): p = 1 / (1 + np.exp(-A @ w)); w += np.linalg.solve((A * (p * (1 - p))[:, None]).T @ A, A.T @ (t - p))
    return 1 / (1 + np.exp(-A @ w))
X = np.column_stack([age, debt]); e = score(X, helped)
order = np.flatnonzero(~helped)[np.argsort(e[~helped])]          # for each one helped, the most similar score among the others
place = np.clip(np.searchsorted(e[order], e[helped]), 1, len(order) - 1)
twin = np.where(abs(e[order[place - 1]] - e[helped]) < abs(e[order[place]] - e[helped]), order[place - 1], order[place])
print(f"against twins with the same score:         {result[helped].mean() - result[twin].mean():+.1f}   (truth: +5)")
for name, v in (("age", age), ("debt", debt)): print(f"mean {name:5s} helped {v[helped].mean():5.1f}   all others {v[~helped].mean():5.1f}   twins {v[twin].mean():5.1f}")
