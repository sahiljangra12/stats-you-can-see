# Walk through a distribution of which you know only the heights, not the total.
rng = np.random.default_rng(6)
height = np.array([1, 2, 3, 4, 5, 6, 7], float)      # seven islands in a row, with their people in thousands

def walk(steps, start=0):
    here, visits = start, np.zeros(7, int)
    for _ in range(steps):
        there = here + rng.choice([-1, 1])           # propose the island to the left or to the right
        if 0 <= there < 7 and rng.random() < height[there] / height[here]:
            here = there                             # go: always uphill, sometimes downhill
        visits[here] += 1
    return visits / steps

print("truth       ", (height / height.sum()).round(3))
for n in (50, 1_000, 50_000):
    print(f"{n:6,d} days ", walk(n).round(3))
