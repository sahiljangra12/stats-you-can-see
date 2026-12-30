# Long tasks. Each step goes right with 95%. How many tasks of 5, 10, 20, 40 steps go right to the end?
import numpy as np
r = np.random.default_rng(83)
def tasks(steps, good=.95, sees=0., cost=0, n=20000):
    """sees: chance that a check notices a mistake. Then the step is done again, at most three times"""
    ok = np.ones(n, bool); work = np.zeros(n)
    for _ in range(steps):
        right = r.random(n) < good; seen = np.ones(n, bool); work += 1 + cost
        for _ in range(3): seen &= ~right & (r.random(n) < sees); right |= seen & (r.random(n) < good); work += seen * (1 + cost)
        ok &= right
    return ok.mean(), work.mean()
print("steps    without a look    a check that sees half    a check that sees 90%    work with it")
for s in (1, 5, 10, 20, 40): a, b, c = tasks(s), tasks(s, sees=.5, cost=.2), tasks(s, sees=.9, cost=.2); print(f"{s:5d} {a[0]:17.0%} {b[0]:25.0%} {c[0]:24.0%} {c[1] / s:15.2f}")
print(f"\nfor 20 steps to go right in 9 of 10 cases, each one needs {.9 ** (1 / 20):.1%}")
