# The night breaks off in the middle, and is started again. How many sales are in the table afterwards?
import sqlite3, numpy as np
r = np.random.default_rng(42); D = 30; raw = {d: [(d, i, 5 + int(r.random() * 40)) for i in range(1000)] for d in range(1, D + 1)}; trouble = {4: 1, 11: 2, 23: 1}       # on day 11 it breaks twice
def month(load):
    db = sqlite3.connect(":memory:", isolation_level=None); db.execute("create table sale(day, number, pounds)")
    for d in raw:
        for t in range(trouble.get(d, 0) + 1):
            try: load(db, d, breaks=t < trouble.get(d, 0))
            except IOError: pass
    return db
def put(db, d, breaks):
    for k, row in enumerate(raw[d]):
        if breaks and k == 600: raise IOError("the line is dead")
        db.execute("insert into sale values(?, ?, ?)", row)
def append(db, d, breaks): put(db, d, breaks)                                       # simply writes behind what is there
def replace(db, d, breaks):                                                         # all or nothing, and the day is cleared first
    db.execute("begin")
    try: db.execute("delete from sale where day = ?", (d,)); put(db, d, breaks); db.execute("commit")
    except IOError: db.execute("rollback"); raise
true = sum(p for d in raw for _, _, p in raw[d]); print(f"the truth: {D * 1000:,} sales, {true:,} pounds\n")
for f in (append, replace):
    db = month(f); n, s = db.execute("select count(*), sum(pounds) from sale").fetchone(); print(f"{f.__name__:8s} {n:7,} sales, {s:9,} pounds   {s / true - 1:+.1%}")
    for d in (5, 6): f(db, d, False)
    print(f"         day 5 and 6 once more, to be safe: {db.execute('select count(*) from sale').fetchone()[0]:,} sales")
# In March somebody notices: since day 12 the prices were already in euros. The table only holds what was made of them.
rate = 1.25; wrong = sum(p * rate for d in raw for _, _, p in raw[d]); right = sum(p * (rate if d < 12 else 1) for d in raw for _, _, p in raw[d])
print(f"\ntable in euros so far {wrong:,.0f}. It should be {right:,.0f}\nraw rows kept: change one line, calculate {D} days again, done.   raw rows thrown away: {19 * 1000:,} rows can no longer be checked")
