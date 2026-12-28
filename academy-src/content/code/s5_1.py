import numpy as np
# A country in which 61% are for the proposal. We ask 1,000 people drawn by lot, and do it 2,000 times.
r = np.random.default_rng(1)
truth, n = 0.61, 1000
polls = r.binomial(n, truth, 2000) / n
margin = 1.96 * np.sqrt(polls * (1 - polls) / n)              # each poll knows only its own answers
hit = np.abs(polls - truth) <= margin
print(f"one poll: {polls[0]:.1%}, plus or minus {margin[0]:.1%}")
print(f"the interval contains the truth in {hit.mean():.1%} of the polls")

print("\nasked     plus or minus")
for k in (100, 1000, 4000, 16000): print(f"{k:6,d} {1.96 * np.sqrt(truth * (1 - truth) / k):12.1%}")

print("\npeople in the country    scatter of a poll of 1,000")
for size in (5_000, 100_000, 100_000_000):
    yes = int(size * truth)
    p = r.hypergeometric(yes, size - yes, n, 4000) / n         # nobody is asked twice
    print(f"{size:21,d} {p.std():16.2%}")
