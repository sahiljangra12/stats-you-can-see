# Screening that helps nobody. Everybody dies on the day fixed by the illness, found early or not.
rng = np.random.default_rng(1)
n = 100_000
speed = rng.exponential(1, n)                       # small = fast illness, large = slow illness
detectable = 4 * speed                              # years between "a test could find it" and symptoms
after = 3 * speed                                   # years from symptoms to death
test = rng.uniform(0, 12, n)                        # the yearly test catches slow illnesses more often
caught = test < detectable
found = np.where(caught, detectable - test, 0)      # years by which the diagnosis comes earlier

five = lambda years: f"{100 * (years > 5).mean():.0f}%"
print("alive 5 years after diagnosis, found by symptoms:", five(after[~caught]))
print("alive 5 years after diagnosis, found by the test:", five((after + found)[caught]))
print("the same people, counted from their symptoms    :", five(after[caught]))
print("everybody, whatever the test did                :", five(after))
