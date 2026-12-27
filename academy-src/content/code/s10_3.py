# Eight schools tried the same kind of coaching (Rubin 1981): effect in points and its standard error
rng = np.random.default_rng(5)
y = np.array([28, 8, -3, 7, -1, 1, 18, 12.0])
se = np.array([15, 10, 16, 11, 9, 11, 10, 18.0])

def sample(n, burn=2_000):
    """Schools differ: effect_j ~ Normal(mu, tau). Draw mu, all effects and tau in turn."""
    mu, tau, keep = 8.0, 5.0, []
    for i in range(n + burn):
        w = 1 / se**2 + 1 / tau**2
        eff = rng.normal((y / se**2 + mu / tau**2) / w, 1 / np.sqrt(w))
        mu = rng.normal(eff.mean(), tau / np.sqrt(8))
        new = tau + rng.normal(0, 6)                  # a Metropolis step for tau, flat prior above 0
        logp = lambda t: -8 * np.log(t) - ((eff - mu)**2).sum() / (2 * t * t)
        if new > 0 and np.log(rng.random()) < logp(new) - logp(tau):
            tau = new
        if i >= burn:
            keep.append([mu, tau, *eff])
    return np.array(keep)

D = sample(40_000)
print("school   alone          together")
for j, s in enumerate("ABCDEFGH"):
    print(f"  {s}   {y[j]:4.0f} ± {se[j]:2.0f}      {D[:, 2+j].mean():5.1f} ± {D[:, 2+j].std():.1f}")
print(f"\nmean effect of all schools: {D[:, 0].mean():.1f} ± {D[:, 0].std():.1f}")
print(f"chance that A beats C     : {(D[:, 2] > D[:, 4]).mean():.2f}")
