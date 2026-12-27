# A real file: 4,870 invented CVs. Where was the gap between the names largest? Search in one half, look again in the other.
d = pd.read_csv("cv.csv")
d["experience"] = pd.cut(d.years, [0, 4, 6, 9, 100], labels=["1-4 years", "5-6", "7-9", "10 or more"]).astype(str)
d["honours"] = d.honors.map({0: "no honours", 1: "honours"})
d["mail"] = d.email.map({0: "no e-mail", 1: "e-mail"})
gap = lambda x: 100 * (x[x.name_sounds == "white"].callback.mean() - x[x.name_sounds == "black"].callback.mean())

def cells(x, least=100):
    """All groups made from one or two of the four columns, if they hold at least 100 CVs."""
    for k in (1, 2):
        for cols in itertools.combinations(["experience", "honours", "mail", "gender"], k):
            for name, g in x.groupby(list(cols)):
                if len(g) >= least:
                    yield " + ".join(name), g.index, gap(g)

first = d.sample(frac=.5, random_state=1)
second = d.drop(first.index)
found = sorted(cells(first), key=lambda c: -c[2])
again = {name: g for name, _, g in cells(second, 1)}
print(f"all CVs: gap {gap(d):.1f} points. {len(found)} groups searched in the first half\n")
print("largest gaps in the first half     first   second half")
for name, _, g in found[:5]:
    print(f"{name:34} {g:5.1f}   {again.get(name, float('nan')):6.1f}")
