# May a machine say “I do not know”? A network that reads digits, and pictures that are none.
d = pd.read_csv("digits.csv"); t = d.digit.to_numpy(); X = d.drop(columns="digit").to_numpy(float) / 16; q = np.random.default_rng(102); f = lambda *s: q.random(s) - .5
def soft(z): e = np.exp(z - z.max(1, keepdims=True)); return e / e.sum(1, keepdims=True)
w = [f(64, 48) * .3, np.zeros(48), f(48, 10) * .1, np.zeros(10)]; m, v = [0 * a for a in w], [0 * a for a in w]; tr, te = np.arange(1200), np.arange(1200, 1797); Y = np.eye(10)[t[tr]]
def run(P, off=()): h = np.maximum(0, P @ w[0] + w[1]); h[:, list(off)] = 0; return h, soft(h @ w[2] + w[3])
for s in range(1, 251):
    h, p = run(X[tr]); e = (p - Y) / 1200; b = e @ w[2].T * (h > 0); G = [X[tr].T @ b, b.sum(0), h.T @ e, e.sum(0)]
    for j in range(4): m[j] = .9 * m[j] + .1 * G[j]; v[j] = .99 * v[j] + .01 * G[j] ** 2; w[j] = w[j] - .005 * m[j] / (1 - .9 ** s) / (np.sqrt(v[j] / (1 - .99 ** s)) + 1e-6)
P = run(X[te])[1]; sure = P.max(1); ok = P.argmax(1) == t[te]
no = np.stack([x.reshape(8, 8)[q.random(8).argsort()].ravel() for x in X[te]])                  # the same lines of ink, in another order: no digits at all
S = run(no)[1].max(1); far = lambda A: np.sqrt(((A[:, None] - X[tr][None]) ** 2).sum(2)).min(1)
print(f"digits: {ok.mean():.0%} right, {(sure > .9).mean():.0%} with more than 90% certainty\nscrambled pictures: {(S > .9).mean():.0%} get a digit with more than 90% certainty")
a, b = far(X[te]), far(no); line = np.quantile(a, .95); print(f"a second look, how far is it from everything that was learned: {(b > line).mean():.0%} of the scrambled ones are noticed, and 5% of the real ones")
print("\nanswers only if certain    answers    of these right    points, wrong = 0    points, wrong = -4")
for c in (0, .5, .8, .95, .99): z = sure >= c; print(f"{c:24.0%} {z.mean():10.0%} {ok[z].mean():16.1%} {(ok & z).mean():20.3f} {(ok & z).mean() - 4 * (~ok & z).mean():21.3f}")
