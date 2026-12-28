# 42 patients with leukaemia, 1963. How many weeks did they stay well? Some were still well when they were last seen.
import pandas as pd
d = pd.read_csv("remission.csv")
def loglik(rate, g):
    """Fell ill after t weeks: ln(rate) - rate * t. Still well after t weeks: only -rate * t."""
    return (g.ended * np.log(rate) - rate * g.weeks).sum()
rates = np.arange(.001, .3, .0001)
for name, g in d.groupby("treatment"):
    L = np.array([loglik(q, g) for q in rates]); top = rates[L.argmax()]
    near = rates[L > L.max() - 1.92]
    print(f"{name:8s} {g.ended.sum():2d} relapses in {g.weeks.sum():3d} weeks: most likely rate {top:.3f} a week, {near[0]:.3f} to {near[-1]:.3f}")

a, b = (g for _, g in d.groupby("treatment"))
rate = lambda g: g.ended.sum() / g.weeks.sum()                   # the top of the hill, by calculus: events divided by time
two = loglik(rate(a), a) + loglik(rate(b), b)
one = loglik(rate(d), d)
print(f"\ntwo rates explain the data exp({two - one:.1f}) = {np.exp(two - one):,.0f} times better than a single one")
wrong = a[a.ended == 1]
print(f"with 6-MP, if one leaves out those still well: {rate(wrong):.3f} instead of {rate(a):.3f}")
