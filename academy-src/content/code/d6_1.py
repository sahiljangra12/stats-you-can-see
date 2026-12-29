import numpy as np
r = np.random.default_rng(12)
def cloud(n, x, y): return np.column_stack([x + 2.4 * (r.random(n) - .5), y + 2.4 * (r.random(n) - .5)])
X = np.vstack([cloud(30, -1.6, -1.1), cloud(30, 1.4, 1.2)]); y = np.repeat([-1., 1.], 30)
def svm(K, y, C, rounds=3000):
    """The widest street. Each point has a weight a; two of them are improved at a time, until nothing changes."""
    a = np.zeros(len(y)); g = -np.ones(len(y))                                   # g: how much each weight would still like to change
    for _ in range(rounds * len(y)):
        up, low = np.where((y > 0) & (a < C) | (y < 0) & (a > 0), -y * g, -np.inf), np.where((y > 0) & (a > 0) | (y < 0) & (a < C), -y * g, np.inf)
        i, j = up.argmax(), low.argmin()
        if up[i] - low[j] < 1e-7: break
        t = (up[i] - low[j]) / max(K[i, i] + K[j, j] - 2 * K[i, j], 1e-12)
        t = min(t, C - a[i] if y[i] > 0 else a[i], a[j] if y[j] > 0 else C - a[j]); a[i] += y[i] * t; a[j] -= y[j] * t; g += t * y * (K[i] - K[j])
    return a, (up[i] + low[j]) / 2
a, b = svm(X @ X.T, y, 1e6); w = (a * y) @ X; on = a > 1e-5
print(f"{len(y)} points, no mistakes: {((X @ w + b) * y > 0).all()}\nwidth of the street: {2 / np.linalg.norm(w):.3f}\npoints at the kerb: {on.sum()}")
a2, b2 = svm(X[on] @ X[on].T, y[on], 1e6); w2 = (a2 * y[on]) @ X[on]
print(f"only these {on.sum()}, and all others thrown away: width {2 / np.linalg.norm(w2):.3f}")
width = []                                                                       # compare with streets in other directions
for q in np.linspace(0, np.pi, 1801): u = np.array([np.cos(q), np.sin(q)]); p = X @ u; width.append(max(p[y > 0].min() - p[y < 0].max(), p[y < 0].min() - p[y > 0].max()))
print(f"the best of 1,801 directions tried one by one: {max(width):.3f}")
