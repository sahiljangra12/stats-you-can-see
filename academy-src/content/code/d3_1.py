import numpy as np
# Invented: bicycles on a bridge, hour by hour, for 40 weeks. The model is always the same straight line.
r = np.random.default_rng(1)
t = np.arange(40 * 7 * 24); hour, day = t % 24, t // 24 % 7
work = day < 5
rush = np.exp(-(hour - 8)**2 / 3) + np.exp(-(hour - 17)**2 / 5)
bikes = 60 + 260 * rush * work + 120 * np.exp(-(hour - 14)**2 / 18) * ~work + r.normal(0, 18, t.size)
train = t < 30 * 7 * 24                                         # learn from 30 weeks, forecast the last 10

def score(*columns):
    X = np.column_stack([np.ones(t.size), *columns])
    w = np.linalg.lstsq(X[train], bikes[train], rcond=None)[0]
    e = bikes - X @ w
    return 1 - (e[~train]**2).mean() / bikes[~train].var()
angle = 2 * np.pi * hour / 24
turns = [f(k * angle) for k in (1, 2, 3, 4) for f in (np.sin, np.cos)]
print("what the model is told                      explained")
print(f"the hour, as a number from 0 to 23        {score(hour):10.0%}")
print(f"the hour, as a place on the clock         {score(*turns[:2]):10.0%}")
print(f"the clock with finer hands                {score(*turns):10.0%}")
print(f"the same, separately for work and weekend {score(*turns, work, *[f * work for f in turns]):10.0%}")
