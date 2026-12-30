import re, hashlib
from collections import Counter, defaultdict
book = open("alice.txt").read(); lines = book.split("\n"); M = 8                       # eight machines. None of them may see the whole book
pieces = [lines[i::M] for i in range(M)]
def owner(word): return int(hashlib.md5(word.encode()).hexdigest(), 16) % M             # everybody can work out who is responsible for a word
def job(add_up_first):
    sent = 0; boxes = [defaultdict(int) for _ in range(M)]
    for piece in pieces:                                                                 # map: each machine reads its own lines
        pairs = [(w, 1) for l in piece for w in re.findall(r"[a-z]+", l.lower())]
        if add_up_first: pairs = Counter(w for w, _ in pairs).items()
        for w, n in pairs: boxes[owner(w)][w] += n; sent += 1                             # shuffle: to the one who is responsible. reduce: add up
    return boxes, sent
boxes, a = job(False); boxes2, b = job(True); total = Counter({w: n for x in boxes for w, n in x.items()})
print(f"{sum(total.values()):,} words, {len(total):,} different ones. The most frequent:", ", ".join(f"{w} {n:,}" for w, n in total.most_common(5)))
print("same result as on a single machine:", total == Counter(re.findall(r"[a-z]+", book.lower())), "\n")
print(f"parcels sent, one for each word:         {a:,}\nparcels sent, if each adds up first:     {b:,}")
print("\nwords on the desk of each machine:       ", *[f"{sum(x.values()):6,}" for x in boxes]); print("different words on the desk of each one: ", *[f"{len(x):6,}" for x in boxes])
