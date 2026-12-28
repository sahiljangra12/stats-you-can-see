# How many trials does a hypothesis need, before it can lose?
rng = np.random.default_rng(0)
def limit(n, p=.1, risk=.05):
    """so many right answers are too many for pure guessing"""
    k = 0
    while at_least(k, n, p) > risk: k += 1
    return k

print("trials   too many for guessing   found, if it knows a bit (30%)   if it knows a lot (90%)")
for n in (3, 5, 10, 20, 40, 80):
    k = limit(n)
    print(f"{n:5d} {k:18d} {at_least(k, n, .3):28.0%} {at_least(k, n, .9):26.0%}")

# And if the question is chosen after the answers? Twenty kinds of tasks, a horse that only guesses
found = np.mean([(rng.binomial(20, .1, 20) >= limit(20)).any() for _ in range(20000)])
print(f"\ntwenty tasks, pure guessing: at least one 'talent' in {found:.0%} of the cases")
