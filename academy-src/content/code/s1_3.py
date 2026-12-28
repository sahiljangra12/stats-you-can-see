import pandas as pd
# 142 countries, every five years from 1952 to 2007
d = pd.read_csv("gapminder.csv")
print(len(d), "rows, empty cells:", int(d.isna().sum().sum()), " rows twice:", int(d.duplicated().sum()))
w = d.pivot(index="country", columns="year", values="life_expectancy")
print("\nmean life expectancy by year:"); print(w.mean().round(1).to_string())

step = w.diff(axis=1)
print("\nsteps in all:", int(step.count().sum()), " downward:", int((step < 0).sum().sum()))
print("the ten deepest:")
for (country, year), v in step.stack().sort_values().head(10).items():
    print(f"  {country:14s} {year - 5} to {year}: {v:6.1f}  (to {w.loc[country, year]:.1f} years)")
print("\nlowest value of all:", w.min().min(), " mean of all rows:", round(d.life_expectancy.mean(), 1))
