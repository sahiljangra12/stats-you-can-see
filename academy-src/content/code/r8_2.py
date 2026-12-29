# Instead of looking for twins, one can let the rare cases count more.
w = np.where(helped, 1 / e, 1 / (1 - e))
print(f"rare ones count more: {np.average(result[helped], weights=w[helped]) - np.average(result[~helped], weights=w[~helped]):+.1f}   heaviest person counts for {w.max():.0f}")

# But is there anybody to compare with at all? Now nobody with a debt below 8 gets help, and everybody above 25 does.
r2 = np.random.default_rng(5); sure = np.where(debt < 8, False, np.where(debt > 25, True, r2.random(n) < .5))
y2 = 60 - .4 * (age - 45) - 1.2 * debt + 5 * sure + r2.normal(0, 6, n)
print("\ndebt         helped   not helped   difference")
for lo, hi in ((0, 8), (8, 14), (14, 25), (25, 99)):
    g = (debt >= lo) & (debt < hi); a, b = g & sure, g & ~sure
    print(f"{lo:2d} to {hi:2d} {a.sum():11d} {b.sum():12d}   " + (f"{y2[a].mean() - y2[b].mean():+9.1f}" if a.any() and b.any() else "nobody to compare with"))
