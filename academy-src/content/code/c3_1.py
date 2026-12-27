import sqlite3
import pandas as pd

db = sqlite3.connect(":memory:")            # a whole database, kept in memory
pd.read_csv("gapminder.csv").to_sql("life", db, index=False)
ask = lambda q: pd.read_sql(q, db)

print(ask("""
    SELECT continent, COUNT(*) AS countries, ROUND(AVG(life_expectancy), 1) AS years
    FROM life
    WHERE year = 2007
    GROUP BY continent
    HAVING COUNT(*) > 5
    ORDER BY years DESC
"""))
