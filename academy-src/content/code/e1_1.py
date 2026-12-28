import sqlite3
import pandas as pd
db = sqlite3.connect(":memory:"); run = db.executescript
ask = lambda q: pd.read_sql(q, db)
# One big table. It looks practical: everything about an order in one row.
run("""
CREATE TABLE big (order_no INTEGER, customer TEXT, street TEXT, item TEXT, price REAL);
INSERT INTO big VALUES
 (1, 'Ada',  'Mill Street 4', 'lamp',  30), (2, 'Ada', 'Mill Street 4', 'chair', 45),
 (3, 'Emil', 'Harbour 9',     'lamp',  30), (4, 'Ada', 'Mill Street 4', 'table', 120);
""")
print(ask("SELECT * FROM big").to_string(index=False))

run("UPDATE big SET street = 'Garden Lane 2' WHERE order_no = 4")        # Ada has moved. Somebody corrects one row.
print("\nWhere does Ada live?\n", ask("SELECT DISTINCT street FROM big WHERE customer = 'Ada'").to_string(index=False))
run("DELETE FROM big WHERE order_no = 3")                                # Emil cancels his only order
print("\nWhere does Emil live?", len(ask("SELECT street FROM big WHERE customer = 'Emil'")), "answers")
print("What does a table cost? ", ask("SELECT price FROM big WHERE item = 'table'").price[0], " A new shelf for 80, not yet sold: no row to put it in")
