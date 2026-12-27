# Strangers: which penguins lie far from everybody, if we take the links between the measurements into account?
from scipy import stats

centre, C = Z.mean(0), np.cov(Z.T)
d2 = np.einsum("ij,jk,ik->i", Z - centre, np.linalg.inv(C), Z - centre)   # squared Mahalanobis distance
limit = stats.chi2.ppf(0.999, 4)
print(f"limit {limit:.1f}: {(d2 > limit).sum()} of {len(Z)} penguins, by luck we would expect {0.001 * len(Z):.1f}")

# inside each species
for s, g in p.groupby("species"):
    G = g[raw.columns].to_numpy(float)
    e = G - G.mean(0)
    q = np.einsum("ij,jk,ik->i", e, np.linalg.inv(np.cov(G.T)), e)
    i = q.argmax()
    print(f"{s:10} strangest: {q[i]:5.1f}  bill {G[i, 0]} x {G[i, 1]} mm, flipper {G[i, 2]:.0f} mm, {G[i, 3]:.0f} g, {g.sex.iloc[i]}")
