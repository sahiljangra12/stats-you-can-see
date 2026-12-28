import random
# A program that finds the middle value. It looks right, and the example works.
def middle(values):
    s = sorted(values)
    return s[len(s) // 2]
print("middle of 3, 1, 2:", middle([3, 1, 2]))

# Say what must always be true, and let the computer look for an example against it.
def promise(f, x):
    m = f(x)
    return sum(v < m for v in x) <= len(x) / 2 and sum(v > m for v in x) <= len(x) / 2 and f([-v for v in x]) == -m
def attack(f, tries=2000, seed=1):
    r = random.Random(seed)
    for i in range(1, tries + 1):
        x = [round(r.random() * 200 - 100) for _ in range(1 + int(r.random() * 9))]
        if not promise(f, x): return i, x
    return tries, None
def shrink(f, x):
    """Throw away what is not needed for the mistake, and make the numbers small."""
    small = True
    while small:
        small = False
        for y in [x[:i] + x[i + 1:] for i in range(len(x)) if len(x) > 1] + [x[:i] + [int(x[i] / 2)] + x[i + 1:] for i in range(len(x)) if x[i]]:
            if not promise(f, y): x, small = y, True; break
    return x
n, bad = attack(middle)
print(f"found against it after {n} tries: {bad}\nshrunk to: {shrink(middle, bad)}")

def middle2(values):
    s = sorted(values); n = len(s)
    return (s[(n - 1) // 2] + s[n // 2]) / 2
print("repaired:", attack(middle2))
