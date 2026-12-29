# Where does it look? Cover one field of 2 x 2 after the other, and see how sure it still is.
n = te[(t[te] == 9) & (q == 9)][0]; p = run(I[n:n + 1], W)[3][0, 9]; M = np.zeros((4, 4))
for i in range(4):
    for j in range(4): C = I[n:n + 1].copy(); C[0, 2 * i:2 * i + 2, 2 * j:2 * j + 2] = 0; M[i, j] = run(C, W)[3][0, 9]
print(f"a 9, {p:.0%} sure. If one covers a field:")
for a, l in zip(show(I[n], 1)[::2], M): print("   " + a + "    " + "".join(f"{v:6.0%}" for v in l))
# A change too small to notice. Once by chance, once aimed.
def slope(P, T):
    h, g, f, s = run(P, W); back = (g == f[:, :, None]) * ((s - T) @ W[2].T)[:, :, None]; dh = back.reshape(-1, 4, 4, 12, 2, 2).transpose(0, 1, 4, 2, 5, 3).reshape(-1, 64, 12) * (h > 0)
    D = (dh @ W[0].T).reshape(-1, 8, 8, 9); G = np.zeros((len(P), 10, 10))
    for a in range(3):
        for b in range(3): G[:, a:a + 8, b:b + 8] += D[:, :, :, 3 * a + b]
    return G[:, 1:9, 1:9]
S = np.sign(slope(I[te], T[te])); N = np.sign(r.random(S.shape) - .5)
print("\nchange of each pixel    right, by chance    right, aimed")
for e in (0, 1, 2, 3): print(f"{e:9d} of 16 {right(run(np.clip(I[te] + e / 16 * N, 0, 1), W)[3], te):18.0%} {right(run(np.clip(I[te] + e / 16 * S, 0, 1), W)[3], te):15.0%}")
