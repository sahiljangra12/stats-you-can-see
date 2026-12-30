# The same model, the same penguins. How much of the weight belongs to the island?
p = pd.read_csv("penguins.csv").dropna(subset=["body_mass_g", "species", "island", "sex"]); y = p.body_mass_g.to_numpy(float) / 1000
D = lambda c: pd.get_dummies(p[c], drop_first=True).to_numpy(float)
def rest(*cols): X = np.column_stack([np.ones(len(y))] + [D(c) for c in cols]); return ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum(), X.shape[1]
full, k = rest("island", "species", "sex"); s2 = full / (len(y) - k); print(f"{len(y)} penguins, model: weight ~ island + species + sex\n\n                                          F for island    F for species    F for sex")
def table(order):
    F = {}; before, a = rest()
    for i, c in enumerate(order): now, b = rest(*order[:i + 1]); F[c] = (before - now) / (b - a) / s2; before, a = now, b
    return F
def last(c): r, a = rest(*[q for q in ("island", "species", "sex") if q != c]); return (r - full) / (k - a) / s2
one, two, three = table(["island", "species", "sex"]), table(["species", "island", "sex"]), {c: last(c) for c in ("island", "species", "sex")}
for name, F in (("one after the other, island first (R)", one), ("one after the other, species first (R)", two), ("each one as the last (SPSS, Stata)", three)): print(f"{name:40s} {F['island']:13.1f} {F['species']:16.1f} {F['sex']:12.1f}")
# And the simplest test of all. R and Excel ask different questions if one only presses the button.
g = pd.read_csv("gapminder.csv"); g = g[g.year == 2007]; a, b = g[g.continent == "Europe"].life_expectancy, g[g.continent == "Oceania"].life_expectancy; na, nb = len(a), len(b); va, vb = a.var() / na, b.var() / nb
t1 = (b.mean() - a.mean()) / np.sqrt(((na - 1) * a.var() + (nb - 1) * b.var()) / (na + nb - 2) * (1 / na + 1 / nb)); t2 = (b.mean() - a.mean()) / np.sqrt(va + vb)
print(f"\nlife expectancy, Oceania ({nb}) against Europe ({na}):  equal spreads assumed (Stata): t = {t1:.2f}     not assumed (R): t = {t2:.2f}")
