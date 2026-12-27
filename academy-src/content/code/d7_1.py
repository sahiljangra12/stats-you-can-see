import numpy as np
import pandas as pd

def k_means(X, k, seed, steps=100):
    """Assign every point to the nearest centre, move the centres, repeat."""
    rng = np.random.default_rng(seed)
    centres = X[rng.choice(len(X), k, replace=False)]
    for _ in range(steps):
        label = ((X[:, None] - centres) ** 2).sum(2).argmin(1)
        new = np.array([X[label == j].mean(0) if (label == j).any() else centres[j] for j in range(k)])
        if np.allclose(new, centres):
            break
        centres = new
    return label, ((X - centres[label]) ** 2).sum()

def best(X, k, tries=20):
    return min((k_means(X, k, s) for s in range(tries)), key=lambda r: r[1])

p = pd.read_csv("penguins.csv").dropna(subset=["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"])
raw = p[["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]]
Z = ((raw - raw.mean()) / raw.std()).to_numpy()

for name, X in (("in grams and millimetres", raw.to_numpy()), ("on one scale", Z)):
    label, _ = best(X, 3)
    print(name)
    print(pd.crosstab(p.species, pd.Series(label, p.index, name="group")).to_string(), "\n")
