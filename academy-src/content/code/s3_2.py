from math import exp, factorial
# Four machines. Each makes chance in its own way, and each has its own shape.
n, r = 100_000, np.random.default_rng(1)
u = r.random((n, 40))
machines = {
    "add 40 small pushes      ": (u - 0.5).sum(1),
    "multiply 40 small factors": np.prod(1 + 0.3 * (u - 0.5) * 2, axis=1),
    "count 40 rare chances    ": (u < 0.05).sum(1),
    "wait for the first hit   ": r.exponential(20, n)}
print("machine                        mean  median  largest / median")
for name, x in machines.items():
    print(f"{name}  {x.mean():8.2f} {np.median(x):7.2f}  {x.max() / np.median(x) if np.median(x) > .5 else float('nan'):8.1f}")

x = machines["add 40 small pushes      "]
print("\nadding: within one standard deviation", f"{np.mean(np.abs(x - x.mean()) < x.std()):.1%}", " within two", f"{np.mean(np.abs(x - x.mean()) < 2 * x.std()):.1%}")
x = np.log(machines["multiply 40 small factors"])
print("multiplying, after a logarithm: within one", f"{np.mean(np.abs(x - x.mean()) < x.std()):.1%}", " within two", f"{np.mean(np.abs(x - x.mean()) < 2 * x.std()):.1%}")
