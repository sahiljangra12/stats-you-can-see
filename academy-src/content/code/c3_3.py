# From long to wide and back. One row for each country and year becomes one row for each country.
long = ask("SELECT country, continent, year, life_expectancy FROM life")
wide = long.pivot(index=["country", "continent"], columns="year", values="life_expectancy")
print(len(long), "rows ->", len(wide), "rows")

change = (wide[2007] - wide[1952]).sort_values()
print("\nsmallest gain in years of life, 1952 to 2007")
print(change.head(4).round(1).to_string())
print("\nlargest gain")
print(change.tail(3).round(1).to_string())

# Years in which a country lost ground compared with five years before: a window function
print("\n", ask("""
    SELECT year, COUNT(*) AS countries_that_fell FROM (
        SELECT year, life_expectancy - LAG(life_expectancy) OVER (PARTITION BY country ORDER BY year) AS step FROM life)
    WHERE step < 0 GROUP BY year ORDER BY countries_that_fell DESC LIMIT 4
"""))
