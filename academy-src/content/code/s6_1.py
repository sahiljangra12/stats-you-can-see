import numpy as np
from math import lgamma
# A lake. We catch 100 fish, mark them, and let them go. Later we catch 80, and 8 of them carry a mark. How many fish are there?
marked, second, seen = 100, 80, 8
def ln_comb(n, k): return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
def loglik(N):                                                  # how probable is "8 of 80" in a lake with N fish?
    return ln_comb(marked, seen) + ln_comb(N - marked, second - seen) - ln_comb(N, second)
lakes = np.arange(marked + second - seen, 6001)
L = np.array([loglik(int(N)) for N in lakes])
print("fish in the lake    chance to see just 8 marks")
for N in (300, 600, 1000, 2000, 4000): print(f"{N:10,d} {np.exp(loglik(N)):22.4f}")
best = lakes[L.argmax()]
print(f"\nthe least surprising lake has {best:,} fish")
near = lakes[L > L.max() - 1.92]                                # not much worse than the best: within 1.92 on the log scale
print(f"lakes that explain it nearly as well: {near[0]:,} to {near[-1]:,}")
