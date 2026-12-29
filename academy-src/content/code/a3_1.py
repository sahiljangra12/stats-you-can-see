import numpy as np, pandas as pd
d = pd.read_csv("digits.csv"); t = d.digit.to_numpy(); I = d.drop(columns="digit").to_numpy(float).reshape(-1, 8, 8) / 16
def show(p, top): return ["".join(" .:-=+*#%@"[int(min(9, max(0, 9 * v / top)))] * 2 for v in l) for l in p]
def slide(p, w):                                               # one small window, moved over the whole picture
    n, m = p.shape[0] - 2, p.shape[1] - 2; return np.array([[(p[i:i + 3, j:j + 3] * w).sum() for j in range(m)] for i in range(n)])
down = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]) / 3; across = down.T
one = I[10]; A, B, C = show(one, 1), show(np.maximum(0, slide(one, down)), 1), show(np.maximum(0, slide(one, across)), 1)
print(f"a handwritten {t[10]}        edges, dark to the right     edges, dark below")
for i in range(8): print(f"{A[i]:20s}   {(B[i - 1] if 0 < i < 7 else ''):24s}   {(C[i - 1] if 0 < i < 7 else '')}")
print(f"\nnumbers to learn, 8 windows of 3 x 3:            {8 * 9 + 8}\nnumbers to learn, each pixel with each of 288:   {64 * 288 + 288:,}")
s = np.zeros((10, 10)); s[1:9, 1:9] = one; moved = np.zeros((10, 10)); moved[2:10, 2:10] = one
print("picture moved by one step, answer of the window moved by one step:", np.allclose(slide(s, down)[:-1, :-1], slide(moved, down)[1:, 1:]))
