# Four groups of ten people. Their bars are exactly the same. Are the groups?
r = np.random.default_rng(1)
def fit(x): x = np.array(x, float); return (x - x.mean()) / x.std(ddof=1) * 8 + 30        # mean 30, spread 8, always
groups = {"even": fit(r.normal(0, 1, 10)),
          "two camps": fit([1, 1.4, 1.2, .8, 1, 9, 9.3, 8.8, 9.1, 9.2]),
          "one outlier": fit([5, 5.2, 4.9, 5.1, 5, 4.8, 5.3, 5.1, 4.9, 12]),
          "still rising": fit(np.arange(10)**1.5)}
print("group           mean   error bar   each person, from 15 to 60")
for name, x in groups.items():
    row = [" "] * 46
    for v in x: row[int(np.clip(round(v) - 15, 0, 45))] = "o"
    print(f"{name:13s} {x.mean():6.1f} {x.std(ddof=1) / np.sqrt(10):9.1f}      |{''.join(row)}|")
print("\nmedians:", *[f"{np.median(x):.1f}" for x in groups.values()])
