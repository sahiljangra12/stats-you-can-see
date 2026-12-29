# Edward Lorenz, 1963: three simple rules for warm air that rises and cold air that sinks.
def weather(start, days, h=.005):
    x, y, z = start; out = []
    def rule(x, y, z): return 10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z
    for i in range(round(days / h)):
        a = rule(x, y, z); b = rule(x + h / 2 * a[0], y + h / 2 * a[1], z + h / 2 * a[2])
        c = rule(x + h / 2 * b[0], y + h / 2 * b[1], z + h / 2 * b[2]); d = rule(x + h * c[0], y + h * c[1], z + h * c[2])
        x, y, z = (v + h / 6 * (p + 2 * q + 2 * r + s) for v, p, q, r, s in zip((x, y, z), a, b, c, d)); out.append(x)
    return out
true = weather((1., 1., 20.), 60)
print("first error      good forecast until time")
for e in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9):
    other = weather((1. + e, 1., 20.), 60); bad = [i for i in range(len(true)) if abs(true[i] - other[i]) > 5]
    print(f"{e:11.0e} {bad[0] * .005:22.1f}")
# The single forecast fails. But do the two worlds have the same climate?
long1, long2 = weather((1., 1., 20.), 400), weather((5., -3., 12.), 400)
for w in (long1, long2): m = sum(w) / len(w); print(f"\nspread of x: {(sum((v - m) ** 2 for v in w) / len(w)) ** .5:.1f}, share of the time on the right side: {sum(v > 0 for v in w) / len(w):.0%}", end="")
print()
