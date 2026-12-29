# 300 schools. What pupils bring from home differs. What the schools add differs, too, but less. Which school is good?
r = np.random.default_rng(62); S = 300; size = (30 + 370 * r.random(S) ** 2).astype(int); home = .5 * g(S); add = .2 * g(S)
start = home + g(S) / np.sqrt(size); end = home + add + g(S) / np.sqrt(size)                       # means of the classes at the beginning and at the end
gain = end - start; b = np.polyfit(start, end, 1); fair = end - np.polyval(b, start); w = add.var() / (add.var() + 2 / size); shrunk = w * fair
top = lambda x: set(np.argsort(-x)[:30]); true = top(add)
print("list of the best 30       agrees with what the school adds    of the 30 truly best    small schools in the list")
for name, x in (("marks at the end", end), ("gain", gain), ("given the start", fair), ("and careful with small ones", shrunk)): print(f"{name:28s} {np.corrcoef(x, add)[0, 1]:18.2f} {len(top(x) & true):28d} {sum(size[i] < 60 for i in top(x)):25d}")
print(f"\nsmall schools: {np.mean(size < 60):.0%} of all")
end2 = home + add + g(S) / np.sqrt(size); start2 = home + g(S) / np.sqrt(size); gain2 = end2 - start2; T = list(top(gain))
print(f"the 30 with the largest gain: {gain[T].mean():+.2f}. The same 30 a year later: {gain2[T].mean():+.2f}. All together: {gain.mean():+.2f}")
