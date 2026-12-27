import numpy as np

# How much four people like five dishes, from 0 to 10
names = ["Ana", "Ben", "Cem", "Dora"]
A = np.array([[9, 8, 8, 1, 2],
              [8, 9, 7, 2, 1],
              [1, 2, 1, 9, 8],
              [2, 1, 2, 8, 9]], float)

U, s, Vt = np.linalg.svd(A, full_matrices=False)
print("strength of each layer:", s.round(2))
for k in (1, 2, 4):
    B = U[:, :k] * s[:k] @ Vt[:k]
    print(f"\n{k} of 4 layers, mean error {abs(A - B).mean():.2f}")
    print(B.round(1))
print("\nweights of the people in layer 2:", dict(zip(names, U[:, 1].round(2).tolist())))
