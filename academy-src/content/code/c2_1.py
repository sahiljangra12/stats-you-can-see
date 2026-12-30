import numpy as np, pandas as pd
x = np.array([2, 3, 5, 5, 8, 9, 13, 21, 34, 55.])                                    # ten numbers. Every program knows what a quartile is
rules = {"R, Julia, pandas, Excel QUARTILE.INC": "linear", "SPSS, Excel QUARTILE.EXC": "weibull", "Stata (summarize), SAS": "averaged_inverted_cdf"}
print(f"{'':38s} lower quarter    upper quarter")
for name, m in rules.items(): a, b = np.quantile(x, [.25, .75], method=m); print(f"{name:38s} {a:13.2f} {b:16.2f}")
print(f"\nspread, divided by n - 1 (R, Stata, SPSS, pandas): {x.std(ddof=1):.3f}     divided by n (NumPy): {x.std():.3f}")
half = np.array([.5, 1.5, 2.5, 3.5]); print("\nrounding", *half, "\n   to the even one (R, Python, Julia): ", *np.round(half).astype(int), "\n   upwards (Excel, Stata, SPSS):       ", *np.floor(half + .5).astype(int))
age = pd.Series([15, 72, np.nan, 40, 81])                                          # one person has not said how old she is
print(f"\nolder than 65:  Python, SPSS: {(age > 65).sum()}     Stata, where a gap counts as larger than any number: {(age.fillna(np.inf) > 65).sum()}")
