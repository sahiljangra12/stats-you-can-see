import sqlite3, numpy as np
r = np.random.default_rng(31); N = 20000; pick = lambda n: (r.random(N) * n).astype(int) + 1
db = sqlite3.connect(":memory:"); q = db.execute                                    # a shop. In the middle the sales, around them what one wants to know about them
q("create table product(id integer primary key, name, kind)"); q("create table shop(id integer primary key, town, country)"); q("create table day(id integer primary key, month, weekday)"); q("create table sale(product, shop, day, pieces, euro)")
P = [("bread", "food"), ("milk", "food"), ("soap", "house"), ("lamp", "house"), ("book", "paper"), ("pen", "paper")]; T = [("Lyon", "France"), ("Nice", "France"), ("Graz", "Austria"), ("Linz", "Austria"), ("Porto", "Portugal")]
db.executemany("insert into product(name, kind) values(?, ?)", P); db.executemany("insert into shop(town, country) values(?, ?)", T); db.executemany("insert into day(month, weekday) values(?, ?)", [(1 + i // 30, i % 7) for i in range(360)])
price = np.array([3, 1, 2, 30, 15, 2]); p, s, d, n = pick(6), pick(5), pick(360), pick(4); db.executemany("insert into sale values(?, ?, ?, ?, ?)", zip(p.tolist(), s.tolist(), d.tolist(), n.tolist(), (n * price[p - 1]).tolist()))
print("Question 1: how much did each kind bring in each country?\n")
for a, b, c, k in q("select country, kind, sum(euro), count(*) from sale join product on product = product.id join shop on shop = shop.id group by country, kind order by country, 3 desc"): print(f"   {a:10s} {b:6s} {c:9,} euro from {k:5,} sales")
print("\nQuestion 2, which nobody had thought of: is Saturday stronger? (0 = Monday)\n")
print("  ", *[f"{w}: {e:,}" for w, e in q("select weekday, sum(euro) from sale join day on day = day.id group by weekday")])
wide = sum(len(P[i - 1][0]) + len(P[i - 1][1]) + len(T[j - 1][0]) + len(T[j - 1][1]) for i, j in zip(p, s)); star = sum(len(a) + len(b) for a, b in P + T)
print(f"\nletters for names and towns:  written beside every sale {wide:,}     written once {star:,}")
