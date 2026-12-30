# A new model is better on average. But for 4% of the orders, those to the island, it is far off. Nobody knows this yet.
r = np.random.default_rng(103); bell = lambda n: np.sqrt(-2 * np.log(1 - r.random(n))) * np.cos(2 * np.pi * r.random(n)); H, A = 24, 1000                     # a day, a thousand orders an hour
island = r.random((H, A)) < .04; old = abs(3.0 * bell((H, A))); new = abs(2.2 * bell((H, A)) + 25 * island); angry = lambda m: m > 12
print(f"mean mistake: old {old.mean():.2f} minutes, new {new[~island].mean():.2f}, and with the island {new.mean():.2f}\n")
def day(share):
    """a share of the orders gets the new one. Every hour we compare the angry ones, and stop if it cannot be luck"""
    who = r.random((H, A)) < share; hurt = 0; a = [0, 0]; n = [0, 0]
    for h in range(H):
        for g, m in ((0, old), (1, new)): k = who[h] == g; a[g] += angry(m[h])[k].sum(); n[g] += k.sum()
        hurt += (angry(new[h]) & who[h]).sum()
        if n[0] and n[1]:
            p = sum(a) / sum(n); z = (a[1] / n[1] - a[0] / n[0]) / np.sqrt(p * (1 - p) * (1 / n[0] + 1 / n[1]) + 1e-12)
            if z > 4: return hurt, f"stopped after {h + 1} hour{'s' if h else ''}"
    return hurt, "nobody has noticed it"
print(f"{'all at once':46s}{day(1.)[0]:5d} angry people   {day(1.)[1]}"); D = [day(.05) for _ in range(200)]; print(f"{'one in twenty first, mean of 200 such days':46s}{np.mean([a for a, _ in D]):5.0f} angry people   noticed on {np.mean(['stopped' in s for _, s in D]):.0%} of the days"); print(f"{'in the shadow: it calculates, nobody sees it':46s}{0:5d} angry people   after 1 hour: {angry(new[0]).sum()} against {angry(old[0]).sum()}")
# A chat program for the same shop. Somebody improves its instructions. Two hundred questions with known answers, before and after.
from math import comb
kind = np.repeat(["where is it", "opening hours", "refund", "allergy"], 50); was = r.random(200) < .82; now = np.where(kind == "refund", was & (r.random(200) < .74), was | (r.random(200) < .45))
won, lost = (now & ~was).sum(), (was & ~now).sum(); p = min(1, 2 * sum(comb(won + lost, i) for i in range(min(won, lost) + 1)) / 2 ** (won + lost))
print(f"\nright before {was.sum()} of 200, right after {now.sum()}. New ones right: {won}. No longer right: {lost}. By chance alone: {p:.0%}"); print("  ", "   ".join(f"{k}: {was[kind == k].sum()} -> {now[kind == k].sum()}" for k in dict.fromkeys(kind)))
