# The same model in three zones of depth: fish ~ depth + period, for each square metre swept.
fish["km"] = fish.depth_m / 1000
fish["late"] = (fish.years == "2000-2002").astype(int)

def change(d):
    """Factor between the periods, with a trusting and a careful 95% interval."""
    X = np.column_stack([np.ones(len(d)), d.km, d.late])
    y = d.fish.to_numpy(float)
    b, m, _ = fit("how many", y, d.km, d.late, exposure=d.area_m2.to_numpy())
    n, k = X.shape
    phi = ((y - m) ** 2 / m).sum() / (n - k)            # 1 if the counts wobble like a Poisson count
    A = np.linalg.inv(X.T @ (X * m[:, None]))
    B = A @ (X.T * (y - m) ** 2) @ X @ A * n / (n - k)  # uses the wobble that is really there
    band = lambda V: np.exp(b[2] + np.array([-1.96, 1.96]) * np.sqrt(V[2, 2]))
    return n, np.exp(b[2]), phi, band(A), band(B)

print("depth            trawls  factor   wobble   trusting         careful")
for name, lo, hi in (("800-1600 m", 800, 1600), ("1600-2500 m", 1600, 2500), ("below 2500 m", 2500, 9999), ("all", 0, 9999)):
    n, f, phi, t, c = change(fish[(fish.depth_m >= lo) & (fish.depth_m < hi)])
    print(f"{name:16} {n:5}   {f:5.2f}   {phi:6.0f}   {t[0]:.2f} to {t[1]:.2f}     {c[0]:.2f} to {c[1]:.2f}")
