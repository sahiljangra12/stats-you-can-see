def silhouette(X, label):
    """Mean of (b - a) / max(a, b): a = distance to the own group, b = to the nearest other group."""
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(2))
    out = []
    for i in range(len(X)):
        own = (label == label[i])
        if own.sum() == 1:
            out.append(0.0)
            continue
        a = D[i, own].sum() / (own.sum() - 1)
        b = min(D[i, label == j].mean() for j in set(label) if j != label[i])
        out.append((b - a) / max(a, b))
    return np.mean(out)

# The same question to penguins and to pure noise with the same shape
noise = np.random.default_rng(0).multivariate_normal(np.zeros(4), np.cov(Z.T), len(Z))
print("groups   penguins   noise")
for k in range(2, 7):
    print(f"{k:6}   {silhouette(Z, best(Z, k)[0]):8.2f}   {silhouette(noise, best(noise, k)[0]):5.2f}")
