# Where does the word "bank" live in these books? And how good are the arrows overall?
unit = lambda A: A / np.linalg.norm(A, axis=1, keepdims=True)
i = list(N.index).index("bank")
S = pd.Series(unit(E) @ unit(E)[i], N.index)
print("bank ->", nearest(E, "bank", 6))
print("closeness to river, hill, shore :", S[["river", "hill", "shore"]].mean().round(2))
print("closeness to money, gold, silver:", S[["money", "gold", "silver"]].mean().round(2))

keep = (group != "other").to_numpy(); G = group[keep].to_numpy()
def hits(A):
    C = unit(A)[keep] @ unit(A)[keep].T; np.fill_diagonal(C, -9)
    return np.mean(G[C.argmax(1)] == G)
luck = np.mean([(G == g).sum() - 1 for g in G]) / (len(G) - 1)
print(f"\nnearest neighbour comes from the same group (family, food, colours ...), {keep.sum()} words")
print(f"by luck {luck:.0%}   raw counts {hits(R):.0%}   surprise, 600 numbers {hits(P):.0%}")
for k in (2, 5, 10, 20, 50):
    print(f"  {k:3d} directions: {hits(U[:, :k] * np.sqrt(s[:k])):.0%}")
