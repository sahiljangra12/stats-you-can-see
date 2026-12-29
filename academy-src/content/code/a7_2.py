# What has changed, when everything was allowed to change? Take the difference apart into directions.
D = full[0] - big[0]; u, s, v = np.linalg.svd(D); share = (s ** 2).cumsum() / (s ** 2).sum()
print("directions    of the change    right, slanted, with these only")
for k in (0, 1, 2, 4, 8, 16, 64): print(f"{k:10d} {share[k - 1] if k else 0:16.0%} {right(slanted, [big[0] + (u[:, :k] * s[:k]) @ v[:k], full[1], full[2], full[3]]):20.0%}")
print("\n                          right as before    right, slanted")
for name, w in (("the finished model", big), ("everything changed", full), ("addition of rank 8, on", lora[8]), ("addition of rank 8, off", big)): print(f"{name:26s} {right(X, w):14.0%} {right(slanted, w):20.0%}")
