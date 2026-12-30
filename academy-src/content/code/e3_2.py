# The same table, stored in two ways: row after row, or column after column. What has to be read?
import math, pandas as pd
t = pd.read_csv("diamonds.csv").iloc[:20000]; cols = list(t.columns); n = len(t); text = lambda t, c: t[c].astype(str).to_list(); size = {c: sum(map(len, text(t, c))) + n for c in cols}
def pack(v):
    """each different entry once, as a list. Then for each place only its number in the list, or “so many times the same”"""
    words = set(v); bits = max(1, math.ceil(math.log2(len(words)))); runs = 1 + sum(a != b for a, b in zip(v, v[1:]))
    return sum(len(w) + 1 for w in words) + math.ceil(min(n * bits, runs * (bits + 16)) / 8), runs
small = {c: pack(text(t, c)) for c in cols}
print(f"{n:,} diamonds, {len(cols)} columns\n\nquestion: mean price of each cut. It needs 2 of the {len(cols)} columns\n   rows:              {sum(size.values()):9,} bytes have to be read\n   columns:           {size['cut'] + size['price']:9,}\n   columns, packed:   {small['cut'][0] + small['price'][0]:9,}")
print(f"\nand one single diamond, with everything about it: rows 1 place, columns {len(cols)} places")
u = t.sort_values(["cut", "color", "clarity"], kind="stable"); s = {c: pack(text(u, c)) for c in cols}; print("\npacked, in bytes     as in the file    sorted by cut, colour, clarity")
for c in ("cut", "color", "clarity", "price"): print(f"{c:18s} {small[c][0]:16,} {s[c][0]:33,}")
print(f"\nthe column cut, as “so many times the same”: {small['cut'][1]:,} entries. After sorting: {s['cut'][1]:,}")
