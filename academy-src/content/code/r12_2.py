# 2014: 166 papers were judged by two committees that did not know of each other. What did they agree on?
import numpy as np
both, only1, only2, none = 22, 21, 22, 101; n = both + only1 + only2 + none
print(f"{n} papers. The two committees disagreed on {only1 + only2}, that is {(only1 + only2) / n:.0%}\nof the {both + only1} papers that committee 1 accepted, committee 2 accepted {both}: {both / (both + only1):.0%}   with a coin it would be {(both + only2) / n:.0%}")
# Can one rebuild this? Each paper has a merit. A reviewer sees it, but through his own glasses.
r = np.random.default_rng(122); N = 200000; bell = lambda *s: np.sqrt(-2 * np.log(1 - r.random(s))) * np.cos(2 * np.pi * r.random(s))
merit = bell(N); one = .55 / (3 - 2 * .55)                                         # the marks of the committees went together with 0.55. So for one single reviewer it is less
def committee(k, share=.26): m = np.sqrt(one) * merit + np.sqrt((1 - one) / k) * bell(N); return m >= np.quantile(m, 1 - share)
top = merit >= np.quantile(merit, .9); print(f"\none reviewer agrees with another one only with {one:.2f}\n\nreviewers    the other committee agrees    the best tenth of the papers is rejected")
for k in (1, 3, 6, 12, 50): a, b = committee(k), committee(k); print(f"{k:9d} {(a & b).sum() / a.sum():26.0%} {1 - a[top].mean():33.0%}")
