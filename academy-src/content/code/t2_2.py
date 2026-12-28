import numpy as np
# Doubting everything costs as much as believing everything. 1,000 claims, 300 of them true. A check is right in 90%.
r = np.random.default_rng(1)
true = np.arange(1000) < 300
says_true = np.where(r.random(1000) < 0.9, true, ~true)
def score(believe):
    return int((believe & ~true).sum()), int((~believe & true).sum())
for name, b in (("believe everything", np.ones(1000, bool)), ("believe nothing", np.zeros(1000, bool)), ("check, then decide", says_true)):
    wrong, missed = score(b); print(f"{name:20s} false things believed: {wrong:4d}   true things missed: {missed:4d}")

# Are you right as often as you think? Ten answers with the confidence that somebody gave them
sure  = np.array([.9, .9, .9, .9, .9, .6, .6, .6, .6, .6])
right = np.array([1, 1, 0, 1, 0, 1, 0, 1, 1, 0])
for s in (.9, .6): print(f"said {s:.0%}, was right in {right[sure == s].mean():.0%}")
print("mean squared distance (Brier score):", ((sure - right) ** 2).mean().round(3), "  always saying 60%:", ((.6 - right) ** 2).mean().round(3))
