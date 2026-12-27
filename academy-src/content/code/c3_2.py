# The same question for people instead of countries: weight each country by its population.
print(ask("""
    SELECT continent,
           ROUND(AVG(life_expectancy), 1) AS mean_of_countries,
           ROUND(SUM(life_expectancy * population) / SUM(population), 1) AS mean_of_people
    FROM life WHERE year = 2007 GROUP BY continent ORDER BY continent
"""))

# A join that multiplies: a second table with two rows for the same country
pd.DataFrame({"country": ["India", "India", "Japan"], "note": ["a", "b", "c"]}).to_sql("notes", db, index=False)
print(ask("""
    SELECT COUNT(*) AS rows_after_join, SUM(population) AS people
    FROM life JOIN notes USING (country) WHERE year = 2007
"""))
print(ask("SELECT COUNT(*) AS rows_before, SUM(population) AS people FROM life WHERE year = 2007 AND country IN ('India', 'Japan')"))
