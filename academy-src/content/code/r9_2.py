# A lot decides who gets a letter: "come to the course". Not everybody obeys. Zeal is not in the table, and helps with everything.
r = np.random.default_rng(9)
def world(n, obey):
    zeal, letter, u, noise = r.random(n), r.random(n) < .5, r.random(n), r.random(n) + r.random(n) - 1
    course = np.where(u < obey, letter, zeal > .6)               # some follow the letter, the others their zeal
    return letter, course, 50 + 5 * course + 20 * zeal + 10 * noise   # the truth: the course brings 5
letter, course, y = world(200000, .3)
seen = y[course].mean() - y[~course].mean(); top = y[letter].mean() - y[~letter].mean(); bottom = course[letter].mean() - course[~letter].mean()
print(f"course against no course:          {seen:+.2f}\nletter against no letter:          {top:+.2f}\nthe letter moves into the course:  {bottom:.0%}\nso the course brings {top:.2f} / {bottom:.2f} = {top / bottom:+.2f}")
print("\npeople who obey    middle half of the answers in 1,000 studies of 1,000 people")
for obey in (.8, .3, .1, .03):
    A = []
    for _ in range(1000): l, c, v = world(1000, obey); A.append((v[l].mean() - v[~l].mean()) / (c[l].mean() - c[~l].mean()))
    q = np.quantile(A, [.25, .75]); print(f"{obey:15.0%} {q[0]:12.1f} to {q[1]:.1f}")
