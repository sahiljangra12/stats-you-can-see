# Seven bridges of Koenigsberg. Can one walk over each exactly once?
bridges = [("north", "island"), ("north", "island"), ("south", "island"), ("south", "island"),
           ("north", "east"), ("south", "east"), ("island", "east")]

def degrees(edges):
    d = {}
    for a, b in edges:
        d[a] = d.get(a, 0) + 1; d[b] = d.get(b, 0) + 1
    return d

def walk_exists(edges, here=None):
    """Try everything."""
    if not edges: return True
    starts = [here] if here else list(degrees(edges))
    return any(walk_exists(edges[:i] + edges[i + 1:], b if s == a else a)
               for s in starts for i, (a, b) in enumerate(edges) if s in (a, b))

print("bridges at each piece of land:", degrees(bridges))
print("a walk over all seven:", walk_exists(bridges))
for extra in [("north", "south"), ("north", "island"), ("island", "east")]:
    e = bridges + [extra]
    print(f"with one more, {extra[0]} to {extra[1]}: odd places {sum(v % 2 for v in degrees(e).values())}, walk {walk_exists(e)}")
