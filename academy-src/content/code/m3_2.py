# How many functions are there from a set with a elements to one with b?  b * b * ... = b^a
from itertools import product, permutations
from math import factorial
for a, b in ((2, 3), (3, 2), (3, 3), (4, 3)):
    every = list(product(range(b), repeat=a))
    one = [f for f in every if len(set(f)) == a]
    onto = [f for f in every if len(set(f)) == b]
    print(f"{a} -> {b}: {len(every):3d} functions = {b}^{a}, one-to-one {len(one)}, onto {len(onto)}, both {sum(f in onto for f in one)}")

# A relation that sorts things into classes: same remainder after division by 3
numbers = range(10)
classes = {}
for n in numbers: classes.setdefault(n % 3, []).append(n)
print("\nclasses:", list(classes.values()))
