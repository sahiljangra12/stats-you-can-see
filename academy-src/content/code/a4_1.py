import numpy as np, pandas as pd

# 102 words from 18 old books. How often did each of 600 frequent words stand within four places of them?
w = pd.read_csv("words.csv", index_col="word_")
group, total = w.group_.drop("ALL"), w.loc["ALL"].iloc[1:].to_numpy(float)
N = w.drop("ALL").iloc[:, 1:].astype(float)
print(N.loc[["bread", "wine", "king", "whale"], ["the", "and", "eat", "drink", "white", "lord"]].astype(int).to_string())

def nearest(E, word, k=4):
    """Neighbours by the angle between arrows (cosine)."""
    U = E / np.linalg.norm(E, axis=1, keepdims=True)
    s = pd.Series(U @ U[list(N.index).index(word)], N.index).drop(word)
    return ", ".join(f"{a} {b:.2f}" for a, b in s.nlargest(k).items())

print("\nraw counts:")
for q in ("bread", "whale", "red"):
    print(f"  {q:6s}-> {nearest(N.to_numpy(), q)}")
