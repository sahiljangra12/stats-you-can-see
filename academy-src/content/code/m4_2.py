# In a room with n people: how likely is it that two share a birthday? Count the opposite.
def shared(n, days=365):
    different = 1.0
    for i in range(n): different *= (days - i) / days
    return 1 - different

for n in (5, 10, 20, 22, 23, 30, 50): print(f"{n:3d} people  {comb(n, 2):5d} pairs   {shared(n):6.1%}")

# Counting twice: 1..1000 divisible by 2 or by 3
a, b, both = 1000 // 2, 1000 // 3, 1000 // 6
print("\ndivisible by 2 or 3:", a, "+", b, "-", both, "=", a + b - both, " check:", sum(n % 2 == 0 or n % 3 == 0 for n in range(1, 1001)))
