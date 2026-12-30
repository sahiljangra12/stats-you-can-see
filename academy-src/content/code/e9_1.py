# Everything breaks at some time. A shop needs six things, each works 99.9% of the time. And the shop?
import numpy as np
from math import comb
hours = 365 * 24; p = .999; show = lambda a: f"{a:.4%}   {(1 - a) * hours:7.2f} hours a year"
print("one part                          ", show(p)); print("six parts, all needed             ", show(p ** 6)); two = 1 - (1 - p) ** 2; print("six parts, each one there twice   ", show(two ** 6))
b = .05; tw = 1 - ((1 - b) * (1 - p)) ** 2 - b * (1 - p); print("the same, but 5% of all failures\n   hit both at once               ", show(tw ** 6), "\n")                    # same room, same mistake, same power line
r = np.random.default_rng(91); N = 4_000_000; bad = 20; q = lambda: r.random(N) < (1 - p) * bad * (1 - b); both = r.random(N) < (1 - p) * bad * b; found = ((q() & q()) | both).mean(); print(f"tried out, with parts that are {bad} times worse: {found:.3%} of the time both are gone. By the formula: {((1 - b) * (1 - p) * bad) ** 2 + b * (1 - p) * bad:.3%}")
print("\nThe shop needs the strength of 100. It should survive the loss of one machine.\n\nmachines    each one    bought in all    paid for nothing    to survive two, buy")
for n in (2, 3, 5, 11): each = 100 / (n - 1); print(f"{n:8d} {each:11.0f} {n * each:16.0f} {n * each - 100:15.0f}%    {(n + 1) * each:16.0f}")
