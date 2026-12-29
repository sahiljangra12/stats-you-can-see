# A competition. 4,000 hidden answers, yes or no. Half of them make the public list, half decide in the end. We know nothing.
r = np.random.default_rng(1)
truth = r.random(4000) < .5
public, final = np.arange(4000) < 2000, np.arange(4000) >= 2000
def climb(attempts):
    votes = np.zeros(4000); kept = 0
    for _ in range(attempts):
        guess = r.random(4000) < .5                              # hand in pure chance
        if (guess == truth)[public].mean() > .5: votes += np.where(guess, 1, -1); kept += 1      # and keep what the list rewards
    mine = votes > 0
    return kept, (mine == truth)[public].mean(), (mine == truth)[final].mean()
print("handed in    kept    public list    final result")
for k in (10, 100, 300, 1000):
    kept, a, b = climb(k); print(f"{k:8,d} {kept:7d} {a:12.1%} {b:14.1%}")
