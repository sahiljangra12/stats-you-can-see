import numpy as np, pandas as pd
r = np.random.default_rng(101)
# Two models. In truth the first one is right in 80% of the cases, the second one in 78%. A test with n questions decides.
def wins(n, a=.80, b=.78, same=.6, rounds=20000):
    """same: how much both find the same questions hard"""
    better = worse = 0; hard = r.random((rounds, 1)); w = np.empty(rounds)
    p11 = a * b + same * (min(a, b) - a * b); p10, p01 = a - p11, b - p11; u = r.random((rounds, 2)); m = n * (p10 + p01)          # only questions that divide them count
    s = np.sqrt(-2 * np.log(1 - u[:, 0])) * np.cos(2 * np.pi * u[:, 1]); d = n * (p10 - p01) + s * np.sqrt(n * (p10 + p01 - (p10 - p01) ** 2)); return (d > 0).mean()
print("questions    the better one is ahead    uncertainty of one result")
for n in (50, 200, 1000, 5000): print(f"{n:9d} {wins(n):26.0%} {1.96 * np.sqrt(.8 * .2 / n):20.1%}")
# The test has been on the internet for years. A third of its questions stood in the texts that the model has read.
print("\nquestions already seen    result in the old test    in fresh questions")
for seen in (0, .1, .33, .6): print(f"{seen:22.0%} {seen * .98 + (1 - seen) * .70:25.0%} {.70:21.0%}")
# Twenty versions of the same model. One shows the best.
best = [(r.random((20, 500)) < .8).mean(1).max() for _ in range(2000)]; print(f"\n20 equally good versions, 500 questions: the best one shows {np.mean(best):.1%} instead of 80%")
