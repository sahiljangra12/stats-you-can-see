import numpy as np, pandas as pd

d = pd.read_csv("countries_2022.csv")
X = d[["gdp_per_person", "energy_per_person_kwh", "co2_per_person"]]
keep = X.notna().all(axis=1) & (X > 0).all(axis=1)
X = np.log10(X[keep])                       # these run over factors of 100, so take logs
Z = (X - X.mean()) / X.std()                # no column may win because of its unit

C = np.cov(Z.T)                             # symmetric, so the directions are perpendicular
values, W = np.linalg.eigh(C)
order = values.argsort()[::-1]
values, W = values[order], W[:, order]
W = W * np.sign(W.sum(axis=0))              # the sign is a free choice: fix it

print(keep.sum(), "of", len(d), "countries have all three numbers")
print("share of variance:", (values / values.sum()).round(3))
print(pd.DataFrame(W, index=X.columns, columns=["PC1", "PC2", "PC3"]).round(2))

score = Z.to_numpy() @ W[:, 0]
names = d.loc[keep, "country"].to_numpy()
o = score.argsort()
print("lowest: ", ", ".join(names[o[:3]]))
print("highest:", ", ".join(names[o[-3:]]))
