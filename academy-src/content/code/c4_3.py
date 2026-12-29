# The shortest round trip through n towns. Try all, remember what you know, or be content with a good one.
from itertools import permutations
r = np.random.default_rng(8)
P = r.random((12, 2)) * 100; D = np.hypot(*(P[:, None] - P[None]).transpose(2, 0, 1)); length = lambda t: sum(D[t[i - 1]][t[i]] for i in range(len(t)))
def try_all(n): return min(length((0,) + t) for t in permutations(range(1, n))), factorial(n - 1)
def remember(n):
    """For each set of towns and each last town: the shortest way that has visited just these."""
    best = {(1, 0): 0.}; steps = 0
    for s in range(1, 1 << n, 2):
        for last in range(n):
            if (s, last) not in best: continue
            for t in range(1, n):
                if not s >> t & 1: k = (s | 1 << t, t); v = best[s, last] + D[last][t]; steps += 1; best[k] = min(best.get(k, 1e9), v)
    return min(best[(1 << n) - 1, t] + D[t][0] for t in range(1, n)), steps
def nearest(n):
    tour, left = [0], set(range(1, n))
    while left: t = min(left, key=lambda j: D[tour[-1]][j]); tour.append(t); left.remove(t)
    better = True                                                # and then turn pieces round as long as it helps
    while better:
        better = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                new = tour[:i] + tour[i:j + 1][::-1] + tour[j + 1:]
                if length(new) < length(tour) - 1e-9: tour, better = new, True
    return length(tour)
print("towns    try all: ways       remember: steps      length    nearest and repair")
for n in (6, 9, 12):
    b, k = remember(n); a = try_all(n)[0] if n < 10 else b; print(f"{n:4d} {factorial(n - 1):18,d} {k:18,d} {b:15.1f} {nearest(n):15.1f}   same as trying all: {abs(a - b) < 1e-9 if n < 10 else 'not tried'}")
print(f"\n25 towns: {factorial(24):.1e} ways, or {25 * 25 * 2.**25:.1e} steps with a good memory")
