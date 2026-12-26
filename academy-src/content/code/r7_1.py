import numpy as np
rng = np.random.default_rng(3)
n, true_effect = 100_000, 0.5

def slope(y, *columns):
    """Least squares. Returns the slope of the first column."""
    X = np.column_stack([np.ones(len(y)), *columns])
    return np.linalg.lstsq(X, y, rcond=None)[0][1]

# fork: Z causes both
Z = rng.normal(size=n); X = Z + rng.normal(size=n); Y = true_effect*X + Z + rng.normal(size=n)
print(f"fork      alone {slope(Y, X):.2f}   holding Z constant {slope(Y, X, Z):.2f}")

# pipe: X works partly through Z
X = rng.normal(size=n); Z = X + rng.normal(size=n); Y = true_effect*X + Z + rng.normal(size=n)
print(f"pipe      alone {slope(Y, X):.2f}   holding Z constant {slope(Y, X, Z):.2f}")

# collider: both cause Z
X = rng.normal(size=n); Y = true_effect*X + rng.normal(size=n); Z = X + Y + rng.normal(size=n)
print(f"collider  alone {slope(Y, X):.2f}   holding Z constant {slope(Y, X, Z):.2f}")
