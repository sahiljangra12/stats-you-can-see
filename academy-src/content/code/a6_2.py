# A small network instead of a table: each character gets 12 numbers, six of them go through 128 cells, out comes a guess for the next one.
r = np.random.default_rng(62); code = np.array([signs.index(c) for c in text]); S = len(signs); K = 6
def cut_out(a, b): i = np.arange(a + K, b); return np.stack([code[i - K + j] for j in range(K)], 1), code[i]
Xb, yb = cut_out(0, cut); Xn, yn = cut_out(cut, len(code)); f = lambda *s: r.random(s) - .5
W = [f(S, 12) * .4, f(K * 12, 128) * .35, np.zeros(128), f(128, S) * .1, np.zeros(S)]; m, v = [0 * a for a in W], [0 * a for a in W]
def forward(X): e = W[0][X].reshape(len(X), -1); h = np.tanh(e @ W[1] + W[2]); z = h @ W[3] + W[4]; z -= z.max(1, keepdims=True); p = np.exp(z); return e, h, p / p.sum(1, keepdims=True)
def loss(X, y): return -np.mean(np.log2(forward(X)[2][np.arange(len(y)), y]))
print(f"{sum(a.size for a in W):,} numbers to learn\n\nsteps    bits a character, in new pages")
for s in range(3001):
    if s in (0, 100, 500, 1500, 3000): print(f"{s:5d} {loss(Xn, yn):18.2f}")
    i = (r.random(256) * len(yb)).astype(int); X, y = Xb[i], yb[i]; e, h, p = forward(X); p[np.arange(256), y] -= 1; p /= 256; b = p @ W[3].T * (1 - h * h); de = b @ W[1].T
    G = [np.zeros_like(W[0]), e.T @ b, b.sum(0), h.T @ p, p.sum(0)]; np.add.at(G[0], X, de.reshape(256, K, 12)); t = s + 1; rate = .005 * (1 - s / 3200)
    for j in range(5): m[j] = .9 * m[j] + .1 * G[j]; v[j] = .999 * v[j] + .001 * G[j] ** 2; W[j] -= rate * (m[j] / (1 - .9 ** t)) / (np.sqrt(v[j] / (1 - .999 ** t)) + 1e-8)
e = W[0] - W[0][[signs.index(c) for c in "abcdefghijklmnopqrstuvwxyz"]].mean(0); e /= np.linalg.norm(e, axis=1, keepdims=True); v, w = ([signs.index(c) for c in g] for g in ("aeiou", "bcdfghklmnprstw")); near = e @ e.T
print(f"\nnobody has told it about vowels. How alike are the numbers of two vowels: {(near[np.ix_(v, v)].sum() - 5) / 20:+.2f}, of a vowel and a consonant: {near[np.ix_(v, w)].mean():+.2f}")
o = list(code[:K]); u = np.random.default_rng(1).random(120)
for q in u: p = forward(np.array([o[-K:]]))[2][0]; o.append(min(S - 1, int((p.cumsum() < q).sum())))
print("it writes:", "".join(signs[j] for j in o[K:]))
