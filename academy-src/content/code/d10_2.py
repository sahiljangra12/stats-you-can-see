# The loud one can be repaired with a single number, learned from days that have passed.
old, new = slice(0, 1000), slice(1000, 5000)
odds = np.log(loud / (1 - loud))
def loss(T, s): p = np.clip(1 / (1 + np.exp(-odds[s] / T)), 1e-9, 1 - 1e-9); return -np.mean(np.where(rain[s], np.log(p), np.log(1 - p)))
grid = np.arange(.5, 5, .01); T = grid[np.argmin([loss(t, old) for t in grid])]
fixed = 1 / (1 + np.exp(-odds / T))
print(f"divide the log odds by {T:.2f}")
print(f"later days, mean squared error: {((loud[new] - rain[new])**2).mean():.3f} before, {((fixed[new] - rain[new])**2).mean():.3f} after")

# What is it good for? An umbrella costs 1, getting wet costs 5. So take it if the chance of rain is above 1 in 5.
cost = lambda p: np.where(p[new] > .2, 1, 5 * rain[new]).mean()
print(f"\ncost a day: always an umbrella 1.00, never {5 * rain[new].mean():.2f}, by the loud one {cost(loud):.2f}, repaired {cost(fixed):.2f}")
