from math import comb, factorial
from itertools import product, permutations, combinations
# Three questions about the same four letters
L = "ABCD"
print("two letters, order counts, repeats allowed :", len(list(product(L, repeat=2))), "= 4^2")
print("two letters, order counts, no repeats      :", len(list(permutations(L, 2))), "= 4 x 3")
print("two letters, order does not count          :", len(list(combinations(L, 2))), "= 4 x 3 / 2")

print("\norders of a pack of 52 cards:", f"{factorial(52):.2e}")
print("hands of 5 cards           :", f"{comb(52, 5):,}")
print("passwords, 8 small letters :", f"{26**8:,}")
print("passwords, 12 small letters:", f"{26**12:,}")
