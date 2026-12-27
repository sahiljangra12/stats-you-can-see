# How much more often than by chance do two words meet? Then keep 20 of 600 directions.
R = N.to_numpy()
expected = R.sum(1, keepdims=True) * total / total.sum()
P = np.maximum(0, np.log(np.maximum(R, 1e-9) / expected))
U, s, Vt = np.linalg.svd(P, full_matrices=False)
E = U[:, :20] * np.sqrt(s[:20])

print("arrows with 20 numbers:")
for q in ("bread", "whale", "red", "morning", "sister", "happy", "room"):
    print(f"  {q:8s}-> {nearest(E, q)}")
