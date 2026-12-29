import numpy as np, pandas as pd
d = pd.read_csv("digits.csv"); t = d.digit.to_numpy(); X = d.drop(columns="digit").to_numpy(float) / 16; T = np.eye(10)[t]
M = X.reshape(-1, 8, 8); slanted = np.stack([np.roll(M[:, i], (3 - i) // 2, 1) for i in range(8)], 1).reshape(-1, 64)   # the new job: writing that slopes
old, few, test = np.arange(1000), np.arange(1000, 1030), np.arange(1030, 1797); r = np.random.default_rng(7); f = lambda *s: r.random(s) - .5
def soft(z): e = np.exp(z - z.max(1, keepdims=True)); return e / e.sum(1, keepdims=True)
def run(P, w): h = np.tanh(P @ w[0] + w[1]); return h, soft(h @ w[2] + w[3])
def right(P, w): return (run(P[test], w)[1].argmax(1) == t[test]).mean()
def learn(P, y, w, rounds, rate, rank=None):
    """rank None: every number may change. Otherwise only A and B, and the large tables get A @ B on top"""
    w = [a.copy() for a in w]; base = [w[0], w[2]]; Q = [f(64, rank) * .4, np.zeros((rank, 64)), f(64, rank) * .4, np.zeros((rank, 10))] if rank else w; m, v = [0 * a for a in Q], [0 * a for a in Q]
    for s in range(1, rounds + 1):
        W = [base[0] + Q[0] @ Q[1], w[1], base[1] + Q[2] @ Q[3], w[3]] if rank else Q; h, p = run(P, W); e = (p - y) / len(P); b = e @ W[2].T * (1 - h * h); G = [P.T @ b, b.sum(0), h.T @ e, e.sum(0)]
        if rank: G = [G[0] @ Q[1].T, Q[0].T @ G[0], G[2] @ Q[3].T, Q[2].T @ G[2]]
        for j in range(4): m[j] = .9 * m[j] + .1 * G[j]; v[j] = .99 * v[j] + .01 * G[j] ** 2; Q[j] = Q[j] - rate * m[j] / (1 - .9 ** s) / (np.sqrt(v[j] / (1 - .99 ** s)) + 1e-6)
    return [base[0] + Q[0] @ Q[1], w[1], base[1] + Q[2] @ Q[3], w[3]] if rank else Q
zero = [f(64, 64) * .3, np.zeros(64), f(64, 10) * .1, np.zeros(10)]; big = learn(X[old], T[old], zero, 300, .005)
print(f"the finished model: {sum(a.size for a in big):,} numbers. Right: {right(X, big):.0%}. If the writing slopes: {right(slanted, big):.0%}\n\n30 examples of slanted writing    numbers that change    right, slanted")
new = learn(slanted[few], T[few], zero, 300, .005); print(f"{'begin again':30s} {sum(a.size for a in big):10,d} {right(slanted, new):22.0%}")
full = learn(slanted[few], T[few], big, 300, .003); print(f"{'change everything':30s} {sum(a.size for a in big):10,d} {right(slanted, full):22.0%}")
lora = {}
for k in (1, 2, 4, 8): lora[k] = learn(slanted[few], T[few], big, 300, .01, k); print(f"{f'a small addition, rank {k}':30s} {k * (64 + 64 + 64 + 10):10,d} {right(slanted, lora[k]):22.0%}")
