# An invented country. 40% carry a risk, and it makes a rare disease five times as frequent: 5 instead of 1 in 10,000 a year.
r = np.random.default_rng(4)
N = 5_000_000
risk = r.random(N) < 0.4
sick = r.random(N) < np.where(risk, 5e-4, 1e-4)
print(f"truth in the whole country: {sick[risk].mean() / sick[~risk].mean():.1f} times as frequent, {sick.sum():,} sick")

def ratio(a, b, c, d): return (a * d) / (b * c) if min(b, c) else np.nan
forward, backward, few = [], [], []
S, H = np.flatnonzero(sick), np.flatnonzero(~sick)
for _ in range(1000):
    i = (r.random(1000) * N).astype(int)                                  # follow 1,000 people for a year
    few.append(sick[i].sum())
    s, h = (g[(r.random(500) * len(g)).astype(int)] for g in (S, H))                   # ask 500 sick ones and 500 others
    a, b = risk[s].sum(), risk[h].sum()
    backward.append(ratio(a, 500 - a, b, 500 - b))
print(f"\nforwards,  1,000 people followed: {np.mean(few):.1f} fall ill on average, and nobody at all in {np.mean(np.array(few) == 0):.0%} of the studies")
print(f"backwards, 1,000 people asked:    odds ratio {np.median(backward):.1f}, usually between {np.quantile(backward, .025):.1f} and {np.quantile(backward, .975):.1f}")
need = int(np.ceil(100 / sick.mean()))
print(f"to see 100 sick people, one must follow {need:,} people for a year")
