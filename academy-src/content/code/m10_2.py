# Fish x and sharks y. Fish multiply, sharks eat them; sharks starve without fish. Fishing takes the share f of both.
def rule(x, y, f): return x * (1.0 - f) - .1 * x * y, .02 * x * y - y * (.6 + f)
def euler(x, y, f, h): a, b = rule(x, y, f); return x + h * a, y + h * b
def better(x, y, f, h):                                  # Runge and Kutta: look at four places before each step
    a1, b1 = rule(x, y, f); a2, b2 = rule(x + h / 2 * a1, y + h / 2 * b1, f)
    a3, b3 = rule(x + h / 2 * a2, y + h / 2 * b2, f); a4, b4 = rule(x + h * a3, y + h * b3, f)
    return x + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), y + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
def run(way, f=0., h=.05, years=200, x=50., y=15.):
    X, Y = [], []
    for _ in range(round(years / h)): x, y = way(x, y, f, h); X.append(x); Y.append(y)
    return X, Y
n = round(20 / .05)
print("most sharks in      years 1 to 20    years 181 to 200")
for name, way in (("simple steps", euler), ("better steps", better)): X, Y = run(way); print(f"{name:14s} {max(Y[:n]):17.1f} {max(Y[-n:]):19.1f}")
print("\nfishing      fish    sharks    share of sharks        (means over 200 years)")
for f in (0., .1, .2, .3):
    X, Y = run(better, f); a, b = sum(X) / len(X), sum(Y) / len(Y); print(f"{f:7.0%} {a:9.1f} {b:9.1f} {b / (a + b):18.1%}")
