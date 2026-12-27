# Four cards. Each has a letter on one side and a number on the other. We see: A, K, 4, 7.
# Rule: if there is a vowel on one side, there is an even number on the other. Which cards must be turned?
from itertools import combinations
seen = ["A", "K", "4", "7"]
letters, numbers = ["A", "K"], ["4", "7"]

def breaks(a, b):
    letter, number = (a, b) if a in letters else (b, a)
    return letter == "A" and number == "7"

def hidden(card):
    return numbers if card in letters else letters

worlds = list(product(*[hidden(c) for c in seen]))
broken = lambda w: any(breaks(c, h) for c, h in zip(seen, w))
print(len(worlds), "possible worlds, the rule is broken in", sum(map(broken, worlds)))

def finds_every_break(turn):
    return all(any(breaks(seen[i], w[i]) for i in turn) for w in worlds if broken(w))

for size in range(1, 5):
    good = [t for t in combinations(range(4), size) if finds_every_break(t)]
    print(f"turn {size}:", [" and ".join(seen[i] for i in t) for t in good] or "never enough")
    if good: break
