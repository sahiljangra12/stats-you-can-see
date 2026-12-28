# The price of a wrong belief. The weather is p. You believe q, and choose the lengths of your words by it.
names = ["sun", "cloud", "rain", "snow"]
def H(p): p = p[p > 0]; return -(p * np.log2(p)).sum()
def cross(p, q): m = p > 0; return -(p[m] * np.log2(q[m])).sum()
kl = lambda p, q: cross(p, q) - H(p)
desert, coast, naive = np.array([.90, .08, .015, .005]), np.array([.25, .25, .40, .10]), np.full(4, .25)
print("true weather   believed    bits needed   bits used   wasted")
for a, x in (("desert", desert), ("coast", coast)):
    for b, y in (("desert", desert), ("coast", coast), ("naive", naive)):
        print(f"{a:12s}   {b:8s} {H(x):12.2f} {cross(x, y):11.2f} {kl(x, y):8.2f}")

# The same number says how fast the days unmask a wrong belief.
r = np.random.default_rng(1)
day = np.searchsorted(np.cumsum(coast), r.random(100_000)); day = np.minimum(day, 3)
gain = np.log2(coast[day] / desert[day])
print(f"\nevidence from one day at the coast against 'desert': {gain.mean():.2f} bits on average")
print(f"days until the odds are 1000 to 1: about {np.log2(1000) / kl(coast, desert):.1f}, and against 'naive' {np.log2(1000) / kl(coast, naive):.0f}")
