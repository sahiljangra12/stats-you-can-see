# Learn the windows from 1,200 digits. Then ask 597 new ones, written by other people.
r = np.random.default_rng(3); T = np.eye(10)[t]; tr, te = np.arange(1200), np.arange(1200, 1797)
def pad(P): Q = np.zeros((len(P), 10, 10)); Q[:, 1:9, 1:9] = P; return Q
def patches(P): return np.stack([P[:, i:i + 8, j:j + 8] for i in range(3) for j in range(3)], -1).reshape(len(P), 64, 9)
def soft(z): e = np.exp(z - z.max(1, keepdims=True)); return e / e.sum(1, keepdims=True)
def run(P, w):
    """windows, then the strongest answer in each of 16 fields of 2 x 2, then a vote"""
    K, k, U, u = w; h = np.maximum(0, patches(pad(P)) @ K + k); g = h.reshape(-1, 4, 2, 4, 2, 12).transpose(0, 1, 3, 5, 2, 4).reshape(-1, 192, 4)
    return h, g, g.max(2), soft(g.max(2) @ U + u)
def learn(P, T, rounds=120):
    w = [.5 * (r.random((9, 12)) - .5), np.zeros(12), .1 * (r.random((192, 10)) - .5), np.zeros(10)]; m = [0 * a for a in w]; X = patches(pad(P))
    for _ in range(rounds):
        h, g, f, p = run(P, w); e = (p - T) / len(P); back = (g == f[:, :, None]) * (e @ w[2].T)[:, :, None]
        dh = back.reshape(-1, 4, 4, 12, 2, 2).transpose(0, 1, 4, 2, 5, 3).reshape(-1, 64, 12) * (h > 0)
        G = [np.tensordot(X, dh, ((0, 1), (0, 1))), dh.sum((0, 1)), f.T @ e, e.sum(0)]
        for a, b, c in zip(w, m, G): b *= .9; b -= .1 * c; a += b
    return w
def plain(P, T, rounds=120):
    X = np.column_stack([P.reshape(len(P), 64), np.ones(len(P))]); w = np.zeros((65, 10)); m = 0 * w
    for _ in range(rounds): m = .9 * m - .5 * X.T @ (soft(X @ w) - T) / len(P); w += m
    return w
def right(q, k): return (q.argmax(1) == t[k]).mean()
W, L = learn(I[tr], T[tr]), plain(I[tr], T[tr]); vote = lambda P: P.reshape(len(P), 64) @ L[:64] + L[64]
def moved(P): Q = np.zeros_like(P); Q[:, :, 1:] = P[:, :, :-1]; return Q
print(f"numbers learned: windows {sum(a.size for a in W):,}, each pixel on its own {L.size}\n\n                     windows    each pixel on its own")
for name, P in (("new digits", I[te]), ("moved by one pixel", moved(I[te]))): print(f"{name:20s} {right(run(P, W)[3], te):7.0%} {right(vote(P), te):18.0%}")
q = run(I[te], W)[3].argmax(1); bad = np.zeros((10, 10), int); np.add.at(bad, (t[te], q), 1); np.fill_diagonal(bad, 0); i, j = np.unravel_index(bad.argmax(), (10, 10)); print(f"\nmost frequent mistake: a {i} is taken for a {j}, {bad.max()} times")
