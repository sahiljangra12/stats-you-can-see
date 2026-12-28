# Walk downhill from 1,000 random places. In one landscape every valley is the deepest. In the other it is not.
r = np.random.default_rng(2)
def bowl(x): return (x**2).sum(-1)
def waves(x): return (x**2 + 6 * (1 - np.cos(2 * x))).sum(-1)      # a bowl with ripples
def bowl_slope(x): return 2 * x
def waves_slope(x): return 2 * x + 12 * np.sin(2 * x)
for d in (1, 2, 5):
    print(f"\n{d} direction{'s' if d > 1 else ''}      reached the deepest point   different ends")
    for name, f, slope in (("bowl  ", bowl, bowl_slope), ("ripples", waves, waves_slope)):
        x = r.uniform(-8, 8, (1000, d))
        for _ in range(3000): x = x - .02 * slope(x)
        ends = len(np.unique(np.round(x, 2) + 0., axis=0))
        print(f"  {name:12s} {np.mean(f(x) < 1e-3):18.1%} {ends:21d}")

# The test for a bowl: halfway between two points, the ground lies below the straight line
a, b = r.uniform(-8, 8, (2, 100_000, 2))
for name, f in (("bowl", bowl), ("ripples", waves)):
    print(f"{name}: below the line in {np.mean(f((a + b) / 2) <= (f(a) + f(b)) / 2 + 1e-12):.0%} of the cases")
