# Now there is money for good results. A teacher has 10 hours: teach the subject, or train the kind of questions in the test.
subject = lambda h: np.sqrt(h); trick = lambda h: 1.2 * np.sqrt(h)
def choose(reward): h = np.linspace(0, 10, 10001); care = (1 - reward) * subject(10 - h) + reward * (.5 * subject(10 - h) + trick(h)); return h[care.argmax()]
print("weight of the money    hours for tricks    result in the test    what they can do")
for w in (0, .1, .3, .6, 1): h = choose(w); print(f"{w:15.0%} {h:19.1f} {.5 * subject(10 - h) + trick(h):21.2f} {subject(10 - h):19.2f}")
# And over all schools: before and after the test decides about money.
r = np.random.default_rng(63); n = 2000; skill = g(n); before = skill + .5 * g(n); pressure = np.clip(-skill + g(n), 0, None); after = skill - .4 * pressure + .9 * pressure * 1.2 + .5 * g(n); left = skill - .4 * pressure
print(f"\ntest and skill agree: before {np.corrcoef(before, skill)[0, 1]:.2f}, after {np.corrcoef(after, left)[0, 1]:.2f}. Mean test {before.mean():+.2f} to {after.mean():+.2f}, mean skill {skill.mean():+.2f} to {left.mean():+.2f}")
