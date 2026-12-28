# Many teams look for effects. One idea in ten is true, and a true effect is 0.3 standard deviations.
r = np.random.default_rng(7)
effect, share, teams = 0.3, 0.1, 200_000
print("people    a true effect   of all results below 0.05,   size of the effects found,")
print("per group   is noticed        so many are true           true size = 1")
for n in (20, 50, 100, 175, 400):
    real = r.random(teams) < share
    se = np.sqrt(2 / n)                                         # standard error of a difference of two means
    d = r.normal(effect * real, se)
    hit = d / se > 1.96                                         # significant, and in the hoped-for direction
    power = hit[real].mean()
    print(f"{n:6d} {power:14.0%} {real[hit].mean():22.0%} {d[hit & real].mean() / effect:25.1f}")
