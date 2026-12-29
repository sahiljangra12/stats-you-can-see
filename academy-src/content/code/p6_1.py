import numpy as np
r = np.random.default_rng(61); g = lambda *s: r.random((*s, 12)).sum(-1) - 6                      # noise like a bell
# How content is somebody with school? Nobody can see it. One can only ask, and each answer is partly mood, partly chance.
n = 4000; trait = g(n)
def ask(k, noise=1.5): return np.clip(np.round(3 + .8 * (trait[:, None] + noise * g(n, k)) / np.sqrt(1 + noise ** 2) * 1.3), 1, 5)
def alpha(A): k = A.shape[1]; return k / (k - 1) * (1 - A.var(0, ddof=1).sum() / A.sum(1).var(ddof=1))              # Cronbach, 1951
print("questions    alpha    agrees with the truth    same answer on another day")
for k in (2, 5, 10, 20, 40): A, B = ask(k), ask(k); print(f"{k:9d} {alpha(A):8.2f} {np.corrcoef(A.sum(1), trait)[0, 1]:24.2f} {np.corrcoef(A.sum(1), B.sum(1))[0, 1]:29.2f}")
# Ten questions that fit together perfectly. But they ask about something else.
other = .3 * trait + np.sqrt(1 - .09) * g(n); C = np.clip(np.round(3 + 1.04 * (other[:, None] + 1.5 * g(n, 10)) / np.sqrt(3.25)), 1, 5)
print(f"\nten questions about being polite: alpha {alpha(C):.2f}, agrees with being content: {np.corrcoef(C.sum(1), trait)[0, 1]:.2f}")
