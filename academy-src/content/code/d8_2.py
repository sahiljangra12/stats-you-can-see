# What if one forgets to bring the columns to the same scale?
raw, w = shadow(X - X.mean(0)); print(f"in the original units, the first shadow keeps {raw[0]:.1%}, and it is almost only {names[abs(w[:, 0]).argmax()]} ({abs(w[:, 0]).max():.3f})")
Y = X.copy(); Y[:, names.index("proline")] /= 1000; Y[:, names.index("ash")] *= 1000
raw2, w2 = shadow(Y - Y.mean(0)); print(f"proline in grams, ash in milligrams:   {raw2[0]:.1%}, almost only {names[abs(w2[:, 0]).argmax()]}")
# How many shadows are worth keeping? Shuffle each column on its own. What is left is luck.
r = np.random.default_rng(8); luck = np.array([shadow(np.column_stack([z[r.random(len(z)).argsort()] for z in Z.T]))[0] for _ in range(200)])
print("\nshadow   wines   shuffled, highest 5%")
for k in range(5): print(f"{k + 1:4d} {share[k]:9.1%} {np.quantile(luck[:, k], .95):12.1%}   {'more than luck' if share[k] > np.quantile(luck[:, k], .95) else 'could be luck'}")
