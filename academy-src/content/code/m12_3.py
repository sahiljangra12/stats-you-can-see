# How good was the alphabet of the telegraph? A dot lasts 1 unit, a dash 3, a gap inside a letter 1, after a letter 3.
morse = dict(zip("abcdefghijklmnopqrstuvwxyz", ".- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..".split()))
time = lambda s: sum(1 if c == "." else 3 for c in s) + len(s) - 1 + 3
T = np.array([time(morse[c]) for c in count])
mean = lambda t: (p * t).sum()
best = np.empty(26); best[np.argsort(-p)] = np.sort(T)           # the same 26 signs, the shortest for the most frequent letter
print(f"signs dealt by lot      {T.mean():.2f} units for each letter")
print(f"as in the alphabet      {mean(T):.2f}")
print(f"dealt as well as can be {mean(best):.2f}")
wrong = sorted(count, key=lambda c: (T - best)[list(count).index(c)] * p[list(count).index(c)])[::-1][:3]
print("letters that cost the most:", ", ".join(f"{c} {morse[c]}" for c in wrong))

# Shannon's limit for these signs: the C at which the sum of 2**(-C * time) over all signs is 1.
lo, hi = 0., 1.
xs = lambda C: (2.**(-C * T)).sum()
for _ in range(60):
    C = (lo + hi) / 2; lo, hi = (C, hi) if xs(C) > 1 else (lo, C)
print(f"\nno other choice of letters for these 26 signs carries more than {C:.3f} bits for each unit of time")
print(f"the alphabet carries {H(p) / mean(T):.3f}: {H(p) / mean(T) / C:.0%} of it")
