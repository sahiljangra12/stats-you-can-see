# 200 nights. Each night the lamp was green: no step has reported an error. Was everything right?
import numpy as np
r = np.random.default_rng(43); N = 200; wave = np.array([1, 1.02, 1, 1.05, 1.2, 1.5, .7]); days = []
for d in range(N): n = int(1000 * wave[d % 7] * (.92 + .16 * r.random())); days.append(20 + 20 * (r.random(n) + r.random(n)))
truth = sum(x.sum() for x in days)
days[40] = days[40][:0]; days[77] = days[76].copy(); days[120] = days[120] * 100; x = days[160].copy(); x[r.random(len(x)) < .4] = np.nan; days[160] = x      # four things that really happen
planted = {40: "empty file", 77: "yesterday's file again", 120: "cents in place of euros", 160: "40% of the prices missing"}
tests = {"are there any rows at all?": lambda d: len(days[d]) == 0, "about as many as a week ago?": lambda d: d > 6 and not .7 < len(days[d]) / max(1, len(days[d - 7])) < 1.4, "is less than 5% missing?": lambda d: len(days[d]) and np.isnan(days[d]).mean() > .05,
         "is the mean price between 30 and 50?": lambda d: len(days[d]) and not 30 < np.nanmean(days[d]) < 50, "is it a new file?": lambda d: d > 0 and np.array_equal(days[d], days[d - 1], equal_nan=True)}
seen = {}
for t, f in tests.items(): hit = [d for d in range(N) if f(d)]; [seen.setdefault(d, []).append(t) for d in hit]; print(f"{t:38s} night {', '.join(map(str, hit)) or 'none'}")
print(); [print(f"night {d}: {w:28s} found by {len(seen.get(d, []))} of 5") for d, w in planted.items()]; print("false alarms:", [d for d in seen if d not in planted])
now = sum(np.nansum(x) for x in days); print(f"\nsum of all nights, true: {truth / 1e6:.2f} million.   with a green lamp: {now / 1e6:.2f} million ({now / truth - 1:+.0%})")
kept = [d for d in range(N) if d not in seen]; print(f"with the tests, {N - len(kept)} nights are held back, and somebody looks")
