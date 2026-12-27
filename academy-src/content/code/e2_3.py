# What an index costs. Count the pages of 4,096 bytes that the database needs.
def pages(*columns):
    d = sqlite3.connect(":memory:")
    pd.read_csv("diamonds.csv").to_sql("diamonds", d, index=False)
    before = d.execute("PRAGMA page_count").fetchone()[0]
    for c in columns:
        d.execute(f"CREATE INDEX i_{c.replace(', ', '_')} ON diamonds ({c})")
    return before, d.execute("PRAGMA page_count").fetchone()[0]

base, _ = pages()
for c in (["carat"], ["cut"], ["carat, price"], ["carat", "cut", "color", "clarity", "price"]):
    print(f"{len(c)} index on {'; '.join(c):38} +{100 * (pages(*c)[1] / base - 1):3.0f}% pages")

# How choosy is each column? An index helps if few rows share a value.
print()
for c in ("carat", "price", "cut", "color"):
    n, distinct = db.execute(f"SELECT COUNT(*), COUNT(DISTINCT {c}) FROM diamonds").fetchone()
    print(f"{c:6} {distinct:6,} different values, on average {n / distinct:8,.1f} rows for each")
