# A lighthouse stands somewhere off a straight coast, 1 km out, and turns. Its flashes hit the shore at random places.
r = np.random.default_rng(5)
place = 3.0
hits = place + np.tan(np.pi * (r.random(5000) - .5))            # the angle is drawn by lot, and the hit follows from it
grid = np.arange(-10, 10, .01)
def most_likely(x):
    return grid[np.argmax([-np.log(1 + (x - g)**2).sum() for g in grid])]
print("flashes     mean of the hits     most likely place     (truth: 3)")
for n in (5, 20, 100, 1000, 5000): print(f"{n:6d} {hits[:n].mean():17.2f} {most_likely(hits[:n]):21.2f}")

miss = [(h.mean() - place, most_likely(h) - place) for h in place + np.tan(np.pi * (r.random((300, 50)) - .5))]
m, l = np.abs(miss).T
print(f"\n300 times 50 flashes: the mean is off by more than 1 km in {np.mean(m > 1):.0%} of the cases, the most likely place in {np.mean(l > 1):.0%}")
