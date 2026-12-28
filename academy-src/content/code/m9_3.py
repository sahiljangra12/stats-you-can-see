import pandas as pd
# Income and life expectancy in 142 countries, 2007. Which line fits best? Let it roll downhill.
d = pd.read_csv("gapminder.csv").query("year == 2007")
x, y = d.gdp_per_person.to_numpy(), d.life_expectancy.to_numpy()

def fit(x, rate, steps):
    a = b = 0.0
    for _ in range(steps):
        e = a + b * x - y                        # how far off is each country?
        a -= rate * 2 * e.mean(); b -= rate * 2 * (e * x).mean()
        if not np.isfinite(a) or abs(a) > 1e9: return a, b, float("inf")
    return a, b, ((a + b * x - y) ** 2).mean()

print("income in dollars, rate 0.1      : error", fit(x, 0.1, 50)[2])
print("income in dollars, rate 1e-9     : error %.0f after 10,000 steps" % fit(x, 1e-9, 10_000)[2])
z = np.log10(x); s = (z - z.mean()) / z.std()    # the logarithm, centred and scaled
a, b, err = fit(s, 0.1, 100)
print("logarithm, centred and scaled    : error %.1f after 100 steps" % err)
slope, start = np.polyfit(z, y, 1)
print(f"\nten times the income goes with {b / z.std():.2f} more years.  Exact formula: {slope:.2f}")
