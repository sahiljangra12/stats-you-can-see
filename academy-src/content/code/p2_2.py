def compare(treated, n1, control, n0):
    """Risks per 100,000, their difference and ratio with 95% intervals, and how many must be vaccinated to prevent one case."""
    p1, p0 = treated / n1, control / n0
    se_d = np.sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
    se_l = np.sqrt(1 / treated - 1 / n1 + 1 / control - 1 / n0)
    lo, hi = np.exp(np.log(p1 / p0) + np.array([-1.96, 1.96]) * se_l)
    print(f"  risk {1e5*p1:.1f} against {1e5*p0:.1f} per 100,000")
    print(f"  fewer cases per 100,000: {1e5*(p0-p1):.1f} (95% interval {1e5*(p0-p1-1.96*se_d):.1f} to {1e5*(p0-p1+1.96*se_d):.1f})")
    print(f"  risk ratio {p1/p0:.2f} ({lo:.2f} to {hi:.2f}), so {100*(1-p1/p0):.0f}% fewer cases")
    print(f"  vaccinate {1/(p0-p1):,.0f} children to prevent one case")

row = lambda e, g: d[(d.experiment == e) & (d.group == g)].iloc[0][["paralytic", "children"]].astype(float)

print("chance decided (vaccine against placebo)")
compare(*row("RandomizedControl", "Vaccinated"), *row("RandomizedControl", "Placebo"))
print("volunteers against everybody in the neighbouring grades")
compare(*row("ObservedControl", "Vaccinated"), *row("ObservedControl", "Controls"))
print("placebo volunteers against families who said no")
compare(*row("RandomizedControl", "Placebo"), *row("RandomizedControl", "NotInoculated"))
