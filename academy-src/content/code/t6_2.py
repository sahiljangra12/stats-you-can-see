# Nine people have to decide: yes or no. Each one is right in 65% of cases. How should they talk?
import numpy as np
r = np.random.default_rng(62); N, P, G = 20000, .65, 9
own = r.random((N, G)) < P                                                         # what each one thinks before the meeting
def round_table(follow):
    """one after the other speaks. If the others so far lean to one side by two votes, one joins them with the chance `follow`"""
    said = np.zeros((N, G), bool); lead = np.zeros(N); u = r.random((N, G))
    for j in range(G): join = (abs(lead) >= 2) & (u[:, j] < follow); said[:, j] = np.where(join, lead > 0, own[:, j]); lead += np.where(said[:, j], 1, -1)
    return said
print("way of deciding                                      right    all of one opinion")
votes = own.sum(1); print(f"one of them alone                                   {own[:, 0].mean():6.1%}\nall write it down first, then the majority          {(votes > 4).mean():6.1%} {((votes == 0) | (votes == G)).mean():14.0%}")
for f, name in ((.5, "one after the other, half of them join in"), (1, "one after the other, everybody joins in")): s = round_table(f).sum(1); print(f"{name:51s} {(s > 4).mean():6.1%} {((s == 0) | (s == G)).mean():14.0%}")
boss = r.random(N) < P; s = np.where(r.random((N, G - 1)) < .7, boss[:, None], own[:, 1:]).sum(1) + boss; print(f"the boss speaks first, and 70% agree with him       {(s > 4).mean():6.1%} {((s == 0) | (s == G)).mean():14.0%}")
print("\npeople    right, if all write first"); [print(f"{g:6d} {(r.random((N, g)) < P).sum(1).__gt__(g / 2).mean():20.0%}") for g in (1, 3, 9, 25, 101)]
