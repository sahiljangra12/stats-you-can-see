# The job is finished when the last one is finished. Each machine needs about a minute, but one in a hundred is ten times as slow today.
import numpy as np
def job(machines, spare, slow=.01, rounds=2000, seed=52):
    r = np.random.default_rng(seed); t = (.9 + .2 * r.random((rounds, machines))) * np.where(r.random((rounds, machines)) < slow, 10, 1)
    if spare: twin = (.9 + .2 * r.random((rounds, machines))) * np.where(r.random((rounds, machines)) < slow, 10, 1); extra = t > 1.2; t = np.where(extra, np.minimum(t, 1.2 + twin), t); return t.max(1).mean(), extra.mean()
    return t.max(1).mean(), 0
print("machines    chance of a slow one    whole job, minutes    with a second try    extra work")
for m in (1, 10, 100, 1000): a, _ = job(m, False); b, x = job(m, True); print(f"{m:8,d} {1 - .99 ** m:18.0%} {a:21.1f} {b:20.1f} {x:15.1%}")
