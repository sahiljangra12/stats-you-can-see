# 300 people, 80 films. Each person has two tastes, each film serves them more or less. We see one rating in five.
r = np.random.default_rng(112); P, F = 300, 80
taste, serve = 2 * r.random((P, 2)) - 1, 2 * r.random((F, 2)) - 1
true = 3.2 + .5 * (r.random((P, 1)) - .5) + .9 * (r.random((1, F)) - .5) + 1.5 * taste @ serve.T
seen = r.random((P, F)) < .2; R = np.round(np.clip(true + .8 * (r.random((P, F)) + r.random((P, F)) - 1), 1, 5) * 2) / 2
test = seen & (r.random((P, F)) < .2); train = seen & ~test; g = R[train].mean()
def shift(X, axis): return (np.where(train, X, 0).sum(axis, keepdims=True)) / (train.sum(axis, keepdims=True) + 3)
film = shift(R - g, 0); person = shift(R - g - film, 1); base = g + film + person
def factors(k, price=1.5, rounds=30):
    U, V = r.random((P, k)) - .5, r.random((F, k)) - .5; E = np.where(train, R - base, 0)
    for _ in range(rounds):                                                   # hold the films fixed and ask the people, then the other way round
        for i in range(P): Q = V[train[i]]; U[i] = np.linalg.solve(Q.T @ Q + price * np.eye(k), Q.T @ E[i, train[i]])
        for j in range(F): Q = U[train[:, j]]; V[j] = np.linalg.solve(Q.T @ Q + price * np.eye(k), Q.T @ E[train[:, j], j])
    return base + U @ V.T
def miss(X, m): return np.sqrt(((X - R)[m] ** 2).mean())
print(f"{seen.mean():.0%} of the table is known\n\nwhat one uses                 known ratings    hidden ratings")
for name, X in (("the mean of all", np.full_like(R, g)), ("how good is the film", g + film), ("and how strict the person", base), ("1 hidden taste", factors(1)), ("2 hidden tastes", factors(2)), ("10 hidden tastes", factors(10, .1))):
    print(f"{name:28s} {miss(X, train):12.2f} {miss(X, test):16.2f}")
