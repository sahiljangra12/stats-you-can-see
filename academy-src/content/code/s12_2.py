# Two things that have nothing to do with each other. Both only remember where they were yesterday.
r = np.random.default_rng(12)
def pair(memory, n=100, worlds=2000):
    e = r.random((worlds, 2, n)) - .5; w = np.zeros_like(e); w[:, :, 0] = e[:, :, 0]
    for t in range(1, n): w[:, :, t] = memory * w[:, :, t - 1] + e[:, :, t]
    return w
def corr(w): z = w - w.mean(2, keepdims=True); return (z[:, 0] * z[:, 1]).sum(1) / np.sqrt((z[:, 0] ** 2).sum(1) * (z[:, 1] ** 2).sum(1))
print("memory    false alarms at 5%    typical size of the correlation")
for m in (0, .5, .9, 1):
    c = corr(pair(m)); print(f"{m:6} {(abs(c) > .197).mean():18.1%} {np.median(abs(c)):26.2f}")
w = pair(1); c = corr(np.diff(w, axis=2))
print(f"\nthe same walks, but looking at the change from day to day: {(abs(c) > .198).mean():.1%} false alarms, typically {np.median(abs(c)):.2f}")
