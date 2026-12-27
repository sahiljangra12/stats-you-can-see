# A picture is a table too: 96 rows, 144 columns, brightness from 0 to 255
P = np.loadtxt("picture.csv", delimiter=",")
U, s, Vt = np.linalg.svd(P, full_matrices=False)
rows, cols = P.shape
share = np.cumsum(s**2) / np.sum(s**2)

print(f"{rows} x {cols} = {rows * cols:,} numbers, {len(s)} layers")
print("layers   numbers kept   part of the file   of the sum of squares   typical error")
for k in (1, 5, 10, 20, 40, 96):
    B = U[:, :k] * s[:k] @ Vt[:k]
    kept = k * (rows + cols + 1)
    print(f"{k:6d}   {kept:12,d}   {kept / P.size:15.0%}   {share[k-1]:20.1%}   {np.sqrt(((P - B)**2).mean()):13.1f}")

missing = np.sqrt((s[20:]**2).sum())
B = U[:, :20] * s[:20] @ Vt[:20]
print("\nerror of 20 layers, measured :", round(np.linalg.norm(P - B), 3))
print("from the layers left out     :", round(missing, 3))
