import numpy as np
# 60 points of a wave with noise. How flexible may the curve be?
r = np.random.default_rng(2)
x = r.random(60) * 2 - 1; y = np.sin(3 * x) + r.normal(0, .4, 60)
X_new = r.random(5000) * 2 - 1; Y_new = np.sin(3 * X_new) + r.normal(0, .4, 5000)
fit = lambda x, y, k: np.polynomial.Polynomial.fit(x, y, k, domain=[-1, 1])
error = lambda f, x, y: ((f(x) - y)**2).mean()
fold = np.argsort(r.random(60)) % 10                            # ten parts. Each one is left out once
cv = np.array([[error(fit(x[fold != j], y[fold != j], k), x[fold == j], y[fold == j]) for j in range(10)] for k in range(1, 11)])
mean, se = cv.mean(1), cv.std(1, ddof=1) / 10**.5
print("degree   error on its own points   cross-validation   new points")
for k in range(1, 11):
    f = fit(x, y, k); print(f"{k:4d} {error(f, x, y):20.3f} {mean[k-1]:20.3f} {error(f, X_new, Y_new):14.3f}")
best = mean.argmin(); simple = np.flatnonzero(mean <= mean[best] + se[best])[0]
print(f"smallest error in the cross-validation: degree {best + 1}. The simplest one that is hardly worse: degree {simple + 1}")
