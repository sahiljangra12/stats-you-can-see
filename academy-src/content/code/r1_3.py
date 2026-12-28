import numpy as np
# Which problem deserves three years? A small game with invented numbers.
# 1,000 possible problems. Each has a value if solved and a chance of being solved. We only see rough guesses of both.
r = np.random.default_rng(2)
rounds = 4000
def play(choose, seen=1.0):
    got = []
    for _ in range(rounds):
        value = r.lognormal(0, 1, 30); chance = r.beta(1.2, 3, 30)       # thirty problems on the table
        v = value * r.lognormal(0, 0.5 * seen, 30); c = np.clip(chance + r.normal(0, 0.1 * seen, 30), 0.01, 1)
        k = choose(v, c); got.append(value[k] * (r.random() < chance[k]))
    return np.mean(got)

print("what a career of choices brings on average:")
print(f"  the first problem that comes along   {play(lambda v, c: 0):.2f}")
print(f"  the easiest                          {play(lambda v, c: c.argmax()):.2f}")
print(f"  the most important                   {play(lambda v, c: v.argmax()):.2f}")
print(f"  importance times chance              {play(lambda v, c: (v * c).argmax()):.2f}")
print(f"  the same, after looking twice as long {play(lambda v, c: (v * c).argmax(), 0.5):.2f}")
