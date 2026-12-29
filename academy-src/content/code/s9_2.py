# Where does the error of a model come from? Repeat the study 2,000 times, which only works in a play world.
r = np.random.default_rng(1)
x = np.linspace(-1, 1, 15); truth = np.sin(3 * x); new = np.linspace(-.95, .95, 39); goal = np.sin(3 * new)
powers = lambda v, k=9: np.vander(v, k + 1, increasing=True)
def ridge(strength):
    """Least squares, plus a price for large weights. Gives the matrix that turns 15 measurements into 39 forecasts."""
    A = powers(x); price = strength * np.eye(A.shape[1]); price[0, 0] = 0
    return powers(new) @ np.linalg.solve(A.T @ A + price, A.T)
Y = truth + r.normal(0, .4, (2000, 15))                         # 2,000 studies with 15 measurements each
print("price for large weights    bias squared    scatter    together")
for s in (0, .001, .01, .1, 1, 10, 100):
    F = Y @ ridge(s).T; bias = ((F.mean(0) - goal)**2).mean(); var = F.var(0).mean()
    print(f"{s:12g} {bias:21.3f} {var:12.3f} {bias + var:11.3f}")
