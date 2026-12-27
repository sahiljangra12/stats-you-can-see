# Induction: a first domino, and a reason why each one knocks over the next.
# Claim: 1 + 3 + 5 + ... (n odd numbers) = n * n
total = 0
for n in range(1, 6):
    step = 2 * n - 1
    print(f"{total:3d} + {step} = {total + step:3d} = {n} x {n}")
    total += step

# The step in general, with algebra instead of examples: k*k + (2k + 1) must be (k + 1)*(k + 1)
import sympy as sp
k = sp.symbols("k")
print("\n(k + 1)^2 - (k^2 + 2k + 1) =", sp.expand((k + 1)**2 - (k**2 + 2*k + 1)))
