import numpy as np
# A wreck lies in one of 100 squares of the sea. A dive into the right square finds it 7 times in 10.
r = np.random.default_rng(3)
y, x = np.mgrid[0:10, 0:10]
prior = np.exp(-((x - 6) ** 2 + (y - 3) ** 2) / 8); prior = (prior / prior.sum()).ravel()

def search(where, rule, see=0.7):
    p = prior.copy()
    for dive in range(1, 2001):
        if   rule == "row by row":        k = (dive - 1) % 100
        elif rule == "best place, never learning": k = int(prior.argmax())
        else:                             k = int(p.argmax())
        if k == where and r.random() < see: return dive
        p[k] *= 1 - see; p /= p.sum()          # nothing found: Bayes
    return 2001

places = r.choice(100, 3000, p=prior)
print("best square before the first dive:", f"{prior.max():.1%}")
q = prior.copy(); k = q.argmax(); q[k] *= 0.3; q /= q.sum(); print("the same square after one empty dive:", f"{q[k]:.1%}")
for rule in ("row by row", "best place, never learning", "best place, learning"):
    d = np.array([search(w, rule) for w in places])
    print(f"{rule:28s} found within 30 dives: {np.mean(d <= 30):4.0%}   within 100: {np.mean(d <= 100):4.0%}")
