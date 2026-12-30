# A thousand people have a rule for buying and selling. None of the rules is worth anything: each one throws a coin every day.
r = np.random.default_rng(43); DAYS, K = 250, 1000
market = .01 * (r.random((2 * DAYS, 6)).sum(1) - 3) / np.sqrt(.5)                          # ups and downs of about 1% a day, on average nothing
pos = np.where(r.random((K, 2 * DAYS)) < .5, 1, -1); gain = pos * market; year = lambda G: np.prod(1 + G, axis=-1) - 1; one, two = year(gain[:, :DAYS]), year(gain[:, DAYS:])
print("first year, chosen from so many rules    the best one won    the same rule in the second year")
for k in (1, 10, 100, 1000): w = [max(range(i, i + k), key=one.__getitem__) for i in range(0, K, k)]; print(f"{k:24,d} {np.mean(one[w]):+26.0%} {np.mean(two[w]):+28.0%}")
b = int(one.argmax()); g = gain[b, :DAYS]; print(f"\nthe best of all: {one[b]:+.0%} in the first year. t = {g.mean() / g.std(ddof=1) * np.sqrt(DAYS):.1f}. In the second year: {two[b]:+.0%}")
cost = .001; turns = (pos[b, 1:DAYS] != pos[b, :DAYS - 1]).sum(); print(f"and it changed its mind {turns} times. At 0.1% each time, {one[b]:+.0%} becomes {(1 + one[b]) * (1 - cost) ** turns - 1:+.0%}")
