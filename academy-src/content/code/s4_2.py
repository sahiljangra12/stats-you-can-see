# Whatever the shape of a single value: the mean of many is a bell. With one condition.
r = np.random.default_rng(2)
draw = {"waiting times ": lambda s: r.exponential(1, s),
        "two hills     ": lambda s: np.where(r.random(s) < .5, r.normal(-2, .5, s), r.normal(2, .5, s)),
        "one in a hundred": lambda s: (r.random(s) < .01) * 1.0,
        "no mean at all  ": lambda s: r.standard_cauchy(s)}
def lopsided(x): z = (x - x.mean()) / x.std(); return (z**3).mean()

print("share within two standard deviations (a bell: 95.4%), and how lopsided (a bell: 0)")
for name, f in draw.items():
    row = []
    for n in (1, 10, 100, 1000):
        m = np.concatenate([f((1000, n)).mean(1) for _ in range(10)])
        row.append(f"{np.mean(np.abs(m - m.mean()) < 2 * m.std()):6.1%} {lopsided(m):6.2f}")
    print(f"{name:17s}", "  |".join(row))

print("\nmiddle half of the means of n values without a mean:")
for n in (1, 100, 1000): m = r.standard_cauchy((2000, n)).mean(1); print(f"  n = {n:4d}: {np.quantile(m, .25):+.1f} to {np.quantile(m, .75):+.1f}")
