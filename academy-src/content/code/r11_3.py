# One study, honest and complete. It only does not say that it tried twenty starting numbers.
def study(seed, n=60):
    r = np.random.default_rng(seed); u = r.random((2, n, 6)).sum(2) - 3; a, b = u / np.sqrt(.5); return (a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / n)
T = np.array([study(s) for s in range(2000)])                                    # in truth there is no difference at all
print(f"one starting number: {(abs(T) > 2).mean():.0%} of the studies find something")
for k in (5, 20): B = abs(T.reshape(-1, k)).max(1); print(f"the best of {k}: {(B > 2).mean():.0%}")
s = int(abs(T[:20]).argmax()); print(f"for instance the starting number {s}: t = {T[s]:.2f}. Whoever runs it again gets the same: {study(s) == T[s]}. With other numbers: {np.median(abs(T)):.2f}")
# Who can repeat it? A fingerprint of data and result says whether anything has changed.
import hashlib
mark = lambda x: hashlib.sha256(np.round(x, 6).tobytes()).hexdigest()[:4]; z = d.earned_1978.to_numpy(float); w = z.copy(); w[3] += .01
print("same data, same fingerprint:", mark(z) == mark(z.copy()), "  one value changed by a cent:", mark(z) == mark(w))
