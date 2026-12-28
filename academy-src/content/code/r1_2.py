from math import sqrt
import numpy as np
# Every explanation must make a prediction. Then the table may answer.
years = list(first)
rate = lambda c: np.array([c[y][1] / c[y][0] for y in years])
births = lambda c: np.array([c[y][0] for y in years])
print("Bad air over the city? Then both clinics suffer alike.")
print(f"  the first was worse in {(rate(first) > rate(second)).sum()} of 6 years, {(rate(first) / rate(second)).min():.1f} to {(rate(first) / rate(second)).max():.1f} times")
print("Too many patients? Then full years are bad years, in every clinic.")
print(f"  the second had {births(second)[-1]:,} births in 1846, more than the first in {(births(first) < births(second)[-1]).sum()} of 6 years, and {rate(second)[-1]:.1%} died")

print("Something on the hands of those who come from the dead? Then washing must help.")
before, after = (4010, 459), (3556, 45)          # first clinic, 1846 and 1848. Washing began in May 1847
p, q = before[1] / before[0], after[1] / after[0]
se = sqrt(p * (1 - p) / before[0] + q * (1 - q) / after[0])
print(f"  1846: {p:.1%}   1848: {q:.1%}   difference {100 * (p - q):.1f} points, 95% interval {100 * (p - q - 1.96 * se):.1f} to {100 * (p - q + 1.96 * se):.1f}")
print(f"  second clinic, where nobody came from the dead: {rate(second)[-1]:.1%} and 1.3%")
