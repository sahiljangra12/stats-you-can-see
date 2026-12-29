# Why did the model say this? Share out the forecast fairly among the columns: the mean of what each adds, over all orders (Shapley, 1953).
from itertools import permutations
names = ["income", "debt", "rent"]; mean = np.array([3., 2., 1.])
def shares(f, x):
    s = np.zeros(3)
    for o in permutations(range(3)):
        z = mean.copy()
        for j in o: before = f(z); z[j] = x[j]; s[j] += (f(z) - before) / 6
    return s
f1 = lambda z: 50 + 10 * (z[0] - 3) - 8 * (z[1] - 2) - 4 * (z[0] - 3) * (z[2] - 1)
x = np.array([2., 4., 2.]); s = shares(f1, x)
print(f"the usual person gets {f1(mean):.0f}, this one {f1(x):.0f}:  " + ", ".join(f"{a} {b:+.0f}" for a, b in zip(names, s)) + f"   together {s.sum():+.0f}")
# Two models that say the same for everybody, because rent is always half of the income minus a half. Who gets the blame?
f2 = lambda z: 50 + 10 * (z[0] - 3) - 8 * (z[1] - 2); f3 = lambda z: 50 + 20 * (z[2] - 1) - 8 * (z[1] - 2)
x = np.array([2., 4., .5]); print("\nthe same person, the same forecast, two models:")
for name, f in (("A", f2), ("B", f3)): print(f"model {name}: {f(x):.0f}   " + ", ".join(f"{a} {b:+.0f}" for a, b in zip(names, shares(f, x))))
# And what would have to change for a yes at 40 points? Several answers, all of them true.
print("\nfor 40 points it would need (model A): debt down by " + f"{(40 - f2(x)) / 8:.1f}, or income up by {(40 - f2(x)) / 10:.1f}")
