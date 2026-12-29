# Two moons that reach into each other, with noise. How narrow may the likeness be, and how much may a mistake cost?
r = np.random.default_rng(606)
def moons(n):
    q, k = np.pi * r.random(n), np.arange(n) % 2; e = .55 * (r.random((n, 2)) + r.random((n, 2)) - 1)
    return np.column_stack([np.where(k, 1 - np.cos(q), np.cos(q)), np.where(k, .5 - np.sin(q), np.sin(q))]) + e, np.where(k, 1., -1.)
(A, u), (B, v) = moons(150), moons(4000)
print("how far a point is felt    cost of a mistake    right, learned    right, new    points that decide")
for width, C in ((3, 1), (1, 1), (.5, 1), (.1, 1), (.03, 1), (.5, .01), (.5, 100), (.5, 10000)):
    K = alike(A, A, width); a, b = svm(K, u, C, 200); f = K @ (a * u) + b; g = alike(B, A, width) @ (a * u) + b
    print(f"{width:15} {C:22} {(f * u > 0).mean():17.0%} {(g * v > 0).mean():13.0%} {(a > 1e-5 * C).sum():15d}")
