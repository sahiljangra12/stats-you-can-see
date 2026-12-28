# Vienna, 1841 to 1846. Two maternity clinics in the same hospital: births and deaths of mothers
first  = {1841: (3036, 237), 1842: (3287, 518), 1843: (3060, 274), 1844: (3157, 260), 1845: (3492, 241), 1846: (4010, 459)}
second = {1841: (2442, 86), 1842: (2659, 202), 1843: (2739, 164), 1844: (2956, 68), 1845: (3241, 66), 1846: (3754, 105)}

print("year   first clinic   second clinic")
for y in first: print(f"{y}   {first[y][1] / first[y][0]:10.1%} {second[y][1] / second[y][0]:14.1%}")
total = lambda c: (sum(b for b, _ in c.values()), sum(d for _, d in c.values()))
(b1, d1), (b2, d2) = total(first), total(second)
print(f"\nall    {d1 / b1:10.1%} {d2 / b2:14.1%}     births {b1:,} and {b2:,}")
print(f"if the first had been like the second: {b1 * d2 / b2:.0f} deaths instead of {d1:,}")
