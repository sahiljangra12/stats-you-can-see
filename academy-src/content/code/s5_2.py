# Machines carry the numbers 1, 2, 3, ... up to N. We have seen five of them. How many are there?
r = np.random.default_rng(2)
N, k = 300, 5
seen = np.argsort(r.random((20000, N)), 1)[:, :k] + 1      # 20,000 times five machines
print("numbers on the first five:", *sorted(seen[0].tolist()))
top = seen.max(1)
rules = {"the largest number seen  ": top,
         "twice the mean, minus one": 2 * seen.mean(1) - 1,
         "largest plus average gap ": top * (1 + 1 / k) - 1}
print("\nrule                         on average   typical error   impossible")
for name, g in rules.items():
    impossible = np.mean(g < top)                               # fewer machines than a number we have seen
    print(f"{name} {g.mean():12.0f} {np.sqrt(((g - N)**2).mean()):14.0f} {impossible:13.0%}")
