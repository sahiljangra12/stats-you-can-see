def descend(f, start, rate, steps):
    p = np.array(start, float); way = [p.copy()]
    for _ in range(steps):
        p = p - rate * gradient(f, p); way.append(p.copy())
        if np.abs(p).max() > 1e6: break
    return np.array(way)

for rate in (0.01, 0.1, 0.3, 0.33):
    way = descend(height, (2, 1), rate, 50)
    print(f"step size {rate:4.2f}: after {len(way) - 1:2d} steps the height is {height(way[-1]):.3g}")

# The same with a million directions: nothing changes but the length of the list
r = np.random.default_rng(0)
a = r.uniform(0.5, 1.5, 1_000_000)              # how steep each direction is
p = r.normal(size=1_000_000)
print(f"\na million directions, height at first: {(a * p**2).sum():,.0f}")
for step in range(1, 31):
    p -= 0.5 * (2 * a * p)
    if step in (1, 5, 30): print(f"after {step:2d} steps: {(a * p**2).sum():.3g}")
