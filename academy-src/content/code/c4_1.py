import numpy as np
from math import log2, factorial
# Count the steps, not the seconds. A list of n names: find one, sort all, compare all with all.
def one_by_one(a, x):
    for i, v in enumerate(a):
        if v == x: return i + 1
def halving(a, x):
    lo, hi, steps = 0, len(a), 0
    while hi - lo > 1: steps += 1; mid = (lo + hi) // 2; lo, hi = (mid, hi) if a[mid] <= x else (lo, mid)
    return steps
print("names          one by one     halving")
for n in (1000, 1_000_000): a = range(n); print(f"{n:9,d} {one_by_one(a, n - 1):14,d} {halving(a, n - 1):11d}")

def show(seconds):
    for unit, s in (("universe ages", 4.35e17), ("years", 3.156e7), ("days", 86400), ("hours", 3600), ("minutes", 60), ("seconds", 1), ("ms", 1e-3)):
        if seconds >= s: return f"{seconds / s:,.0f} {unit}" if seconds / s < 1e6 else f"{seconds / s:.0e} {unit}"
    return "at once"
print("\na billion steps a second   n = 20         n = 60               n = 1,000,000")
for name, f in (("n", lambda n: n), ("n log n", lambda n: n * log2(n)), ("n squared", lambda n: n * n), ("2 to the n", lambda n: 2.**n if n < 1000 else 1e300), ("n factorial", lambda n: float(factorial(n)) if n < 100 else 1e300)):
    print(f"{name:24s} {show(f(20) / 1e9):14s} {show(f(60) / 1e9):20s} {show(f(1_000_000) / 1e9) if f(1_000_000) < 1e299 else 'never'}")
