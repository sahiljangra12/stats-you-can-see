import numpy as np
from scipy import stats

def log_rank(d, a, b):
    """At every relapse: how many did we see in group a, how many would we expect if the groups were alike?"""
    seen = expected = variance = 0
    for t in sorted(set(d.weeks[d.ended == 1])):
        risk = d[d.weeks >= t]
        n, na = len(risk), (risk.treatment == a).sum()
        now = d[(d.weeks == t) & (d.ended == 1)]
        k = len(now)
        seen += (now.treatment == a).sum()
        expected += k * na / n
        if n > 1:
            variance += k * (na / n) * (1 - na / n) * (n - k) / (n - 1)
    chi = (seen - expected) ** 2 / variance
    return seen, expected, chi, stats.chi2.sf(chi, 1)

seen, expected, chi, p = log_rank(d, "6-MP", "placebo")
print(f"relapses with 6-MP: {seen}, expected {expected:.1f}")
print(f"chi-square {chi:.2f}, p = {p:.6f}")

rate = d.groupby("treatment").apply(lambda g: g.ended.sum() / g.weeks.sum(), include_groups=False)
print(f"rate ratio, placebo against 6-MP: {rate['placebo'] / rate['6-MP']:.1f}")
