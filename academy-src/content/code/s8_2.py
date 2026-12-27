# 23 shuttle flights. Damage to the rings or not, and the temperature at the start.
hurt = rings.temp_f[rings.damage == 1]
fine = rings.temp_f[rings.damage == 0]
print(f"{len(hurt)} flights with damage, at {hurt.min()} to {hurt.max()} °F")
print(f"{len(fine)} flights without,     at {fine.min()} to {fine.max()} °F\n")

straight, _, _ = fit("how much", rings.damage, rings.temp_f)
bent, m, _ = fit("yes or no", rings.damage, rings.temp_f)

# how sure is the line? (inverse of the matrix from the last step)
X = np.column_stack([np.ones(len(rings)), rings.temp_f])
V = np.linalg.inv(X.T @ (X * (m * (1 - m))[:, None]))
chance = lambda e: 100 / (1 + np.exp(-e))
print("temperature   straight line   bent line   95% interval")
for t in (31, 53, 65, 81):
    x = np.array([1, t])
    e, half = x @ bent, 1.96 * np.sqrt(x @ V @ x)
    print(f"{t:6} °F {100 * (x @ straight):14.0f}% {chance(e):11.2f}% {chance(e - half):9.0f}% to {chance(e + half):.0f}%")
