# 60 columns, and only 4 of them matter. Two kinds of price: on the squares, or on the plain sizes.
r = np.random.default_rng(7)
n, p = 80, 60
w = np.zeros(p); w[[3, 17, 30, 44]] = (3, -2, 1.5, 1)
X = r.normal(size=(n, p)); y = X @ w + r.normal(0, 2, n)
def lasso(X, y, price, rounds=300):
    """One column after the other: take its best weight, and pull it towards zero by a fixed amount."""
    b = np.zeros(X.shape[1]); size = (X**2).sum(0); left = y.copy()
    for _ in range(rounds):
        for j in range(X.shape[1]):
            left += X[:, j] * b[j]; c = X[:, j] @ left
            b[j] = np.sign(c) * max(0, abs(c) - price) / size[j]; left -= X[:, j] * b[j]
    return b
models = {"least squares": np.linalg.lstsq(X, y, rcond=None)[0], "price on squares": np.linalg.solve(X.T @ X + 10 * np.eye(p), X.T @ y), "price on sizes": lasso(X, y, 30)}
print("model               columns used    error of the weights    the four that matter")
for name, b in models.items(): print(f"{name:18s} {(abs(b) > 1e-9).sum():10d} {((b - w)**2).sum():21.2f}       {np.round(b[[3, 17, 30, 44]], 1)}")
