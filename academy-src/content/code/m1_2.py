# An argument is valid if there is no world in which all premises are true and the conclusion is false
def counterexample(premises, conclusion):
    for p, q in product([True, False], repeat=2):
        if all(f(p, q) for f in premises) and not conclusion(p, q):
            return f"fails for P = {p}, Q = {q}"
    return "valid"

rule = lambda p, q: implies(p, q)
forms = {
    "P, so Q":         ([rule, lambda p, q: p],     lambda p, q: q),
    "not Q, so not P": ([rule, lambda p, q: not q], lambda p, q: not p),
    "Q, so P":         ([rule, lambda p, q: q],     lambda p, q: p),
    "not P, so not Q": ([rule, lambda p, q: not p], lambda p, q: not q),
}
print("Given: if P then Q.")
for name, (a, b) in forms.items():
    print(f"  {name:16s} {counterexample(a, b)}")

nonsense = counterexample([lambda p, q: p, lambda p, q: not p], lambda p, q: q)
print("\nFrom 'P' and 'not P' follows any Q:", nonsense)
