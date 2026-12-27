from bisect import bisect_left

class Page:                       # one block of the disk: sorted keys and, above the lowest level, children
    def __init__(self, keys, children=None):
        self.keys, self.children = keys, children

def build(keys, per_page):
    """A search tree from sorted keys, built from the bottom up."""
    level = [Page(keys[i:i + per_page]) for i in range(0, len(keys), per_page)]
    while len(level) > 1:
        level = [Page([c.keys[0] for c in level[i:i + per_page]], level[i:i + per_page]) for i in range(0, len(level), per_page)]
    return level[0]

def find(page, key):
    read = 1
    while page.children:
        i = bisect_left(page.keys, key + 1) - 1        # the last child that begins at or before the key
        page = page.children[max(i, 0)]
        read += 1
    return key in page.keys, read

for n in (100, 10_000, 1_000_000):
    tree = build(list(range(n)), 100)
    found, read = find(tree, n * 2 // 3)
    print(f"{n:>9,} rows: found {found} after {read} pages. Reading everything: {-(-n // 100):,} pages")
