# A network with one hidden layer learns what no straight line can: red inside the ring, blue outside.
r = np.random.default_rng(3)
P = r.random((400, 2)) * 2 - 1; t = ((P**2).sum(1) < .5).astype(float)
Q = r.random((2000, 2)) * 2 - 1; s = ((Q**2).sum(1) < .5).astype(float)
def learn(hidden, rounds=3000, rate=.5):
    W = r.normal(0, 1, (2, hidden)); b = r.normal(0, 1, hidden); v = r.normal(0, 1, hidden) / hidden**.5; c = 0.
    for _ in range(rounds):
        H = np.tanh(P @ W + b); out = 1 / (1 + np.exp(-(H @ v + c)))          # forwards
        e = (out - t) / len(t)                                                 # the blame of each answer
        back = np.outer(e, v) * (1 - H**2)                                     # handed back through the bend, to each hidden cell
        v -= rate * H.T @ e; c -= rate * e.sum(); W -= rate * P.T @ back; b -= rate * back.sum(0)
    H = np.tanh(Q @ W + b); return ((H @ v + c > 0) == s).mean()
A = np.column_stack([np.ones(400), P]); line = np.linalg.lstsq(A, t - .5, rcond=None)[0]
print(f"a straight line:    {((np.column_stack([np.ones(2000), Q]) @ line > 0) == s).mean():.0%} right on new points (always say outside: {1 - s.mean():.0%})")
for k in (1, 2, 4, 16): print(f"{k:2d} hidden cells:    {learn(k):.0%}")
