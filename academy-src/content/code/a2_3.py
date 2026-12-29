# The blame passes through every layer. What is left of it at the first one?
r = np.random.default_rng(5)
bends = {"sigmoid": (lambda z: 1 / (1 + np.exp(-z)), lambda z: (q := 1 / (1 + np.exp(-z))) * (1 - q)),
         "tanh":    (np.tanh, lambda z: 1 - np.tanh(z)**2),
         "relu":    (lambda z: np.maximum(0, z), lambda z: (z > 0).astype(float))}
def blame(bend, scale, layers=20, width=100):
    f, df = bends[bend]; W = [r.normal(0, scale / width**.5, (width, width)) for _ in range(layers)]
    h = r.normal(size=(50, width)); Z = []
    for w in W: z = h @ w; Z.append(z); h = f(z)
    g = r.normal(size=(50, width)); last = np.sqrt((g**2).mean())
    for w, z in zip(W[::-1], Z[::-1]): g = (g * df(z)) @ w.T
    return np.sqrt((g**2).mean()) / last
print("bend      size of the weights    share of the blame that reaches the first of 20 layers")
for bend, scale in (("sigmoid", 1), ("tanh", 1), ("tanh", 2), ("relu", 1), ("relu", 2**.5), ("relu", 2)):
    print(f"{bend:8s} {scale:12.2f} {np.mean([blame(bend, scale) for _ in range(20)]):26.1e}")
