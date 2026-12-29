import numpy as np
# Loans. The score is honest in both towns: of all people with "30%", 30% do not pay back. But in one town more people are poor.
r = np.random.default_rng(12); n = 200000
def town(lift): z = r.random(n) + r.random(n) + r.random(n) - 1.5; p = 1 / (1 + np.exp(-(lift + 2.2 * z))); return p, r.random(n) < p
A, B = town(-1.6), town(-.4)
def report(name, p, bad, cut):
    no = p > cut; print(f"{name:7s} {bad.mean():12.0%} {no.mean():13.0%} {(no & ~bad).sum() / (~bad).sum():22.0%} {(~no & bad).sum() / bad.sum():22.0%} {bad[no].mean():21.0%}")
print("said 30%, came true:", " and ".join(f"{b[(p > .28) & (p < .32)].mean():.0%}" for p, b in (A, B)))
head = "\n          do not pay     refused    refused, though honest    accepted, do not pay    of the refused, do not pay"
print(head + "      (one limit for all: 40%)"); report("town A", *A, .4); report("town B", *B, .4)
goal = (A[0] > .4)[~A[1]].mean(); cut = np.quantile(B[0][~B[1]], 1 - goal)
print(head + f"      (limit in B: {cut:.0%})"); report("town A", *A, .4); report("town B", *B, cut)
