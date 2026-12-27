# Induction: a first domino, and a reason why each one knocks over the next.
# Claim: 1 + 3 + 5 + ... (n odd numbers) = n * n
total = 0
for n in range(1, 6):
    step = 2 * n - 1
    print(f"{total:3d} + {step} = {total + step:3d} = {n} x {n}")
    total += step

# The step in general, with letters instead of examples. [1, 2, 1] stands for k*k + 2k + 1
def times(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x * y
    return out

print("\nold square plus next angle:", [1, 0 + 2, 0 + 1])
print("(k + 1) times (k + 1)     :", times([1, 1], [1, 1]))
