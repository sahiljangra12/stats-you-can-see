import numpy as np, pandas as pd
d = pd.read_csv("donation.csv"); T = d.pivot(index="state", columns="number", values="rate") * 100; Q = d.drop_duplicates("number").quarter.tolist()
# From summer 2011 on, everybody in California had to say yes or no when getting a driving licence. Before, one could leave the box empty.
ca, rest = T.loc["California"], T.drop("California"); B, A = [1, 2, 3], [4, 5, 6]; m = rest.mean()
print(f"share of people who are registered as organ donors, %\n\n                        {'     '.join(q.replace(' quarter ', '/') for q in Q)}"); print(f"California             {'  '.join(f'{v:8.1f}' for v in ca)}\n{len(rest)} other states        {'  '.join(f'{v:8.1f}' for v in m)}")
print(f"\nCalifornia, after minus before:       {ca[A].mean() - ca[B].mean():+.2f} points\nthe others, after minus before:       {m[A].mean() - m[B].mean():+.2f}\ndifference of the differences:        {(ca[A].mean() - ca[B].mean()) - (m[A].mean() - m[B].mean()):+.2f}")
print(f"\nCalifornia against the others, after: {ca[A].mean() - m[A].mean():+.1f}. But that was already so before: {ca[B].mean() - m[B].mean():+.1f}")
