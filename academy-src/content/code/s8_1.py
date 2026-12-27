import numpy as np, pandas as pd

# For each kind of answer: average -> line, line -> average, and how much the answers wobble at that average
KIND = {
    "how much":  (lambda m: m,                  lambda e: e,                     lambda m: np.ones_like(m)),
    "yes or no": (lambda m: np.log(m / (1 - m)), lambda e: 1 / (1 + np.exp(-e)), lambda m: m * (1 - m)),
    "how many":  (np.log,                       np.exp,                          lambda m: m),
}

def fit(kind, y, *columns, exposure=1.0):
    """One recipe for the whole family. Returns the line, the averages and the number of steps."""
    y = np.asarray(y, float)
    X = np.column_stack([np.ones(len(y)), *columns])
    to_line, to_average, wobble = KIND[kind]
    known = np.log(np.ones(len(y)) * np.asarray(exposure))  # 0 if everybody was watched equally long
    b = np.zeros(X.shape[1])
    b[0] = to_line(y.mean()) - known.mean()            # start: a flat line
    for step in range(1, 50):
        m = to_average(X @ b + known)
        change = np.linalg.solve(X.T @ (X * wobble(m)[:, None]), X.T @ (y - m))
        b = b + change
        if abs(change).max() < 1e-9:
            break
    return b, to_average(X @ b + known), step

stones = pd.read_csv("diamonds.csv")
rings = pd.read_csv("orings.csv")
fish = pd.read_csv("fish.csv")

jobs = [
    ("price of a diamond",    "how much",  np.log(stones.price), np.log2(stones.carat), 1.0),
    ("damaged shuttle rings", "yes or no", rings.damage,         rings.temp_f,          1.0),
    ("fish in a net",         "how many",  fish.fish,            fish.depth_m / 1000,   fish.area_m2),
]
for name, kind, y, x, seen in jobs:
    b, m, steps = fit(kind, y, x, exposure=seen)
    left = y - m
    flat = abs(left.sum()) < 1e-3 and abs((left * x).sum()) < 1e-3
    print(f"{name:22} {kind:10} slope {b[1]:7.3f}   e^slope {np.exp(b[1]):5.2f}   {steps} steps   leftovers cancel: {flat}")
