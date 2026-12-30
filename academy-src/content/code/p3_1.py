# A piece of the book of life, 3,000 letters, with four genes. A machine reads 6,000 scraps of 50 letters from a patient.
import numpy as np
r = np.random.default_rng(31); L = 3000; book = (r.random(L) * 4).astype(np.int8); genes = {"A": (200, 500), "B": (900, 1500), "C": (1800, 2000), "D": (2300, 2800)}; busy = {"A": 1, "B": 4, "C": 6, "D": .5}
mother, father = book.copy(), book.copy(); spot = 1234; father[spot] = (book[spot] + 2) % 4                      # one letter is different, in one of the two copies
w = np.concatenate([np.full(b - a - 49, busy[g]) for g, (a, b) in genes.items()]); at = np.concatenate([np.arange(a, b - 49) for a, b in genes.values()]); w = np.cumsum(w / w.sum())
start = at[np.searchsorted(w, r.random(6000))]; scraps = np.array([(father if h else mother)[s:s + 50] for s, h in zip(start, r.random(6000) < .5)]); wrong = r.random(scraps.shape) < .01; scraps = np.where(wrong, (scraps + 1 + (r.random(scraps.shape) * 3).astype(np.int8)) % 4, scraps)
# Where does each scrap belong? Look up twelve letters in an index, then compare the rest.
index = {}; [index.setdefault(book[i:i + 12].tobytes(), []).append(i) for i in range(L - 11)]
def place(s):
    for o in (0, 12, 24, 36):
        for i in index.get(s[o:o + 12].tobytes(), []):
            if 0 <= i - o <= L - 50 and (book[i - o:i - o + 50] != s).sum() <= 5: return i - o
    return -1
found = np.array([place(s.astype(np.int8)) for s in scraps]); print(f"placed: {(found >= 0).mean():.1%}, of these at the right spot: {(found == start)[found >= 0].mean():.1%}\n\ngene   letters    scraps    scraps for each 1,000 letters")
for g, (a, b) in genes.items(): n = ((found >= a) & (found < b)).sum(); print(f"  {g} {b - a:9d} {n:9,d} {n / (b - a) * 1000:18,.0f}")
seen = np.zeros((L, 4), int); [np.add.at(seen, (np.arange(f, f + 50), s), 1) for f, s in zip(found, scraps) if f >= 0]; depth = seen.sum(1); other = depth - seen[np.arange(L), book]
print(f"\nplaces where at least one scrap says something else than the book: {(other > 0).sum():,}\nplaces where at least a fifth of the scraps does:"); [print(f"   letter {i}: {'ACGT'[book[i]]} in the book, {'ACGT'[int(np.where(np.arange(4) == book[i], -1, seen[i]).argmax())]} in {other[i]} of {depth[i]} scraps") for i in np.flatnonzero((depth >= 20) & (other >= .2 * depth))]
