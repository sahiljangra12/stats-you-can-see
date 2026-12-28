# An idea is worth something if it demands something that nobody has seen yet.
# If the sea floor grows in the middle, and the magnetism of the Earth turns round now and then,
# there must be stripes in the rock: the same to the left and to the right.
turns = [0.78, 0.99, 1.07, 1.77, 1.95, 2.58, 3.58]            # millions of years ago
def field(age): return 1 if sum(age > t for t in turns) % 2 == 0 else -1
r = np.random.default_rng(6)
speed = 11.0                                                    # km per million years on each side. The searcher does not know it.
x = np.linspace(-38, 38, 305)                                   # km from the ridge
measured = np.array([field(abs(v) / speed) for v in x]) + r.normal(0, .9, x.size)

same = np.corrcoef(measured, measured[::-1])[0, 1]
print("left and right alike? correlation", round(same, 2))
speeds = np.arange(5, 25, .25)
fit = [np.corrcoef(measured, [field(abs(v) / s) for v in x])[0, 1] for s in speeds]
s = speeds[int(np.argmax(fit))]
print(f"the speed that fits best: {s:.2f} km per million years = {s / 10:.1f} cm per year on each side")
print(f"5,000 km of ocean at {2 * s / 10:.1f} cm per year: {5000 / (2 * s):.0f} million years")
