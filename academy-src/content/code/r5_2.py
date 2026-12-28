from math import comb
# London, 1948. 107 patients with tuberculosis of the lungs. Envelopes decide who gets streptomycin.
got, died_got, bed, died_bed = 55, 4, 52, 14
print(f"dead after six months: {died_got / got:.0%} with streptomycin, {died_bed / bed:.0%} with bed rest alone")

# Suppose the medicine had done nothing. Then the same 18 would have died in either group,
# and only the envelopes would have decided on which side they lie.
n, dead = got + bed, died_got + died_bed
ways = [comb(got, k) * comb(bed, dead - k) for k in range(dead + 1)]
print(f"4 or fewer of the 18 in the first group: {sum(ways[:died_got + 1]) / comb(n, dead):.2%} of all envelopes")

r = np.random.default_rng(2)
deal = (np.argsort(r.random((50000, n)), 1)[:, :dead] < got).sum(1)
print(f"dealt 50,000 times:                      {np.mean(deal <= died_got):.2%}")
diff = died_bed / bed - died_got / got
se = (died_got * (got - died_got) / got**3 + died_bed * (bed - died_bed) / bed**3)**.5
print(f"difference {diff:.0%}, usual range {diff - 1.96 * se:.0%} to {diff + 1.96 * se:.0%}")
