# Checking many cases is not a proof. Euler's formula n*n + n + 41 gives primes ... for how long?
def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))

n = 0
while prime(n * n + n + 41):
    n += 1
v = n * n + n + 41
print(f"prime for n = 0 to {n - 1}, then n = {n} gives {v} = {int(v**0.5)} x {v // int(v**0.5)}")

# Circles: n points on a circle, all joined by lines. Into how many pieces is it cut (at most)?
from math import comb
print("points:", list(range(1, 9)))
print("pieces:", [1 + comb(k, 2) + comb(k, 4) for k in range(1, 9)], " doubling would give 32 at n = 6")
