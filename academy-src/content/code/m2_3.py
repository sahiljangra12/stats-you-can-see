# Euclid: take some primes, multiply them, add 1. No prime of the list divides the result.
def smallest_factor(n):
    d = 2
    while d * d <= n:
        if n % d == 0: return d
        d += 1
    return n

primes = [2]
for _ in range(7):
    product_ = 1
    for p in primes: product_ *= p
    new = smallest_factor(product_ + 1)
    print(f"{' x '.join(map(str, primes))} + 1 = {product_ + 1:,}   new prime: {new}")
    primes.append(new)
print("\nThe result itself need not be prime:", 2 * 3 * 5 * 7 * 11 * 13 + 1, "=", smallest_factor(30031), "x", 30031 // smallest_factor(30031))
