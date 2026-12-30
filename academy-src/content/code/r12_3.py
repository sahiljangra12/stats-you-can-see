# Australia, March 2012: researchers write proposals for money. What does the choosing itself cost?
sent, days, funded = 3727, 34, 731; year = 230
print(f"{sent:,} proposals of {days} days each: {sent * days:,} days, or {sent * days / year:.0f} working years\nfor each proposal that was funded, {sent * days / funded:.0f} days were written\nwhoever hands in one every year has got nothing after 3 years with a chance of {(1 - funded / sent) ** 3:.0%}")
# Three ways to choose. The merit is invented, the glasses of the reviewers are those of the last program.
r = np.random.default_rng(123); M = 40 * sent; m = bell(M); win = funded / sent; best = m >= np.quantile(m, .9)
see = lambda k, extra=0.: np.sqrt(one) * m + np.sqrt((1 - one) / k + extra) * bell(M)
def ranked(s): return s >= np.quantile(s, 1 - win)
def lots(s, half=.5): ok = s >= np.quantile(s, 1 - half); return ok & (r.random(M) < win / half)
print(f"\n{'way of choosing':50s}{'merit':>7s}{'best tenth funded':>20s}{'days':>10s}")
for name, f, d in (("draw lots among all", r.random(M) < win, 1), ("long proposal, three reviewers, ranked", ranked(see(3)), 34), ("short proposal, seen less clearly, ranked", ranked(see(3, .1)), 8), ("short proposal, weak half out, then lots", lots(see(3, .1)), 8)): print(f"{name:50s}{m[f].mean():7.2f}{f[best].mean():20.0%}{sent * d:10,}")
