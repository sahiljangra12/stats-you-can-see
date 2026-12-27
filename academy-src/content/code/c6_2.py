# An index that is stored with three decimals after every change. Cut off, or round?
rng = np.random.default_rng(1982)
steps = 2_800 * 460                                       # changes a day, trading days in 22 months
drift = 98.892 / steps                                    # so that the true index ends near 1,098.892
moves = rng.normal(drift, 0.02, steps)
moves += drift - moves.mean()

exact = 1000 + moves.sum()
cut = near = 1000.0
for m in moves:
    cut = math.floor((cut + m) * 1000) / 1000
    near = round(near + m, 3)
print(f"changes                 {steps:,}")
print(f"exact                   {exact:9.3f}")
print(f"rounded after each step {near:9.3f}")
print(f"cut off after each step {cut:9.3f}")
print(f"lost per step           {(exact - cut) / steps:.5f}")
