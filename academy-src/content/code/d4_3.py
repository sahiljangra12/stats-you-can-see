# How far can luck carry a rule? Yesterday is a sample, and we have chosen the rule that fits it best.
r = np.random.default_rng(6)
def lucky(rules, n, runs=60):
    """All rules are coins. How good does the best one look on n old cases?"""
    return np.mean([(r.binomial(n, .5, rules) / n).max() for _ in range(runs)])
print("rules tried    best on 50 old cases    on 500    on 5,000    the bound for 500")
for m in (1, 10, 1000, 100_000):
    b = .5 + np.sqrt(np.log(2 * m / .05) / (2 * 500))            # holds for all rules at once, in 95 of 100 cases
    print(f"{m:11,d} {lucky(m, 50):18.0%} {lucky(m, 500):13.0%} {lucky(m, 5000):10.0%} {b:14.0%}")

# And if tomorrow is not like yesterday?
r = np.random.default_rng(9)
P, y = world(1000)
for shift in (0, .5, 1.0):
    T, _ = world(1500); inside = T[:, 1] > .45 * np.sin(3 * (T[:, 0] - shift))
    truth = np.where(r.random(1500) < .15, ~inside, inside)
    print(f"the border has moved by {shift:.1f}: {np.mean(ask(P, y, T, 25) == truth):.0%} right")
