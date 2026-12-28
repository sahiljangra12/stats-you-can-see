# 1936: ten million ballots were sent out, more than two million came back. The published counts:
landon, roosevelt, sent = 1_293_669, 972_897, 10_000_000
answers = landon + roosevelt
poll, truth = roosevelt / answers, 0.61 / (0.61 + 0.37)          # share of the votes for these two
print(f"poll: {poll:.1%} for Roosevelt from {answers:,} answers. Margin of error: {1.96 * np.sqrt(poll * (1 - poll) / answers):.2%}")
print(f"election: {truth:.1%}. The poll was wrong by {truth - poll:.1%}")

# Suppose the ten million had been a perfect picture of the voters. Who must have answered?
print(f"\nwould be enough: {roosevelt / (sent * truth):.0%} of one side answer, and {landon / (sent * (1 - truth)):.0%} of the other")

# How many people drawn by lot make an equally large error on average?
worth = truth * (1 - truth) / (truth - poll)**2
print(f"worth as much as {worth:.1f} people drawn by lot")
r = np.random.default_rng(3)
for n in (6, 100, 1000):
    p = r.binomial(n, truth, 100_000) / n
    print(f"{n:5d} drawn by lot: closer to the truth than the poll in {np.mean(np.abs(p - truth) < truth - poll):.1%} of the cases")
