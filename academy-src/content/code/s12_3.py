# A field of 20 x 20 squares. Fertile ground comes in patches. A new fertiliser does nothing at all.
r = np.random.default_rng(3)
def field(smooth):
    z = r.random((40, 40)) - .5
    for _ in range(smooth): z = (z + np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1)) / 5
    z = z[:20, :20]; return (z - z.mean()) / z.std()
def moran(z): return ((z[1:] * z[:-1]).sum() + (z[:, 1:] * z[:, :-1]).sum()) / 760 / (z ** 2).mean()
left = np.zeros((20, 20), bool); left[:, :10] = True                                     # fertiliser on the left half
chess = np.add.outer(np.arange(20), np.arange(20)) % 2 == 0                              # or on every second square
def alarm(z, m): a, b = z[m], z[~m]; return abs(a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / a.size + b.var(ddof=1) / b.size) > 1.96
print("patches     how alike neighbours are     false alarms:   half and half    every second square")
for s, name in ((0, "none"), (2, "small"), (10, "large")):
    Z = [field(s) for _ in range(1000)]
    print(f"{name:10s} {np.mean([moran(z) for z in Z]):24.2f} {np.mean([alarm(z, left) for z in Z]):32.1%} {np.mean([alarm(z, chess) for z in Z]):22.1%}")
# How does one test honestly in one field? Shuffle the squares and see how alike neighbours can be by chance.
z = field(2); s = [moran(r.random((20, 20)).ravel().argsort().argsort().reshape(20, 20) * 1. - 199.5) for _ in range(999)]
print(f"\none field: {moran(z):.2f}. In 999 shuffled fields the largest value was {max(s):.2f}")
