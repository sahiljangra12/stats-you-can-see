import numpy as np
# A bakery. How many loaves will be asked for tomorrow? Two years of invented days, with a weekly rhythm.
r = np.random.default_rng(5)
day = np.arange(730); weekday = day % 7
asked = (100 + np.array([0, -8, -5, 0, 15, 45, -20])[weekday] + 0.02 * day + r.normal(0, 12, 730)).round()

old, new = day < 550, day >= 550                 # learn from the past, judge on the future
error = lambda guess: np.abs(asked[new] - guess).mean()
print("always the mean of the past :", error(asked[old].mean()).round(1), "loaves off")
print("the same as yesterday       :", error(asked[549:-1]).round(1))
same_day = np.array([asked[i - 7] for i in day[new]])
print("the same as a week ago      :", error(same_day).round(1))
X = np.column_stack([weekday == k for k in range(7)] + [day]).astype(float)
w = np.linalg.lstsq(X[old], asked[old], rcond=None)[0]
model = X @ w
print("weekday and trend, a model  :", error(model[new]).round(1))
