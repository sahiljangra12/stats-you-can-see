import numpy as np, pandas as pd
b = pd.read_csv("births.csv").dropna()
b["smokes"] = (b.smoker == "smoker").astype(int)
print(len(b), "births,", b.smokes.sum(), "to mothers who smoke")

def fit(y, *cols):
    X = np.column_stack([np.ones(len(y)), *cols]); k = X.shape[1]
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ beta
    bread = np.linalg.inv(X.T @ X)
    V = bread @ (X.T * e**2) @ X @ bread * len(y) / (len(y) - k)   # robust to unequal spread
    return beta[1], 1.96 * np.sqrt(V[1, 1])

g = b.weight_kg.to_numpy() * 1000
for name, cols in {"weight on smoking": [b.smokes], "… holding weeks constant": [b.smokes, b.weeks]}.items():
    est, half = fit(g, *cols)
    print(f"{name:27s}{est:7.0f} g   95% interval {est-half:5.0f} to {est+half:5.0f}")
est, half = fit(b.weeks.to_numpy().astype(float), b.smokes)
print(f"{'weeks on smoking':27s}{est:7.2f} weeks, interval {est-half:.2f} to {est+half:.2f}")
