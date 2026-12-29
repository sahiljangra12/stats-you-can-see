# Red points in the middle, blue ones all around. No straight street exists. Give each point a height.
r = np.random.default_rng(66); q, far = 2 * np.pi * r.random(120), np.concatenate([r.random(60), 1.6 + r.random(60)])
Z, t = np.column_stack([far * np.cos(q), far * np.sin(q)]), np.repeat([1., -1.], 60)
def right(K, t, C): a, b = svm(K, t, C, 50); return ((K @ (a * t) + b) * t > 0).mean(), (a > 1e-5).sum()
print(f"flat:                         {right(Z @ Z.T, t, 10)[0]:.0%} right")
H = np.column_stack([Z, (Z ** 2).sum(1)]); print(f"with the height x² + y²:      {right(H @ H.T, t, 10)[0]:.0%} right")
# One never needs the height itself, only how alike two points are. This number may be calculated directly.
def alike(A, B, width): return np.exp(-((A[:, None] - B[None]) ** 2).sum(2) / (2 * width ** 2))
s, m = right(alike(Z, Z, 1.), t, 10); print(f"only with likeness:           {s:.0%} right, {m} points decide")
a, b = np.array([1., 2]), np.array([3., 1]); lift = lambda v: np.array([v[0] ** 2, v[1] ** 2, 2 ** .5 * v[0] * v[1]])
print(f"\nthe same number in two ways: lift both and multiply {lift(a) @ lift(b):.0f}, or multiply and square {(a @ b) ** 2:.0f}")
