# A path along a cliff. Each step costs 1, a fall costs 100. Nobody says where the goal is. It is only told what each step cost.
H, L = 4, 12; MOVE = ((-1, 0), (0, 1), (1, 0), (0, -1)); U = np.random.default_rng(92).random((400000, 2)); k = 0
def step(p, m):
    q = (min(H - 1, max(0, p[0] + MOVE[m][0])), min(L - 1, max(0, p[1] + MOVE[m][1])))
    return ((3, 0), -100, False) if q[0] == 3 and 0 < q[1] < 11 else (q, -1, q == (3, 11))
def learn(careful, games=600, rate=.5, explore=.1):
    """careful: count on what one will really do next, mistakes included. Otherwise: count on the best next step"""
    global k; Q = np.zeros((H, L, 4)); score = []
    def choose(p): global k; k += 1; return int(U[k, 1] * 4) if U[k, 0] < explore else int(Q[p].argmax())
    for _ in range(games):
        p, total, end = (3, 0), 0, False; m = choose(p)
        while not end:
            q, pay, end = step(p, m); n = choose(q); Q[p][m] += rate * (pay + (0 if end else Q[q][n] if careful else Q[q].max()) - Q[p][m]); p, m = q, n; total += pay
        score.append(total)
    return Q, score
def path(Q):
    p, seen = (3, 0), []
    for _ in range(40):
        seen.append(p); p, _, end = step(p, int(Q[p].argmax()))
        if end: break
    return seen + [p]
for name, c in (("counts on the best next step", False), ("counts on its own mistakes", True)):
    Q, s = learn(c); P = path(Q); print(f"{name}: first 10 games {np.mean(s[:10]):.0f}, last 100 games {np.mean(s[-100:]):.0f}, best path {len(P) - 1} steps")
    for i in range(H): print("   " + "".join("S" if (i, j) == (3, 0) else "G" if (i, j) == (3, 11) else "~" if i == 3 and 0 < j < 11 else "o" if (i, j) in P else "." for j in range(L)))
