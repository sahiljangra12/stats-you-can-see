import numpy as np

# where a bike rented today is tomorrow: columns = from, rows = to
A = np.array([[0.8, 0.1],    # to the park
              [0.2, 0.9]])   # to the station

def power_iteration(A, steps=60, seed=0):
    """Multiply again and again. The strongest direction wins."""
    v = np.random.default_rng(seed).normal(size=len(A))
    for _ in range(steps):
        v = A @ v
        v = v / np.linalg.norm(v)      # only the direction matters
    return v @ A @ v, v                # how much it is stretched, and where

lam, v = power_iteration(A)
print("eigenvalue by hand     ", round(lam, 6))
print("share of bikes         ", (v / v.sum()).round(4))

values, vectors = np.linalg.eig(A)     # the library
values, vectors = values.real, vectors.real
i = np.argmax(values)
print("eigenvalues by library ", np.sort(values)[::-1].round(6))
print("share by library       ", (vectors[:, i] / vectors[:, i].sum()).round(4))
