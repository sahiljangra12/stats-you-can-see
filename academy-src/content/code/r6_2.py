# When may one compare without a lot? If one has measured what decided about taking part.
r = np.random.default_rng(4)
n = 20000
keen = r.random(n) < .5                                          # keen people take part more often, and earn more anyway
gets = r.random(n) < np.where(keen, .8, .2)
y0 = 20 + 10 * keen + r.normal(0, 4, n)
y = y0 + 3 * gets                                                # the course brings everybody 3
naive = y[gets].mean() - y[~gets].mean()
inside = [y[gets & (keen == k)].mean() - y[~gets & (keen == k)].mean() for k in (True, False)]
print(f"all together:             {naive:5.2f}")
print(f"among the keen:           {inside[0]:5.2f}\namong the others:         {inside[1]:5.2f}")
print(f"mean of the two:          {np.mean(inside):5.2f}   (truth: 3)")

share = np.where(keen, gets[keen].mean(), gets[~keen].mean())    # how probable was it that somebody like this takes part?
weight = np.where(gets, 1 / share, 1 / (1 - share))
print(f"the rare ones count more: {np.average(y[gets], weights=weight[gets]) - np.average(y[~gets], weights=weight[~gets]):5.2f}")

hidden = r.normal(size=n)                                        # and if something else decides, which nobody has written down?
gets2 = r.random(n) < 1 / (1 + np.exp(-hidden)); y2 = y0 + 4 * hidden + 3 * gets2
print(f"with a hidden reason:     {np.mean([y2[gets2 & (keen == k)].mean() - y2[~gets2 & (keen == k)].mean() for k in (True, False)]):5.2f}   and nothing in the table warns you")
