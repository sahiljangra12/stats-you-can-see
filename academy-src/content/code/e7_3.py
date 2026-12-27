import numpy as np
rng = np.random.default_rng(7)

# Answer only questions about totals, and still give away one person
married = (p.status == "married or spouse present").to_numpy()
everyone, without_first = married.sum(), married[1:].sum()
print("total, and total without person 1:", everyone, without_first, "-> person 1 is", "married" if everyone - without_first else "not married")

# Repair: add noise to every answer. Epsilon says how much one person may change the odds.
def noisy(x, eps):
    return x + rng.laplace(0, 1 / eps)

print("\nepsilon   guess about person 1 is right   typical error of the total")
for eps in (0.1, 0.5, 1, 5):
    right = np.mean([(noisy(everyone, eps) - noisy(without_first, eps) > .5) == married[0] for _ in range(20_000)])
    err = np.mean([abs(noisy(everyone, eps) - everyone) for _ in range(20_000)])
    print(f"{eps:7.1f}   {right:29.0%}   {err:26.1f}")

many = np.mean([noisy(everyone, .5) - noisy(without_first, .5) for _ in range(1_000)])
print(f"\nask 1,000 times with epsilon 0.5 and take the mean of the differences: {many:.2f}")
