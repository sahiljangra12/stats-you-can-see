# 48 songs. Whoever comes sees what others have downloaded. How much does he follow them, and how much his own ear?
r = np.random.default_rng(113); good = np.arange(48) / 47                       # the last song is the best one
def market(follow, people=3000):
    got = np.zeros(48)
    for u, v in zip(r.random(people), r.random(people)):
        w = (got + 1) ** follow; j = np.searchsorted((w / w.sum()).cumsum(), u); got[min(j, 47)] += v < .15 + .5 * good[min(j, 47)]
    return got
def unequal(x): x = np.sort(x); n = len(x); return (2 * np.arange(1, n + 1) - n - 1) @ x / (n * x.sum())
print("follow the others    inequality    songs that lead in 20 worlds    place of the winner, 1 is best")
for f in (0, .5, 1, 1.3):
    M = [market(f) for _ in range(20)]; win = [int(m.argmax()) for m in M]
    print(f"{f:12} {np.mean([unequal(m) for m in M]):17.2f} {len(set(win)):20d} {np.mean([48 - w for w in win]):31.1f}")
