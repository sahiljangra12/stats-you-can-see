from itertools import product

# "If P then Q" is false in one case only: P is true and Q is false
implies = lambda p, q: (not p) or q

print("P      Q      if P then Q")
for p, q in product([True, False], repeat=2):
    print(f"{p!s:6s} {q!s:6s} {implies(p, q)}")

def always(rule, n=2):
    """Is the rule true in every possible world?"""
    return all(rule(*w) for w in product([True, False], repeat=n))

print("\nsame as 'if not Q then not P':", always(lambda p, q: implies(p, q) == implies(not q, not p)))
print("same as 'if Q then P'        :", always(lambda p, q: implies(p, q) == implies(q, p)))
