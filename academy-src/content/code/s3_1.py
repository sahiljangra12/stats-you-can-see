import numpy as np
# A random variable is a number that depends on chance. Two dice, and four things one can ask of them
r = np.random.default_rng(0)
values = np.arange(2, 13)
chance = np.array([1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]) / 36

mean = (values * chance).sum()
variance = ((values - mean) ** 2 * chance).sum()
print("expected value:", round(mean, 4), "  variance:", round(variance, 4), "  standard deviation:", round(variance**0.5, 4))

throws = r.integers(1, 7, (100_000, 2)).sum(1)
print("100,000 throws: mean", throws.mean().round(3), " variance", throws.var().round(3))

one = 35 / 12                                   # variance of a single die
print("variances add up if the dice do not know each other:", round(one + one, 4))
same = 2 * r.integers(1, 7, 100_000)            # one die, counted twice
print("one die counted twice: mean", same.mean().round(2), " variance", same.var().round(2), " (four times one die)")
