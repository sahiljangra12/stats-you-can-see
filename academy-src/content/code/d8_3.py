# A sheet of paper with 400 points, rolled up. Its true width and length are known to us, but not to the calculation.
r = np.random.default_rng(88); n = 400; turn, high = 1.5 * np.pi * (1 + 2 * r.random(n)), 20 * r.random(n)
R = np.column_stack([turn * np.cos(turn), high, turn * np.sin(turn)]); length = (turn * np.sqrt(1 + turn ** 2) + np.arcsinh(turn)) / 2
def agree(a, b): return abs(np.corrcoef(a, b)[0, 1])
s, w = shadow(R); P = (R - R.mean(0)) @ w
print(f"straight shadows: the first two keep {s[:2].sum():.0%}. Best agreement with the length of the sheet: {max(agree(P[:, k], length) for k in range(3)):.2f}")
# Do not jump through the air. Walk from neighbour to neighbour along the paper, and measure this way.
air = np.sqrt(((R[:, None] - R[None]) ** 2).sum(2))
def unroll(k):
    near = np.sort(air, 1)[:, k]; walk = np.where((air <= near[:, None]) | (air <= near[None]), air, np.inf)
    for m in range(n): walk = np.minimum(walk, walk[:, m, None] + walk[None, m])
    J = np.eye(n) - 1 / n; value, way = np.linalg.eigh(-.5 * J @ walk ** 2 @ J); return way[:, -1] * np.sqrt(value[-1])
print("\nneighbours    agreement with the length")
for k in (6, 8, 12, 30, 60): print(f"{k:6d} {agree(unroll(k), length):18.2f}")
