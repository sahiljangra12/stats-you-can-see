# What a bad thermometer does. Salt and blood pressure, invented: one more gram of salt means 2 points more.
r = np.random.default_rng(5)
n = 20_000
salt = r.normal(9, 2, n); pressure = 110 + 2 * salt + r.normal(0, 10, n)
slope = lambda x, y: np.cov(x, y)[0, 1] / np.var(x, ddof=1)
print("salt measured           slope    predicted")
print(f"exactly              {slope(salt, pressure):8.2f}      2.00")
for name, error in (("one day, scatter 2  ", 2), ("one day, scatter 4  ", 4)):
    print(f"{name} {slope(salt + r.normal(0, error, n), pressure):8.2f} {2 * 2**2 / (2**2 + error**2):9.2f}")
days = salt[:, None] + r.normal(0, 4, (n, 8))
print(f"mean of eight days   {slope(days.mean(1), pressure):8.2f} {2 * 4 / (4 + 16 / 8):9.2f}")

# Two measurements of the same people are enough to repair it
again = np.corrcoef(days[:, 0], days[:, 1])[0, 1]
print(f"\ntwo days agree with each other: {again:.2f}.  Repaired: {slope(days[:, 0], pressure) / again:.2f}")
print(f"error in the pressure instead: {slope(salt, pressure + r.normal(0, 20, n)):.2f}")
