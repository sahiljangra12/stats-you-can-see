from math import comb
# Berlin, 1904. A horse that counts? Oskar Pfungst's tests: (trials, right answers)
tests = {"reading numbers": ((42, 41), (49, 4)),
         "reading words  ": ((14, 14), (12, 0)),
         "adding         ": ((31, 29), (31, 3))}
print("                  questioner knows   does not know")
for name, ((n, a), (m, b)) in tests.items(): print(f"{name} {a:6d} of {n} = {a / n:4.0%} {b:7d} of {m} = {b / m:4.0%}")
print("horse sees the questioner:     50 of 56 =", f"{50 / 56:.0%}")
print("horse does not see him:         2 of 35 =", f" {2 / 35:.0%}")

def at_least(k, n, p): return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k, n + 1))
print(f"\n29 or more of 31 by guessing, one chance in ten each: {at_least(29, 31, .1):.0e}")
print(f"3 or more of 31 by guessing:                          {at_least(3, 31, .1):.0%}")
