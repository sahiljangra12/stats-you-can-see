# One world, 200 examples, and a rule that asks its k nearest neighbours.
r = np.random.default_rng(4)
def world(n):
    P = r.uniform(-1, 1, (n, 2))
    inside = P[:, 1] > .45 * np.sin(3 * P[:, 0])                # the true border is a wave
    y = np.where(r.random(n) < .15, ~inside, inside)            # and 15% of the cases do not keep to it
    return P, y
def ask(P, y, Q, k):
    D = ((Q[:, None] - P[None])**2).sum(2)
    return y[np.argsort(D, 1)[:, :k]].mean(1) > .5
Q, z = world(800)
print("neighbours   right on yesterday's cases   right on new ones")
for k in (1, 5, 15, 45, 125, 199):
    S = []
    for _ in range(10):
        P, y = world(200); S.append((np.mean(ask(P, y, P, k) == y), np.mean(ask(P, y, Q, k) == z)))
    a, b = np.mean(S, 0); print(f"{k:6d} {a:24.0%} {b:23.0%}")
print("nobody can be right in more than 85% of the new cases")
