# Four plans for a river. For each one: what it brings to 1,000 people a year, in euros. Who is asked?
plans = {"leave it as it is": [(1000, 0)], "dam": [(900, 300), (100, -1500)], "small weirs": [(700, 120), (300, 0)], "dam, and the hundred are paid": [(900, 125), (100, 25)]}
def judge(parts): x = np.repeat([v for _, v in parts], [n for n, _ in parts]); return x.mean(), x.min(), (x < 0).sum(), np.median(x), (np.minimum(x, 0) * 2 + np.maximum(x, 0)).mean()
print("plan                              mean    the worst off    lose something    the one in the middle    losses count twice")
R = {k: judge(v) for k, v in plans.items()}
for k, (a, b, c, d, e) in R.items(): print(f"{k:32s} {a:5.0f} {b:16.0f} {c:17d} {d:24.0f} {e:21.0f}")
print("\nbest plan, if one looks at"); [print(f"   {name:26s} {max(R, key=lambda k: R[k][i] if i != 2 else -R[k][2] * 1000 + R[k][0])}") for i, name in enumerate(("the mean", "the worst off", "how many lose, then mean", "the one in the middle", "losses counted twice"))]
# And if one is not sure? With the chance p, the dam breaks once in its life. Harm 20,000 for each of the hundred below it.
print("\nchance that it breaks    dam, mean    for the hundred below"); [print(f"{p:17.0%} {R['dam'][0] - p * 20000 * .1:16.0f} {-1500 - p * 20000:20.0f}") for p in (0, .01, .05, .1)]
