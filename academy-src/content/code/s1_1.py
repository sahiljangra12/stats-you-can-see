import numpy as np
# Four small data sets, published by Francis Anscombe in 1973
x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
sets = {
    "one":   (x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    "two":   (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    "three": (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    "four":  ([8] * 7 + [19] + [8] * 3, [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])}

print("set    mean x  mean y  sd y  correlation  line")
for name, (a, b) in sets.items():
    a, b = np.array(a, float), np.array(b); k, c = np.polyfit(a, b, 1)
    print(f"{name:6s} {a.mean():5.1f} {b.mean():7.2f} {b.std(ddof=1):6.2f} {np.corrcoef(a, b)[0, 1]:9.2f}      y = {c:.1f} + {k:.2f} x")
