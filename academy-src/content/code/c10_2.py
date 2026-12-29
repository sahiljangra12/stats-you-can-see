# Where does the time go? Do not guess. Count.
from collections import Counter
work = Counter(); words = ("the time you think you save is the time you spend on the wrong line " * 60).split()
def clean(w): work["clean"] += len(w); return w.strip().lower()
def known(w, seen): work["search"] += (seen.index(w) if w in seen else len(seen)) + 1; return w in seen
def report(c): work["report"] += len(c)
def run(texts, quick):
    work.clear(); seen = {} if quick else []; names = [f"{w}{i % 211}" for i, w in enumerate(texts)]
    for w in names:
        w = clean(w)
        if quick: work["search"] += 1; seen[w] = 1
        elif not known(w, seen): seen.append(w)
    report(seen); return dict(work), sum(work.values())
a, A = run(words, False); b, B = run(words, True)
for k in a: print(f"{k:8s} {a[k]:9,d} steps {a[k] / A:7.1%}")
print(f"together {A:9,d}\n\nmake “clean” twice as fast: {A / (A - a['clean'] / 2):.2f} times as fast in all\nreplace the search by a dictionary: {A / B:.0f} times as fast")
