# 3,000 invented counties. Everybody everywhere has the same risk: 1 in 10,000 each year. Only the sizes differ.
r = np.random.default_rng(3)
people = np.exp(r.normal(np.log(25_000), 1.4, 3000)).astype(int)
risk = 1 / 10_000
cases = r.poisson(people * risk * 10)            # counted over ten years
rate = cases / people / 10 * 100_000             # per 100,000 people and year

order = np.argsort(rate, kind="stable")
low, high, big = order[:100], order[-100:], np.argsort(people)[-100:]
print("                           people (median)    rate")
for name, g in (("the 100 lowest rates ", low), ("the 100 highest rates", high), ("the 100 largest      ", big)):
    print(f"{name} {np.median(people[g]):18,.0f}    {rate[g].min():5.1f} to {rate[g].max():5.1f}")
print("the truth, everywhere:                        10.0")

expected = people * risk * 10
z = (cases - expected) / np.sqrt(expected)
print(f"\noutside of two standard errors: {np.mean(np.abs(z) > 2):.1%} of all counties. Expected by chance: about 5%")
print("strangest county, in standard errors:", round(np.abs(z).max(), 1))
