# Was that bad luck with one split? Repeat it 40 times.
one, two = [], []
for s in range(40):
    a = d.sample(frac=.5, random_state=s)
    b = d.drop(a.index)
    later = {n: g for n, _, g in cells(b, 1)}
    name, _, g = max(cells(a), key=lambda c: c[2])
    one.append(g)
    two.append(later[name])
print(f"the best group, where it was found : {np.mean(one):.1f} points on average")
print(f"the same group, looked at again    : {np.mean(two):.1f} points")
print(f"all CVs                            : {gap(d):.1f} points")
