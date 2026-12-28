import numpy as np
# Learning from examples, in ten lines: look for the most similar cases, and ask them.
r = np.random.default_rng(1)
n = 600
area = r.uniform(20, 160, n); km = r.uniform(0, 20, n)          # flats: size, and distance from the centre
rent = 200 + 8 * area - 10 * km + 1.4 * np.maximum(0, 7 - km) * area + r.normal(0, 90, n)
dear = rent / area > 10                                         # a yes or no question about the same flats
X = np.column_stack([(area - area.mean()) / area.std(), (km - km.mean()) / km.std()])
old, new = np.arange(n) < 400, np.arange(n) >= 400
def neighbours(q, k): return np.argsort(((X[old] - q)**2).sum(1))[:k]

near = [neighbours(q, 10) for q in X[new]]
guess = np.array([rent[old][i].mean() for i in near])           # a number: the mean of the neighbours. This is regression
vote = np.array([dear[old][i].mean() > .5 for i in near])       # a yes or no: their vote. This is classification
A = np.column_stack([np.ones(n), X]); w = np.linalg.lstsq(A[old], rent[old], rcond=None)[0]
miss = lambda g: np.abs(g - rent[new]).mean()
print("How far off, on 200 flats that nobody has shown to the rule?")
print(f"   always say the mean      {miss(rent[old].mean()):5.0f}\n   a straight formula       {miss(A[new] @ w):5.0f}\n   ask ten similar flats    {miss(guess):5.0f}")
most = dear[old].mean() > .5
print(f"Expensive for its size? Always the more frequent answer: {np.mean(dear[new] == most):.0%} right. Ten neighbours: {np.mean(vote == dear[new]):.0%}")
