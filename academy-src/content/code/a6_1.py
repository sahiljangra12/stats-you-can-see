import numpy as np
from collections import Counter, defaultdict
text = " ".join(open("alice.txt").read().lower().split()); text = "".join(c for c in text if c in "abcdefghijklmnopqrstuvwxyz .,!?'-"); cut = len(text) * 9 // 10
book, new = text[:cut], text[cut:]; signs = sorted(set(text)); print(f"{len(text):,} characters of “Alice in Wonderland”, {len(signs)} different ones")
def count(book, k):
    """after each piece of k characters: what came next, and how often?"""
    T = [defaultdict(Counter) for _ in range(k + 1)]
    for m in range(k + 1):
        for i in range(m, len(book)): T[m][book[i - m:i]][book[i]] += 1
    return T
def chance(T, past, c, k):                                      # mix long and short pieces: long ones count more if they are well known
    p = 1 / len(signs)
    for m in range(k + 1):
        q = T[m].get(past[len(past) - m:]) if m else T[0][""]
        if q: n = sum(q.values()); u = len(q); p = (q[c] + u * p) / (n + u)
    return p
def bits(T, s, k): return -np.mean([np.log2(chance(T, s[max(0, i - k):i], s[i], k)) for i in range(k, len(s))])
def write(T, k, n, seed=1):
    r = np.random.default_rng(seed); out = "alice "
    for u in r.random(n): p = np.array([chance(T, out[-k:] if k else "", c, k) for c in signs]); out += signs[min(len(signs) - 1, int((p.cumsum() < u * p.sum()).sum()))]
    return out[6:]
big = count(book, 7); print("\nlooks back    bits a character, in the book    in new pages    how it writes")
for k in (0, 1, 2, 3, 5, 7): print(f"{k:6d} {bits(big, book[:6000], k):23.2f} {bits(big, new, k):21.2f}       {write(big, k, 56)}")
