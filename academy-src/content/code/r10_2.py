# The same number from a regression with a level for every state and every quarter
state = pd.get_dummies(d.state).to_numpy(float)
time = pd.get_dummies(d.quarter).to_numpy(float)[:, 1:]
treat = (d.changed & d.after).to_numpy(float)
X = np.column_stack([treat, state, time])
beta = np.linalg.lstsq(X, 100 * d.signed_up, rcond=None)[0]
print(f"effect from the regression: {beta[0]:.2f} points")

# Did the two sides run in parallel before the change? Pretend that it came earlier.
for pretend in (2, 3):
    e = d[d.quarter < 4]
    g = 100 * e.groupby([e.changed, e.quarter >= pretend]).signed_up.mean().unstack()
    g = g[True] - g[False]
    print(f"pretended change in quarter {pretend}: {g[True] - g[False]:+.2f} points")
