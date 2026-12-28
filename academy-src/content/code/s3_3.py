# Deaths by horse kicks in ten corps of the Prussian army over twenty years, published by Bortkiewicz in 1898
deaths = np.arange(5)
seen = np.array([109, 65, 22, 3, 1])           # in how many of the 200 corps-years?
m = (deaths * seen).sum() / seen.sum()
v = ((deaths - m) ** 2 * seen).sum() / (seen.sum() - 1)
print("corps-years:", seen.sum(), " deaths:", (deaths * seen).sum(), " mean:", m, " variance:", round(v, 3))

poisson = lambda k, m: exp(-m) * m**k / factorial(k)
print("\ndeaths  seen  expected if nothing but chance is at work")
for k in range(5): print(f"{k:4d} {seen[k]:7d} {200 * poisson(k, m):8.1f}")

print(f"\nat least one corps-year with 4 or more, by chance alone: {1 - (1 - (1 - sum(poisson(k, m) for k in range(4)))) ** 200:.0%}")
# And if two of the ten corps were five times as dangerous?
rate = np.array([m * 10 / 18] * 8 + [m * 50 / 18] * 2)
mixed = r.poisson(np.tile(rate, (20000, 20)))
print(f"with two dangerous corps the variance would be about {mixed.var():.2f} instead of {m:.2f}")
