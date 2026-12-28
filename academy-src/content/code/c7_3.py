import pandas as pd
# Real figures: 142 countries, 1952 to 2007. Has the gap between Africa and Europe grown or shrunk?
g = pd.read_csv("gapminder.csv")
def middle(continent, year, column): return g[(g.continent == continent) & (g.year == year)][column].median()
for column, unit in (("life_expectancy", "years"), ("gdp_per_person", "dollars")):
    print(f"\n{column.replace('_', ' ')} in {unit}, median of the countries")
    print("year    Africa   Europe   difference    ratio")
    for year in (1952, 1982, 2007):
        a, e = middle("Africa", year, column), middle("Europe", year, column)
        print(f"{year} {a:9,.0f} {e:8,.0f} {e - a:12,.0f} {e / a:8.1f}")
