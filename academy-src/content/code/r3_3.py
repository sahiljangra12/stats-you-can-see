# A remedy that does nothing. Forty small and large studies. But who prints a study that found nothing?
r = np.random.default_rng(31)
def world(n, truth, drawer):
    """n studies; those without a clear success end in the drawer with this chance"""
    size = 20 + 480 * r.random(4000) ** 3; se = 2 / np.sqrt(size); u, w = r.random(4000), r.random(4000)
    e = truth + se * np.sqrt(-2 * np.log(1 - u)) * np.cos(2 * np.pi * w); shown = (e / se > 1.64) | (r.random(4000) > drawer)
    return e[shown][:n], se[shown][:n]
def egger(e, s): X = np.column_stack([np.ones(len(e)), 1 / s]); w, *_ = np.linalg.lstsq(X, e / s, rcond=None); q = e / s - X @ w; return w[0] / np.sqrt(q @ q / (len(e) - 2) * np.linalg.inv(X.T @ X)[0, 0])
print("true effect    stay in the drawer    all together: effect    looks certain    lopsided")
for truth, drawer in ((0, 0), (0, .5), (0, .9), (.3, 0), (.3, .9)):
    R = [world(40, truth, drawer) for _ in range(400)]; T = [together(e, s ** 2) for e, s in R]
    print(f"{truth:7} {drawer:18.0%} {np.mean([m for m, _ in T]):24.2f} {np.mean([m / s > 1.96 for m, s in T]):18.0%} {np.mean([egger(e, s) > 1.68 for e, s in R]):12.0%}")
