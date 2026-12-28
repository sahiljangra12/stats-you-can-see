import numpy as np
from itertools import combinations
# A kitchen buys bread and beans. Each portion gives units of energy, protein and iron. All numbers are invented.
gives = np.array([[3, 2], [1, 3], [1, 1]])                      # rows: energy, protein, iron. Columns: bread, beans
need = np.array([18, 12, 7])
price = np.array([2.0, 3.0])                                    # bread costs 2, beans cost 3

# The best plan lies in a corner, where two of the limits meet
limits = np.vstack([gives, np.eye(2)]); right = np.append(need, [0, 0])
names = ["energy", "protein", "iron", "no bread", "no beans"]
print("corner              bread  beans   allowed    cost")
found = []
for i, j in combinations(range(5), 2):
    if abs(np.linalg.det(limits[[i, j]])) < 1e-9: continue
    x = np.linalg.solve(limits[[i, j]], right[[i, j]])
    fine = (limits @ x >= right - 1e-9).all()
    print(f"{names[i]:8s} {names[j]:8s} {x[0]:7.1f} {x[1]:6.1f} {'yes' if fine else 'no':>8s} {price @ x:8.1f}")
    if fine: found.append((price @ x, *x))
print(f"\ncheapest: {min(found)[0]:.1f}, with {min(found)[1]:.1f} bread and {min(found)[2]:.1f} beans")
r = np.random.default_rng(1)
P = r.uniform(0, 20, (200_000, 2)); P = P[(P @ gives.T >= need).all(1)]
print(f"best of {len(P):,} allowed plans drawn by lot: {(P @ price).min():.2f}")
print("corners for 77 foods and 9 needs: up to", f"{float(np.prod(np.arange(78, 87) / np.arange(1, 10))):.1e}")
