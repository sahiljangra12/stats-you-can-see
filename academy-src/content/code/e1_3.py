# Every fact exactly once: four tables. And rules that the database itself defends.
run("""
PRAGMA foreign_keys = ON;
CREATE TABLE customer (id INTEGER PRIMARY KEY, name TEXT NOT NULL, street TEXT NOT NULL);
CREATE TABLE item     (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, price REAL CHECK (price > 0));
CREATE TABLE orders   (id INTEGER PRIMARY KEY, customer INTEGER NOT NULL REFERENCES customer);
CREATE TABLE line     (orders INTEGER REFERENCES orders, item INTEGER REFERENCES item, number INTEGER CHECK (number > 0), PRIMARY KEY (orders, item));
INSERT INTO customer VALUES (1, 'Ada', 'Mill Street 4'), (2, 'Emil', 'Harbour 9'), (3, 'Noor', 'Mill Street 4');
INSERT INTO item     VALUES (1, 'lamp', 30), (2, 'chair', 45), (3, 'table', 120), (4, 'shelf', 80);
INSERT INTO orders   VALUES (1, 1), (2, 2), (3, 1), (4, 3), (5, 2);
INSERT INTO line     VALUES (1, 1, 1), (1, 2, 2), (2, 1, 1), (3, 3, 1), (4, 2, 4), (5, 2, 1);
""")
whole = """SELECT o.id AS "order", c.name AS customer, c.street, i.name AS item, i.price, l.number
           FROM line l JOIN orders o ON o.id = l.orders JOIN customer c ON c.id = o.customer JOIN item i ON i.id = l.item ORDER BY 1, i.id"""
back = ask(whole)
print("nothing is lost:", back.sort_values(["order", "item"]).values.tolist() == t.sort_values(["order", "item"]).values.tolist())

run("UPDATE customer SET street = 'Garden Lane 2' WHERE id = 1")
print("Ada moves, one row changed. Streets in her orders:", ask(whole).query("customer == 'Ada'").street.unique().tolist())

for what, q in (("an order from nobody  ", "INSERT INTO orders VALUES (6, 99)"), ("a second lamp         ", "INSERT INTO item VALUES (5, 'lamp', 31)"),
                ("minus two chairs      ", "INSERT INTO line VALUES (2, 2, -2)"), ("delete Emil, keep orders", "DELETE FROM customer WHERE id = 2")):
    try: run(q); print(what, "accepted")
    except sqlite3.IntegrityError as e: print(f"{what:25s} refused: {e}")
