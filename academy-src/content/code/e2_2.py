import sqlite3
import pandas as pd

db = sqlite3.connect(":memory:")
pd.read_csv("diamonds.csv").to_sql("diamonds", db, index=False)
plan = lambda q: db.execute("EXPLAIN QUERY PLAN " + q).fetchone()[3]

q = "SELECT AVG(price) FROM diamonds WHERE carat = 1.23"
print("no index     :", plan(q))
db.execute("CREATE INDEX by_carat ON diamonds (carat)")
print("with an index:", plan(q))
print("hidden key   :", plan("SELECT AVG(price) FROM diamonds WHERE carat * 100 = 123"))
db.execute("CREATE INDEX by_both ON diamonds (carat, price)")
print("covering     :", plan(q))
print("answer       :", round(db.execute(q).fetchone()[0], 2), "dollars, from", db.execute("SELECT COUNT(*) FROM diamonds WHERE carat = 1.23").fetchone()[0], "diamonds")
