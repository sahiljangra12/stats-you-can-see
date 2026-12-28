# How to prove that nothing cheaper exists: give each need a price, and never pay more for a food than it costs.
candidates = []
limits2 = np.vstack([gives.T, np.eye(3)]); right2 = np.append(price, [0, 0, 0])
for c in combinations(range(5), 3):
    M = limits2[list(c)]
    if abs(np.linalg.det(M)) < 1e-9: continue
    y = np.linalg.solve(M, right2[list(c)])
    if (y >= -1e-9).all() and (gives.T @ y <= price + 1e-9).all(): candidates.append((need @ y, *y))
top = max(candidates)
print(f"prices of the needs: energy {top[1]:.2f}, protein {top[2]:.2f}, iron {top[3]:.2f}")
print("value of one bread:", round(gives[:, 0] @ top[1:], 2), "of", price[0], "  value of one bean:", round(gives[:, 1] @ top[1:], 2), "of", price[1])
print(f"so every plan that covers the needs costs at least {top[0]:.1f}. And we have one for {min(found)[0]:.1f}")

def cheapest(need):
    C = []
    for i, j in combinations(range(5), 2):
        if abs(np.linalg.det(limits[[i, j]])) < 1e-9: continue
        q = np.append(need, [0, 0]); x = np.linalg.solve(limits[[i, j]], q[[i, j]])
        if (limits @ x >= q - 1e-9).all(): C.append(price @ x)
    return min(C)
print("\none more unit of     costs (measured with a small step)")
for i, name in enumerate(names[:3]): print(f"{name:18s} {(cheapest(need + .1 * np.eye(3)[i]) - cheapest(need)) / .1:7.2f}")
r = np.random.default_rng(3)
Y = r.uniform(0, 3, (300_000, 3)); Y = Y[(Y @ gives <= price).all(1)]
print(f"\n{len(Y):,} other honest price lists: none of them promises more than {(Y @ need).max():.2f}")
