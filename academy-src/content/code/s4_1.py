import numpy as np
# The mean of n dice, thrown again and again. How much does it still jump?
r = np.random.default_rng(1)
one = np.sqrt(35 / 12)                          # standard deviation of a single die
print("dice     jumps by   predicted    in 1 of 20 cases further away than")
for n in (1, 4, 16, 64, 256, 1024):
    means = 1 + 6 * r.random((20000, n)) // 1 if n < 300 else np.array([(1 + 6 * r.random((500, n)) // 1).mean(1) for _ in range(40)]).ravel()
    means = means.mean(1) if means.ndim == 2 else means
    print(f"{n:4d} {means.std():12.3f} {one / np.sqrt(n):11.3f} {np.quantile(np.abs(means - 3.5), .95):18.2f}")

heads = r.random(1_000_000) < 0.5
print("\ntosses    share of heads   heads too many")
for n in (10, 100, 10_000, 1_000_000):
    print(f"{n:9,d} {heads[:n].mean():12.4f} {heads[:n].sum() - n / 2:14.0f}")
