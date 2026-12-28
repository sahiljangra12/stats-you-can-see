from itertools import combinations
# Which column decides which? Let the computer look for facts that are stored more than once.
t = pd.DataFrame([(1, "Ada", "Mill Street 4", "lamp", 30, 1), (1, "Ada", "Mill Street 4", "chair", 45, 2), (2, "Emil", "Harbour 9", "lamp", 30, 1),
                  (3, "Ada", "Mill Street 4", "table", 120, 1), (4, "Noor", "Mill Street 4", "chair", 45, 4), (5, "Emil", "Harbour 9", "chair", 45, 1)],
                 columns=["order", "customer", "street", "item", "price", "number"])
def decides(a, b): return bool((t.groupby(list(a))[b].nunique() == 1).all())

found = []
for k in (1, 2):
    for a in combinations(t.columns, k):
        for b in t.columns:
            if b not in a and decides(a, b) and not any(set(x) < set(a) and y == b for x, y in found): found.append((a, b))
for a, b in found: print(" + ".join(a), "->", b)
key = [a for k in (1, 2) for a in combinations(t.columns, k) if all(b in a or decides(a, b) for b in t.columns)]
print("\none row is found by:", [" + ".join(a) for a in key][0])
print("customer decides street, and stands in", len(t), "rows for", t.customer.nunique(), "customers:", len(t) - t.customer.nunique(), "copies too many")
