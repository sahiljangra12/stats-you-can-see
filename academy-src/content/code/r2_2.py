# Three explanations. Each must say beforehand what it expects in each of four situations.
# Chance of a right answer:    knows+seen  knows+hidden  ignorant+seen  ignorant+hidden
ideas = {"the horse can count    ": (.9, .9, .9, .9),
         "a secret sign, on purpose": (.9, .1, .1, .1),
         "it reads the questioner  ": (.9, .1, .1, .1),
         "pure guessing            ": (.1, .1, .1, .1)}
seen = ((56, 50), (35, 2), (31, 3), None)        # what was found. The fourth was not needed.
def fits(p): return np.prod([comb(n, k) * q**k * (1 - q)**(n - k) for q, t in zip(p, seen) if t for n, k in [t]])

import numpy as np
best = max(fits(p) for p in ideas.values())
for name, p in ideas.items(): print(f"{name:26s} fits {fits(p) / best:8.1g} times as well as the best")
print("\nTwo ideas predict the same. No table can part them. A new test is needed:")
print("strangers ask, who know no secret sign, and the owner is far away.")
