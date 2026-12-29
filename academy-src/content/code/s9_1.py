import numpy as np
import pandas as pd
# Baseball, 1970. 18 players after their first 45 times at bat. How good will they be in the rest of the season?
d = pd.read_csv("batters.csv")
early, later = d.hits_first_45 / 45, d.later_average
mean = early.mean()
luck = mean * (1 - mean) / 45                                   # so much would 18 equally good players differ, by luck alone
seen = ((early - mean)**2).sum() / (len(d) - 3)                 # and so much do they really differ
keep = max(0, 1 - luck / seen)                                  # what is left of the differences when luck is taken off
better = mean + keep * (early - mean)
print(f"differences that luck alone would make: {luck**.5:.3f}, seen: {early.std():.3f}. Keep {keep:.0%} of each difference")
print("\nplayer              first 45   pulled in   rest of the season")
for i in (0, 1, 8, 16, 17): print(f"{d.player[i]:18s} {early[i]:8.3f} {better[i]:10.3f} {later[i]:12.3f}")
off = lambda guess: ((guess - later)**2).sum()
print(f"\nsum of the squared errors: {off(early):.4f} as measured, {off(better):.4f} pulled in, that is {off(early) / off(better):.1f} times less")
print(f"closer to the truth for {(abs(better - later) < abs(early - later)).sum()} of {len(d)} players")
