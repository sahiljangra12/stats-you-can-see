import numpy as np
# A real table with holes: 218 countries and areas in 2022. Income is missing in some. In which?
c = pd.read_csv("countries_2022.csv")
hole = c.gdp_per_person.isna()
print("income missing in", int(hole.sum()), "of", len(c))
print(f"people, median: with income {c.population[~hole].median():12,.0f}   without {c.population[hole].median():12,.0f}")
print("the largest without: ", ", ".join(c[hole].nlargest(4, "population").country))

# What does the usual repair do? We hide 54 known values in the same way, repair them, and compare with the truth
known = c[~hole].copy(); r = np.random.default_rng(4)
truth = np.log10(known.gdp_per_person); x = np.log10(known.co2_per_person)
hide = np.zeros(len(known), bool); hide[np.argsort(known.population.to_numpy())[:54]] = True      # the small ones, as in reality
fill_mean = truth.where(~hide, truth[~hide].mean())
a, b = np.polyfit(x[~hide], truth[~hide], 1); line = a * x + b; spread = (truth - line)[~hide].std()
fill_line = truth.where(~hide, line)
fill_noise = truth.where(~hide, line + r.normal(0, spread, len(known)))

print("\n                         mean   spread   correlation with CO2")
for name, y in (("the truth", truth), ("rows with holes dropped", truth[~hide]), ("filled with the mean", fill_mean), ("filled with a line", fill_line), ("line and honest noise", fill_noise)):
    print(f"{name:24s} {y.mean():.3f} {y.std():7.3f} {np.corrcoef(x[y.index], y)[0, 1]:10.2f}")
