import numpy as np, pandas as pd
c = pd.read_csv("co2.csv").co2.to_numpy()                                          # numbers that come one by one, and are gone again
n, mean, S = 0, 0., 0.
for x in c: n += 1; old = mean; mean += (x - mean) / n; S += (x - old) * (x - mean)    # Welford, 1962: three numbers are enough
print(f"seen one by one: {n} numbers, mean {mean:.3f}, spread {np.sqrt(S / (n - 1)):.3f}\nall at once:                  mean {c.mean():.3f}, spread {c.std(ddof=1):.3f}\n")
# But what is the mean of something that does not end? One has to say how far back.
smooth = {.02: c[0], .2: c[0]}; window = []
print("after    mean of all    last 12    slowly forgotten    quickly forgotten    in truth now")
for i, x in enumerate(c, 1):
    window = (window + [x])[-12:]
    for a in smooth: smooth[a] += a * (x - smooth[a])
    if i in (12, 120, 240, 444): print(f"{i:5d} {c[:i].mean():14.1f} {np.mean(window):10.1f} {smooth[.02]:19.1f} {smooth[.2]:20.1f} {x:15.1f}")
print("\nto remember: the mean of all 2 numbers, the window 12, the forgetting one 1")
