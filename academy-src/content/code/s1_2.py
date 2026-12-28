# Look: a drawing made of letters is enough
def draw(a, b, rows=9, cols=34):
    g = [[" "] * cols for _ in range(rows)]
    for u, v in zip(a, b): g[rows - 1 - int((v - 3) / 10 * (rows - 1) + .5)][int((u - 4) / 15 * (cols - 1) + .5)] = "o"
    return ["|" + "".join(r) for r in g] + ["+" + "-" * cols]

for left, right in (("one", "two"), ("three", "four")):
    print(f"{left:38s}{right}")
    for p, q in zip(draw(*sets[left]), draw(*sets[right])): print(f"{p:38s}{q}")

# What one point does
a, b = (np.array(v, float) for v in sets["three"]); i = b.argmax()
print("\nset three without its highest point: correlation", np.corrcoef(np.delete(a, i), np.delete(b, i))[0, 1].round(4))
a, b = (np.array(v, float) for v in sets["four"]); i = a.argmax()
print("set four without its far point: spread of x =", np.delete(a, i).std())
