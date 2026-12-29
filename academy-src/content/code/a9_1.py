import numpy as np
# Ten machines in a hall. Each pays with its own chance. You have 1,000 coins. Try, or stay with the best one so far?
r = np.random.default_rng(9); chance = .2 + .6 * r.random((400, 10)); coins = r.random((400, 1000)); a, b = r.random((400, 1000)), r.random((400, 1000))
def play(explore, fade=False):
    W = np.zeros(1000); hit = np.zeros(1000); rows = np.arange(400); won, n = np.zeros((400, 10)), np.zeros((400, 10)); best = chance.argmax(1)
    for t in range(1000):
        e = explore / (1 + t / 20) if fade else explore; j = np.where(a[:, t] < e, (b[:, t] * 10).astype(int), ((won + 1e-9 * np.arange(10)) / np.maximum(n, 1) + (n == 0) * 1e-6).argmax(1))
        x = coins[:, t] < chance[rows, j]; won[rows, j] += x; n[rows, j] += 1; W[t] = x.mean(); hit[t] = (j == best).mean()
    return W.sum(), hit[-100:].mean()
print(f"who knew it all would win {1000 * chance.max(1).mean():.0f} of 1,000, who only guesses {1000 * chance.mean():.0f}\n\ntries something else    wins    at the end at the best machine")
for name, e, f in (("never", 0, False), ("1% of the time", .01, False), ("10% of the time", .1, False), ("50% of the time", .5, False), ("often, then less", 1, True)): w, h = play(e, f); print(f"{name:20s} {w:7.0f} {h:23.0%}")
