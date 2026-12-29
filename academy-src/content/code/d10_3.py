# A promise that needs no bell curve: a range that contains the price of nine out of ten diamonds.
import pandas as pd
d = pd.read_csv("diamonds.csv").iloc[::9]; d = d[d.carat < 2.6]; r = np.random.default_rng(5)
d = d.iloc[np.argsort(r.random(len(d)))]; c, y = np.log(d.carat.to_numpy()), d.price.to_numpy(float)
a, b, e = np.split(np.arange(len(d)), [2000, 3000])               # learn, measure the mistakes, try it out
w = np.polyfit(c[a], np.log(y[a]), 2); guess = np.exp(np.polyval(w, c))
def band(miss): k = int(np.ceil((len(miss) + 1) * .9)); return np.sort(miss)[k - 1]
q = band(abs(y[b] - guess[b])); f = band(abs(np.log(y[b] / guess[b])))
plain = abs(y - guess) <= q; share = abs(np.log(y / guess)) <= f
print(f"same width for all: price ± {q:,.0f} dollars.   As a share: from {np.exp(-f):.0%} to {np.exp(f):.0%} of the guess")
print("\nnew diamonds        how many    same width    as a share")
size = np.exp(c)
for name, g in (("all", e), ("up to 0.5 carat", e[size[e] <= .5]), ("0.5 to 1.2 carat", e[(size[e] > .5) & (size[e] <= 1.2)]), ("above 1.2 carat", e[size[e] > 1.2])):
    print(f"{name:18s} {len(g):8,d} {plain[g].mean():13.0%} {share[g].mean():13.0%}")
