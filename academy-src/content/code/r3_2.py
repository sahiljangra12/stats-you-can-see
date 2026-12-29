# Why do they differ? One thing stands in the table: how far from the equator the trial was.
x = d.latitude.to_numpy(float); near = x < 30
for name, g in (("near the equator", near), ("far from it", ~near)):
    q = ((y[g] - together(y[g], v[g])[0]) ** 2 / v[g]).sum(); h = 1 / v[g]; t2 = max(0, (q - (g.sum() - 1)) / (h.sum() - (h ** 2).sum() / h.sum()))
    m, s = together(y[g], v[g], t2); print(f"{name:18s} {g.sum()} trials   {np.exp(m):.2f}   ({np.exp(m - 1.96 * s):.2f} to {np.exp(m + 1.96 * s):.2f})")
def line(spread):
    w = 1 / (v + spread); A = np.column_stack([np.ones(k), x]); H = (A * w[:, None]).T @ A; b = np.linalg.solve(H, (A * w[:, None]).T @ y); return b, np.linalg.inv(H), ((y - A @ b) ** 2 * w).sum()
lo, hi = 0., 5.
for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if line(mid)[2] > k - 2 else (lo, mid)     # the spread that is still left
b, V, _ = line(lo)
print(f"\nspread between the trials: {tau2:.2f}, and {lo:.2f} once the latitude is known")
for l in (13, 33, 55): print(f"at {l} degrees one expects {np.exp(b[0] + b[1] * l):.2f}")
