# Where do good ideas come from? A small game with invented numbers. An idea has a worth, and nobody sees it at once.
r = np.random.default_rng(7)
def best_of(n, judge, times=20000):
    """have n ideas, guess the worth of each, work on the one that looks best"""
    worth = r.lognormal(0, 1, (times, n)); looks = worth * r.lognormal(0, judge, (times, n))
    return worth[np.arange(times), looks.argmax(1)].mean()

print("ideas   worth of the chosen one: poor judge   good judge")
for n in (1, 3, 10, 30, 100): print(f"{n:5d} {best_of(n, 1.5):30.1f} {best_of(n, .4):12.1f}")

# Two fields with 40 tools each. An idea joins two tools.
inside, across = 40 * 39 // 2, 40 * 40
print(f"\npairs of tools: within one field {inside}, within the other {inside}, between them {across}")
