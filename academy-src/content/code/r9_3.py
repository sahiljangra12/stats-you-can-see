# Whoever has 60 points or more gets a scholarship. The truth: it brings 3. Good students do better anyway, and not in a straight line.
r = np.random.default_rng(21); n = 4000
points = 100 * (r.random(n) + r.random(n)) / 2; got = points >= 60
later = 40 + .3 * points + 8 * np.sin(points / 12) + 3 * got + 8 * (r.random(n) + r.random(n) - 1)
def jump(p, y, width):
    s = abs(p - 60) < width; x, t = p[s] - 60, p[s] >= 60; A = np.column_stack([np.ones(s.sum()), t, x, x * t])
    w, *_ = np.linalg.lstsq(A, y[s], rcond=None); e = y[s] - A @ w; return w[1], np.sqrt((e @ e / (s.sum() - 4)) * np.linalg.inv(A.T @ A)[1, 1]), s.sum()
print(f"all with against all without: {later[got].mean() - later[~got].mean():+.1f}\n\npoints from the line    people    jump    uncertainty")
for w in (60, 20, 10, 5, 2): j, s, m = jump(points, later, w); print(f"{w:16d} {m:12,d} {j:+9.1f} {s:12.1f}")
# Now kind teachers lift some of those with 55 to 60 points over the line: the keen ones, who would have done better anyway.
keen = r.random(n); push = (points > 55) & (points < 60) & (keen > .5); p2 = np.where(push, 60 + 2 * r.random(n), points)
y2 = later + 6 * (keen - .5) + 3 * push + .3 * (p2 - points)
for name, p, y in (("honest marks", points, later), ("lifted marks", p2, y2)):
    a, b = ((p >= 57) & (p < 60)).sum(), ((p >= 60) & (p < 63)).sum(); print(f"\n{name}: jump {jump(p, y, 10)[0]:+.1f}   people just below {a}, just above {b}", end="")
print()
