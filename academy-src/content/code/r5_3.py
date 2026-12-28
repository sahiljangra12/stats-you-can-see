# The coin is not enough. Three locks, and what happens if one of them stays open. The treatment does nothing.
r = np.random.default_rng(3)
def trial(envelope, blind, n=200):
    """n patients, two groups, a yes or no result. Returns the logarithm of the odds ratio, and its standard error."""
    ill = r.normal(size=n); coin = r.random(n) < .5
    if not envelope:                                            # the doctor sees the next lot, and sometimes sends a very ill patient home
        stay = ~(coin & (ill > .8) & (r.random(n) < .6)); ill, coin = ill[stay], coin[stay]
    well = r.random(ill.size) < 1 / (1 + np.exp(1.2 * ill))
    if not blind: well = np.where(coin & ~well, r.random(ill.size) < .08, well)     # hope helps when one looks at the result
    a, b, c, d = [(coin == g).astype(int) @ (well == w) + .5 for g, w in ((1, 1), (1, 0), (0, 1), (0, 0))]
    return np.log(a * d / (b * c)), (1 / a + 1 / b + 1 / c + 1 / d)**.5
print("coin  envelope  blind   odds of recovery,     trials that")
print("                        no effect would be 1   report a success")
for envelope, blind in ((1, 1), (0, 1), (1, 0), (0, 0)):
    R, se = np.array([trial(envelope, blind) for _ in range(4000)]).T
    print(f"yes   {'yes' if envelope else 'no ':8s}  {'yes' if blind else 'no ':5s} {np.exp(R.mean()):13.2f} {np.mean(R > 1.96 * se):22.1%}")
