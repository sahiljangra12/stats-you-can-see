# Can throwing away repair a picture? Add noise to every pixel, then keep k layers.
rng = np.random.default_rng(3)
noise = rng.normal(0, 25, P.shape)
N = P + noise
Un, sn, Vn = np.linalg.svd(N, full_matrices=False)
rms = lambda D: np.sqrt((D**2).mean())

print("typical error of the noisy picture:", round(rms(N - P), 1))
E_ = {k: rms(Un[:, :k] * sn[:k] @ Vn[:k] - P) for k in range(1, 97)}
for k in (1, 5, 10, 15, 20, 30, 50, 96):
    print(f"{k:3d} layers kept: error {E_[k]:5.1f}")
best = min(E_, key=E_.get)
print("best number of layers:", best, "with error", round(E_[best], 1))

edge = 25 * (np.sqrt(96) + np.sqrt(144))
print("\nstrongest layer that pure noise makes:", round(np.linalg.svd(noise, compute_uv=False)[0], 1))
print("rule of thumb for that number        :", round(edge, 1))
print("layers of the noisy picture above it :", int((sn > edge).sum()))
